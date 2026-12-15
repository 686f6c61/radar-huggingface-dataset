# Kipina/Valo-1-Kajo

## Resumen

Valo 1 Kajo es un modelo de lenguaje base de menos de un millón de parámetros (990.080 parámetros distintos, con embeddings atados) desarrollado por Kipina y entrenado desde cero sobre 500 millones de tokens en 8 minutos utilizando una única GPU RTX 5060 Ti. El objetivo declarado por el autor es demostrar hasta dónde puede llegar un modelo sub-1M en el Open SLM Leaderboard optimizando la calidad y la programación de los datos en lugar de alargar el entrenamiento.

El modelo emplea la arquitectura `Qwen3NextForCausalLM` en configuración densa (sin mezcla de expertos), con 6 capas, dimensión oculta de 112, atención completa con GQA, normalización RMSNorm y RoPE. Su contexto es de 1.024 tokens y su vocabulario de 1.024 tokens BPE a nivel de byte. Es relevante en el contexto de la investigación sobre modelos extremadamente pequeños y eficientes, donde compite con otros modelos de menos de 2M de parámetros en el leaderboard mencionado.

Se distribuye bajo licencia Apache-2.0, solo en inglés, como modelo base sin ajuste de instrucciones ni de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (`Qwen3NextForCausalLM`), todas las capas con atención completa y MLP denso |
| Parámetros totales | 990.080 (embeddings atados); el fichero almacena 1.062.656 valores por los pesos de gate por dimensión |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible (solo safetensors en el repo) |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 6 capas con dimensión oculta 112, 4 cabezas de consulta y 2 cabezas clave-valor (GQA), dimensión de cabeza 28, QK-norm y una puerta de salida sigmoide por cabeza. La capa feed-forward usa SwiGLU con dimensión 320, la normalización es RMSNorm y el codificado posicional es RoPE con theta 100.000. El vocabulario es de 1.024 tokens mediante BPE a nivel de byte, con los dígitos separados uno por token.

El entrenamiento se realizó desde cero sobre 500 millones de tokens en 8 minutos en una RTX 5060 Ti. No se indica en la información disponible si se aplicaron técnicas de RLHF, DPO u otras etapas de ajuste; el autor lo describe explícitamente como modelo base. La innovación destacable es la eficiencia del pipeline de datos y del calendario de entrenamiento, no una innovación arquitectónica.

## Capacidades

- Generación de texto a corto alcance en inglés, con coherencia limitada por el tamaño del modelo.
- Predicción de siguiente token y completado de frases muy cortas (el ejemplo de la model card produce "Plants need water and air.").
- Capacidades de razonamiento, matemáticas y sentido común muy limitadas, próximas al azar en varios benchmarks.
- No soporta tool calling ni function calling entrenados: el vocabulario reserva tokens para chat, razonamiento y uso de herramientas, pero no fueron entrenados.
- No soporta agentes ni razonamiento multi-paso.
- Multilingüe no: solo inglés.
- No dispone de modo thinking, visión ni audio.
- No está ajustado a instrucciones ni a seguridad.

## Casos de uso

- Investigación sobre modelos sub-1M: sirve como referencia reproducible para estudiar el efecto de la calidad de datos y del calendario de entrenamiento en modelos extremadamente pequeños, dado que el autor documenta el coste (8 minutos en una RTX 5060 Ti) y el resultado en el leaderboard.
- Experimentos de tokenización: su vocabulario de 1.024 tokens con dígitos separados permite analizar el impacto de vocabularios mínimos en modelos pequeños y comparar con tokenizadores más grandes.
- Benchmarking de infraestructura: al ser un modelo de 990K parámetros, se puede usar para validar pipelines de evaluación con `lm-evaluation-harness` y comprobar la integración con `transformers` sin coste de cómputo apreciable.
- Docencia y divulgación: ilustra de forma tangible las limitaciones de un modelo de menos de un millón de parámetros en tareas de sentido común (HellaSwag, ARC, PIQA) y por qué el escalado importa.
- Pruebas de despliegue en entornos muy restringidos: puede ejecutarse en CPU o en GPU de gama baja para validar flujos de carga de safetensors, generación y decodificación en pipelines de CI.
- Línea base para comparativas: como modelo base con licencia Apache-2.0 y métricas públicas en el Open SLM Leaderboard, sirve de punto de partida en estudios comparativos de modelos por debajo de 2M de parámetros.

