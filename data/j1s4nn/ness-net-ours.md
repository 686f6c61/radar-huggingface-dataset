# j1s4nn/ness-net-ours

## Resumen

NESS-Net es una red neuronal para deteccion de objetos salientes en imagenes RGB-D (salient object detection), es decir, la tarea de segmentar el objeto o region mas llamativa de una escena combinando informacion de color e informacion de profundidad. El modelo original fue publicado por Zheng, Li, Shu, Xu y Sarem en IEEE Transactions on Circuits and Systems for Video Technology (volumen 36, numero 7, 2026), y esta ficha describe la reproduccion independiente realizada por Md Jisan Hossen (usuario j1s4nn).

El repositorio no contiene un modelo nuevo, sino checkpoints reentrenados de la arquitectura NESS-Net: un backbone Swin Transformer de tipo Swin-B inicializado con pesos de ImageNet, entrenado en dos etapas (general y refinamiento) sobre el conjunto RGB-D liberado por los autores originales, con 2.185 muestras y supervisión debil mediante garabatos (scribble supervision). El entrenamiento se repartio entre una GPU G4 de 102 GB y una L4 de 24 GB.

Su relevancia es acotada: se trata de un artefacto de reproduccion academica con 0 descargas y 1 like en el momento de la consulta, pensado para revision cientifica y comparacion de resultados, no como modelo listo para produccion. La licencia es de uso exclusivo para investigacion academica y el repositorio upstream original no tiene licencia declarada, lo que limita cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (Swin-B) con modulo de guiado por bordes NAMLab y supervision por garabatos, en dos etapas (general y refinamiento con profesor EMA) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entradas de 384x384) |
| Tipos de cuantizacion | no disponible (checkpoints en precision completa, sin versiones cuantizadas publicadas) |
| Idiomas soportados | en (etiqueta declarada; el modelo no procesa texto) |
| Licencia | academic-research-use (uso exclusivo para investigacion academica) |
| Formato de pesos | state dictionaries de PyTorch (`torch.save`, archivos `.pth`) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno NESS-Net del paper original: un backbone Swin Transformer de tamano base (Swin-B) inicializado con pesos de ImageNet, sobre el que se anaden modulos de guiado por bordes (edge-guided) y una cabeza de segmentacion para producir mapas de saliencia a partir de pares RGB-D. El entrenamiento se divide en dos etapas: una etapa general de 35 epocas con supervision debil por garabatos, y una etapa de refinamiento de 30 epocas que emplea un profesor EMA y pseudo-etiquetas (`gt_refinement`) liberadas por los autores originales.

Los detalles del protocolo son: batch size 4, optimizador Adam, tasa de aprendizaje 5e-5, entradas de 384x384 y semilla 42. La etapa general se ejecuto en dos tramos, epocas 1-20 en una GPU G4 de 102 GB y epocas 21-35 en una L4 de 24 GB; la etapa de refinamiento completa se hizo en la L4. No se especifica el numero total de tokens ni la composicion detallada del dataset mas alla de las 2.185 muestras RGB-D de entrenamiento.

## Capacidades

- Segmentacion de objetos salientes en imagenes RGB-D (pares color + profundidad).
- Generacion de mapas de saliencia binarios y mapas de probabilidad por pixel.
- Deteccion de la region dominante de una escena aprovechando la informacion de profundidad como pista complementaria.
- Dos variantes de inferencia: pesos de la etapa general (`general_35.pth`) y pesos del profesor EMA de refinamiento (`refinement_30.pth`).
- Entrada de imagen fija a 384x384 pixeles.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni procesamiento de texto o audio.
- Capacidad multilingue: no aplica; el modelo solo procesa imagenes y la etiqueta de idioma "en" es meramente administrativa.

## Casos de uso

- Revision academica de reproducciones: investigadores pueden cargar `general_35.pth` o `refinement_30.pth` y contrastar los valores de S-measure y MAE publicados en `metrics.csv` frente a los del paper original, usando el informe de 12 paginas como referencia metodologica.
- Segmentacion de primer plano en robotica de percepcion: el modelo puede aislar el objeto dominante de una escena captada por camaras RGB-D (por ejemplo, Realsense) para tareas de agarre o navegacion, aprovechando la rama de profundidad.
- Preprocesado en pipelines de vision industrial: generar mascaras de saliencia como etapa previa a la inspeccion de piezas o al recorte automatico, con entradas estandarizadas de 384x384.
- Edicion fotografica asistida: producir mapas de saliencia para separar sujeto y fondo antes de aplicar desenfoque, recorte o reemplazo de fondo en fotografias con profundidad disponible.
- Analisis de escenas en investigacion de conduccion autonoma: usar la saliencia RGB-D como senal auxiliar para identificar obstaculos o regiones de interes en imagenes de camaras estereo.
- Docencia y experimentacion con supervision debil: el modelo sirve para estudiar el efecto de la supervision por garabatos y del refinamiento con profesor EMA, comparando las dos etapas publicadas.
- Benchmarking de hardware: los checkpoints permiten medir tiempos de inferencia en GPUs de consumo o de datacenter, ya que el repositorio documenta el reparto de entrenamiento entre G4 y L4.

