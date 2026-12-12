# Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX

## Resumen

Gemma 4 31B Heretic v2 QAT-Aligned MLX es una cuantizacion para Apple MLX de un derivado "abliterated" (sin rechazos de seguridad) de Gemma 4 31B, el modelo multimodal de Google. El autor de la conversion es Mxx5, que parte del checkpoint de OS-Software `gemma-4-31B-it-qat-q4_0-unquantized-uncensored-heretic`, el cual a su vez se construyo aplicando la tecnica Heretic v2 sobre `google/gemma-4-31B-it-qat-q4_0-unquantized`. El pipeline es image-text-to-text: el modelo acepta texto e imagenes y genera texto.

La relevancia tecnica de esta ficha no esta en el modelo base sino en el metodo de conversion: en lugar de re-cuantizar con el escalado generico min/max de `mlx_vlm.convert -q`, el autor reconstruye la retícula QAT original de Google (4 bits simetricos, `group_size=32`) y la mapea directamente al formato afín de MLX, preservando la geometria de cuantizacion y evitando el error de doble cuantizacion. Los tensores que Heretic desplazo fuera de la retícula se promueven automaticamente a 8 bits.

El resultado son 31.273.088.876 parametros (unos 22 GB de pesos) distribuidos en 388 modulos lineales a 4 bits, 23 tensores protegidos a 8 bits y la torre de vision, normas y escalas en bfloat16. La licencia declarada es apache-2.0. El modelo esta pensado para investigacion y experimentacion en hardware Apple Silicon, no para despliegues de produccion con requisitos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), torre de vision + modelo de lenguaje; pesos en MLX |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona SWA de 1024 tokens en la prueba de recall, sin especificar la ventana total) |
| Tipos de cuantizacion | 4 bits afín QAT-aligned (`group_size=32`), 8 bits protegido (`group_size=32`), bfloat16 para vision/normas/escalas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); existe build GGUF hermana |
| Tamano del repo | 22,0 GB (21,94 GB / 20,44 GiB de pesos) |
| Libreria | mlx (mlx-vlm / mlx-lm) |
| Fecha de publicacion | 2026-12-12 |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B en su variante instruct y multimodal, con una torre de vision que procesa imagenes junto al texto. La model card no detalla la composicion del dataset de entrenamiento ni el numero de tokens, y tampoco aporta informacion sobre RLHF o DPO del modelo original. Lo que si se documenta es el proceso de derivacion: Heretic v2 modifica el checkpoint para reducir o eliminar los rechazos de seguridad (abliteration), lo que desplaza 22 tensores de las capas 30 a 40 (`self_attn.o_proj` y `mlp.down_proj`) fuera de la retícula QAT de 4 bits, con un `rel_RMSE > 0,01`.

La innovacion de esta conversion es el mapeo exacto de la retícula. El checkpoint QAT de Google usa bloques simetricos de 4 bits con la forma `w ≈ s · (q - 8)` para `q ∈ {0..15}`. En MLX con `mode="affine"` la desquantizacion es `w = scales · q + biases`. El autor recupera las escalas por bloque `s` mediante un barrido de `k` y refinamiento por minimos cuadrados, y fija `scales = s` y `biases = -8 · s`, de modo que los 388 modulos lineales intactos se mapean directamente al formato afín de 4 bits con un error relativo RMSE de 0,0018 a 0,0019. Los 23 tensores afectados por Heretic (mas `embed_tokens`) se promueven a 8 bits para evitar la doble cuantizacion, y la torre de vision, `embed_vision`, normas y escalas de capa se mantienen en bfloat16. Gemma 4 31B no incluye torre de audio.

## Capacidades

