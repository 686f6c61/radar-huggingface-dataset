# Kangshiqi/preamble

## Resumen

Preamble es una familia de decodificadores causales disenados especificamente para la clasificacion de trafico de red. El modelo lee bytes en orden de llegada y predice el siguiente token, primero dentro de un paquete y despues a traves de los paquetes de un flujo. La familia la forman cinco tamanos (1M, 3M, 10M, 25M y 64M parametros) que comparten un tokenizador byte-pair de 3.000 entradas, un mismo corpus y un mismo objetivo de entrenamiento. El autor es Kangshiqi y el repositorio raiz corresponde a Preamble-10M, con 9.949.888 parametros.

El modelo resuelve el problema de clasificar flujos de red (trafico VPN, benigno, malware, botnet) a partir de los bytes crudos de los primeros paquetes, sin necesidad de ingenieria de caracteristicas manual ni de campos de cabecera especificos. Frente a aproximaciones clasicas como ET-BERT o TrafficFormer, el autor reporta una latencia batch-1 de 4,28 ms en una RTX 3090 y un throughput de 1.966 flujos/s a batch 32, lo que lo situa como una alternativa ligera para despliegue en linea.

Es relevante ahora porque demuestra que un decodificador causal preentrenado a escala muy reducida (10M de parametros) puede igualar o superar a modelos especializados mucho mayores en tareas de clasificacion de trafico, con un coste computacional minimo y adaptacion mediante LoRA de rango 8 que actualiza menos de 216.000 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal (4 capas, ancho 448, 14 cabezas query, 7 cabezas key-value, dimension de cabeza 32, FFN con compuerta de ancho 1.152, RoPE base 1.000.000, RMSNorm, embeddings de entrada y salida atados) |
| Parametros totales | 9.949.888 (Preamble-10M); familia de 999.808 a 64.252.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens en etapa de paquete; 1.024 tokens en etapa de flujo; ventana de clasificacion de 512 bytes de hasta cuatro paquetes |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos del repositorio) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`stage1.safetensors`, `stage2.safetensors`, `config.json`) |

## Arquitectura y entrenamiento

Preamble-10M es un transformer decoder causal de cuatro capas con ancho 448, 14 cabezas de atencion query y 7 cabezas key-value (GQA), dimension de cabeza 32 y una red feed-forward con compuerta de ancho 1.152. Emplea embeddings rotatorios con base 1.000.000, normalizacion RMS y embeddings de entrada y salida atados. El entrenamiento se divide en dos etapas: una etapa de paquete sobre ventanas de hasta 64 tokens y una etapa de flujo que continua desde ese checkpoint sobre ventanas de hasta 1.024 tokens. Cada carpeta de tamano contiene los checkpoints de ambas etapas.

El corpus de preentrenamiento no se ha publicado. La adaptacion a clasificacion se realiza concatenando los bytes de los paquetes en orden de captura, recortando a los primeros 512 bytes de como maximo cuatro paquetes, y aplicando una cabeza lineal que lee el ultimo token visible. Sobre Preamble-10M se aplica LoRA de rango 8 en las proyecciones de atencion y feed-forward, actualizando menos de 216.000 parametros. A presupuesto equiparable en la etapa de flujo, la perdida de validacion baja de 0,758 en el modelo de 1M a 0,503 en el de 64M, lo que evidencia un escalado monotono del preentrenamiento.

## Capacidades

- Clasificacion de trafico de red a partir de bytes crudos en orden de llegada, sin ingenieria de caracteristicas.
- Prediccion del siguiente token dentro de un paquete y a traves de paquetes de un flujo (modelado causal de bytes).
- Adaptacion eficiente mediante LoRA de rango 8 para tareas downstream de clasificacion.
- Distincion de trafico VPN, benigno, malware y botnet segun los conjuntos evaluados (VPN6, USTC Benign, USTC Malware, CTU-13).
- Inferencia de baja latencia apta para despliegue en linea (4,28 ms batch-1 en RTX 3090).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (orientado a bytes, no a texto natural).
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Clasificacion de trafico en linea en un IDS/IPS: el modelo procesa los primeros 512 bytes de hasta cuatro paquetes y devuelve una etiqueta de flujo con latencia de milisegundos, adecuado para inspeccion en tiempo real en puntos de agregacion.
- Deteccion de malware en trafico de red: con un macro-F1 reportado de 98,64 en USTC Malware, puede integrarse como clasificador binario o multiclase en pipelines de seguridad para priorizar alertas.
- Identificacion de trafico VPN y tunelizado: los 98,12 de macro-F1 en VPN6 lo hacen util para politicas de gestion de trafico y cumplimiento en redes corporativas.
- Deteccion de botnets: con 95,10 de macro-F1 en CTU-13, sirve para monitorizar flujos sospechosos en redes de campus o empresariales y alimentar sistemas de respuesta.
- Clasificacion en dispositivos de borde: con 10M de parametros y 0,8 GB de repositorio, cabe en GPUs de consumo y en CPU, permitiendo despliegue en gateways o equipos de borde sin infraestructura dedicada.
- Adaptacion rapida a nuevas redes: gracias a LoRA de rango 8 (menos de 216.000 parametros actualizados), se puede reajustar el modelo a un nuevo entorno de captura o cifrado TLS con coste de entrenamiento minimo.
- Investigacion en modelado de bytes: la familia de cinco tamanos y el codigo de entrenamiento publicado permiten estudiar escalado y transferencia en tareas de trafico.

