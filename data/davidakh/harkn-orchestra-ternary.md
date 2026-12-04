# DavidAkh/Harkn-Orchestra-Ternary

## Resumen

Harkn Orchestra Ternary es un modelo de transcripcion musical automatica (audio a tablatura de guitarra) desarrollado por David Akhmedbayev (DavidAkh), un disenador y desarrollador de Swift. Se trata de una version cuantizada a ternario (1.58-bit) del modelo original Harkn Orchestra, un transformer encoder-decoder entrenado desde cero para convertir audio de guitarra en tablatura. La innovacion principal es que el 84% de sus pesos (7,3M de 8,7M de parametros) solo toman los valores -1, 0 o +1, lo que reduce el fichero de pesos de 34,8 MB a 4,6 MB (7,6 veces mas pequeno) manteniendo practicamente el mismo rendimiento en validacion (perdida 0,2847 frente a 0,2835; precision de token 89,1% frente a 89,2%).

El modelo resuelve un problema concreto de nicho: la transcripcion automatica de audio de guitarra a tablatura, una tarea que tradicionalmente requiere oido musical o software especializado. Al ser un modelo de solo 8,7M de parametros, es extremadamente ligero y puede ejecutarse en hardware de consumo, incluyendo Apple Silicon mediante la libreria MLX. La cuantizacion ternaria lo hace especialmente atractivo para despliegues con restricciones de almacenamiento o ancho de banda.

Es relevante ahora porque demuestra que la cuantizacion extrema (1.58-bit) mediante fine-tuning con reconocimiento de cuantizacion (quantization-aware fine-tuning) puede aplicarse a modelos pequenos de dominios especializados sin perdida significativa de calidad. El modelo se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones, y fue creado el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con capas BitLinear (ternarias) en encoder y decoder |
| Parametros totales | 8,7M |
| Parametros activos | No aplica (no es MoE) |
| Parametros ternarios | 7,3M (84% del total) |
| Parametros en float16 | 1,3M (front end convolucional, embeddings, layer norms, biases y capa de salida) |
| Longitud de contexto | Ventanas de audio de 10 segundos |
| Tipos de cuantizacion | Ternaria (1.58-bit, valores -1/0/+1) con escala float32 por capa; resto en float16 |
| Idiomas soportados | No aplica (modelo de audio a tablatura, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado, 4,6 MB) |
| Libreria | MLX |
| Tamano del repo | 0,0 GB (segun Hugging Face; fichero de pesos de 4,6 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder disenado especificamente para transcripcion de audio a tablatura de guitarra. La arquitectura completa se hereda del modelo base Harkn Orchestra: un front end convolucional que procesa el audio, seguido de un encoder y un decoder transformer. En esta version ternaria, las 64 capas `Linear` del encoder y del decoder (7,3M parametros) se sustituyeron por capas `BitLinear`, siguiendo el enfoque de BitNet b1.58. Cada capa BitLinear mantiene una copia maestra en float de sus pesos, pero en cada paso forward calcula con una version ternaria: cada peso se divide por la media absoluta de pesos de la capa, se redondea y se recorta a -1, 0 o +1, y luego se multiplica por esa unica escala. Los gradientes atraviesan el redondeo mediante un estimador straight-through, permitiendo que la copia maestra siga aprendiendo.

El entrenamiento partio del checkpoint publicado de Harkn Orchestra y se ejecuto durante 10 epocas sobre los mismos 90.079 clips de entrenamiento sintetico, con learning rate 2e-4, 500 pasos de warmup y precision mixta (calculo en float16, pesos maestros en float32). El proceso completo duro aproximadamente 72 minutos en un Mac Studio. La mejor perdida de validacion se alcanzo en la epoca 9, que es el checkpoint publicado. Aproximadamente un tercio de los pesos ternarios resultaron ser 0, lo que implica que esas conexiones quedan completamente desactivadas. Los elementos sensibles (front end convolucional, embeddings, layer norms, biases y capa de salida, 1,3M parametros) se mantuvieron en float16. El almacenamiento empaqueta cada peso ternario en 2 bits (cuatro por byte) mas una escala float32 por capa; al cargar, `ternary.py` descomprime los pesos a un modelo normal (codigos x escala), por lo que en memoria y en velocidad se comporta como el original en float16.

## Capacidades

- Transcripcion automatica de audio de guitarra a tablatura ASCII.
- Salida estructurada de notas en formato JSON (mediante el flag `--json`).
- Procesamiento de ventanas de audio de 10 segundos.
- Funcionamiento en afinacion estandar de guitarra.
- Ejecucion en Apple Silicon mediante MLX (tambien con `mlx[cpu]` en Linux).
- Modelo extremadamente ligero (4,6 MB en disco) apto para entornos con recursos limitados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo linguistico).
- No dispone de modo thinking, vision ni audio mas alla de la transcripcion musical.

## Casos de uso

