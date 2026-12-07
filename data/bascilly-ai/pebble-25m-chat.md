# bascilly-ai/Pebble-25M-Chat

## Resumen

Pebble-25M-Chat es un modelo de lenguaje conversacional de muy pequeno tamano (24,5 millones de parametros) desarrollado por bascilly-ai. Se trata del ajuste fino supervisado (SFT) del modelo base Pebble-25M, y su interes principal radica en su arquitectura hibrida que combina bloques Mamba2 (modelos de espacio de estados) con bloques de atencion clasica en una proporcion de 3:1. Esta combinacion busca aprovechar la eficiencia computacional y de memoria de los SSM junto con la capacidad de modelado de dependencias de la atencion tradicional.

El modelo emplea una dimension oculta de 608, 8 capas (6 Mamba2 y 2 de atencion), un vocabulario reducido de 2048 tokens mediante BPE a nivel de byte personalizado y una longitud de contexto de 2048 tokens. El entrenamiento utilizo un esquema de optimizacion poco habitual: Muon para los pesos bidimensionales ocultos y AdamW para embeddings, normalizaciones y escalares, con pesos maestros en fp32 y autocast en bf16.

Su relevancia es fundamentalmente experimental: demuestra que es posible entrenar un modelo hibrido Mamba2/Transformer con 25.000 millones de tokens en un presupuesto minimo y obtener un modelo conversacional funcional, aunque con capacidades muy limitadas. No esta pensado para produccion real, sino como referencia de investigacion sobre arquitecturas eficientes a escala reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 / Transformer (patron 3 bloques Mamba2 : 1 bloque de atencion) |
| Parametros totales | 24.486.710 (~25M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el ejemplo de uso carga en fp32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

Otros detalles: dimension oculta 608, 8 capas (6 Mamba2, 2 de atencion), vocabulario de 2048 tokens con BPE a nivel de byte personalizado, precision de entrenamiento fp32 con autocast bf16.

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido en el que se intercalan bloques Mamba2 y bloques de atencion con un patron repetitivo de tres bloques Mamba2 por cada bloque de atencion. Con 8 capas en total, esto resulta en 6 capas Mamba2 y 2 capas de atencion. La implementacion de Mamba2 incluida depende de kernels CUDA/Triton (paquetes `causal-conv1d` y `mamba-ssm`), por lo que requiere GPU con arquitectura Ampere o superior.

El modelo base se preentreno con aproximadamente 25.000 millones de tokens distribuidos entre FineWeb-Edu (30%, 7,5B), DCLM (20%, 5B), Cosmopedia-v2 (15%, 3,75B), FineMath-4+ (15%, 3,75B), FinePhrase (12%, 3B) y NPset (8%, 2B). Posteriormente, la version Chat recibio un ajuste fino supervisado (SFT) con aproximadamente 250 millones de tokens provenientes del dataset smol-smoltalk de HuggingFaceTB. El esquema de optimizacion emplea Muon para los pesos bidimensionales ocultos y AdamW para embeddings, normalizaciones y escalares, una eleccion poco comun que busca mejorar la convergencia en modelos pequenos.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Conversacion multi-turno basica mediante el formato `User: ...\nAssistant: ...`.
- Razonamiento aritmetico elemental (evaluado en ArithMark-2.0 y ArithMark-3.0, con resultados proximos al azar).
- Respuesta a preguntas de sentido comun y conocimiento general a nivel muy basico (PIQA, ARC, HellaSwag).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion sobre arquitecturas hibridas SSM/atencion: el modelo sirve como banco de pruebas reproducible de bajo coste para estudiar el equilibrio entre bloques Mamba2 y de atencion en modelos pequenos.
- Educacion y docencia: util para demostrar el ciclo completo de preentrenamiento y SFT en un modelo que cabe en cualquier GPU consumer, con fines pedagogicos.
- Pruebas de infraestructura de inferencia: permite validar pipelines con kernels CUDA/Triton (causal-conv1d, mamba-ssm) y `trust_remote_code` antes de escalar a modelos mayores.
- Generacion de texto de relleno o prototipado: para maquetar interfaces de chat o flujos conversacionales sin depender de APIs externas, aceptando calidad limitada.
- Experimentos de tokenizacion: su vocabulario reducido de 2048 tokens permite estudiar el impacto de vocabularios pequenos en la calidad de generacion.
- Benchmarking de tecnicas de optimizacion (Muon + AdamW): util para comparar estrategias de entrenamiento en regimenes de presupuesto minimo.
- Fine-tuning academico: al ser Apache 2.0 y de 0,1 GB, es adecuado para ejercicios de ajuste fino en entornos con recursos muy limitados.

## Benchmarks y rendimiento

Evaluacion zero-shot de opcion multiple segun la model card:

| Benchmark | Pebble-25M | Pebble-25M Chat | Pebble-10M | BananaMind-2-Mini | Aleatorio |
|---|---:|---:|---:|---:|---:|
| PIQA | 59,25% | 53,37% | 58,43% | **59,63%** | 50,00% |
| ARC-Easy | 38,17% | 26,68% | 37,29% | **39,86%** | 25,00% |
| ARC-Challenge | 18,60% | 19,62% | 18,60% | **25,68%** | 25,00% |
| HellaSwag | 27,62% | 25,63% | 26,81% | **29,72%** | 25,00% |
| ArithMark-2.0 | 27,60% | 26,20% | **27,64%** | 27,52% | 25,00% |
| ArithMark-3.0 | 33,80% | 28,80% | 32,80% | **34,90%** | 25,00% |

Notas: PIQA, ARC y HellaSwag se evaluaron en sus splits de test; ArithMark-2.0 y ArithMark-3.0 en sus splits de train por falta de test adecuado. El SFT degrada el rendimiento en la mayoria de benchmarks respecto al modelo base, un patron habitual en modelos muy pequenos donde el ajuste conversacional reduce la capacidad de opcion multiple.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (24,5M parametros); el ejemplo oficial reporta el uso real de memoria tras la carga.
- GPU recomendadas: cualquier GPU CUDA con arquitectura Ampere o superior (RTX 30xx, RTX 40xx, A100, H100) por los kernels Triton de Mamba2.
- Cabe holgadamente en cualquier GPU consumer con CUDA; no requiere GPU de datacenter.
- Opciones de despliegue: transformers con `trust_remote_code=True` y dependencias `causal-conv1d` y `mamba-ssm`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible (la arquitectura personalizada y los kernels Mamba2 limitan el soporte directo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Pebble-25M-Chat | 24,5M | 2048 | Apache 2.0 | Hibrido Mamba2/Transformer, SFT con smol-smoltalk |
| Pebble-25M | ~25M | 2048 | Apache 2.0 | Modelo base sin SFT; mejor en benchmarks de opcion multiple |
| Pebble-10M | ~10M | No disponible | No disponible | Peor en la mayoria de benchmarks que BananaMind-2-Mini |
| BananaMind-2-Mini | No disponible | No disponible | No disponible | Mejor puntuacion global en los benchmarks reportados |

## Limitaciones y advertencias

- Calidad de generacion muy limitada: con 25M de parametros y un vocabulario de 2048 tokens, la coherencia y el conocimiento factual son minimos.
- Alto riesgo de alucinacion: los resultados en benchmarks de conocimiento estan proximos al azar en varios casos (ARC-Challenge 19,62%, HellaSwag 25,63%).
- Solo soporta ingles; no hay capacidades multilingues.
- Contexto maximo de 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- El SFT degrada el rendimiento en benchmarks respecto al modelo base, lo que sugiere sobreajuste o perdida de capacidades.
- Requiere `trust_remote_code=True` y ejecucion de codigo personalizado del autor; conviene auditar el codigo antes de usarlo en entornos sensibles.
- Dependencia de kernels CUDA/Triton especificos (causal-conv1d, mamba-ssm) que limitan la portabilidad y el despliegue en CPU.
- Licencia Apache 2.0 permite uso comercial, pero las capacidades del modelo no lo hacen apto para produccion real.
- Sin datos publicados de sesgos; al entrenarse sobre FineWeb-Edu, DCLM y otros corpus web, es probable que herede sesgos de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bascilly-ai/Pebble-25M-Chat
- Modelo base: https://huggingface.co/basically-ai/Pebble-25M
- Dataset SFT smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Paper de Mamba2 (referencia de arquitectura): no disponible en la informacion proporcionada
- Blog o demo oficial: no disponible en la informacion proporcionada
