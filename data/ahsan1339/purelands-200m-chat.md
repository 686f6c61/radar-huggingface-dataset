# ahsan1339/purelands-200m-chat

## Resumen

PureLands-200M-Chat es un modelo de lenguaje conversacional de 201 millones de parámetros desarrollado por el usuario independiente ahsan1339. Se trata de un ajuste fino supervisado (SFT) del modelo base PureLands-200M, que a su vez fue entrenado desde cero sobre 2.270 millones de tokens. El ajuste se realizó sobre el conjunto de datos SmolTalk (460.000 conversaciones, 418 millones de tokens), con el objetivo de dotar al modelo base de capacidad conversacional multi-turno.

El modelo resuelve una tarea acotada: mantener conversaciones sencillas en inglés, dar respuestas directas a preguntas factuales comunes, generar listas de consejos y escribir textos cortos como poemas. No está pensado para razonamiento complejo, matemáticas ni código, y el propio autor lo advierte: con 200 millones de parámetros y una ventana de contexto de 1.024 tokens, produce errores factuales con seguridad aparente.

Su relevancia es principalmente educativa y de experimentación: demuestra un pipeline completo de entrenamiento desde cero (preentrenamiento con Muon + AdamW, ajuste fino con enmascarado de turnos de usuario y sistema) y ofrece builds ONNX (fp16 y q8) que permiten ejecutarlo localmente en el navegador mediante WebGPU o CPU. La licencia Apache-2.0 facilita su reutilización y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles de capas y dimensiones no disponibles) |
| Parametros totales | 201.079.680 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | ONNX fp16 y ONNX q8 (int8); no se documentan GGUF ni otras |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (pesos y codigo); datos: FineWeb-Edu ODC-BY, SmolTalk Apache-2.0 |
| Formato de pesos | safetensors (principal), ONNX (fp16 y q8 con KV cache) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only entrenado desde cero (from-scratch) en su versión base sobre 2.270 millones de tokens, presumiblemente procedentes de FineWeb-Edu según la sección de licencia de la model card. La arquitectura concreta (número de capas, dimensión oculta, cabezas de atención) no se detalla en la información disponible. El repositorio incluye código personalizado (`custom_code`, `trust_remote_code=True`), lo que indica que el cargador no es el estándar de Transformers.

El ajuste fino conversacional se realizó sobre smol-smoltalk: 460.000 conversaciones y 418 millones de tokens, de los cuales 303 millones corresponden a respuestas del asistente, que son los únicos turnos incluidos en la función de pérdida (los turnos de usuario y sistema se enmascaran). Las conversaciones se empaquetaron en filas de 1.024 tokens. Se ejecutó una época completa: 3.187 pasos de 131.072 tokens cada uno. Se emplearon los mismos optimizadores que en el preentrenamiento con tasas de aprendizaje reducidas: Muon a 0,002 para las matrices y AdamW a 6e-4 para embeddings y normalizaciones, con 30 pasos de calentamiento y decaimiento lineal hasta cero. El entrenamiento se completó en una única H100 en bf16 con `torch.compile`, a unas 268.000 tokens por segundo, en aproximadamente 29 minutos. No se documenta RLHF, DPO ni ningún ajuste de seguridad.

## Capacidades

- Generación de texto conversacional multi-turno en inglés con plantilla de chat definida (`User:` / `Assistant:` con `<|endoftext|>` como separador y token de parada).
- Respuesta a preguntas factuales sencillas y de conocimiento común (por ejemplo, capitales de países).
- Generación de listas de consejos paso a paso y textos creativos cortos (poemas, descripciones).
- Seguimiento de instrucciones simples.
- Soporte opcional de línea de sistema (`System: ...`) al inicio de la conversación.
- Inferencia en navegador mediante ONNX con WebGPU o CPU (builds fp16 y q8 con KV cache).
- No soporta tool calling ni function calling, no tiene modo de razonamiento (thinking), no procesa visión ni audio, y no se documenta capacidad de agentes multi-paso.

## Casos de uso

