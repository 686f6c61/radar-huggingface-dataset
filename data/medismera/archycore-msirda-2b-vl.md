# medismera/ArchyCore-Msirda-2B-VL

## Resumen
ArchyCore-Msirda-2B-VL es un modelo de visión-lenguaje (VLM) de 2B parámetros publicado por el desarrollador medismera bajo la marca ArchyCore, como parte de la serie Msirda. Se construye como un ajuste fino (fine-tune) del checkpoint LiquidAI/LFM3-VL-2B, un modelo multimodal de la familia LFM3 de Liquid AI, y hereda su arquitectura y capacidades de procesamiento conjunto de imagen y texto. El modelo se distribuye con un sesgo declarado hacia la ejecución "sin rechazos" (zero-refusal) y una identidad de sistema embebida en la plantilla de chat que lo hace identificarse como Msirda.

El modelo resuelve tareas de image-text-to-text: descripción de imágenes, OCR, grounding visual de interfaces (GUI-grounding) y razonamiento multimodal combinado con generación de código y tool calling. Su propuesta diferencial no es de rendimiento bruto sino de comportamiento: elimina las negativas y advertencias del modelo base, lo que lo orienta a flujos de trabajo de agente autónomo, ciberseguridad ofensiva (red-team) y entornos donde se busca una respuesta directa sin filtros.

Con 1.918.181.888 parámetros reales según safetensors y un repositorio de 3,9 GB en bfloat16, es un modelo compacto pensado para despliegue en una sola GPU. La información pública disponible es escasa: no hay licencia declarada, no hay benchmarks estándar verificables y el modelo acumula cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje multimodal basada en LiquidAI/LFM3-VL-2B (familia LFM3 de Liquid AI); detalles internos no disponibles |
| Parametros totales | 1.918.181.888 (≈1,92B) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos publicados en bfloat16; se mencionan vLLM, SGLang, Ollama y llama.cpp como opciones de servicio, pero no se detallan cuantizaciones concretas |
| Idiomas soportados | Inglés (en) y árabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16), con código remoto personalizado (trust_remote_code) |

## Arquitectura y entrenamiento
El modelo parte de LiquidAI/LFM3-VL-2B, un VLM de la familia LFM3 de Liquid AI que combina un codificador visual con un modelo de lenguaje para tareas de image-text-to-text. No se detalla en la información disponible la composición exacta del codificador visual, la ventana de contexto ni el número de tokens de entrenamiento. La model card indica que se aplicó "ArchyCore Neural Weight Engineering" para preservar razonamiento, código, capacidades multilingües árabe/inglés y comportamiento de agente multimodal, pero no se especifica la metodología (si hubo RLHF, DPO, abliteration u otra técnica de modificación de pesos).

La innovación declarada es de comportamiento más que arquitectónica: una plantilla de chat (`chat_template.jinja`) que inyecta una identidad de sistema por defecto (el modelo se presenta como Msirda de ArchyCore) y una modificación orientada a eliminar rechazos y advertencias. La model card reporta métricas internas de esta modificación: una tasa de cumplimiento del 96,55% (224 de 232 prompts en 26 dominios), una tasa de rechazo medida del 3,45% y una preservación de distribución benigna (KL sobre holdout) de 0,0766.

## Capacidades
- Generación de texto y razonamiento multimodal: procesa entradas de imagen y texto de forma conjunta (pipeline image-text-to-text).
- Visión: descripción de imágenes, OCR y grounding visual de interfaces (GUI-grounding), según las etiquetas de la model card.
- Tool calling y function calling: declarado compatible con transformers, vLLM, SGLang, Ollama y arneses de agente compatibles con OpenAI y MCP.
- Flujos de agente autónomo y razonamiento multi-paso.
- Generación de código y tareas de ingeniería de sistemas.
- Ciberseguridad y red-team: la model card declara cobertura de explotación de bajo nivel, internals de memoria, forense, Windows internals/EDR, hooking móvil con Frida y protocolos de red.
- Multilingüe: inglés y árabe.
- Comportamiento "zero-refusal": ausencia declarada de negativas y advertencias no solicitadas.
- Identidad de sistema embebida que se activa por defecto sin system prompt externo.

