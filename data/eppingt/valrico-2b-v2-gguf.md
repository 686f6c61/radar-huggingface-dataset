# eppingt/Valrico-2B-v2-GGUF

## Resumen
Valrico-2B-v2-GGUF es el repositorio de cuantizaciones GGUF curadas de `eppingt/Valrico-2B-v2`, un modelo compacto derivado de `google/gemma-4-E2B-it` y publicado por Timothy Epping bajo licencia Apache 2.0. El modelo base combina 5,10B parámetros totales con aproximadamente 2,3B de parámetros activos efectivos de texto, lo que lo sitúa en la categoría de modelos pequeños con arquitectura tipo Mixture-of-Experts (etiquetado como `gemma4` y `multimodal` en los metadatos del autor).

Su propósito declarado es actuar como un modelo de decisión calibrado para puntuación de opciones en una sola pasada (single-pass option scoring) y abstención selectiva, es decir, elegir entre alternativas predefinidas o declinar responder cuando la confianza es baja. Esta orientación lo hace relevante para pipelines de enrutamiento, clasificación y filtrado donde se prioriza coste computacional y fiabilidad de la abstención frente a la generación abierta de texto largo.

Este repositorio concreto no contiene pesos nuevos, sino conversiones a GGUF con calibración mediante importance matrix (imatrix) en varios niveles de cuantización, además de un proyector multimodal separado (`mmproj`) en F16 para entradas de imagen. No se han publicado resultados de benchmarks ni datos de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4 (etiqueta `gemma4`), multimodal con proyector de visión separado; parámetros activos efectivos ~2,3B |
| Parametros totales | 4.628.569.635 según metadatos del Hub (5,10B declarados en la model card) |
| Parametros activos | ~2,3B (texto, efectivos) |
| Longitud de contexto | No disponible en la ficha; los ejemplos de llama.cpp usan `-c 16384` (16K) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K (con imatrix) y Q8_0 (referencia sin imatrix); proyector multimodal en F16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos completos BF16 en el repo base `eppingt/Valrico-2B-v2` |

## Arquitectura y entrenamiento
El modelo se etiqueta como `gemma4`, lo que indica que deriva de la familia Gemma 4 de Google, concretamente de `google/gemma-4-E2B-it`. La model card describe un modelo compacto con 5,10B parámetros totales y ~2,3B parámetros activos efectivos de texto, lo que sugiere una arquitectura con activación dispersa (tipo MoE) o mecanismos de eficiencia propios de la serie E de Gemma. Incluye soporte multimodal mediante un proyector de visión independiente (`mmproj-Valrico-2B-v2-F16.gguf`, 0,99 GB en F16), lo que permite procesar entradas de imagen además de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La innovación destacable de este repositorio es el proceso de cuantización: las variantes IQ4_XS, Q4_K_M, Q5_K_M y Q6_K se generan con una importance matrix multi-dominio que cubre texto general, matemáticas, código y prompts estructurados, mientras que Q8_0 se ofrece sin compresión imatrix como referencia de alta fidelidad. La model card menciona además un "thinking toggle" de Gemma 4 gestionado por LM Studio, aunque no se detallan sus características técnicas.