## Benchmarks y rendimiento

Resultados zero-shot con `acc_norm` del `lm-evaluation-harness` sobre los pesos publicados, según la model card:

| Benchmark | Valo 1 Kajo | Azar |
|---|---:|---:|
| HellaSwag | 27,91 | 25 |
| ARC-Easy | 30,51 | 25 |
| ARC-Challenge | 22,87 | 25 |
| PIQA | 54,73 | 50 |
| ArithMark-4 | 23,75 | 25 |
| Intelligence Index | 3,83 | 0 |

Comparativa en el Open SLM Leaderboard (snapshot 2026-12-11, modelos por debajo de 2M de parámetros):

| # | Modelo | Parámetros | HellaSwag | ARC-E | ARC-C | PIQA | AM4 | Index |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | GPT-S-1.4M | 1,43M | 26,89 | 31,57 | 21,93 | 55,17 | 25,8 | 4,26 |
| 2 | Valo 1 Kajo | 990K | 27,91 | 30,51 | 22,87 | 54,73 | 23,75 | 3,83 |
| 3 | CMA-1M-Mini | 959K | 29,35 | 29,29 | 21,76 | 54,62 | 23,0 | 3,67 |
| 4 | BananaMind-2.1-Pico-Preview | 1,48M | 26,89 | 29,50 | 22,53 | 54,30 | 23,4 | 2,90 |
| 5 | Dillionv2-1.3M | 1,29M | 27,27 | 29,71 | 22,44 | 53,05 | 25,3 | 2,90 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (990.080 parámetros, unos 4 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 5060 Ti (la usada para el entrenamiento), RTX 4090, A100 o H100; no hay requisito mínimo relevante.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales y también en CPU.
- Opciones de despliegue: `transformers` (librería declarada en la model card); no se indica soporte verificado para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el dato conocido es que el entrenamiento de 500M de tokens requirió 8 minutos en una RTX 5060 Ti.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Intelligence Index | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Valo 1 Kajo | 990K | 1.024 | 3,83 | Apache-2.0 | Hugging Face (Kipina/Valo-1-Kajo) |
| GPT-S-1.4M | 1,43M | No disponible | 4,26 | No disponible | Open SLM Leaderboard |
| CMA-1M-Mini | 959K | No disponible | 3,67 | No disponible | Open SLM Leaderboard |
| BananaMind-2.1-Pico-Preview | 1,48M | No disponible | 2,90 | No disponible | Open SLM Leaderboard |
| Dillionv2-1.3M | 1,29M | No disponible | 2,90 | No disponible | Open SLM Leaderboard |

## Limitaciones y advertencias

- Con menos de un millón de parámetros, el modelo retiene muy poco conocimiento; las generaciones son de corto alcance y a menudo incoherentes. No debe tratarse la salida como factual.
- ARC-Challenge queda por debajo del azar (22,87 frente a 25), igual que la mayoría de modelos de este tamaño.
- Solo inglés; no está ajustado a instrucciones ni a seguridad.
- El vocabulario reserva tokens para chat, razonamiento y uso de herramientas, pero no fueron entrenados: no deben usarse como si funcionaran.
- Ventana de contexto muy corta (1.024 tokens), lo que limita tareas multi-turno o documentos largos.
- No hay datos publicados sobre sesgos; a este tamaño el riesgo de alucinación y de incoherencia es alto.
- Licencia Apache-2.0: permite uso comercial, pero el modelo no es apto para producción en tareas que requieran fiabilidad factual.
- No se han publicado pesos cuantizados (GGUF, etc.) ni integraciones verificadas con servidores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Kipina/Valo-1-Kajo
