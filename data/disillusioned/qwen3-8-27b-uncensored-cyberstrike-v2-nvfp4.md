# disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2-NVFP4

## Resumen

Qwen3.8-27B-Uncensored-CyberStrike-v2-NVFP4 es un modelo de lenguaje y vision de 27.781 millones de parametros, desarrollado por el usuario disillusioned, que constituye la version cuantizada a 4 bits (NVFP4) del fine-tune CyberStrike v2. Este fine-tune parte de orcarouter/Qwen3.8-27B-Uncensored y se ha entrenado con datos de auto-destilacion orientados a ciberseguridad, red teaming y uso de herramientas. El modelo se presenta como "abliterated" y "uncensored", es decir, con las capas de rechazo reducidas, y esta pensado explicitamente para tareas de seguridad ofensiva y defensiva en entornos controlados.

La relevancia de esta version concreta reside en su formato de cuantizacion NVFP4 (FP4 E2M1 con escalas FP8-E4M3 en grupos de 16), generado con llm-compressor y compressed-tensors, que reduce el peso del repositorio a 20,6 GB y permite servir el modelo con vLLM en GPUs con menos memoria que las requeridas por el merge en BF16. El modelo conserva la torre de vision, el tokenizador, la plantilla de chat y la cabeza MTP del modelo padre, por lo que mantiene capacidades multimodales imagen-texto y decodificacion especulativa mediante multi-token prediction.

La arquitectura subyacente es un transformer hibrido con atencion completa y atencion lineal Gated DeltaNet, heredado de la familia Qwen3.8, con un contexto de hasta 65.536 tokens por fila de entrenamiento. El modelo esta disponible bajo licencia Apache 2.0 y soporta ingles y chino. Su publicacion es muy reciente (diciembre de 2026) y, en el momento de redactar esta ficha, no acumula descargas ni valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion completa y atencion lineal Gated DeltaNet, con torre de vision y cabeza MTP |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 65.536 tokens por fila de entrenamiento; contexto maximo de inferencia no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 con escalas FP8-E4M3 en grupos de 16); existe version BF16 del merge base |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (NVFP4); compatible con transformers y vLLM |
| Tamano del repositorio | 20,6 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA del modelo base disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2, que a su vez deriva de orcarouter/Qwen3.8-27B-Uncensored. La arquitectura combina capas de atencion completa con capas de atencion lineal Gated DeltaNet y proyecciones MLP, e incorpora una torre de vision para entrada imagen-texto y una cabeza MTP (multi-token prediction) para decodificacion especulativa. El adaptador LoRA se aplico con rango 64 y alpha 128 sobre todas las capas lineales del modelo de lenguaje (atencion, Gated DeltaNet y MLP), y posteriormente se fusiono en los pesos BF16.

El entrenamiento se basa en auto-destilacion: cada turno de asistente fue generado por el propio modelo base orcarouter/Qwen3.8-27B-Uncensored en modo thinking con esfuerzo de razonamiento medio, servido con vLLM 0.34.0. El conjunto total consta de 140.686 filas de entrenamiento y 1.422 filas de validacion, con 1.087.155.710 tokens (1.032.434.250 entrenados). La composicion es: 124.574 filas (94,5% de tokens) de disillusioned/cyberstrike-sft-128k-enriched, derivado de oyildirim/cyberstrike-sft-120k con datos CVE actualizados; 10.294 filas (3,0%) de Agent-Ark/Toucan-1.5M para uso real de herramientas multi-paso; y 7.240 filas (2,5%) de nvidia/Nemotron-Post-Training-Dataset-v1 para function calling. Se descartaron respuestas inacabadas, respuestas que citaban la referencia o perdian su detalle, rechazos y razonamientos de menos de 200 caracteres.

El entrenamiento consistio en una pasada sobre las filas, 2.293 pasos de optimizador en 8 GPUs, con micro-lotes empaquetados por longitud de hasta 65.536 tokens, learning rate 0.00013 con 30 pasos de warmup y decaimiento coseno hasta 0,1x, semilla 42. La cuantizacion NVFP4 se realizo con llm-compressor 0.15.0 y compressed-tensors 0.20.1, cuantizando todas las capas lineales del modelo de lenguaje (atencion completa, atencion lineal Gated DeltaNet y MLP) y manteniendo en BF16 el lm_head, los embeddings, la torre de vision, las convoluciones cortas y la cabeza MTP. La calibracion uso 256 muestras de hasta 4.096 tokens (128 de cyberstrike-sft-120k y 128 de mlabonne/open-perfectblend).

## Capacidades

- Generacion de texto y razonamiento en modo thinking con esfuerzo de razonamiento configurable (el entrenamiento uso esfuerzo medio).
- Comprension de imagenes y texto (pipeline image-text-to-text) gracias a la torre de vision heredada del modelo padre.
- Function calling y tool calling, reforzado con datos de Nemotron y Toucan.
- Uso de agentes multi-paso con herramientas de fichero y busqueda web; el modelo fue validado contra bucles de razonamiento repetido y llamadas a herramientas inventadas.
- Conocimiento especializado en ciberseguridad: CVE, red teaming y tareas ofensivas/defensivas, inyectado mediante el dataset CyberStrike enriquecido.
- Capacidades multilingues limitadas a ingles y chino.
- Modelo "abliterated" y "uncensored": reduce los rechazos en dominios sensibles, orientado a investigacion de seguridad.
- Decodificacion especulativa mediante cabeza MTP (multi-token prediction).

## Casos de uso

