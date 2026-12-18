# Kangshiqi/preamble

## Resumen

Preamble es una familia de decodificadores causales disenada especificamente para clasificacion de trafico de red. Desarrollada por el autor Kangshiqi, la familia incluye cinco tamanos (1M, 3M, 10M, 25M y 64M parametros) que comparten un tokenizador byte-pair de 3.000 entradas, un corpus de preentrenamiento y un mismo objetivo de entrenamiento en dos fases: primero a nivel de paquete (ventanas de hasta 64 tokens) y despues a nivel de flujo (ventanas de hasta 1.024 tokens).

El modelo lee bytes en orden de llegada y predice el siguiente token, primero dentro de un paquete y luego a traves de los paquetes de un flujo. Para la tarea de clasificacion se concatenan los bytes de hasta cuatro paquetes (maximo 512 bytes) y una cabeza lineal lee el ultimo token visible. Sobre el backbone se aplica LoRA de rango 8 en las proyecciones de atencion y feed-forward, actualizando menos de 216.000 parametros del modelo de 10M.

La relevancia de Preamble-10M radica en que, segun los datos declarados por el autor, supera a un decodificador equivalente entrenado desde cero en las cuatro tareas de clasificacion evaluadas, con un coste computacional muy bajo (0,73 ms de latencia mediana por flujo en una RTX 3090). El repositorio raiz corresponde a Preamble-10M (9.949.888 parametros) e incluye codigo de carga e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador causal tipo transformer (4 capas, ancho 448, 14 cabezas de consulta, 7 cabezas clave-valor, dimension de cabeza 32, feed-forward con compuerta de ancho 1.152) |
| Parametros totales | 9.949.888 (Preamble-10M, repositorio raiz) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens en etapa de paquete; 1.024 tokens en etapa de flujo; clasificacion con ventana de 512 bytes |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card); el modelo opera sobre bytes, no sobre texto natural |
| Licencia | No disponible |
| Formato de pesos | safetensors (`stage1.safetensors`, `stage2.safetensors`, `config.json`) |

## Arquitectura y entrenamiento

Preamble-10M es un decodificador causal con cuatro bloques transformer de ancho 448. Cada bloque emplea embeddings rotatorios con base 1.000.000, normalizacion RMS y embeddings de entrada y salida compartidos (tied). La atencion usa 14 cabezas de consulta y 7 cabezas clave-valor (GQA) con dimension de cabeza 32. El feed-forward tiene ancho con compuerta de 1.152.

El entrenamiento se divide en dos etapas: la etapa de paquete entrena sobre ventanas de hasta 64 tokens (264.000 pasos para el modelo de 10M) y la etapa de flujo continua desde ese checkpoint sobre ventanas de hasta 1.024 tokens (620.000 pasos). La familia completa comparte tokenizador byte-pair de 3.000 entradas y corpus de preentrenamiento, que no ha sido publicado. A presupuesto equivalente en la etapa de flujo, la perdida de validacion baja de 0,758 en el modelo de 1M a 0,503 en el de 64M. Para clasificacion se aplica LoRA de rango 8 sobre las proyecciones de atencion y feed-forward, actualizando menos de 216.000 parametros, y una cabeza lineal sobre el ultimo token visible. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Clasificacion de trafico de red a partir de los bytes en bruto de hasta cuatro paquetes (maximo 512 bytes), en orden de llegada.
- Modelado generativo causal de secuencias de bytes (prediccion del siguiente token dentro del paquete y entre paquetes del flujo).
- Adaptacion eficiente mediante LoRA de rango 8 para tareas de clasificacion supervisada.
- Inferencia de baja latencia con fusion de pesos LoRA y reproduccion de CUDA Graph.
- Clasificacion por lotes con soporte para ordenacion por longitud de token para incrementar el rendimiento.
- Capacidad multilingue: no disponible (etiqueta de idioma `en`; el modelo procesa bytes, no texto natural).
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible.

## Casos de uso

- Clasificacion de trafico VPN en tiempo real: el modelo identifica flujos VPN con un macro-F1 de 98,12 en VPN6 usando solo los primeros 512 bytes de hasta cuatro paquetes, lo que permite decidir con muy poca informacion y baja latencia (0,73 ms por flujo).
- Deteccion de trafico benigno frente a malicioso: con macro-F1 de 99,98 en USTC Benign y 98,64 en USTC Malware, Preamble-10M puede integrarse en un IDS/IPS para etiquetar flujos entrantes antes de aplicar politicas de seguridad.
- Analisis de capturas de botnet: con un macro-F1 de 95,10 en CTU-13, el modelo sirve para clasificar flujos de capturas de red y priorizar alertas en un SOC.
- Monitorizacion de red en produccion con bajo coste: al requerir solo PyTorch 2.4+, safetensors y tokenizers, y ejecutarse en CPU o GPU consumer, puede desplegarse en nodos de captura modestos para clasificar flujos por lotes.
- Clasificacion de flujos cortos: el modelo lidera la familia en flujos naturalmente cortos (1 o 2 paquetes), con 98,71 en VPN6 y 87,87 en USTC Malware, lo que lo hace adecuado para entornos donde la mayoria de conexiones son efimeras.
- Adaptacion a nuevas taxonomias de trafico: mediante LoRA de rango 8 (menos de 216.000 parametros actualizados) un equipo puede reentrenar la cabeza de clasificacion y el adaptador para nuevas clases o dominios sin reentrenar el backbone.
- Pipelines de analisis offline de capturas: el soporte de procesamiento por lotes (hasta 3.970 flujos/s ordenando por longitud de token en una RTX 3090) permite clasificar grandes volumenes de capturas almacenadas para auditoria o investigacion.

