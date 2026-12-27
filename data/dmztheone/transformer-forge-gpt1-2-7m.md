# dmztheone/transformer-forge-gpt1-2.7m

## Resumen
Transformer Forge · GPT-1 Mini es un modelo de generacion de texto de tipo causal decoder presentado por el autor dmztheone en Hugging Face. Se trata de un proyecto educativo, entrenado desde cero en Python y Rust, que reproduce una version reducida de la arquitectura GPT-1 con 2.692.608 parametros y un checkpoint de 10,77 MB en precision FP32. Su proposito no es competir en capacidad general, sino servir como banco de pruebas reproducible para estudiar el entrenamiento, la inferencia y las diferencias entre implementaciones.

El modelo se distribuye en cinco checkpoints: uno mas largo (stories-10k, 10.000 actualizaciones del optimizador) y cuatro cortos emparejados (baseline y lower-lr, en Python y Rust, con 300 actualizaciones). Todos comparten vocabulario y arquitectura GPT-1 reducida. El repo ocupa aproximadamente 0,1 GB y esta etiquetado como text-generation, en ingles, con soporte de SafeTensors.

Su relevancia es fundamentalmente didactica e investigadora: permite inspeccionar perdida de validacion/prueba, efecto de la tasa de aprendizaje y equivalencia numerica entre implementaciones Python y Rust sobre un modelo lo bastante pequeno para entrenarse y ejecutarse en CPU. No dispone de descargas ni likes, y la licencia no esta indicada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Decoder causal tipo GPT-1 (transformer), pesos de embedding y salida atados |
| Parametros totales | 2.692.608 (2,69 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en FP32; no se documentan formatos cuantizados) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (FP32, pesos atados); requiere loader propio, no compatible con AutoModel de Transformers |

## Arquitectura y entrenamiento
El modelo es un decoder causal de tipo transformer con la arquitectura GPT-1 pero de dimension reducida, con los pesos de la capa de embedding y de la cabeza de salida atados (tied embedding and output weights). El vocabulario es el tokenizador GPT-1. No se documentan el numero de capas, cabezas de atencion, dimension oculta, longitud maxima de contexto ni la composicion exacta de tokens de entrenamiento en la informacion disponible.

El entrenamiento se realizo desde cero en dos implementaciones (Python y Rust) con un protocolo de comparacion controlado. El checkpoint `stories-10k` realizo 10.000 actualizaciones con LR pico 0,002, muestreando 1,28 millones de objetivos de entrenamiento del primer shard de TinyStories, con ventanas de validacion propias y sin medicion en test. Los cuatro checkpoints cortos realizaron 300 actualizaciones, muestreando 38.400 objetivos de entrenamiento de cuatro shards de TinyStories y del primer shard de Wikipedia en ingles (20231101.en), con muestreo proporcional a las ventanas disponibles. La evaluacion empleo 32 ventanas de validacion fijas y 512 documentos de test independientes por fuente, con 32 objetivos de siguiente token por documento.

No se indica el uso de RLHF, DPO ni tecnicas de alineacion. Las innovaciones destacadas son de ingenieria y reproducibilidad: paridad numerica Python/Rust (coincidencia en 120 de 120 continuaciones sembradas tras corregir la semilla de muestreo de Rust) y medicion de latencia, throughput y memoria pico en CPU.

## Capacidades
- Generacion de texto autoregresiva y completado de continuaciones en ingles (el modelo card lo describe como "English text completion").
- Aprendizaje de estructuras narrativas sencillas a partir de TinyStories.
- Ejecucion en CPU con cargadores propios en Python y Rust.
- Inferencia determinista con semillas fijas para experimentos reproducibles.
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, tool calling, agentes, vision, audio, modo de razonamiento con etiquetas think ni capacidades multilingues.

## Casos de uso
- Laboratorio docente de transformers: usar el modelo como ejemplo minimo para explicar atencion causal, embeddings atados y perdida de entropia cruzada en clase, gracias a su tamano de 2,69 M de parametros y checkpoints de 10,77 MB.
- Estudio comparativo de tasa de aprendizaje: comparar `baseline` (LR pico 0,002) y `lower-lr` (LR pico 0,001), donde el modelo card reporta que bajar la LR aumento la perdida de test en 0,145 nats y la perplejidad de 1.035,52 a 1.196,71.
- Validacion de paridad entre implementaciones: comprobar que una implementacion Rust reproduce las salidas de una implementacion Python sobre las 120 continuaciones sembradas documentadas.
- Experimentos de entrenamiento desde cero en CPU: reproducir el ciclo completo de entrenamiento en un entorno de recursos limitados, con la referencia de rendimiento documentada en el benchmark emparejado 001 (entre 4 m 17 s y 7 m 52 s por ejecucion).
- Banco de pruebas de medidores de inferencia: usar las metricas publicadas (p95 de generacion de 979 a 2.391 ms y entre 17,44 y 29,25 tokens/s en CPU) para calibrar herramientas de benchmarking.
- Demostracion interactiva en navegador: el playground publicado permite probar los checkpoints sin instalacion local.

## Benchmarks y rendimiento
El modelo card publica resultados de validacion y test (entropia cruzada media en nats y Top-1 de siguiente token exacto), no benchmarks estandar tipo MMLU, HumanEval o GSM8K.

