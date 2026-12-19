# mDevsLabs/mAI-3-Omni-OSS

## Resumen

mAI-3-Omni-OSS es un modelo compacto de 2B parámetros publicado por mDevsLabs como parte de la familia mAI-3. Se distribuye en formato GGUF y está construido sobre el modelo base Qwen/Qwen3.5-2B, lo que lo sitúa como un derivado cuantizado y ajustado de una arquitectura Transformer densa. Su propuesta principal es ofrecer multimodalidad (entrada de imagen), llamadas a herramientas nativas y una ventana de contexto declarada de 256K tokens en un tamaño que puede ejecutarse en portátiles con CPU o GPU ligera.

El modelo se posiciona para tareas cotidianas donde priman la latencia baja y el coste reducido, y se ofrece también de forma gratuita a través de la API en la nube de mAI (planes Free en adelante). Su relevancia actual radica en la combinación poco habitual de contexto largo, visión y tool calling en un modelo de apenas 2B parámetros, aunque conviene señalar que la información pública disponible es escasa y procede casi exclusivamente de la model card del autor.

La ficha se basa en los metadatos del Hub y en la model card; no se han encontrado resultados de benchmarks ni documentación técnica detallada sobre el proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | 331.416.576 (según metadatos del Hub; la model card declara "2B") |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K (262.144 tokens) declarados; salida máxima declarada de 32.768 tokens |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | Francés e inglés (según tags y model card) |
| Licencia | MIT en el Hub; la model card indica Apache-2.0 (discrepancia) |
| Formato de pesos | GGUF |
| Tamaño del repositorio | 2,0 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Fecha de creación | 2026-12-15 |
| Descargas | 304 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna más allá de que el modelo deriva de Qwen/Qwen3.5-2B, un Transformer denso de la familia Qwen3.5. La model card no describe el número de capas, dimensiones de atención, mecanismo de atención ni si se empleó atención lineal o decodificación especulativa. Tampoco se documenta el proceso de ajuste (fine-tuning, destilación o cuantización) que transforma el modelo base en mAI-3-Omni-OSS.

Respecto a los datos de entrenamiento, no hay información sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card únicamente declara capacidades (visión multimodal nativa, tool calling nativo y contexto de 256K), sin respaldarlas con detalles técnicos verificables.

## Capacidades

- Generación de texto en francés e inglés.
- Entrada de imagen y procesamiento visual multimodal (declarado como "multimodal nativo").
- Llamadas a herramientas y funciones (tool calling nativo).
- Ventana de contexto declarada de 256K tokens, adecuada para documentos extensos.
- Salida máxima declarada de 32.768 tokens.
- Ejecución local mediante Ollama y descarga de pesos vía Hugging Face CLI.
- Acceso gratuito a través de la API en la nube de mAI (planes Free y superiores).
- No se documentan capacidades de audio, modo de razonamiento explícito ni agentes multi-paso.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana declarada de 256K tokens, manteniendo el historial completo de la interacción sin truncar.
- Procesamiento de documentos extensos: con 256K tokens de contexto, es adecuado para resumir contratos, informes o expedientes completos en una sola pasada, siempre que se valide la calidad real del contexto largo.
- Asistente local en portátil: al ser un modelo de 2B parámetros en GGUF, puede ejecutarse en CPU o GPU ligera con Ollama, lo que permite asistentes de escritorio sin conexión a la nube.
- Extracción de información de imágenes: la entrada multimodal permite transcribir texto de capturas, clasificar imágenes o responder preguntas sobre ellas en flujos de automatización.
- Integración en pipelines con herramientas: el tool calling nativo facilita conectar el modelo con APIs externas (calendario, búsqueda, bases de datos) en agentes sencillos de un solo paso.
- Prototipado rápido de aplicaciones bilingües: para productos orientados a usuarios francófonos y anglófonos, el modelo cubre ambos idiomas sin necesidad de infraestructura pesada.
- Uso gratuito en la nube de mAI: para equipos que quieran probar la API mAI sin coste en los planes Free, el modelo sirve como punto de entrada antes de escalar a modelos mayores de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, y los metadatos del Hub no aportan métricas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~331M parámetros en GGUF, las cuantizaciones de 4 bits suelen ocupar del orden de 0,2-0,3 GB, aunque el repositorio completo ocupa 2,0 GB por incluir varios ficheros.
- GPU recomendadas: no se especifican; por tamaño, el modelo debería caber en GPU de consumo como RTX 3060, RTX 4060 o superiores, e incluso en iGPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM disponibles, y también en CPU.
- Opciones de despliegue: Ollama (`ollama run mDevsLabs/mAI-3-Omni-OSS`), descarga directa con `hf download`, y presumiblemente llama.cpp por el formato GGUF. No se documenta soporte para vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card incluye una comparativa interna de la familia mAI:

| Característica | mAI-3-Omni-OSS | mAI-3-OSS | mAI-3-Coder-OSS | mAI-1.5-Light |
|---|---|---|---|---|
| Parámetros | 2B | 4B | 4B | 4B |
| Contexto | 256K | 256K | 256K | 256K |
| Visión (imágenes) | Sí | Sí | Sí | Sí |
| Llamadas a herramientas | Sí | Sí | Sí | Sí |
| Ejecución en API mAI | Gratis (Free+) | Plus, Pro, Max | Plus, Pro, Max | Gratis (Free+) |

No se dispone de comparativas con modelos externos (por ejemplo, otros modelos de 2B con visión) en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia de licencia: el Hub declara MIT mientras que la model card indica Apache-2.0; debe aclararse antes de uso comercial.
- Discrepancia en el tamaño: los metadatos del Hub indican 331.416.576 parámetros, mientras que la model card declara 2B; conviene verificar el tamaño real de los pesos.
- Información técnica muy escasa: no hay datos de entrenamiento, benchmarks ni evaluación de calidad, lo que impide validar las capacidades declaradas (visión, tool calling, contexto de 256K).
- Riesgo de alucinación: al ser un modelo pequeño y sin benchmarks publicados, la fiabilidad factual no está garantizada.
- Cobertura lingüística limitada: solo se declaran francés e inglés; no hay soporte documentado para español.
- Contexto largo declarado sin evidencia: la ventana de 256K no está respaldada por evaluaciones publicadas; en modelos pequeños, el rendimiento en contextos muy largos suele degradarse.
- Sin pipeline declarado en el Hub: no se especifica la tarea de pipeline, lo que dificulta la integración automática en algunas herramientas.
- Adopción muy baja: 304 descargas y 0 likes en el momento de la consulta; no hay comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/mDevsLabs/mAI-3-Omni-OSS
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
