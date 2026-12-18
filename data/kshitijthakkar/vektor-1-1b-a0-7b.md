# kshitijthakkar/Vektor-1.1B-A0.7B

## Resumen

Vektor-1.1B-A0.7B es un modelo de lenguaje compacto de tipo Mixture-of-Experts (MoE) híbrido desarrollado por el usuario de Hugging Face kshitijthakkar. Se presenta como un modelo orientado a conversación agéntica, seguimiento de instrucciones y uso de herramientas, con un total de aproximadamente 1,13 mil millones de parámetros y unos 0,7 mil millones activos por token. Emplea la familia arquitectónica Qwen3.5, con 24 capas de texto (18 de atención lineal/GDN y 6 de atención completa) más una capa adicional de Multi-Token Prediction (MTP) destinada a decodificación especulativa.

El modelo soporta un contexto de hasta 32.768 tokens y se distribuye en formato BF16 con safetensors fragmentados, tokenizador, plantilla de chat y configuración de procesador. Su relevancia actual radica en que propone un diseño híbrido de atención y MoE en un tamaño muy reducido, pensado para despliegue en entornos con recursos limitados y para investigación sobre comportamiento agéntico eficiente.

No obstante, el propio autor advierte de que las evaluaciones de calidad y servicio de la Stage 5 siguen en curso: no se publican puntuaciones de benchmarks, ni afirmaciones de aceptación o aceleración, y la ruta MTP es experimental y está desactivada por defecto en el Playground.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-family hybrid MoE; 24 capas de texto (18 linear-attention/GDN y 6 full-attention) + 1 capa MTP draft |
| Parametros totales | ~1,13B (1.129.177.664 según metadatos del Hub) |
| Parametros activos | ~0,7B |
| Longitud de contexto | Hasta 32.768 tokens (sujeto a memoria y límites del backend) |
| Tipos de cuantizacion | BF16 en el checkpoint principal; variantes GGUF publicadas en repositorio separado |
| Idiomas soportados | Inglés (en) |
| Licencia | other / mixed-upstream-terms (no asumir Apache-2.0 ni derechos comerciales irrestrictos) |
| Formato de pesos | Safetensors fragmentados (BF16), tokenizador, chat template y configuración de procesador |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de tipo MoE perteneciente a la familia Qwen3.5. Consta de 24 capas de texto, de las cuales 18 usan atención lineal/GDN (Gated DeltaNet) y 6 usan atención completa, combinando así eficiencia en contexto largo con capacidad de atención global. Sobre el tronco se añade una capa MTP (Multi-Token Prediction) de un solo nivel, entrenada con 300 pasos de optimizador sobre 19 tensores y 20.509.184 parámetros entrenables, orientada a decodificación especulativa.

El entrenamiento se realizó sobre el dataset derivado Vektor Agent Mix 3B, que documenta fuentes upstream y sus términos individuales. El proceso incluye varias etapas: una Stage 2 de SFT (checkpoint disponible en `sft-final/`) y una Stage 3A de GRPO (checkpoint final en `grpo-step150/`, con 150 pasos completados; el JSONL de métricas exportado termina en el paso 139). El checkpoint publicado en la raíz del repositorio corresponde a la Stage 4 final, con el tronco y la cabeza MTP fusionados e integridad verificada. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones.
- Comportamiento agéntico y razonamiento multi-paso (etiquetado como "agentic").
- Uso de herramientas (tool use) según la intención declarada del modelo.
- Contexto largo de hasta 32.768 tokens, con arquitectura híbrida que combina atención lineal y completa.
- Decodificación especulativa mediante cabeza MTP, aunque experimental y desactivada por defecto.
- Capacidad multimodal heredada del config (image-text-to-text, MRoPE), si bien la ruta de servicio probada con vLLM 0.35.0 es solo texto.
- Soporte únicamente en inglés según la model card.

## Casos de uso

