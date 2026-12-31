# matched-ports-anon/Llama-3.1-8B-l31math-TN-100k

## Resumen
`Llama-3.1-8B-l31math-TN-100k` es un checkpoint de referencia publicado por el usuario `matched-ports-anon`, derivado de `tokyotech-llm/Llama-3.1-8B-math-ablation-exp2-LR2.5e-5-WD0.1-iter0005000` y de la familia base `NousResearch/Meta-Llama-3.1-8B`. No es un producto conversacional: es el "target retrenado" (T_N) del banco de pruebas del paper "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models", pensado para reproducir las puntuaciones de referencia y comparar métodos de portado de instruction tuning entre modelos emparentados.

El modelo parte de un checkpoint de 8.030.261.248 parámetros (8B) con arquitectura Llama-3.1 y se ha ajustado por supervisión completa (full fine-tune) sobre 100.000 conversaciones de la mezcla Tulu 3 SFT, en un único epoch de 3.125 pasos de optimizador. Es relevante ahora porque permite auditar experimentalmente cómo se transfieren vectores de chat entre modelos de la misma familia, y porque fija una línea base reproducible que evita comparar métodos de portado contra pesos que nunca fueron entrenados con la receta de referencia.

El repo ocupa 16,1 GB, contiene safetensors por fragmentos, tokenizer, `chat_template.jinja` y sumas SHA256, y no tiene descargas ni likes en el momento de redactar esta ficha. Su uso previsto es exclusivamente de investigación y evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-3.1 (transformer causal decoder-only, 8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento truncó secuencias a 1.024 tokens |
| Tipos de cuantizacion | no especificada por el autor; pesos publicados en bfloat16 y compatibles con cuantización estándar de vLLM/llama.cpp por el formato safetensors |
| Idiomas soportados | no disponible (los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors por fragmentos (bfloat16), `config.json`, `generation_config.json`, tokenizer y `chat_template.jinja` |

## Arquitectura y entrenamiento
Se trata de una arquitectura transformer de tipo decoder-only de la familia Llama-3.1, con 8.030.261.248 parámetros, heredada del checkpoint base `tokyotech-llm/Llama-3.1-8B-math-ablation-exp2-LR2.5e-5-WD0.1-iter0005000`, que a su vez procede de `NousResearch/Meta-Llama-3.1-8B`. El ajuste se hizo con supervisión completa (TRL `SFTTrainer`, transformers 5.17.0), sin RLHF, sin DPO y sin afinado de seguridad.

Los datos son el split de entrenamiento de `allenai/tulu-3-sft-olmo-2-mixture-0225`, mezclado con semilla 0, seleccionando las primeras 100.000 conversaciones que terminan en turno de asistente y que no superan los 6.000 caracteres. Se empleó la plantilla de chat de `NousResearch/Meta-Llama-3.1-8B-Instruct` con pérdida sobre tokens de prompt y respuesta, truncando secuencias a 1.024 tokens. La optimización usó AdamW (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0), tasa de aprendizaje pico de 5e-6, 10 pasos de calentamiento y decaimiento lineal hasta cero, con batch efectivo de 32 y un total de 3.125 pasos de optimizador. Los pesos se entrenaron en float32 con autocast bfloat16 y se publican como copia en bfloat16 (redondeo al par más cercano, el mismo que aplica vLLM al cargar). El coste de cómputo fue de unas 3,6 GPU-horas en una NVIDIA H200.

## Capacidades
- Generación de texto conversacional de un solo turno y multiturno, con la plantilla de chat de Llama-3.1-Instruct.
- Seguimiento de instrucciones con restricciones de formato (verificable mediante IFEval).
- Razonamiento matemático básico y resolución de problemas, heredado del base de ablación matemática de TokyoTech.
- Ajuste a formatos de respuesta exigidos en prompt (longitud, estructura, palabras clave), favorecido por la presencia de Persona-IF en la mezcla Tulu 3.
- Generación de código y explicaciones técnicas en la medida en que lo permite un SFT sobre conversaciones generalistas.
- Capacidad de rol de asistente con estilo instructivo, limitada por la ausencia de ajuste por preferencias.
- Soporte multilingüe: no evaluado más allá de la evaluación del benchmark; los datos son mayoritariamente en inglés.
- Tool calling y function calling: no documentado ni evaluado por el autor.
- Modo de razonamiento explícito o etiquetas think: no disponible.

## Casos de uso
- Reproducción de resultados del benchmark de portado de chat-vector: cargando este checkpoint con transformers 5.x o vLLM y ejecutando los scorers del benchmark se obtiene la referencia T_N contra la que se mide cualquier método de portado mediante la fórmula `(method - untuned) / (T_N - untuned)`.
- Auditoría de diferencias de pesos entre ejecuciones emparejadas: al compartir batallas y orden de datos con el donante `matched-ports-anon/Llama-3.1-8B-donor-B-100k`, permite analizar qué cambios de pesos atribuyen al modelo base frente al ajuste.
- Referencia de línea base para otro donante (own-first-5%, T5): útil como punto intermedio para medir cuánto aportan los primeros 156 pasos de optimización frente a la receta completa.
- Estudio de sensibilidad al proceso de scoring: con IFEval moviéndose entre 1,7 y 3,0 puntos entre trabajos de evaluación, este checkpoint sirve para calibrar la estabilidad de los pipelines propios.
- Desarrollo y depuración de evaluadores de instruction following: el modelo produce respuestas cortadas en el token de fin de turno, lo que facilita probar extractores y post-procesado.
- Investigación sobre seguridad de modelos SFT sin alineación: al no tener ajuste de seguridad, sirve como sujeto de estudio controlado para medir la prevalencia de contenido incorrecto antes de aplicar técnicas de mitigación.
- Comparación de calidad de plantillas de chat: permite medir el efecto que tiene usar la plantilla guardada con el tokenizer frente a una plantilla fijada por commit en el benchmark.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| IFEval (prompt-level strict, 541 prompts) | greedy, bfloat16, vLLM 0.31.0, lm-evaluation-harness 0.4.13, corte en el primer token de fin de turno, semilla 0 | 61,0 % |
| IFEval | target sin ajustar (referencia del benchmark) | 24,6 % |
| IFEval | T5 del target (primeros 5 % del recipe, 156 pasos) | 45,1 % |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada en bfloat16: unos 16-17 GB para los 8.030.261.248 parámetros más la caché KV; con cuantización de 8 bits en torno a 9-10 GB y en 4 bits en torno a 5-6 GB.
- GPU recomendadas: NVIDIA H200 (utilizada en el entrenamiento, unas 3,6 GPU-horas por ejecución completa), A100 40/80 GB, H100 80 GB y L40S 48 GB para inferencia sin cuantizar.
- GPU de consumo: cabe en una RTX 4090 (24 GB) en bfloat16 con margen y en tarjetas de 12-16 GB si se cuantiza a 4 u 8 bits.
- Despliegue: vLLM (versión empleada en el benchmark, 0.31.0), transformers 5.x (la configuración usa `rope_parameters` y `dtype`), text-generation-inference y llama.cpp/Ollama a partir de los safetensors convertidos a GGUF.
- Latencia y throughput: no disponibles; solo se documenta la evaluación con decodificación greedy y corte en el primer token de fin de turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-l31math-TN-100k | 8,03B | no disponible (entrenado a 1.024 tokens) | 61,0 % (protocolo del benchmark) | Llama 3.1 Community License | Hugging Face, 0 descargas |
| Target sin ajustar (`tokyotech-llm/Llama-3.1-8B-math-ablation-exp2-LR2.5e-5-WD0.1-iter0005000`) | 8,03B | no disponible | 24,6 % | Llama 3.1 Community License | Hugging Face |
| Target con primeros 5 % (T5) | 8,03B | no disponible | 45,1 % | Llama 3.1 Community License | no disponible como repo independiente |
| Donante `matched-ports-anon/Llama-3.1-8B-donor-B-100k` | 8,03B | no disponible | no disponible | Llama 3.1 Community License | Hugging Face |

## Limitaciones y advertencias
- Uso previsto estrictamente como referencia de benchmark; el autor declara explícitamente que no es un producto de chat y que queda fuera de alcance cualquier uso como asistente, en productos o en contextos médicos, legales o financieros.
- Sin ajuste por preferencias ni de seguridad, y sin evaluación de seguridad: puede generar texto falso, dañino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento; según el paper, cambiar la semilla desplaza IFEval hasta 3,2 puntos.
- El propio scoring es ruidoso: repetir la evaluación del mismo modelo en otro trabajo mueve IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; solo se deben comparar métodos dentro de un mismo trabajo de evaluación.
- La mezcla de datos incluye Persona-IF, diseñada para los tipos de restricción que mide IFEval, por lo que la subida en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del target y los prompts de IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en el idioma o dominio del target fuera de las tareas reportadas.
- Se publica una copia en bfloat16 y no los pesos originales en float32; las diferencias con estos últimos son de redondeo en bfloat16.
- Licencia Llama 3.1 Community License con Acceptable Use Policy: existen restricciones de uso comercial y obligaciones de atribución ("Built with Llama") que deben revisarse antes de cualquier despliegue en producción.
- El benchmark evaluó con la plantilla fijada por commit de `NousResearch/Meta-Llama-3.1-8B-Instruct`, mientras que `chat_template.jinja` en este repo es la plantilla guardada con el tokenizer durante el entrenamiento: pueden no coincidir.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-l31math-TN-100k
- Modelo base (target TokioTech): https://huggingface.co/tokyotech-llm/Llama-3.1-8B-math-ablation-exp2-LR2.5e-5-WD0.1-iter0005000
- Familia base: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B
- Familia donante del benchmark: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Licencia y política de uso: `LICENSE` y `USE_POLICY.md` en el repositorio del modelo
- Paper de referencia: "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models" (anonimizado para revisión; sin URL disponible)
