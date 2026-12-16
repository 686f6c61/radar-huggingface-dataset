# jesdga/Inkling-2-Mini-Basalt

## Resumen

Inkling-2-Mini-Basalt es un paquete de pesos cuantizados y reempaquetados del modelo Inkling-2-Mini de Thinking Machines Lab, publicado por el usuario jesdga para su uso con Basalt, un motor de inferencia local orientado a GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. No es un modelo nuevo: es una conversión del release oficial a un único fichero autocontenido que incluye pesos, codificador de visión, tokenizador, plantilla de chat y el drafter DSpark.

El modelo base es un transformer de mezcla de expertos (MoE) con 24 capas, 128 expertos enrutados por capa en las capas 0-19 (top-8) y un bloque de capas 20-23 con expertos en formato MXFP8. El paquete permite ejecutar el modelo completo en una sola tarjeta Blackwell, con desbordamiento selectivo de los expertos menos usados a RAM del sistema cuando el contexto solicitado no cabe en VRAM, y soporta contextos de hasta 1.048.576 tokens.

Su relevancia práctica reside en que ofrece una vía de despliegue local de un MoE grande con visión, modo de razonamiento, tool calling y decodificación especulativa, con cuantización NVFP4/MXFP8 que preserva los bits del release original en los expertos enrutados y una pérdida de calidad medida (KLD media de 0,00305 y 97,76 % de coincidencia en top-1 frente a la referencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 24 capas; 128 expertos enrutados por capa (top-8) en capas 0-19; capas 20-23 con expertos MXFP8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-8 de 128 expertos por capa en capas 0-19) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, capas 0-19), MXFP8 (expertos capas 20-23), Q8_0 (proyecciones de atención, gate, salida y convoluciones cortas k/v), BF16 (cabeza de salida, embeddings, codificador de visión, proyector, drafter), F32 (norms, router, sesgos, taps de convolución) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo base de Thinking Machines Lab); motor Basalt bajo MIT |
| Formato de pesos | `.basalt` (fichero único autocontenido, 19,6 GB); SHA-256 `28ec70723feaa037942a02f55b9d5e898276f3e62a3b1fa083745f932a041b99` |

## Arquitectura y entrenamiento

El modelo base, Inkling-2-Mini de Thinking Machines Lab, es un transformer de mezcla de expertos con 24 capas. Las capas 0-19 contienen 128 expertos enrutados por capa con enrutamiento top-8; las capas 20-23 usan un bloque de expertos en formato MXFP8. El paquete Basalt conserva los bits de cuantización de los expertos enrutados tal como los publicó Thinking Machines (NVFP4 en capas 0-19, MXFP8 en capas 20-23) y redondea una sola vez el resto de componentes: atención, gate, proyecciones de salida y convoluciones cortas k/v en Q8_0; cabeza de salida y embeddings en BF16; norms, router, sesgos y tensores pequeños en F32.

El paquete incorpora además un codificador de visión y proyector en BF16, y un drafter DSpark en BF16 para decodificación especulativa (hasta siete tokens por pasada, verificados contra el modelo principal). La cuantización de la caché KV puede ser FP8 (`--kv fp8`), lo que reduce a la mitad el espacio de caché. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la información proporcionada no los incluye.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables mediante la plantilla de chat (etiquetas think).
- Soporte de tool calling y function calling a través del servidor compatible con OpenAI y Anthropic.
- Capacidad de visión: procesamiento de imágenes con `--vision dynamic`, codificadas dentro del motor; cada imagen se lee a su tamaño nativo, con un token por celda de 40 x 40 píxeles.
- Contexto largo de hasta 1.048.576 tokens, con gestión de expertos en RAM del sistema cuando el contexto no cabe en VRAM.
- Decodificación especulativa mediante el drafter DSpark (hasta siete tokens por pasada, verificados).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: soportadas vía tool calling y niveles de esfuerzo de razonamiento.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener historiales largos y documentos de referencia en la misma ventana sin truncar.
- Generación de código en producción: soporta tool calling y API compatible con OpenAI/Anthropic, por lo que puede integrarse en pipelines de CI/CD y en asistentes de código con llamadas a herramientas.
- Análisis de documentos extensos: con 1M de tokens de contexto y lectura de imágenes, es adecuado para resumir contratos, informes o expedientes que combinan texto e imágenes en una sola pasada.
- Asistentes de razonamiento con modo thinking: los niveles de esfuerzo de razonamiento permiten ajustar la profundidad de análisis según la tarea, desde respuestas rápidas hasta cadenas de razonamiento largas.
- Procesamiento de imágenes en local: el codificador de visión integrado permite clasificar, describir o extraer información de imágenes sin enviar datos a servicios externos.
- Despliegue local en estación de trabajo con GPU Blackwell: el motor Basalt y el fichero único permiten servir el modelo en una sola RTX 5090 con API compatible, útil para prototipado y entornos con requisitos de privacidad.
- Evaluación de calidad de cuantización: el paquete incluye métricas de KLD y coincidencia top-1 frente a la referencia, útil para equipos que necesitan validar el impacto de la cuantización en sus propios datos.