- Investigación sobre agentes compactos: el modelo sirve como banco de pruebas para estudiar comportamiento agéntico y uso de herramientas con un presupuesto de parámetros reducido (~0,7B activos), lo que facilita experimentación académica con recursos limitados.
- Evaluación de decodificación especulativa con MTP: al incluir una cabeza MTP entrenada, es adecuado para medir paridad de salida y ganancias de throughput frente a decodificación estándar en entornos controlados.
- Prototipado de asistentes conversacionales en inglés: con 32.768 tokens de contexto, puede gestionar conversaciones multi-turno con historial extenso en fase de prototipo, siempre que se respeten los límites de memoria del backend.
- Pruebas de seguimiento de instrucciones y tool calling en pipelines de evaluación: el autor prevé suites como IFEval, BFCL e IFStruct, por lo que el modelo encaja como sujeto de evaluación comparativa en investigación.
- Despliegue en hardware de consumo mediante GGUF: las variantes GGUF publicadas permiten ejecutar el modelo con llama.cpp u Ollama en GPU de gama media o incluso CPU, útil para demos y validación local.
- Integración en pipelines de CI para evaluación de agentes: su tamaño reducido permite ejecutar pruebas automatizadas de conversación y uso de herramientas en runners con GPU modesta.
- Estudio de arquitecturas híbridas de atención: la combinación de 18 capas GDN y 6 de atención completa lo convierte en un caso práctico para analizar el equilibrio entre eficiencia y recuperación de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las suites de Stage 5 (IFEval, GSM8K, MATH-500, BFCL, IFStruct, recuperación en contexto largo, tool-decline/abstention y Halo SRE) están pendientes, y que no se emite ninguna afirmación de puntuación, aceptación o aceleración.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,3 GB solo para pesos (1,13B × 2 bytes), más overhead de KV cache y activaciones; con contexto de 32.768 tokens el consumo de KV cache puede ser significativo y depende del backend.
- En cuantización GGUF (4-8 bits), el modelo puede caber en GPUs de consumo con 4-8 GB de VRAM, como RTX 3060, RTX 4060 o RTX 4070.
- GPU recomendadas para servicio en BF16: A100, H100 o L40S para mayor throughput y contexto largo; RTX 4090 viable para inferencia individual.
- Opciones de despliegue: vLLM 0.35.0 (ruta probada, solo texto, con `--trust-remote-code`, `--language-model-only`, `--max-model-len 32768` y override de `mrope_section` a `[11,11,10]`), llama.cpp u Ollama mediante las variantes GGUF publicadas.
- Latencia y throughput: no disponibles; el autor señala que hardware, longitud de prompt, concurrencia y asignación de caché afectan materialmente a los resultados, y que la decodificación especulativa debe permanecer desactivada hasta completar la revisión de throughput y calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vektor-1.1B-A0.7B | ~1,13B total / ~0,7B activos (MoE) | 32.768 | other (mixed-upstream-terms) | Hugging Face (BF16 y GGUF) |
| Qwen3.5 (familia base) | no disponible en la información | no disponible | según términos upstream | Hugging Face |
| Alternativas MoE compactas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes para una comparativa cuantitativa con alternativas concretas; la única referencia estructural es la familia Qwen3.5 de la que deriva la arquitectura.

## Limitaciones y advertencias

- Evaluaciones pendientes: no existen puntuaciones oficiales de benchmarks; cualquier uso en producción debe considerar que la calidad no está validada.
- Ruta MTP experimental: la decodificación especulativa está desactivada por defecto y no debe habilitarse hasta completar la revisión de paridad y calidad.
- Licencia restrictiva: etiquetada como `other` con términos upstream mixtos; no se deben asumir derechos comerciales irrestrictos ni Apache-2.0. Ningún publicador upstream respalda el modelo.
- Idioma: solo inglés; no hay soporte multilingüe declarado.
- Multimodalidad no validada: aunque el config incluye metadatos image-text-to-text y MRoPE, la ruta probada en vLLM es solo texto y el autor normaliza el `mrope_section` a `[11,11,10]`.
- Riesgo de alucinación: no evaluado; al no haber benchmarks de fiabilidad ni de abstención (tool-decline/abstention pendiente), el riesgo es desconocido.
- Sesgos: no documentados en la información disponible.
- Contexto largo: los 32.768 tokens están sujetos a memoria de runtime y límites del backend; el rendimiento en recuperación de contexto largo está pendiente de evaluación.
- Procedencia del entrenamiento: el dataset derivado tiene términos upstream mixtos y el JSONL de métricas de GRPO termina en el paso 139 frente a los 150 confirmados por el responsable de la ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kshitijthakkar/Vektor-1.1B-A0.7B
- Playground: https://huggingface.co/spaces/kshitijthakkar/vektor-1.1b-playground
- Dataset de entrenamiento y procedencia: https://huggingface.co/datasets/kshitijthakkar/Vektor-Agent-Mix-3B
- Variantes GGUF: https://huggingface.co/kshitijthakkar/Vektor-1.1B-A0.7B-GGUF