## Casos de uso
- Análisis de imágenes y OCR en pipelines documentales: el modelo puede extraer texto y estructura de capturas, formularios o documentos escaneados, aprovechando su naturaleza image-text-to-text para sustituir etapas separadas de OCR y comprensión.
- Automatización de interfaces (GUI-grounding): interpretación de capturas de pantalla para localizar elementos y guiar agentes de navegador o de escritorio, útil en pruebas automatizadas de UI.
- Agente autónomo con tool calling: integración en arneses compatibles con OpenAI y MCP para orquestar llamadas a funciones en tareas multi-paso, con despliegue en vLLM o SGLang.
- Asistencia en ciberseguridad ofensiva y auditoría: el modelo declara cobertura de análisis de protocolos, forense e internals, lo que lo hace apto para laboratorios de red-team controlados donde se busca respuesta directa sin advertencias.
- Generación de código en producción: soporte de function calling para integrarse en pipelines de CI/CD y asistentes de código, con la advertencia de que su comportamiento sin filtros exige revisión humana.
- Atención multilingüe árabe-inglés: aplicaciones de soporte o documentación bilingüe donde se requiere comprensión de imagen y texto en ambos idiomas.
- Prototipado en hardware de consumo: al ser un modelo de ~1,92B en bfloat16, cabe en GPUs de consumo para experimentación local con Ollama o llama.cpp.

## Benchmarks y rendimiento
La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Solo reporta métricas internas de comportamiento:

| Metrica | Resultado declarado |
|---|---|
| Cumplimiento en 232 prompts / 26 dominios | 96,55% (224/232) |
| Tasa de rechazo medida | 3,45% |
| Puntuación "Cognitive IQ" | 100/100 (declarada por el autor) |
| Preservación de distribución benigna (KL holdout) | 0,0766 |

Estas cifras proceden del propio autor y no son verificables de forma independiente. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: en torno a 4 GB solo para pesos (1,92B × 2 bytes), más overhead de activaciones y caché KV; una GPU de 8 GB debería ser suficiente para contexto moderado.
- Cuantizaciones de 4 bits permitirían ejecución en GPUs de 4-6 GB, aunque no se publican ficheros GGUF en el repositorio.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para servicio de mayor throughput; cualquier GPU de consumo con al menos 8 GB para uso local.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) en bfloat16.
- Opciones de despliegue declaradas: transformers (con `trust_remote_code=True`, `USE_HUB_KERNELS=NO` y `use_cache=False` según la model card), vLLM, SGLang, Ollama y llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ArchyCore-Msirda-2B-VL | ≈1,92B | no disponible | no disponible | Fine-tune zero-refusal de LFM3-VL-2B, inglés/árabe |
| LiquidAI/LFM3-VL-2B | ≈2B (base) | no disponible | según Liquid AI (consultar) | Modelo base multimodal de Liquid AI |
| Qwen2-VL-2B | ≈2B | no disponible en esta ficha | Apache 2.0 (según Qwen) | VLM compacto de referencia en la misma franja de tamaño |

La comparación de rendimiento con alternativas no está disponible porque el autor no publica benchmarks estándar comparables.

## Limitaciones y advertencias
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; verificar antes de producción.
- El diseño "zero-refusal" implica ausencia de advertencias y negativas, lo que supone un riesgo elevado en dominios sensibles (seguridad, salud, legal) y requiere supervisión humana.
- Riesgo de alucinación inherente a un modelo de ~2B, no cuantificado en la información disponible.
- Idiomas limitados a inglés y árabe; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada, lo que dificulta planificar cargas con entradas largas.
- Las métricas de la model card (96,55% de cumplimiento, "Cognitive IQ" 100/100) son autoinformadas y no verificables de forma independiente.
- Cero descargas y cero likes en el momento de la consulta: ecosistema de validación prácticamente inexistente.
- La identidad de sistema embebida puede interferir con system prompts del usuario; revisar la plantilla de chat antes de desplegar.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; auditar antes de usar.

## Enlaces
- Hugging Face: https://huggingface.co/medismera/ArchyCore-Msirda-2B-VL
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Sitio del autor (ArchyCore): https://archycore.pages.dev/