## Benchmarks y rendimiento

Resultados publicados en la model card (media sobre nueve benchmarks RGB-D):

| Etapa | S-measure | MAE |
|---|---|---|
| General | 0.866 | 0.049 |
| Refinement | 0.872 | 0.047 |

Notas de la reproduccion: la etapa de refinamiento mejora la S-measure en siete de los nueve benchmarks, con la mayor ganancia en LFSD (+0.016). Frente al paper original, los mayores deficits en refinamiento son NJU2K (-0.029) y DES (-0.014). Los valores por dataset (S-measure, F-measure adaptativa, E-measure adaptativa y MAE para cuatro modelos) estan en `metrics.csv` y en los ficheros `metrics_*.csv`, `eval_*.log` y `test_*.log`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el backbone Swin-B y las entradas de 384x384 sugieren un consumo moderado, pero no se publica una cifra concreta.
- GPU utilizadas en entrenamiento: G4 (102 GB) para las epocas 1-20 de la etapa general y L4 (24 GB) para el resto; esto indica que el entrenamiento completo cabe en una GPU de 24 GB.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras tarjetas de consumo; el modelo deberia caber en tarjetas con suficiente VRAM para un Swin-B a 384x384, pero no hay datos publicados.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` y `load_state_dict`); no se publican integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | S-measure (RGB-D) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NESS-Net (esta reproduccion) | Swin-B, cifra no disponible | 384x384 | 0.872 (refinamiento) | academic-research-use | Hugging Face (j1s4nn/ness-net-ours) |
| NESS-Net original (Zheng et al.) | Swin-B, cifra no disponible | no disponible | superior en NJU2K y DES segun la comparacion del autor | sin licencia en el repositorio upstream | codigo de los autores |
| Otros modelos RGB-D SOD | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Licencia de uso exclusivo para investigacion academica: no permite uso comercial sin autorizacion expresa; el repositorio upstream original no tiene licencia declarada, lo que anade incertidumbre juridica.
- Es una reproduccion, no el modelo oficial: los resultados difieren del paper original, con deficits de hasta -0.029 en S-measure en NJU2K y -0.014 en DES.
- Entrenado con supervision debil por garabatos y pseudo-etiquetas, lo que puede producir bordes imprecisos y errores en objetos con contornos ambiguos.
- Dominio limitado a deteccion de objetos salientes RGB-D; no es un modelo de proposito general ni procesa texto.
- Entrada fija de 384x384: escenas de alta resolucion requieren redimensionado, con posible perdida de detalle en objetos pequenos.
- Riesgo de sesgo hacia las distribuciones de los nueve benchmarks de entrenamiento y evaluacion; no se documentan analisis de sesgo demografico ni de dominio.
- Riesgo de alucinacion en el sentido de generar mascaras plausibles pero incorrectas en escenas fuera de distribucion.
- Solo se declara el idioma "en" a nivel administrativo; el modelo no tiene capacidades linguisticas.
- Repositorio de 47,1 GB con multiples checkpoints por epoca y logs; conviene descargar solo los ficheros necesarios.
- No se publican cifras de latencia, VRAM de inferencia ni pruebas en GPUs de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j1s4nn/ness-net-ours
- Repositorio GitHub de la reproduccion: https://github.com/j1s4nn/ness-net-reproduction
- Aviso legal (NOTICE): https://github.com/j1s4nn/ness-net-reproduction/blob/main/NOTICE
- DOI en Zenodo: https://doi.org/10.5281/zenodo.24913705
- Informe de reproduccion (PDF): https://huggingface.co/j1s4nn/ness-net-ours/blob/main/report.pdf
- Metricas por dataset: https://huggingface.co/j1s4nn/ness-net-ours/blob/main/metrics.csv
- Paper original (IEEE TCSVT): https://doi.org/10.1109/TCSVT.2026.3673067
- Perfil del autor en GitHub: https://github.com/j1s4nn
