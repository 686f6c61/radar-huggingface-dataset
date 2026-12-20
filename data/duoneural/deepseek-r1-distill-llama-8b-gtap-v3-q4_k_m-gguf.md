# DuoNeural/DeepSeek-R1-Distill-Llama-8B-GTAP-v3-Q4_K_M-GGUF

## Resumen

DeepSeek-R1-Distill-Llama-8B-GTAP-v3-Q4_K_M-GGUF es una cuantización GGUF en precisión Q4_K_M del modelo DeepSeek-R1-Distill-Llama-8B, publicada por el laboratorio DuoNeural. El modelo base es un destilado de razonamiento de DeepSeek-R1 sobre la arquitectura Llama 3.1 8B (32 capas, GQA 32:8, SwiGLU FFN, RoPE con 128k de contexto máximo) que genera trazas de pensamiento extensas antes de responder.

La particularidad de esta variante es el método de cuantización propietario G-TAP v3 (Generalized Thouless-Anderson-Palmer), un enfoque de mecánica estadística que aplica amortiguación de cavidad Onsager sobre los pesos antes de cuantizar, con el objetivo declarado de reducir el ruido de discretización acumulado en cadenas de razonamiento largas. El checkpoint se presenta como un artefacto de investigación experimental pendiente de validación externa.

Es relevante para desarrolladores que quieran ejecutar un modelo de razonamiento de 8B en hardware de consumo con llama.cpp u Ollama, aunque las métricas publicadas por el autor (GSM8K 84%, Olympiad 40%, perplejidad 3,3492) proceden de evaluaciones internas sin verificación independiente y deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B: 32 capas, GQA 32:8, SwiGLU FFN, RoPE 128k) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128k tokens en el modelo base; ejemplos de uso con 8192 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (~4,8 bpw, 4,58 GiB) |
| Idiomas soportados | No disponible |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base DeepSeek-R1-Distill-Llama-8B es un destilado de DeepSeek-R1 sobre Llama 3.1 8B, entrenado para generar cadenas de pensamiento internas (etiquetas think) antes de la respuesta final, con un modo de cómputo en tiempo de inferencia que produce trazas de deliberación de cientos de tokens. La arquitectura es un transformer denso estándar con atención por grupos de consulta (32 cabezas de consulta, 8 de clave/valor) y ventana RoPE de 128k.

Sobre ese modelo, DuoNeural aplica su método G-TAP v3: modela los pesos como vidrios de espín en campos de cavidad de activación, resta el término de reacción de Onsager y proyecta las actualizaciones en el semiplano contractivo de Lyapunov, con el objetivo de preservar los atractores de razonamiento durante secuencias de pensamiento extendidas. No se documentan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card no aporta detalles sobre datos de calibración del proceso de cuantización (por ejemplo, el dataset usado para el imatrix, aunque la etiqueta imatrix aparece en los tags).

## Capacidades

- Generación de texto con razonamiento en cadena (etiquetas think) activado mediante el formato de prompt nativo de DeepSeek-R1.
- Resolución de problemas matemáticos de nivel escolar y universitario, según las métricas internas del autor (GSM8K 84% en 25 pruebas).
- Razonamiento matemático de competición (olimpiadas), con un 40% declarado en 10 problemas.
- Generación de código, aunque con rendimiento bajo en la prueba AST declarada (10% en 10 casos).
- Conversación multi-turno (tag conversational) y uso como endpoint compatible.
- No se documenta soporte de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.
- Capacidades multilingües no documentadas; el modelo base Llama 3.1 tiene cobertura multilingüe, pero la model card no la detalla.

## Casos de uso