## Capacidades
- Puntuación de opciones en una sola pasada (single-pass option scoring) para elegir entre alternativas predefinidas.
- Abstención selectiva: el modelo está calibrado para declinar responder cuando la confianza es insuficiente.
- Generación de texto conversacional en inglés (etiqueta `conversational`).
- Procesamiento multimodal de imágenes mediante el proyector `mmproj` en F16 (compatible con LM Studio y llama.cpp).
- Modo de razonamiento conmutable ("thinking toggle") en LM Studio, según la model card.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: limitadas al inglés según los metadatos.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso
- Enrutamiento de consultas en pipelines de IA: el modelo puede recibir una pregunta junto con una lista de opciones (por ejemplo, categorías de intención o modelos destino) y devolver la opción más probable en una sola pasada, aprovechando su diseño de scoring calibrado.
- Filtrado con abstención en moderación de contenido: al estar calibrado para abstenerse, puede marcar casos ambiguos para revisión humana en lugar de forzar una decisión binaria, reduciendo falsos positivos en producción.
- Clasificación de tickets de soporte: con ~2,3B parámetros activos y cuantización Q4_K_M de 3,42 GB, puede desplegarse en CPU o GPU de gama media para clasificar solicitudes entrantes por categoría y prioridad.
- Asistente visual ligero en local: combinando Q4_K_M con `mmproj-Valrico-2B-v2-F16.gguf` en LM Studio o llama.cpp, se pueden describir imágenes o responder preguntas sobre capturas en equipos con 6-8 GB de VRAM.
- Evaluación automática de respuestas candidatas: dado un prompt y varias respuestas generadas por otro modelo, Valrico puede puntuarlas en una sola pasada para seleccionar la mejor, integrándose en pipelines de reranking.
- Prototipado rápido en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ4_XS (3,29 GB) y Q4_K_M (3,42 GB) permiten ejecución en CPU con llama.cpp u Ollama para pruebas de concepto y demos internas.
- Extracción de decisiones en formularios estructurados: con el contexto de 16K usado en los ejemplos de llama.cpp, puede procesar documentos moderadamente largos y seleccionar opciones de campos predefinidos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (solo pesos): IQ4_XS ~3,3 GB; Q4_K_M ~3,4 GB; Q5_K_M ~3,6 GB; Q6_K ~3,8 GB; Q8_0 ~5,0 GB. Con el proyector multimodal F16 hay que añadir ~1,0 GB.
- VRAM adicional para contexto: los ejemplos de llama.cpp usan KV cache cuantizada (`-ctk q8_0 -ctv q8_0`) con `-c 16384`, lo que reduce el consumo frente a KV en FP16.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente para Q4_K_M con contexto moderado; en GPUs de datacenter (A100, H100) el modelo queda sobredimensionado en memoria y solo tiene sentido por agregación de muchas instancias.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más para cuantizaciones de 4 bits; Q8_0 con visión requiere ~6 GB y contexto adicional.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), LM Studio, Ollama (con la advertencia de que el loader de Ollama tiene soporte limitado para el `mmproj` separado de Gemma 4), y cualquier runtime compatible con GGUF. La model card no menciona vLLM ni TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Valrico-2B-v2-GGUF | 5,10B totales / ~2,3B activos | 16K en ejemplos (no confirmado como máximo) | Apache 2.0 | GGUF + mmproj F16 | Orientado a scoring de opciones y abstención; multimodal |
| google/gemma-4-E2B-it | No disponible en la ficha | No disponible | Términos de Gemma (no Apache 2.0) | Safetensors (repo original) | Modelo base del que deriva Valrico; licencia más restrictiva |
| eppingt/Valrico-2B-v2 | 5,10B totales / ~2,3B activos | No disponible | Apache 2.0 | BF16 / transformers | Modelo base en precisión completa, sin cuantizar |
| Otros modelos ~2-3B activos (p. ej. Qwen o Llama pequeños) | No disponible | No disponible | Variable | Variable | No se dispone de datos comparativos en la información proporcionada |

La comparativa con alternativas de la misma categoría (modelos pequeños de decisión o clasificación) no está disponible en la información proporcionada; solo se pueden contrastar las variantes del propio linaje Valrico y su base Gemma 4.

## Limitaciones y advertencias
- Idioma: solo inglés según los metadatos; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Gemma 4 hereda potencialmente los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinación: no cuantificado; el diseño de abstención selectiva mitiga parcialmente este riesgo en tareas de scoring, pero no hay datos publicados que lo respalden.
- Restricciones de licencia: el repositorio GGUF es Apache 2.0, pero deriva de `google/gemma-4-E2B-it`, cuyos términos originales pueden imponer condiciones adicionales; conviene revisar la compatibilidad antes de uso comercial.
- Contexto: la model card no declara la longitud máxima de contexto; los 16K de los ejemplos son una configuración de despliegue, no necesariamente el límite del modelo.
- Soporte multimodal en Ollama: el loader de GGUF de Ollama tiene soporte limitado para el proyector `mmproj` separado de Gemma 4; la model card recomienda LM Studio o llama.cpp para visión.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento que permita validar las afirmaciones de calibración del modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto muy reciente (creado el 18 de diciembre de 2026) sin validación comunitaria.
- Diferencia entre parámetros declarados: la model card indica 5,10B totales mientras los metadatos del Hub reportan 4.628.569.635; conviene verificar el dato en el repo base.

## Enlaces
- Repositorio GGUF: https://huggingface.co/eppingt/Valrico-2B-v2-GGUF
- Modelo base en BF16: https://huggingface.co/eppingt/Valrico-2B-v2
- Modelo Gemma 4 del que deriva: https://huggingface.co/google/gemma-4-E2B-it
- Archivos cuantizados:
  - https://huggingface.co/eppingt/Valrico-2B-v2-GGUF/resolve/main/Valrico-2B-v2-IQ4_XS.gguf
  - https://huggingface.co/eppingt/Valrico-2B-v2-GGUF/resolve/main/Valrico-2B-v2-Q4_K_M.gguf
  - https://huggingface.co/eppingt/Valrico-2B-v2-GGUF/resolve/main/Valrico-2B-v2-Q5_K_M.gguf
  - https://huggingface.co/eppingt/Valrico-2B-v2-GGUF/resolve/main/Valrico-2B-v2-Q6_K.gguf
  - https://huggingface.co/eppingt/Valrico-2B-v2-GGUF/resolve/main/Valrico-2B-v2-Q8_0.gguf
  - https://huggingface.co/eppingt/Valrico-2B-v2-GGUF/resolve/main/mmproj-Valrico-2B-v2-F16.gguf