- Transcripcion de riffs para guitarristas: un musico graba un riff de 10 segundos y el modelo genera la tablatura ASCII correspondiente, eliminando la necesidad de transcribir a oido. Es adecuado por su especializacion en guitarra y su bajo coste computacional.
- Herramienta de aprendizaje musical: estudiantes de guitarra pueden convertir grabaciones de referencia en tablaturas para practicar, aprovechando la salida JSON para integrarla en aplicaciones de practica.
- Integracion en aplicaciones moviles o de escritorio: con solo 4,6 MB de pesos, el modelo cabe en el bundle de una app sin inflar el tamano de descarga, y puede ejecutarse localmente en Apple Silicon mediante MLX.
- Prototipado rapido de pipelines de music information retrieval (MIR): investigadores pueden usar el modelo como baseline ligero para tareas de transcripcion antes de escalar a modelos mayores.
- Generacion de datasets de tablaturas: el modelo puede procesar lotes de clips sinteticos o grabaciones controladas para generar tablaturas etiquetadas de forma automatica, gracias a su bajo coste de inferencia.
- Educacion y demos interactivas: al ejecutarse en un Mac Studio o portatil con Apple Silicon en pocos segundos, es viable para talleres, demos en vivo o notebooks educativos sobre cuantizacion extrema y transcripcion musical.
- Investigacion sobre cuantizacion: sirve como caso de estudio reproducible de quantization-aware fine-tuning ternario en un dominio especializado, con scripts y dataset publicados.

## Benchmarks y rendimiento

Los unicos datos disponibles son metricas de validacion medidas durante el entrenamiento (teacher-forced loss y precision de siguiente token sobre 50 lotes de validacion). No se han medido puntuaciones de tablatura (F1) en el conjunto de test para esta version.

| Metrica | Harkn Orchestra (float32) | Harkn Orchestra Ternary |
|---|---|---|
| Fichero de pesos | 34,8 MB | 4,6 MB |
| Perdida de validacion | 0,2835 | 0,2847 |
| Precision de token en validacion | 89,2% | 89,1% |
| Parametros | 8,7M | 8,7M (7,3M ternarios) |
| Precision tras redondeo directo a ternario (referencia) | 91% (antes) | 22% (redondeo ingenuo, no este modelo) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a este dominio. Tampoco hay puntuaciones de F1 de tablatura en test.

## Requisitos de hardware

- VRAM estimada: el modelo completo en memoria ocupa el equivalente a un modelo de 8,7M de parametros en float16 (aproximadamente 17-20 MB en memoria una vez descomprimido), mas el overhead de MLX y del front end de audio. Es negligible para cualquier GPU moderna.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4, incluido Mac Studio) es el objetivo principal por el uso de MLX. Tambien puede ejecutarse en CPU Linux con `mlx[cpu]`.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en CPU, dado su tamano minimo.
- Opciones de despliegue: MLX (libreria nativa), con scripts `transcribe.py` y `ternary.py` incluidos. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo linguistico y usa MLX).
- Latencia y throughput: no disponible. El autor indica que el modelo no es mas rapido que el original porque los pesos se descomprimen al cargar; un kernel que calcule directamente sobre los codigos empaquetados seria el siguiente paso.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de transcripcion de audio a tablatura de guitarra en la informacion proporcionada. La comparativa mas directa es con su modelo base:

| Modelo | Parametros | Contexto | Perdida validacion | Precision token | Licencia | Formato |
|---|---|---|---|---|---|---|
| Harkn Orchestra | 8,7M | Ventanas de 10 s | 0,2835 | 89,2% | MIT | float32 (34,8 MB) |
| Harkn Orchestra Ternary | 8,7M (7,3M ternarios) | Ventanas de 10 s | 0,2847 | 89,1% | MIT | safetensors empaquetado (4,6 MB) |

No disponible para otros modelos de transcripcion musical.

## Limitaciones y advertencias

- Entrenado exclusivamente con audio sintetico; las grabaciones reales obtendran puntuaciones inferiores.
- Solo funciona con guitarra en afinacion estandar.
- Procesa ventanas de audio de 10 segundos; no maneja piezas mas largas de forma nativa.
- Las metricas comparativas son solo de validacion (precision de token teacher-forced), no F1 de tablatura completa en el conjunto de test.
- El fichero es mas pequeno pero no mas rapido: los pesos se descomprimen al cargar el modelo.
- Riesgo de alucinacion de notas en audio ambiguo o con instrumentacion no contemplada (no documentado explicitamente, pero inherente a la tarea).
- Licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Modelo de nicho con cero descargas y cero likes en el momento de la consulta; no hay validacion externa de la comunidad.
- No soporta otros instrumentos, polifonia compleja fuera de guitarra ni otros idiomas (no aplica).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAkh/Harkn-Orchestra-Ternary
- Modelo base Harkn Orchestra: https://huggingface.co/DavidAkh/Harkn-Orchestra
- Dataset de entrenamiento: https://huggingface.co/datasets/DavidAkh/Harkn-Orchestra-Dataset
- Paper de referencia BitNet b1.58: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible (los scripts se incluyen en el repositorio de Hugging Face)
- Demo: no disponible
