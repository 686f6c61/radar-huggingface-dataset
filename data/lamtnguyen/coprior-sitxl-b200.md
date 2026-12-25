# LamTNguyen/coprior-sitxl-b200

## Resumen

CoPrior-XL/2 400K en B200 es un repositorio de entrenamiento autocontenido que reproduce el pipeline de CoPrior sobre SiT-XL/2, un modelo de difusión basado en transformers con 685 millones de parametros. El autor, LamTNguyen, empaqueta codigo, wheels de Python 3.11 y torch 2.7.1+cu128, y datos auxiliares necesarios para ejecutar el entrenamiento en GPUs NVIDIA B200 (admitiendo tambien configuraciones de 1, 2, 4 u 8 GPUs). El objetivo es entrenar conjuntamente SiT-XL/2, DINOv2-B (solo los 4 bloques finales) y un prior de 30,86 millones de parametros que modela la distribucion de la representacion CLS en linea sobre `c0.detach()`, con una fase de cooldown posterior de 10.000 pasos en la que SiT y DINO se congelan.

El entrenamiento usa un batch global de 256 y una funcion de perdida compuesta: loss de imagen mas 0,5 veces REPA, sin que la loss del prior propague gradientes a SiT ni a DINO. Se ejecuta en 400.000 pasos con checkpoints cada 2.500 iteraciones y evaluaciones FID-50K en los hitos 50K, 100K, 200K y 400K. El repositorio tiene un tamano de 0,2 GB y licencia MIT, pero no publica pesos entrenados: es un paquete de entrenamiento reproducible, no un modelo listo para inferencia.

Es relevante para investigadores que necesitan reproducir experimentos de priors sobre modelos de difusion en hardware Blackwell (B200) y para equipos que quieran auditar o reutilizar infraestructura de entrenamiento con REPA. La arquitectura subyacente es SiT (Scalable Interpolant Transformers) para generacion de imagenes condicionada por el prior CLS, con DINOv2-B como extractor de representaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SiT-XL/2 (difusion en transformers) + DINOv2-B + prior MLP de 30,86M sobre CLS |
| Parametros totales | 685M (SiT-XL/2) + DINOv2-B + 30,86M (prior) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusion de imagenes, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (generacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`latest.pt`, ~12 GB por checkpoint); no publicados en el repo |

## Arquitectura y entrenamiento

El modelo subyacente SiT-XL/2 (685M parametros) es un transformer de difusion que genera imagenes latentes condicionadas por una representacion CLS producida por un prior. Ese prior tiene 30,86 millones de parametros y aprende en linea la distribucion de la etiqueta CLS usando `c0.detach()` como entrada, de forma que la loss del prior no modifica el gradiente de SiT ni de DINOv2-B. El entrenamiento se realiza en un unico stage donde SiT, los 4 bloques finales de DINOv2-B y el prior se actualizan simultaneamente con learning rates distintos: 1e-4 para SiT, 2e-5 para DINO a partir del paso 5.000 y 3e-4 para el prior.

Tras 400.000 pasos, SiT y DINO se congelan y se ejecuta un cooldown de 10.000 pasos entrenando solo el prior. La loss de imagen se complementa con 0,5 veces REPA (Representation Alignment), siguiendo el trabajo de sihyun-yu/REPA. El batch global es de 256 imagenes repartidas entre 1, 2, 4 u 8 GPUs. Los hitos de evaluacion con FID-50K se realizan en los pasos 50K, 100K, 200K y 400K; en el paso 400K se evaluan diez configuraciones (SDE-250, Prior-CFG y Euler con 2, 3 y 5 pasos). El dataset de entrenamiento es ImageNet en formato latente, descargado de repos de Hugging Face junto con DINOv2-B y SD-VAE.

## Capacidades

- Generacion de imagenes condicionadas mediante SiT-XL/2 con representaciones CLS muestreadas por el prior.
- Entrenamiento reproducible de un prior de distribucion CLS sobre representaciones de DINOv2-B.
- Pipeline completo de entrenamiento conjunto (SiT + DINO + prior) con reanudacion desde `latest.pt`.
- Evaluacion automatica de FID-50K en hitos y multiples configuraciones de sampler.
- Gestion de checkpoints con retencion de los hitos 50K, 100K, 200K y 400K antes y despues del cooldown.
- Integracion con Hugging Face Hub para subir checkpoints y resultados (`HF_REPO`, `HF_VISIBILITY`).
- Registro de metricas opcional en Weights & Biases (`ENABLE_WANDB=1`).
- Soporte multi-GPU mediante escalado de micro-batch y acumulacion de gradientes.
- Scripts de setup, fetch, smoke y start para ejecucion desatendida.

## Casos de uso

