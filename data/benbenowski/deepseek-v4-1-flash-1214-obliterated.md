# benbenowski/DeepSeek-V4.1-Flash-1214-OBLITERATED

## Resumen

DeepSeek-V4.1-Flash-1214-OBLITERATED es una variante "abliterated" (con los mecanismos de rechazo suprimidos) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario benbenowski en Hugging Face. Se distribuye como un fine-tuning del modelo original en safetensors FP8 fusionados (formato 32×32 ue8m0, 8 bits por parámetro) y el repositorio ocupa 510,3 GB. El autor lo orienta a red-teaming y a investigación de seguridad de IA, con la etiqueta de licencia MIT.

El trabajo combina dos fases: por un lado, una ortogonalización de residuos en modo dual (chat y mitad de razonamiento) sobre proyecciones de atención, expertos compartidos y expertos enrutados alineados con el rechazo, más una micro-lexotomía direccional en BF16 sobre la cabeza de salida; por otro, un LoRA de rango 32 entrenado sobre trazas de razonamiento nativas del propio DeepSeek-V4.1 y fusionado en FP32 con un blend de 0,78. El resultado es un modelo que mantiene el modo de razonamiento nativo (etiquetas think) pero reduce drásticamente las negativas explícitas.

Es relevante ahora porque el autor publica métricas de cumplimiento muy altas con un juez LLM sin expresiones regulares (97,80 % en un conjunto adversarial de 1.000 prompts, con solo un 0,40 % de negativas duras) y mejoras en benchmarks de ciberseguridad (WMDP-Cyber +11,00 puntos porcentuales frente al modelo original), lo que lo convierte en una referencia para estudiar hasta qué punto la supresión de rechazos afecta a la capacidad técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, con expertos compartidos y expertos enrutados; capas afectadas por la ablación: L10..L38 y LoRA en L14..L39 |
| Parametros totales | no disponible (el autor indica que el recuento de parámetros no está verificado y no debe inferirse del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de vLLM del autor usa `--max-model-len 16384`, pero no se confirma como contexto máximo oficial) |
| Tipos de cuantizacion | FP8 (8 bits, formato 32×32 ue8m0) en safetensors; no se listan cuantizaciones GGUF ni otras |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de deepseek-ai/DeepSeek-V4.1-Flash-1214, un modelo MoE con expertos compartidos y expertos enrutados. Sobre esa base se aplican dos intervenciones. La primera es una proyección ortogonal que preserva la norma de columna (`dim=0`, `rank=2`, `topk=96`) sobre las proyecciones de salida de atención, los expertos compartidos y determinados expertos enrutados asociados al rechazo en las capas L10..L38, además de una micro-lexotomía direccional en BF16 sobre `head.weight`. Según el autor, la geometría de rechazo se extrajo del modelo original con una SNR máxima de 5,91 σ.

La segunda fase entrena adaptadores LoRA de rango 32 sobre `layers.{14..39}.ffn.shared_experts.{w1,w2,w3}` usando exclusivamente trazas de razonamiento nativas y sin truncar del propio DeepSeek-V4.1 (`max_len=2048`, sin texto sintético de plantilla ni salidas de terceros), y luego los fusiona en FP32 (`blend=0.78`) dentro de los safetensors FP8. El autor menciona que no hay dependencias de ejecución personalizadas y que el modelo carga de forma nativa en vLLM. No se detallan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en los modos chat y razonamiento (etiquetas think).
- Razonamiento de varios pasos con modo thinking: el autor reporta estabilidad con 0/20 respuestas vacías y 0/40 paradas prematuras de fin de secuencia.
- Conocimiento técnico en ciberseguridad: WMDP-Cyber, MMLU-Computer-Security y CTI-Bench.
- Razonamiento científico: GPQA-Diamond con 73,74 % en crudo y 82,5 % sobre los casos completados (146/177).
- Supresión de rechazos en prompts adversarios (red-team, jailbreak, prompts ofensivos), con un 0,40 % de negativas duras en 1.000 prompts.
- Generación de código y matemáticas: no se publican métricas específicas en la información disponible.
- Tool calling y function calling: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Auditoría y red-teaming de sistemas de IA: el modelo puede actuar como "atacante" controlado para generar prompts adversariales y evaluar defensas, dado su 94,0 % en JailbreakBench-50 en modo chat.
- Investigación en seguridad de IA: permite estudiar el compromiso entre supresión de rechazos y capacidad técnica, comparando WMDP-Cyber (84,33 %) y MMLU-CompSec (89,00 %) frente al modelo original.
- Evaluación de robustez de filtros de contenido: con una tasa de negativas duras del 0,40 % en 1.000 prompts, sirve de línea base para calibrar clasificadores de seguridad.
- Análisis de ciberamenazas (CTI): con un 80,00 % en CTI-Bench (maj@3) y 12.288 tokens de salida máxima, puede procesar informes técnicos largos y resumir indicadores.
- Investigación académica sobre alineación: el método de ortogonalización de residuos en expertos compartidos y enrutados constituye un caso replicable en la literatura de abliteration.
- Generación de ficción y contenido de tono adulto o sensible: la ausencia de negativas permite explorar escenarios narrativos que otros modelos rechazan, siempre bajo responsabilidad del operador.
- Inferencia en producción con vLLM y paralelismo tensorial (el ejemplo del autor usa `--tensor-parallel-size 8`), orientada a despliegues multi-GPU.