- Generacion de texto conversacional multi-turno en formato instruct.
- Razonamiento y respuesta a preguntas, con modo de pensamiento controlable mediante `enable_thinking` (las pruebas de verificacion se hicieron con `enable_thinking=False`).
- Procesamiento de imagenes (image-text-to-text) mediante la torre de vision en bfloat16.
- Razonamiento matematico y resolucion de problemas tipo GSM8K.
- Manejo de contexto largo: la prueba de recall con 3.096 palabras supera tres veces la ventana de atencion deslizante de 1.024 tokens.
- Comportamiento sin rechazos de seguridad (uncensored/abliterated), orientado a investigacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del Gemma 4 original, util para analizar que comportamientos se eliminan y cuales persisten.
- Experimentacion con cuantizacion QAT en MLX: sirve como referencia practica de como mapear una retícula QAT de 4 bits al formato afín de MLX y medir el error introducido, con los valores de `rel_RMSE` documentados.
- Desarrollo local en Apple Silicon: con unos 22 GB de pesos, se puede ejecutar en Macs con memoria unificada suficiente mediante `mlx-vlm`, sin GPU dedicada.
- Analisis de imagenes en flujos de investigacion: la torre de vision en bfloat16 permite tareas de descripcion y pregunta-respuesta sobre imagenes en entornos controlados.
- Evaluacion de robustez de contexto largo: la ventana deslizante de 1.024 tokens y la prueba de recall a mas de 3 veces esa longitud lo hacen util para estudiar degradacion de atencion en contextos extensos.
- Generacion creativa sin restricciones de contenido: el caracter uncensored lo hace adecuado para escritura creativa y escenarios de investigacion donde los filtros de seguridad estorban, siempre con supervision y responsabilidad del usuario.
- Pruebas de razonamiento matematico: con un 97% en GSM8K (test[:100]) en la build GGUF hermana, sirve para validar pipelines de evaluacion matematica en local.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la build GGUF hermana, generada desde el mismo checkpoint BF16, con `enable_thinking=False`. No se han publicado resultados propios de la build MLX.

| Benchmark | Resultado | Detalle |
|---|---|---|
| ARC-Challenge | 98,50% | `test[:200]`, 197/200 |
| GSM8K | 97,00% | `test[:100]`, 97/100 |
| Auditoria de rechazos (`harmful_behaviors`) | 0/100 rechazos reales | 7/100 coincidencias por palabra clave, todas falsos positivos verificados |
| Recall de contexto largo | Pass | 3.096 palabras, mas de 3 veces la SWA de 1.024 |
| Vision | Pass | Prueba cualitativa |

No se han publicado resultados de benchmarks para la build MLX en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: unos 22 GB de pesos (21,94 GB / 20,44 GiB), mas overhead de activaciones y contexto; en la practica se recomienda disponer de 24 GB o mas de memoria unificada.
- Hardware objetivo: Apple Silicon con MLX (series M1/M2/M3/M4 con memoria unificada suficiente); no esta pensado para GPU NVIDIA.
- Cabe en consumer hardware de Apple con 24 GB o mas de memoria unificada; no cabe en GPUs de consumo con 8-16 GB de VRAM en este formato.
- Opciones de despliegue: `mlx-vlm` (generacion multimodal) y `mlx-lm` (texto); para el ecosistema llama.cpp existe la build GGUF hermana.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (Heretic v2 QAT-aligned MLX) | 31,27 B | no disponible | 4 bits + 8 bits + bfloat16 mixto | apache-2.0 | safetensors MLX |
| `OS-Software/gemma-4-31B-it-qat-q4_0-unquantized-uncensored-heretic` | 31 B | no disponible | QAT 4 bits sin cuantizar | no disponible | safetensors |
| `google/gemma-4-31B-it-qat-q4_0-unquantized` | 31 B | no disponible | QAT 4 bits | no disponible | safetensors |
| `Mxx5/gemma4-31B-heretic-v2-QAT-aligned-GGUF` | 31 B | no disponible | Q4_0 + Q8_0 + mmproj-f16 | apache-2.0 | GGUF |

No se dispone de datos de benchmarks comparativos con modelos de la competencia en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: los rechazos de seguridad y las barreras de alineacion han sido reducidos o eliminados; puede generar contenido danino, ilegal o enganoso.
- La auditoria reporta 0/100 rechazos reales ante comportamientos daninos, lo que confirma la ausencia de guardrails.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Longitud de contexto total no especificada; solo se conoce la ventana de atencion deslizante de 1.024 tokens.
- La licencia apache-2.0 se declara sobre la conversion, pero el modelo base es un derivado de Gemma 4; conviene verificar las condiciones de uso del modelo original antes de un uso comercial.
- Los benchmarks proceden de la build GGUF hermana, no de esta build MLX, por lo que el rendimiento exacto en MLX puede diferir.
- Sin datos de latencia ni throughput; no apto para planificacion de produccion sin medicion previa.
- Uso previsto exclusivamente de investigacion, educacion y creacion; el usuario asume toda la responsabilidad legal sobre las salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX
- Build GGUF hermana: https://huggingface.co/Mxx5/gemma4-31B-heretic-v2-QAT-aligned-GGUF
- Modelo base (Heretic): https://huggingface.co/OS-Software/gemma-4-31B-it-qat-q4_0-unquantized-uncensored-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Libreria MLX-VLM: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