## Benchmarks y rendimiento

Datos declarados por el autor (macro-F1 de test en %, media sobre semillas 0, 1 y 2; todos los flujos usan la misma ventana de cuatro paquetes y 512 bytes; resultados no verificados):

| Conjunto de datos | Todos los flujos de test | Flujos naturalmente cortos |
|---|---:|---:|
| VPN6 | 98,12 | 98,71 |
| USTC Benign | 99,98 | 99,49 |
| USTC Malware | 98,64 | 87,87 |
| CTU-13 | 95,10 | 85,80 |

Rendimiento en inferencia (clasificador VPN6 de seis clases con LoRA fusionado y CUDA Graph, 256 flujos de validacion, RTX 3090, PyTorch 2.4.1, BF16 autocast):

| Tamano de lote | Medicion | Resultado |
|---:|---|---:|
| 1 | Latencia mediana | 0,73 ms |
| 1 | Latencia percentil 95 | 0,83 ms |
| 32 | Rendimiento en orden original | 2.534 flujos/s |
| 32 | Rendimiento tras ordenar por longitud de token | 3.970 flujos/s |

En tareas de entorno cruzado (capturas y regiones no vistas), la mejor escala preentrenada alcanza 26,40% de macro-F1 en PARROT y 29,68% en ITC. Preamble-64M lidera las cinco escalas en las tres tareas de entorno cruzado y en la media de las cuatro tareas de flujo completo; Preamble-10M lidera en flujos cortos.

## Requisitos de hardware

- El modelo de 10M parametros ocupa aproximadamente 40 MB en BF16 (0,8 GB es el tamano total del repositorio, que incluye las cinco escalas y codigo); cabe holgadamente en cualquier GPU consumer y en CPU.
- Latencia medida en RTX 3090: 0,73 ms mediana por flujo con lote 1; rendimiento de 2.534 flujos/s (lote 32, orden original) y 3.970 flujos/s (lote 32, ordenado por longitud de token).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para la ruta optimizada con CUDA Graph; la carga en CPU es posible segun el ejemplo de la model card (`load_backbone("stage2", device="cpu")`).
- Opciones de despliegue: codigo propio del repositorio (`inference.py`, `backbone.py`, `ClassifierRunner`, `load_classifier`); requiere PyTorch 2.4 o superior, safetensors, tokenizers y NumPy. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Las mediciones de latencia incluyen la cabeza de clasificacion y la seleccion de clase, y excluyen la recoleccion de paquetes, la tokenizacion, las transferencias host, el encolado, la ordenacion, la fusion de pesos y la captura de grafos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card unicamente compara Preamble-10M con un decodificador equivalente entrenado desde cero (sin cuantificar los resultados de este ultimo) y con las otras escalas de la propia familia Preamble (1M, 3M, 25M y 64M).

| Modelo | Parametros | Contexto | Macro-F1 (media tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Preamble-10M | 9.949.888 | 1.024 tokens (flujo) | No disponible como media; 98,12 / 99,98 / 98,64 / 95,10 por tarea | No disponible | Hugging Face |
| Preamble-64M | 64.252.288 | 1.024 tokens (flujo) | Lidera en tareas de entorno cruzado y media de flujo completo | No disponible | Hugging Face |
| Decodificador desde cero | No disponible | No disponible | Inferior a Preamble-10M en las cuatro tareas (sin cifras) | No disponible | No disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- El corpus de preentrenamiento no se ha publicado, lo que impide auditar la composicion de los datos y reproducir el entrenamiento.
- El rendimiento cae notablemente en flujos naturalmente cortos para USTC Malware (87,87 frente a 98,64) y CTU-13 (85,80 frente a 95,10).
- En tareas de entorno cruzado (PARROT, ITC) el mejor resultado es bajo (26,40% y 29,68% de macro-F1), lo que indica poca generalizacion a capturas y regiones no vistas.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- El modelo opera sobre bytes de trafico de red, no sobre texto natural; no es un modelo de lenguaje general.
- La ventana de clasificacion se limita a los primeros 512 bytes de como maximo cuatro paquetes, lo que puede descartar informacion relevante en flujos largos.
- Las mediciones de latencia excluyen la tokenizacion y la transferencia de datos al dispositivo, por lo que el rendimiento real en produccion sera mayor.
- Se requiere PyTorch 2.4 o superior y una copia local del repositorio con `backbone.py`, `inference.py`, `config.json`, `tokenizer.json` y `stage2.safetensors`.
- El repositorio incluye las cinco escalas (0,8 GB en total); el uso de Preamble-10M requiere seleccionar los archivos de la raiz.

## Enlaces

- Hugging Face: https://huggingface.co/Kangshiqi/preamble
- Codigo de entrenamiento y evaluacion: https://github.com/TrafficClassification/preamble