## Benchmarks y rendimiento

Resultados declarados por el autor (macro-F1 en test, media sobre semillas 0, 1 y 2, ventana de cuatro paquetes y 512 bytes):

| Conjunto | Todos los flujos de test | Flujos naturalmente cortos (1-2 paquetes) |
|---|---:|---:|
| VPN6 | 98,12 | 98,71 |
| USTC Benign | 99,98 | 99,49 |
| USTC Malware | 98,64 | 87,87 |
| CTU-13 | 95,10 | 85,80 |

Rendimiento en entornos cruzados (capturas y regiones no vistas): el mejor tamano preentrenado alcanza 26,40% de macro-F1 en PARROT y 29,68% en ITC. Preamble-64M lidera en las tres tareas de entorno cruzado y en la media de las cuatro tareas con flujos completos; Preamble-10M lidera en flujos cortos.

Latencia y throughput en RTX 3090 (solo forward pass y cabeza de clasificacion, sin tokenizacion ni transferencia host-device): 4,28 ms de mediana a batch 1, frente a 10,25 ms de YaTC; 1.966 flujos/s a batch 32, 7,8 veces mas que ET-BERT y TrafficFormer.

Perdida de validacion en etapa de flujo a presupuesto equiparable: 0,758 (1M), descendiendo hasta 0,503 (64M).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para Preamble-10M (9,95M de parametros); el repositorio completo ocupa 0,8 GB.
- GPU recomendadas: RTX 3090 (mediciones del autor), cualquier GPU consumer con al menos 2 GB de VRAM; A100/H100 no necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1060 en adelante) e incluso en CPU.
- Opciones de despliegue: PyTorch 2.4 o superior con `safetensors`, `tokenizers` y NumPy; el codigo de carga esta en el repositorio (`inference.load_backbone`, `encode`). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: 4,28 ms batch-1 y 1.966 flujos/s batch-32 en RTX 3090 (sin tokenizacion ni transferencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (CTU-13) | Latencia batch-1 (RTX 3090) | Licencia |
|---|---|---:|---:|---:|---|
| Preamble-10M | 9,95M | 1.024 tokens (flujo) | 95,10 | 4,28 ms | no disponible |
| YaTC | no disponible | no disponible | no disponible | 10,25 ms | no disponible |
| ET-BERT | no disponible | no disponible | no disponible | ~7,8x menor throughput | no disponible |
| TrafficFormer | no disponible | no disponible | no disponible | ~7,8x menor throughput | no disponible |

Los datos de comparacion proceden unicamente de las afirmaciones del autor en la model card; no se dispone de parametros, contexto ni licencia de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Las particiones archivadas pueden compartir sesion de captura, y las tareas publicadas exponen cabeceras dentro de la ventana de bytes; las puntuaciones no miden el rendimiento en una red nueva.
- Las cifras de entorno cruzado (26,40% en PARROT, 29,68% en ITC) son la comparacion relevante para capturas, regiones o suites de cifrado TLS distintas; el rendimiento cae drasticamente fuera del entorno de entrenamiento.
- Cada tamano es una unica ejecucion de preentrenamiento; las tres semillas downstream solo miden la varianza de adaptacion sobre checkpoints fijos.
- El corpus de preentrenamiento no se ha publicado, lo que limita la reproducibilidad y el analisis de sesgos.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de sobreajuste a las cabeceras presentes en la ventana de bytes, lo que puede inflar las metricas en los conjuntos publicados.
- El modelo esta orientado a bytes de trafico, no a texto natural; las capacidades multilingues y de generacion de texto no aplican.
- No se han publicado datos de cuantizacion ni soporte para frameworks de despliegue estandar (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Hugging Face: https://huggingface.co/Kangshiqi/preamble
- Codigo de entrenamiento y evaluacion: https://github.com/TrafficClassification/preamble
- Paper de referencia: *Pretraining and scaling causal decoders for network traffic classification* (citado en la model card; enlace no disponible)
