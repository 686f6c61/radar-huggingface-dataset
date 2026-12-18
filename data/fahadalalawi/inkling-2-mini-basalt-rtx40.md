# FahadAlAlawi/Inkling-2-Mini-Basalt-RTX40

## Resumen

Inkling-2-Mini-Basalt-RTX40 es un paquete de pesos cuantizados y reempaquetados del modelo Inkling-2-Mini de Thinking Machines Lab, preparado por FahadAlAlawi para su uso con Basalt-RTX40, un motor de inferencia compatible con GPUs NVIDIA RTX 40-Series (`sm_89`) que expone APIs compatibles con OpenAI y Anthropic. El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidades de visión y modo de razonamiento, y este paquete lo distribuye en un único archivo autocontenido de 19,6 GB que incluye pesos, codificador de visión, tokenizador, plantilla de chat y un drafter especulativo denominado DSpark.

La relevancia de este paquete radica en que permite ejecutar un MoE de gran tamaño en GPUs de consumo de la serie RTX 40 mediante cuantización mixta (NVFP4 y MXFP8 en los expertos enrutados, Q8_0 en proyecciones de atención y salida, BF16 en embeddings y visión) y una gestión flexible de expertos que permite mantener en RAM del sistema los expertos que no caben en VRAM, habilitando contextos de hasta 1.048.576 tokens a costa de memoria del sistema. No es una release oficial de Thinking Machines Lab, sino una conversión derivada del release oficial bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con codificador de visión y drafter especulativo DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con top-8 y 128 expertos por capa en las capas 0-19) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`), sujeto a memoria del sistema y colocación de expertos |
| Tipos de cuantizacion | NVFP4 (expertos enrutados capas 0-19), MXFP8 (expertos capas 20-23), Q8_0 (proyecciones de atención, gate, salida y convoluciones k/v), BF16 (embeddings, cabeza de salida, visión, drafter), F32 (norms, router, biases) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo base); Basalt-RTX40 bajo MIT |
| Formato de pesos | `.basalt` (archivo único autocontenido, 19,6 GB) |

## Arquitectura y entrenamiento

El modelo base, `thinkingmachines/Inkling-2-Mini`, es un transformer de tipo Mixture of Experts con 24 capas y 128 expertos enrutados por capa con top-8 en las capas 0-19, y un esquema de cuantización distinto (MXFP8) en las capas 20-23. Incluye un codificador de visión que procesa imágenes a su tamaño original con un token por celda de 40 x 40 píxeles, convoluciones cortas k y v, y un drafter especulativo DSpark que propone hasta siete tokens por pasada, verificados posteriormente para garantizar que la salida sea la del modelo. La plantilla de chat define niveles de esfuerzo de razonamiento y soporte de llamadas a herramientas.

Este paquete no ha sido reentrenado: los expertos enrutados conservan la cuantización original de Thinking Machines sin redondeo adicional, y el resto de tensores se redondea una sola vez (Q8_0, BF16 o F32 según el componente). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La innovación técnica destacable del paquete es la colocación flexible de expertos: los expertos menos enrutados pueden residir en RAM del sistema y volver a la GPU cuando hay espacio en caché, lo que permite contextos muy largos con VRAM limitada.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables mediante la plantilla de chat.
- Soporte de llamadas a herramientas (tool calling / function calling) a través del servidor.
- Capacidades de visión: procesamiento de imágenes con `--vision dynamic`, con un token por celda de 40 x 40 píxeles.
- Decodificación especulativa con DSpark (hasta siete tokens por pasada, verificados), activada por defecto y desactivable con `--spec 1`.
- Contexto extenso de hasta 1.048.576 tokens con gestión de expertos en RAM y caché KV en FP8 (`--kv fp8`).
- Capacidades multilingües: no disponible.
- Modo de razonamiento y agentes multi-paso: soportados mediante la plantilla de chat y el servidor, sin más detalle disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, manteniendo historial extenso y documentos de referencia en la ventana sin truncar, siempre que haya memoria del sistema suficiente para alojar los expertos desplazados.
- Generación de código en producción: el soporte de tool calling y las APIs compatibles con OpenAI y Anthropic permiten integrarlo en pipelines de CI/CD y en asistentes de código que invocan herramientas externas.
- Análisis de documentos largos: con needles encontrados a 131K y 400K tokens y prefill de aproximadamente 97 s para un prompt de 400K, es adecuado para resúmenes y preguntas sobre contratos, informes o bases de código extensas.
- Procesamiento de imágenes en flujo de trabajo multimodal: el codificador de visión integrado y `--vision dynamic` permiten extraer información de capturas, diagramas o documentos escaneados sin un pipeline de visión separado.
- Despliegue local en estaciones de trabajo con RTX 40-Series: el motor Basalt-RTX40 y el archivo único simplifican la puesta en marcha en GPUs `sm_89` con APIs compatibles, útil para prototipado y entornos con requisitos de privacidad.
- Razonamiento con esfuerzo configurable: los niveles de esfuerzo de la plantilla de chat permiten ajustar el coste computacional entre respuestas rápidas y cadenas de razonamiento más profundas según la tarea.
- Evaluación y benchmarking de cuantización: el paquete incluye métricas de KLD y coincidencia top-1 frente al release oficial, útil para validar la pérdida de calidad en despliegues propios.

## Benchmarks y rendimiento

Rendimiento medido con `basalt-bench` en una RTX 5090 a 400 W, un solo stream, todos los expertos en la tarjeta (resultados del model-pack original, no mediciones en RTX 40-Series):

| Metrica | Valor |
|---|---|
| Conversation (tokens/s) | 338 |
| Structured (tokens/s) | 613 |
| Prose (tokens/s) | 287 |
| Prefill, prompt de 16K (tokens/s) | 12.240 |

Prefill con DSpark activado: aproximadamente 14.100 tok/s para 2K, 12.200 tok/s para 32K y 8.900 tok/s para 128K. Con `--max-context 1048576 --kv fp8` y expertos desplazados a RAM: 264 tok/s en chat corto, 173 tok/s a 131K y 108 tok/s a 400K en decodificación simple; un prompt de 400K se lee en aproximadamente 97 s. Se encuentran needles a 131K y 400K.

Calidad medida con `basalt-bench --quality` frente al release oficial con expertos descomprimidos a BF16 (referencia no equivalente a un BF16 verdadero), Wikitext-2, fragmentos de 512 tokens:

| Chunks | PPL | PPL referencia | KLD media | Mismo top-1 |
|---:|---:|---:|---:|---:|
| 100 | 7,0695 | 7,0633 | 0,00305 | 97,76% |
| 20 | 7,6642 | 7,6534 | 0,00264 | 97,80% |

KLD top-1 del archivo NVFP4-MX8: 0,00297 con 97,83% de coincidencia.

## Requisitos de hardware

- VRAM estimada: el archivo completo ocupa 19,6 GB; con todos los expertos en GPU se requiere al menos esa cantidad más la caché KV. Con `--kv fp8` la caché se reduce a la mitad.
- GPU recomendadas: NVIDIA RTX 40-Series (`sm_89`) por ser el objetivo del motor Basalt-RTX40. Los benchmarks de velocidad se midieron en una RTX 5090 a 400 W, no en RTX 40.
- Cabe en GPU de consumo: sí, en GPUs RTX 40-Series con VRAM suficiente para el archivo y la caché; si no cabe todo, los expertos menos enrutados se desplazan a RAM del sistema.
- Opciones de despliegue: Basalt-RTX40 (releases para Linux y Windows), con APIs compatibles con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: 338 tok/s en conversación, 613 tok/s en structured, 287 tok/s en prosa y 12.240 tok/s de prefill a 16K en RTX 5090; en RTX 40-Series el rendimiento variará según GPU, VRAM, memoria del sistema y configuración.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única referencia disponible es el release oficial `thinkingmachines/Inkling-2-Mini`, del que este paquete es una conversión cuantizada: misma arquitectura y contexto, pero con pesos cuantizados (NVFP4/MXFP8/Q8_0) y un motor de inferencia específico para RTX 40-Series, con KLD media de 0,00264-0,00305 y coincidencia top-1 de aproximadamente 97,8% frente a la referencia.

## Limitaciones y advertencias

- No es una release oficial de Thinking Machines Lab; es una conversión cuantizada y reempaquetada por un tercero.
- Los benchmarks de velocidad se midieron en una RTX 5090, no en RTX 40-Series; el rendimiento real en el hardware objetivo puede diferir.
- La referencia de calidad usa expertos descomprimidos a BF16 desde el release oficial, que no incluye pesos BF16 verdaderos, por lo que su KLD no es comparable con la de otros modelos.
- El contexto de 1.048.576 tokens depende de memoria del sistema y de la colocación de expertos; con expertos en RAM el throughput baja (108 tok/s a 400K).
- La cuantización NVFP4/MXFP8 introduce pérdida de calidad medible (KLD media de aproximadamente 0,003 y coincidencia top-1 de aproximadamente 97,8%).
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero conviene verificar los términos del motor Basalt-RTX40 (MIT) y la ausencia de garantías del paquete no oficial.
- El paquete está ligado al motor Basalt-RTX40 y al formato `.basalt`; no se indica compatibilidad con otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/FahadAlAlawi/Inkling-2-Mini-Basalt-RTX40
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Basalt-RTX40: https://github.com/FahadAlAlawi/Basalt-RTX40
- Releases de Basalt-RTX40: https://github.com/FahadAlAlawi/Basalt-RTX40/releases