- Reproduccion de experimentos de CoPrior: un laboratorio puede ejecutar `bash b200.sh start` en un nodo B200 para regenerar la curva de entrenamiento y los FID-50K publicados en el hito 400K sin depender de pesos preentrenados.
- Auditoria de infraestructura de difusion: el repo empaqueta wheels, Python 3.11 y torch 2.7.1+cu128, lo que permite verificar que un entorno Blackwell reproduce exactamente las dependencias originales antes de invertir horas de computo.
- Estudio de priors sobre representaciones congeladas: investigadores que trabajan en destilacion de CLS podem sustituir el prior de 30,86M por variantes propias y comparar FID-50K con las diez configuraciones incluidas.
- Desarrollo de samplers eficientes: la evaluacion con Euler de 2, 3 y 5 pasos frente a SDE-250 permite medir el compromiso calidad-coste computacional de distintos esquemas de difusion.
- Entrenamiento transferido a otros dominios: el pipeline de REPA con SiT-XL/2 y DINOv2-B es reutilizable cambiando el dataset latente (por ejemplo, a un dataset propio) para entrenar priors de clases especificas.
- Punto de partida para destilacion hacia modelos mas pequenos: los checkpoints intermedios (50K, 100K, 200K) permiten entrenar estudiantes a distintas fases del maestro sin partir desde cero.
- Almacenamiento de checkpoints con subida automatica a HF Hub: equipos con nodos efimeros pueden configurar `HF_REPO` para conservar los hitos (~12 GB cada uno) fuera del nodo local.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. El README describe un protocolo de evaluacion (FID-50K en los pasos 50K, 100K, 200K y 400K; en 400K se mide con SDE-250, Prior-CFG y Euler de 2, 3 y 5 pasos), pero no incluye las cifras obtenidas. El directorio `adm/VIRTUAL_imagenet256_labeled.npz` contiene las estadisticas `mu, sigma` del conjunto de referencia ADM necesarias para calcular FID, no imagenes.

## Requisitos de hardware

- VRAM: no disponible en la documentacion; el script ajusta automaticamente micro-batch y acumulacion de gradientes al agotarse la VRAM (`MICRO_BS` configurable manualmente).
- GPU objetivo: NVIDIA B200 (Blackwell), con 1, 2, 4 u 8 GPUs por ejecucion segun la variable de entorno. El README indica explicitamente que no se ejecuta en ARM (por ejemplo GB200).
- Cabe en GPU consumer: no disponible. El diseno presupone entorno CUDA 12.8 con soporte para 12.8, lo que suele requerir gama Blackwell; no se documenta soporte para GPUs consumer.
- Software necesario: Linux x86_64, glibc 2.28 o superior, driver compatible con CUDA 12.8, Python 3.11 y torch 2.7.1+cu128 (empaquetados en wheels del repo).
- Almacenamiento: aproximadamente 350 GB libres en `./workdir` (configurable via `ROOT`).
- Despliegue/inferencia: no se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI porque el repositorio no contiene pesos entrenados publicados; la salida es un checkpoint PyTorch.
- Latencia y throughput: no disponibles. El batch global esta fijado en 256 y los hitos de evaluacion son a 50K, 100K, 200K y 400K pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| CoPrior-XL/2 400K en B200 (este repo) | SiT-XL/2 685M + DINOv2-B + prior 30,86M | Difusion de imagenes | MIT | Solo codigo y pipeline; sin pesos |
| SiT-XL/2 (original) | 685M | Difusion de imagenes | no disponible en la informacion | Pesos publicos del proyecto SiT; no confirmado en esta busqueda |
| REPA (sihyun-yu/REPA) | Depende de backbone | Difusion + alineacion representacional | MIT | Codigo publico en GitHub |
| DINOv2-B | ~86M | Representaciones visuales | Licencia propia (no MIT) | Pesos publicos en Hugging Face |

La comparativa se limita a los componentes identificados en el README; no hay datos de otros modelos CoPrior con los que contrastar calidad. Las cifras de parametros de DINOv2-B corresponden a la version base estandar y no estan reafirmadas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye pesos entrenados; no puede usarse directamente para inferencia. Quien lo consuma debe ejecutar el pipeline completo de 400.000 pasos mas el cooldown de 10.000.
- Requisitos de hardware muy especificos: Linux x86_64, glibc 2.28 o superior, CUDA 12.8 y GPUs B200. No funciona en ARM (GB200) ni se documenta soporte para GPUs consumer.
- Espacio en disco de aproximadamente 350 GB y checkpoints de ~12 GB cada uno; ademas, la descarga de DINOv2-B, SD-VAE y latentes de ImageNet se realiza en `b200.sh fetch` y puede fallar por red (el propio README indica reejecutar el fetch si se corta).
- El README advierte explicitamente: si aparece loss NaN o errores recurrentes, detener la ejecucion y enviar logs, sin modificar hiperparametros. Es una senal de que la receta esta calibrada y no tolera cambios ciegos.
- Riesgo de alucinacion: no aplica en el sentido textual, pero el modelo genera imagenes sinteticas y puede producir artefactos propios de la difusion.
- Sesgos y calidad: al entrenarse sobre ImageNet latente, hereda los sesgos y el sesgo de clase de ese conjunto; no se documenta analisis de sesgos.
- Idiomas: no aplica; el modelo no procesa texto.
- Licencia MIT, por lo que el codigo es reutilizable comercialmente, pero los componentes de terceros (DINOv2-B, SD-VAE, Inception, REPA) mantienen sus propias licencias; el prior no se distribuye con pesos.
- La variable `adm/VIRTUAL_imagenet256_labeled.npz` incluye solo estadisticas `mu, sigma` del conjunto ADM, no imagenes; quien intente reproducir FID sin esa referencia obtendra metricas no comparables.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/LamTNguyen/coprior-sitxl-b200
- REPA (codigo en GitHub): https://github.com/sihyun-yu/REPA