| Checkpoint | Actualizaciones | LR pico | Perdida validacion | Perdida test | Top-1 |
|---|---:|---:|---:|---:|---:|
| stories-10k | 10.000 | 0,002 | 3,557 | no disponible | no disponible |
| baseline-python | 300 | 0,002 | 6,560 | 6,943 | 7,11 % |
| baseline-rust | 300 | 0,002 | 6,560 | 6,943 | 7,11 % |
| lower-lr-python | 300 | 0,001 | 6,686 | 7,087 | 6,45 % |
| lower-lr-rust | 300 | 0,001 | 6,686 | 7,087 | 6,45 % |

Desglose por fuente en el benchmark emparejado 001:

| Ejecucion | Perdida TinyStories | Perdida Wikipedia | Tiempo total | p95 de generacion | Tokens/s | RSS pico de entrenamiento |
|---|---:|---:|---:|---:|---:|---:|
| Baseline Python | 5,586 | 8,299 | 6 m 26 s | 2.391 ms | 17,44 | 410,5 MiB |
| Baseline Rust | 5,586 | 8,299 | 5 m 05 s | 1.072 ms | 27,73 | 194,8 MiB |
| Lower LR Python | 5,717 | 8,458 | 7 m 52 s | 1.777 ms | 24,11 | 431,6 MiB |
| Lower LR Rust | 5,717 | 8,458 | 4 m 17 s | 979 ms | 29,25 | 195,6 MiB |

Notas del propio autor: la perdida de validacion de `stories-10k` no es directamente comparable con la de los cuatro runs cortos porque usaron muestreos y ventanas distintos; las mediciones son de una sola ejecucion sobre CPU con carga concurrente variable, y no deben usarse para clasificar motores.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el modelo esta pensado para CPU. Un checkpoint FP32 ocupa 10,77 MB y el modelo completo cabe en cualquier GPU consumer actual con holgura.
- GPU recomendadas: no se especifican; cualquier GPU con al menos unas decenas de MB de memoria es suficiente. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU consumer: cabe en cualquier GPU consumer, incluso integradas.
- Despliegue: cargador propio en Python 3.12 y en Rust, mas un servidor de streaming (`playground.py`). No es compatible con AutoModel de Transformers; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU, p95 de 979 a 2.391 ms y entre 17,44 y 29,25 tokens/s para una continuacion de 16 tokens a partir de 8 tokens de entrada, segun ejecucion y motor (Rust mas rapido y con menor RSS pico, entorno a 195 MiB frente a 410-432 MiB en Python).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---:|---|---|---|
| Transformer Forge GPT-1 Mini | 2,69 M | no disponible | Educativo, from-scratch, Python y Rust | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible modelos directamente comparables de la misma categoria y tamano para establecer una comparativa cuantitativa.

## Limitaciones y advertencias
- Capacidad muy limitada: con 2,69 M de parametros y perdidas de test del orden de 6,94 nats (perplejidad superior a 1.000), las continuaciones son de baja calidad y solo utiles para fines educativos o de experimentacion.
- Entrenado exclusivamente en ingles; no hay soporte multilingue.
- Riesgo alto de alucinacion y de continuaciones incoherentes, especialmente con los checkpoints de 300 actualizaciones.
- Longitud de contexto no documentada; no debe asumirse una ventana amplia.
- No compatible con la carga estandar de Transformers (`AutoModel`); requiere el cargador propio del repositorio, lo que anade friccion de integracion.
- Licencia no disponible: no hay autorizacion explicita para uso comercial; conviene contactar con el autor o consultar el repositorio antes de reutilizarlo.
- Las cifras de rendimiento proceden de una sola ejecucion sobre CPU con carga variable; no son comparables entre motores segun el propio autor.
- La perdida de validacion de `stories-10k` no es comparable con la de los runs cortos por diferencias de protocolo.
- No se documentan sesgos especificos mas alla de los derivados de TinyStories y de Wikipedia en ingles.

## Enlaces
- Hugging Face: https://huggingface.co/dmztheone/transformer-forge-gpt1-2.7m
- Playground en navegador: https://dmoliveira.github.io/transformer-forge-llms-from-scratch/playground.html
- Informe interactivo de benchmarks: https://dmoliveira.github.io/transformer-forge-llms-from-scratch/benchmarks.html
- Repositorio GitHub: https://github.com/dmoliveira/transformer-forge-llms-from-scratch
- Script de descarga: https://github.com/dmoliveira/transformer-forge-llms-from-scratch/blob/main/gpt/download.py
- Inferencia en Python: https://github.com/dmoliveira/transformer-forge-llms-from-scratch/blob/main/gpt/generate.py
- Inferencia en Rust: https://github.com/dmoliveira/transformer-forge-llms-from-scratch/blob/main/rust/src/main.rs
- Servidor de streaming: https://github.com/dmoliveira/transformer-forge-llms-from-scratch/blob/main/gpt/playground.py
- Protocolo de medicion: https://github.com/dmoliveira/transformer-forge-llms-from-scratch/blob/main/BENCHMARKS.md
- Informe por fuente: https://dmoliveira.github.io/transformer-forge-llms-from-scratch/experiments/paired-001/report.json
- Informes Python y Rust: https://dmoliveira.github.io/transformer-forge-llms-from-scratch/benchmarks-python.html y https://dmoliveira.github.io/transformer-forge-llms-from-scratch/benchmarks-rust.html
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset Wikipedia en ingles: https://huggingface.co/datasets/wikimedia/wikipedia
