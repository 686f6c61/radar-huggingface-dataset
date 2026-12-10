# Myric/Qwen4-35B-A3B-APEX-GGUF

## Resumen

Qwen4-35B-A3B-APEX-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. El modelo base declara 35.000 millones de parámetros con 3.000 millones activos por token, distribuidos en 256 expertos enrutados con top-8, e incorpora una cabeza MTP (multi-token prediction) de una capa y una estructura de embeddings n-gram por capa (PLE). Esta ficha concreta la publica el usuario Myric bajo licencia Apache 2.0 y está pensada para su uso con `llama.cpp` sin modificaciones de código.

La particularidad de esta publicación es el esquema de cuantización APEX, que asigna tipos por bandas de profundidad en lugar de por sensibilidad medida por tensor: los expertos enrutados de las bandas extremas se mantienen en Q6_K, los de la banda media bajan a Q3_K, los expertos compartidos van en Q8_0 y la tabla n-gram/PLE de 20.500 millones de parámetros se fija en Q4_0. El resultado es un único archivo de 34,90 GB con 4,95 bits por peso según la contabilidad de `llama.cpp`.

Es relevante ahora porque demuestra que un MoE de esta escala puede ejecutarse en memoria unificada de una estación compacta (el autor cita un GB10) con una ventana de contexto configurada de 262.144 tokens, manteniendo un rendimiento de decodificación de 52,8 tok/s dentro de un arnés de pruebas agénticas. No obstante, el propio autor advierte de que las comprobaciones de perplejidad, divergencia KL y acuerdo de token superior no se han ejecutado para este artefacto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos enrutados (top-8), cabeza MTP de 1 capa y estructura n-gram/PLE por capa |
| Parámetros totales | 56.376.690.560 según safetensors del modelo base; 56.823.261.843 según el GGUF (incluye 20,5 B de tabla n-gram/PLE y 2 B de MTP) |
| Parámetros activos | 3.000 millones por token (35 B declarados por el autor del modelo base) |
| Longitud de contexto | 262.144 tokens configurados en la ejecución de referencia (`-c 262144`) |
| Tipos de cuantización | APEX 5 bpw: Q6_K (242 tensores), Q8_0 (160), Q3_K (60), F32 (92), Q4_K (19), Q4_0 (1); 4,95 BPW efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-APEX-5bpw.gguf`, 34.900.932.960 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos enrutados y enrutamiento top-8, lo que activa aproximadamente 3.000 millones de parámetros por token sobre un total declarado de 35.000 millones. A esta estructura se suman dos componentes singulares: una cabeza MTP de una capa, orientada a la predicción multi-token y potencialmente útil para decodificación especulativa, y una tabla de embeddings n-gram/PLE por capa de 20.500 millones de parámetros que se lee de forma perezosa y no consume cómputo activo. El GGUF incluye además 92 tensores de coeficientes recurrentes/SSM fijados en F32 (106,43 millones de parámetros), lo que sugiere componentes de estado recurrente en la arquitectura.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF, DPO) del modelo base en la información proporcionada. Respecto a la cuantización, el autor emplea un recipe de 574 entradas generado por un wrapper propio y una matriz de importancia (`imatrix`) ponderada por código de 271 chunks × 512 sobre el corpus `laguna_calib_codeweighted.txt`, con 633 entradas. La asignación es estructural por bandas de profundidad contra un objetivo de tamaño, no por sensibilidad medida por tensor; dos tensores (`blk.1.ple_key.weight` y `blk.1.ple_value.weight`, 21,0 millones de parámetros) quedan sin clasificar y heredan el tipo base. El cuantizador es el row-band de Qwen4 sobre `llama.cpp` en el commit `b3faf79e8`, y el runtime de referencia es `74e7f4465`.

## Capacidades

- Generación de texto conversacional y razonamiento en modo thinking, con parámetros de muestreo recomendados por el autor del modelo base (temperatura 1,0, top_p 0,95, top_k 20, min_p 0,0).
- Ejecución de tareas agénticas de múltiples pasos: el artefacto supera las 42 tareas de la suite OpenCode con 253 pruebas, sin truncamientos ni desbordamientos de contexto.
- Uso de herramientas y llamadas a funciones dentro de pipelines agénticos, evidenciado por el arnés de pruebas empleado.
- Contexto largo: la ejecución de referencia alcanzó un pico de 22.854 tokens sobre una ventana configurada de 262.144, sin desbordamientos.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del repositorio).
- Capacidades multilingües: no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Asistencia de código en agentes autónomos: el modelo puede integrarse en un bucle agéntico que planifique, edite archivos y ejecute pruebas, aprovechando la ventana de 262.144 tokens para mantener el estado del repositorio y el historial de herramientas en contexto.
- Automatización de tareas de CI/CD con razonamiento multi-paso: con tool calling y contexto largo, encaja en la revisión de parches, generación de pruebas y triaje de fallos dentro de un pipeline, siempre que se validen antes las métricas de calidad pendientes.
- Análisis de documentos extensos: la ventana configurada permite procesar contratos, informes técnicos o expedientes completos en una sola pasada, con la salvedad de que el pico medido en pruebas fue de 22,9K tokens y no se ha validado el rendimiento en el extremo de la ventana.
- Despliegue en estaciones compactas de memoria unificada: el archivo de 34,90 GB y el footprint proyectado de ~29 GB con KV en f16 a contexto completo lo hacen viable en hardware tipo GB10 para laboratorios con recursos limitados.
- Servicio de inferencia local con `llama-server`: al no requerir cambios de código en `llama.cpp`, puede levantarse como servidor compatible con la API de OpenAI para prototipado interno y evaluación comparativa.
- Investigación sobre cuantización de MoE: el recipe de 574 entradas y la `imatrix` publicados permiten reproducir y auditar la asignación por bandas, así como experimentar con variantes de tipo por banda.
- Generación de texto conversacional de propósito general: el pipeline declarado es text-generation y las etiquetas incluyen `conversational`, por lo que sirve para asistentes de chat con contexto largo en entornos controlados.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la suite agéntica OpenCode ejecutada por el autor sobre un GB10, con `-c 262144`, KV en f16 y un solo slot. No son benchmarks académicos estándar (MMLU, HumanEval, GSM8K) y no se ofrecen resultados de perplejidad, divergencia KL ni acuerdo de token superior.

| Suite | Tareas | Pruebas | Tiempo de tarea | Tokens de salida |
|---|---:|---:|---:|---:|
| general | 25/25 | 25/25 | 942 s | 39.475 |
| hard | 5/5 | 59/59 | 444 s | 20.465 |
| frontier | 9/9 | 142/142 | 2.530 s | 100.293 |
| tier4a | 3/3 | 27/27 | 81 s | 2.508 |
| **total** | **42/42** | **253/253** | **3.996 s** | **162.741** |

- Puntuación media de 1,00 en todas las suites; 158.080 tokens de entrada y 162.741 de salida.
- Tasa de prefill medida por el arnés: 1.426,6 tok/s; decodificación: 52,8 tok/s (incluye tiempo de llamadas a herramientas, no es una cifra de `llama-bench`).
- La suite frontier se reanudó tras una terminación externa en el minuto 61; las 5 tareas restantes se reejecutaron y pasaron.
- Comprobaciones no ejecutadas para este artefacto: perplejidad, divergencia KL frente a logits BF16 de referencia y acuerdo de token superior.

## Requisitos de hardware

- Tamaño del archivo: 34,90 GB (32,50 GiB); el autor proyecta un footprint de pesos más KV de aproximadamente 29 GB de memoria unificada en un GB10 con KV en f16 a contexto completo.
- Memoria para inferencia: al menos ~35 GB de memoria disponible para cargar los pesos; con contexto largo, prever 40 GB o más según la ventana efectiva y el número de slots.
- GPU recomendadas: el autor valida en GB10 (memoria unificada). Para GPU discretas, se requiere un acelerador con 48 GB o más (A6000, L40S, A100 80 GB, H100) para cargar el archivo completo con margen; no hay datos de ejecución publicados en estas plataformas.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090, 3090) sin particionado por capas y offload a CPU/RAM, lo que degradaría la latencia; no se han publicado mediciones de ese escenario.
- Opciones de despliegue: `llama.cpp` (runtime de referencia `74e7f4465`, `llama-server` con `-ngl 999 -fa on --jinja --parallel 1`); compatible con Ollama y otros frontends basados en GGUF, aunque no se han validado en la información disponible.
- Latencia y throughput: prefill de 1.426,6 tok/s y decodificación de 52,8 tok/s medidos por el arnés en GB10 con un slot y contexto de 262.144; no hay cifras de `llama-bench` ni de otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-APEX-GGUF (este) | 56,4 B en safetensors / 56,8 B en GGUF | 3 B | 262.144 configurados | Apache 2.0 | GGUF 4,95 BPW | Hugging Face, 530 descargas |
| Qwen4-35B-A3B (base) | 35 B declarados (más 20 B n-gram y 2 B MTP) | 3 B | no disponible en la información | Apache 2.0 | safetensors / BF16 | Hugging Face |
| Qwen4-35B-A3B-Q8_0 (variante del mismo laboratorio, no publicada) | 56,8 B en GGUF | 3 B | no disponible | Apache 2.0 | GGUF 8,51 BPW, 59,99 GB | No publicada con esta tarjeta |
| Conversión BF16 del mismo laboratorio (no publicada) | 56,8 B en GGUF | 3 B | no disponible | Apache 2.0 | GGUF BF16, 112,81 GB | No publicada con esta tarjeta |

No se dispone de datos de benchmarks comparativos frente a otras familias de modelos en la información proporcionada, por lo que la comparación se limita a parámetros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Calidad no validada en tres de las cinco comprobaciones del estándar del autor: perplejidad, divergencia KL frente a logits BF16 y acuerdo de token superior no se han ejecutado para este artefacto. El propio autor declara explícitamente que no afirma que el modelo sea "bueno" en esas dimensiones.
- La asignación APEX es estructural por bandas de profundidad, no por sensibilidad medida por tensor; la banda media de expertos enrutados (16,1 B de parámetros) está en Q3_K, lo que puede degradar la calidad en dominios no cubiertos por la `imatrix` ponderada por código.
- Dos tensores (`blk.1.ple_key.weight` y `blk.1.ple_value.weight`, 21,0 M de parámetros) quedan sin clasificar y heredan el tipo base; el autor lo señala como pendiente en el dry-run del asignador.
- Los parámetros de muestreo son sensibles: sustituir la configuración recomendada (temperatura 1,0, top_p 0,95, top_k 20, min_p 0,0) cambia los resultados de forma material según el autor.
- La cifra de "35B" del nombre no coincide con los 56,4 B reales en safetensors ni con los 56,8 B del GGUF; al comparar bits por peso hay que declarar el denominador empleado.
- La tasa de decodificación de 52,8 tok/s está medida dentro del arnés e incluye tiempo de llamadas a herramientas; no debe interpretarse como throughput puro de `llama-bench`.
- Un solo slot (`--parallel 1`) en la validación: no hay datos de concurrencia ni de rendimiento con múltiples peticiones simultáneas.
- Idiomas soportados no disponibles: no se puede garantizar un comportamiento multilingüe adecuado sin evaluación adicional.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas para este artefacto en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validación de calidad en perplejidad y KL desaconseja desplegarlo en producción sin una evaluación propia previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Myric/Qwen4-35B-A3B-APEX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- `llama.cpp` (runtime de referencia `74e7f4465`, cuantizador `b3faf79e8`): no se proporciona URL en la información disponible
- Paper, blog o demo del modelo base: no disponible en la información proporcionada