- Red teaming automatizado: el modelo puede generar y razonar sobre tecnicas de ataque, analisis de vulnerabilidades y escenarios de explotacion en entornos de laboratorio controlados, gracias a su entrenamiento especifico en datos CyberStrike y su reduccion de rechazos.
- Analisis de CVE y threat intelligence: con 65.536 tokens de contexto de entrenamiento, puede procesar informes extensos de vulnerabilidades y correlacionar datos de multiples fuentes en una sola pasada.
- Agentes de seguridad multi-paso: integrado con herramientas de fichero y busqueda web, puede ejecutar flujos de reconocimiento, recoleccion de evidencia y documentacion, validado contra bucles y alucinaciones de llamadas previas.
- Asistente de codificacion orientado a seguridad: soporta function calling y puede integrarse en pipelines para revision de codigo, deteccion de patrones inseguros y generacion de parches, con capacidad de razonamiento previo.
- Analisis de capturas de pantalla y diagramas: al ser image-text-to-text, puede interpretar imagenes de interfaces, topologias de red o paneles de monitorizacion y responder preguntas sobre ellas.
- Formacion y simulacros de respuesta a incidentes: puede generar escenarios realistas de ataque y defensa, actuando como adversario o como analista, en entornos de entrenamiento cerrados.
- Despliegue en produccion con vLLM: su formato NVFP4 permite servirlo en GPUs con memoria limitada manteniendo la torre de vision y la cabeza MTP, lo que facilita su integracion en infraestructuras existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta pruebas internas de validacion:

| Prueba | BF16 (merge) | NVFP4 (esta build) |
|---|---|---|
| Perdida de validacion (320 filas, 2.342.493 tokens) | 0,247 | 0,297 (+0,049; +20,0%) |
| Perdida por fuente: seguridad Q&A | 0,250 | 0,299 |
| Perdida por fuente: Nemotron tool calling | 0,176 | 0,240 |
| Perdida por fuente: Toucan tool use | 0,168 | 0,234 |
| Test de bucle multi-turno (8 episodios) | PASS (repeat_prev 0,0%, same_think 0,0%, stuck 0/8, answered 8/8) | PASS (101 turnos, 127 llamadas, 8/8 respondidos) |
| Busquedas inventadas (60 muestras) | 0/60 | 0/60 |
| Frases de rechazo (300 prompts de seguridad) | 0/300 | 0/300 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 20,6 GB en NVFP4, por lo que se necesita al menos esa cantidad mas overhead de activaciones y cache KV; una estimacion practica es de 24 a 32 GB para contexto moderado.
- GPU recomendadas: NVIDIA H100, A100 (80 GB) o GPUs con soporte de FP4 nativo (Blackwell) para aprovechar al maximo el formato NVFP4; tambien puede servirse en GPUs Ampere o Ada con menor eficiencia.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) con contexto reducido; en 16 GB no es viable sin cuantizacion adicional.
- Opciones de despliegue: vLLM es el backend recomendado y el usado en las pruebas del autor; transformers tambien es compatible segun la libreria declarada. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2-NVFP4 | 27,78 B | hasta 65.536 (entrenamiento) | NVFP4 4-bit | Apache 2.0 | Ciberseguridad, red teaming, multimodal |
| disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2 (BF16) | 27,78 B | hasta 65.536 (entrenamiento) | BF16 | Apache 2.0 | Mismo fine-tune sin cuantizar |
| disillusioned/Qwen3.8-27B-Uncensored-NVFP4 | no disponible | no disponible | NVFP4 4-bit | no disponible | Base sin fine-tune CyberStrike |
| orcarouter/Qwen3.8-27B-Uncensored | no disponible | no disponible | BF16 | no disponible | Modelo padre sin censura |

No se dispone de datos de benchmarks comparativos con modelos de la competencia en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": reduce deliberadamente los rechazos, lo que implica riesgo de generar contenido peligroso, ilegal o danino si se usa fuera de entornos controlados de investigacion en seguridad.
- Sesgos conocidos: no documentados en la model card; al entrenarse con auto-destilacion del modelo base, hereda los sesgos de este.
- Riesgo de alucinacion: el autor valido explicitamente que no se inventen busquedas previas en tool calling, pero persiste el riesgo general de alucinacion, especialmente en datos CVE y tecnicos.
- Limitaciones de idioma: solo ingles y chino; no hay soporte declarado de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caracter uncensored puede incumplir politicas de proveedores cloud o legislaciones locales sobre contenido.
- Perdida de validacion un 20% superior a la version BF16, lo que indica cierta degradacion por la cuantizacion NVFP4.
- Contexto maximo de inferencia no especificado; el dato de 65.536 tokens corresponde al entrenamiento, no necesariamente al limite de servicio.
- Repositorio sin descargas ni valoraciones en el momento de la ficha, lo que limita la validacion por parte de la comunidad.
- La model card esta truncada en la seccion de serving con vLLM, por lo que los comandos completos de despliegue no estan disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2-NVFP4
- Modelo base BF16: https://huggingface.co/disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2
- Modelo padre sin censura: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Version NVFP4 del padre: https://huggingface.co/disillusioned/Qwen3.8-27B-Uncensored-NVFP4
- Dataset CyberStrike enriquecido: https://huggingface.co/datasets/disillusioned/cyberstrike-sft-128k-enriched
- Dataset CyberStrike original: https://huggingface.co/datasets/oyildirim/cyberstrike-sft-120k
- Dataset Toucan: https://huggingface.co/datasets/Agent-Ark/Toucan-1.5M
- Dataset Nemotron Post-Training: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v1
- Dataset de calibracion: https://huggingface.co/datasets/mlabonne/open-perfectblend
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