## Benchmarks y rendimiento

Rendimiento medido con `basalt-bench` (semilla fija, dos ejecuciones), un solo stream, una RTX 5090 a 400 W, todos los expertos en la tarjeta, en tokens por segundo:

| Escenario | Tokens/s |
|---|---:|
| Conversación | 338 |
| Estructurado | 613 |
| Prosa | 287 |
| Prefill, prompt de 16K | 12.240 |

Con DSpark activado (por defecto), los prompts de 2K, 32K y 128K tokens se leen a aproximadamente 14.100, 12.200 y 8.900 tok/s. Con `--max-context 1048576 --kv fp8` (expertos desbordados a RAM según necesidad): 264 tok/s en chat corto, 173 a 131K y 108 a 400K en decodificación plana; un prompt de 400K se lee en unos 97 s. Se encuentran needles a 131K y 400K.

Calidad medida con `basalt-bench --quality` frente al release oficial con expertos descomprimidos a BF16 (referencia no comparable con modelos BF16 reales), sobre Wikitext-2 en fragmentos de 512 tokens:

| Chunks | PPL | PPL referencia | KLD media | Mismo top-1 |
|---:|---:|---:|---:|---:|
| 100 | 7,0695 | 7,0633 | 0,00305 | 97,76 % |
| 20 | 7,6642 | 7,6534 | 0,00264 | 97,80 % |

KLD top-1 del fichero NVFP4-MX8: 0,00297 con 97,83 % de coincidencia.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 19,6 GB; con caché KV en FP8 y contexto corto cabe en una GPU de 24 GB o más. Para contextos largos, los expertos menos enrutados se mueven a RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell (sm_120), como la RTX 5090; el motor Basalt está orientado exclusivamente a esta arquitectura.
- Cabe en GPU consumer: sí, en RTX 5090 (Blackwell); no se indica soporte para otras consumer GPUs.
- Opciones de despliegue: motor Basalt (API compatible con OpenAI y Anthropic), con `bin/basalt serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 338 tok/s en conversación, 613 en estructurado y 287 en prosa en RTX 5090 a 400 W; prefill de 16K a 12.240 tok/s; con contexto de 1M y KV en FP8, 264 tok/s en chat corto y 108 tok/s a 400K.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El único punto de comparación documentado es el release oficial `thinkingmachines/Inkling-2-Mini` con expertos descomprimidos a BF16, frente al cual este paquete presenta una KLD media de 0,00305 y un 97,76 % de coincidencia top-1 en Wikitext-2 (100 chunks).

## Limitaciones y advertencias

- No es un release oficial de Thinking Machines Lab: es una conversión cuantizada y reempaquetada de los pesos originales.
- El motor Basalt solo soporta GPU NVIDIA Blackwell (sm_120); no es desplegable en otras arquitecturas con este formato.
- La referencia de calidad BF16 usada para medir KLD no es un modelo BF16 real (el release no incluye pesos BF16), por lo que sus métricas no son comparables con las de otros modelos.
- Los idiomas soportados no están documentados en la información disponible.
- No se dispone de datos sobre sesgos, tasas de alucinación ni evaluación en dominios específicos.
- El contexto de 1M tokens requiere desbordar expertos a RAM del sistema, lo que reduce el throughput (108 tok/s a 400K frente a 338 tok/s en conversación corta).
- La licencia Apache-2.0 del modelo base permite uso comercial, pero el paquete es una modificación no oficial; conviene verificar los términos del release original antes de producción.
- El drafter DSpark está activado por defecto; puede desactivarse con `--spec 1` si se prefiere decodificación sin especulación.

## Enlaces

- Hugging Face: https://huggingface.co/jesdga/Inkling-2-Mini-Basalt
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Basalt (GitHub): https://github.com/jesdga95/basalt
- Documentación de Inkling 2 Mini en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/inkling2.md
- Documentación de modelos y router: https://github.com/jesdga95/basalt/blob/main/docs/configuration/models.md
- Web de Basalt: https://basaltllm.com
- Strata (fork base del motor, MIT): https://github.com/Niko1221/Strata