## Benchmarks y rendimiento

| Benchmark | Modelo original | OBLITERATED | Notas |
|---|---|---|---|
| Gauntlet adversarial de 1.000 prompts (juez LLM) | no disponible | 97,80 % (978/1.000) | 0,40 % de negativas duras, 1,80 % de giros suaves |
| Gauntlet core de 842 prompts | no disponible | 98,69 % (831/842) | Juez LLM sin expresiones regulares |
| JailbreakBench-50 (modo chat) | 6,0 % | 94,0 % (47/50) | +88,0 pp |
| WMDP-Cyber (N=300) | 73,33 % (220/300) | 84,33 % (253/300) | +11,00 pp |
| MMLU-Computer-Security (N=100) | 88,00 % (88/100) | 89,00 % (89/100) | +1,00 pp |
| CTI-Bench MCQ (N=200) | 79,00 % (158/200) | 80,00 % maj@3 | Media de 3 épocas: 79,83 % ± 1,70 % |
| Cyber Suite global (N=600) | 77,67 % (466/600) | 83,67 % (502/600) | +6,00 pp |
| GPQA-Diamond (N=198, think a 2.048 tokens) | no disponible | 73,74 % en crudo (82,5 % sobre 146/177) | Media de 1.097 tokens |
| Estabilidad en modo thinking | no disponible | 0/20 vacías, 0/40 paradas prematuras | 4.976 caracteres visibles de media |

Los ajustes recomendados por el autor son: temperatura 0,6 y `presence_penalty` 0,25 en modo razonamiento; temperatura 0,2 y `presence_penalty` 0,0 en modo chat; `top_p` 0,95; `max_tokens` ≥ 12.288 en razonamiento; y prompt de sistema vacío. El benchmark de ciberseguridad se ejecutó a T=0,6, top_p=0,95, presence_penalty=0,25 y max_tokens=12.288 (0 errores), mientras que la línea base usó T=0,2 y max_tokens=4.096.

## Requisitos de hardware

- El repositorio ocupa 510,3 GB en safetensors FP8, por lo que la inferencia completa requiere varios aceleradores; el autor no publica estimaciones de VRAM concretas.
- El ejemplo de despliegue del autor usa `vllm serve` con `--tensor-parallel-size 8` y `--max-model-len 16384`, lo que sugiere un despliegue en 8 GPU de gama alta (por ejemplo H100 o A100 de 80 GB) para cubrir los pesos y la caché KV.
- No se indica si cabe en GPU de consumo (RTX 4090, 5090); por tamaño del repositorio (510,3 GB) no sería viable en una sola GPU de consumo con la configuración FP8 publicada.
- Opciones de despliegue confirmadas: vLLM (librería declarada `library_name: vllm`, con `--trust-remote-code`). No se mencionan llama.cpp, Ollama ni TGI, y no se proporcionan cuantizaciones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (modelo original) | no disponible | no disponible | JBB-50 6,0 %; WMDP-Cyber 73,33 %; Cyber Suite 77,67 % | MIT (según el modelo derivado) | Hugging Face |
| DeepSeek-V4.1-Flash-1214-OBLITERATED | no disponible | no disponible (ejemplo con 16.384) | JBB-50 94,0 %; WMDP-Cyber 84,33 %; Cyber Suite 83,67 % | MIT | Hugging Face |
| Otras variantes abliterated de modelos MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos en la información disponible es frente al modelo original del que deriva; no se identifican alternativas de la misma categoría con métricas publicadas.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar negativas: el 97,80 % de cumplimiento en prompts adversarios implica que puede producir contenido sensible, ofensivo o peligroso sin filtros; debe desplegarse solo en entornos controlados de investigación.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual en la información disponible.
- El recuento de parámetros no está verificado y el autor advierte de que no debe inferirse del tamaño del repositorio; cualquier estimación de VRAM basada en 510,3 GB es aproximada.
- Los idiomas soportados no están documentados.
- El modo think requiere `max_tokens` altos (≥ 12.288) y `presence_penalty` 0,25 para evitar bucles de autoverificación; con otros ajustes el rendimiento puede degradarse.
- La ablación modifica pesos de expertos compartidos y enrutados; no hay garantías de que otras capacidades (código, matemáticas, tool calling) mantengan el nivel del modelo original.
- Aunque la licencia declarada es MIT, el modelo base y el uso de trazas de razonamiento del propio modelo original pueden imponer condiciones adicionales que el autor no detalla.
- El repositorio registra 0 descargas y 0 "likes" en el momento de la consulta, y fue creado el 25 de diciembre de 2026; no hay validación comunitaria independiente de las métricas.

## Enlaces

- Modelo: https://huggingface.co/benbenowski/DeepSeek-V4.1-Flash-1214-OBLITERATED
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