- Demostración educativa de un pipeline completo de entrenamiento desde cero: sirve para estudiar cómo se pasa de un modelo base preentrenado a un chat mediante SFT con enmascarado de turnos, comparando pérdidas de validación (2,375 en base frente a 1,323 en chat).
- Chatbot ligero embebido en navegador: los builds ONNX permiten desplegar un asistente conversacional básico sin servidor, útil para demos interactivas o aplicaciones offline con WebGPU.
- Generación de textos cortos y creativos: poemas, descripciones o respuestas breves donde el coste computacional debe ser mínimo y la precisión factual no es crítica.
- Prototipado rápido de interfaces conversacionales: permite validar plantillas de chat, formatos de prompt y flujos de UI antes de migrar a modelos mayores.
- Experimentación con cuantización y despliegue edge: comparar fp16 frente a q8 en términos de calidad y latencia en hardware de consumo.
- Docencia e investigación sobre alineación y SFT: el modelo ilustra fallos típicos (invención de personas, recetas incorrectas) que sirven para estudiar alucinación en modelos pequeños.
- Filtrado o clasificación conversacional muy simple donde la ventana de 1.024 tokens sea suficiente y el inglés sea el único idioma requerido.

## Benchmarks y rendimiento

| Metrica | Base | Chat |
|---|---|---|
| Perdida de validacion en respuestas SmolTalk reservadas | 2,375 | 1,323 |
| HellaSwag acc_norm (10.042 ejemplos) | 32,05 | 32,22 |
| HellaSwag acc | 29,70 | 29,50 |

El ajuste conversacional mejora sustancialmente la pérdida de validación en respuestas de chat sin degradar el rendimiento en HellaSwag, lo que indica que el SFT no ha erosionado el conocimiento adquirido en el preentrenamiento. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 0,4 GB para los pesos (201 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en q8, alrededor de 0,2 GB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en RTX 3060, RTX 4090, e incluso en iGPU mediante WebGPU.
- Cabe en GPU de consumo: sí, en todas las GPU modernas e integradas compatibles con WebGPU.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, ONNX Runtime (builds fp16 y q8 con KV cache) y ejecución en navegador vía WebGPU o CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se alcanzaron unas 268.000 tokens por segundo en una H100 con bf16 y `torch.compile`. No se publican cifras de latencia o throughput en inferencia. El cargador personalizado no implementa caché KV ni soporta lotes con padding, lo que limita el rendimiento en producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PureLands-200M-Chat | 201 M | 1.024 | Apache-2.0 | SFT sobre SmolTalk; ONNX para navegador; sin benchmarks estándar publicados |
| SmolLM2-135M-Instruct | 135 M | 8.192 | Apache-2.0 | Modelo instruct de Hugging Face con contexto muy superior y benchmarks publicados |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 | Apache-2.0 | Mayor tamaño y contexto, multilingüe, con soporte de tool calling |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 | Apache-2.0 | Mayor capacidad general, contexto superior, ampliamente desplegado |

La comparación directa con estos modelos es desfavorable en contexto y capacidades generales, pero PureLands-200M-Chat destaca por su tamaño mínimo y por ofrecer builds ONNX listos para navegador. No se dispone de datos de benchmarks comparativos directos en la información proporcionada.

## Limitaciones y advertencias

- Tamaño muy reducido: con 200 millones de parámetros afirma hechos falsos con seguridad; las recetas y pasos de cómo hacer las cosas pueden ser incorrectos.
- Ventana de contexto de solo 1.024 tokens: pierde el hilo en conversaciones largas y no puede procesar documentos extensos.
- Sin capacidad real de razonamiento ni matemáticas.
- Sin ajuste de seguridad: no ha recibido RLHF ni entrenamiento de alineación; no debe usarse en contextos donde la corrección o la seguridad sean críticas.
- Invención de personas: ante preguntas como "¿quién eres?", puede adoptar identidades ficticias (por ejemplo, una fotógrafa llamada Emily) porque SmolTalk contiene conversaciones de role-play.
- Solo inglés: no soporta castellano ni otros idiomas de forma fiable.
- El cargador personalizado no implementa caché KV ni soporta lotes con padding, lo que limita su uso en producción de alto rendimiento.
- Licencia Apache-2.0 permisiva para uso comercial de los pesos, pero los datos de preentrenamiento (FineWeb-Edu) están bajo ODC-BY, lo que conviene verificar según el uso previsto.
- No se documentan sesgos específicos más allá de los derivados de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahsan1339/purelands-200m-chat
- Modelo base: https://huggingface.co/ahsan1339/PureLands-200M
- Demo en navegador (Space): https://huggingface.co/spaces/ahsan1339/purelands-chat
- Repositorio de código y write-up: https://github.com/ahsantauqeer/purelands
- Dataset de ajuste fino: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