- Asistente de razonamiento matemático en local: el modelo puede resolver problemas paso a paso con trazas de pensamiento visibles, útil para herramientas educativas que quieran mostrar el proceso de resolución en un portátil con GPU de 8-12 GB.
- Evaluación de técnicas de cuantización: investigadores que comparen el efecto de G-TAP v3 frente a cuantizaciones Q4_K_M estándar sobre el mismo modelo base, midiendo perplejidad y tasas de cierre de las etiquetas think.
- Prototipado de pipelines de razonamiento en llama.cpp: integración mediante llama-server con API compatible con OpenAI para experimentar con temperatura y top-p en tareas de deliberación.
- Generación de explicaciones paso a paso en entornos sin conexión: al caber en 4,58 GiB, puede desplegarse en equipos de campo o entornos aislados donde no se permite acceso a APIs en la nube.
- Investigación sobre estabilidad de cadenas de pensamiento largas: el autor reporta una tasa de cierre de etiquetas think del 92% y una traza media de 433 tokens, métricas relevantes para estudiar derivas y bucles repetitivos en modelos de razonamiento cuantizados.
- Base para fine-tuning ligero o experimentos de destilación: al ser un GGUF, sirve como referencia de inferencia, aunque para reentrenamiento habría que partir del modelo base en safetensors.

## Benchmarks y rendimiento

Los siguientes datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente:

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| Perplejidad en holdout continuo (131k tokens) | 3,3492 | Evaluación interna |
| GSM8K (CoT nativo) | 21/25 (84,0%) | Muestra pequeña |
| Matemáticas de olimpiada | 4/10 (40,0%) | Muestra pequeña |
| Ejecución AST de código Python | 1/10 (10,0%) | Muestra pequeña |
| Longitud media de traza de pensamiento | 433,0 tokens | — |
| Tasa de cierre de etiquetas think | 92,0% | — |
| Throughput de decodificación | 112,6 t/s | RTX 4080 Super 32 GB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,6-5,5 GiB para el archivo Q4_K_M (4,58 GiB) más overhead de contexto KV; con 8192 tokens de contexto el consumo total ronda los 6-7 GiB.
- GPU recomendadas: RTX 4080 Super 32 GB (medida por el autor a 112,6 t/s); cualquier GPU con 8 GB o más de VRAM puede ejecutarlo con offload parcial o total.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB en adelante (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090) y en Apple Silicon con 16 GB unificados.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF; los tags indican endpoints_compatible.
- Latencia y throughput: 112,6 t/s en RTX 4080 Super 32 GB según el autor; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Llama-8B-GTAP-v3-Q4_K_M (este) | 8,03B | 128k (base) | GSM8K 84% interno, perplejidad 3,3492 | other | GGUF en HF |
| DeepSeek-R1-Distill-Llama-8B (base) | 8,03B | 128k | Benchmarks públicos de DeepSeek no disponibles en esta ficha | MIT (según el modelo base) | Safetensors y GGUF en HF |
| Qwen2.5-7B-Instruct | 7,6B | 128k | No disponible en esta ficha | Apache 2.0 | Safetensors y GGUF |
| Llama 3.1 8B Instruct | 8,03B | 128k | No disponible en esta ficha | Llama 3.1 Community | Safetensors y GGUF |

La comparación se limita a parámetros, contexto y licencia; no hay datos de rendimiento verificables para contrastar en la información disponible.

## Limitaciones y advertencias

- Checkpoint experimental: la propia model card lo declara pendiente de verificación y validación empírica externa.
- Métricas con muestras muy pequeñas (10-25 problemas), por lo que los porcentajes tienen alta varianza y no son extrapolables.
- El rendimiento en código Python es bajo según el propio autor (10%), lo que desaconseja su uso como asistente de programación.
- La licencia "other" heredada del modelo base impone restricciones que deben revisarse antes de uso comercial; no se detallan los términos en la información disponible.
- El modelo base puede alucinar y generar cadenas de razonamiento repetitivas; el autor reporta un 8% de trazas sin cierre de etiquetas think.
- Requiere el formato de prompt nativo de DeepSeek-R1 para activar el razonamiento; usarlo con plantillas genéricas degrada el comportamiento.
- No hay datos sobre sesgos, cobertura idiomática ni evaluación de seguridad.
- El método G-TAP v3 no cuenta con publicaciones revisadas por pares en la información disponible; las afirmaciones teóricas deben considerarse hipótesis del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DuoNeural/DeepSeek-R1-Distill-Llama-8B-GTAP-v3-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
