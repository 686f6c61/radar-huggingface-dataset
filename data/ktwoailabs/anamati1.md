# Ktwoailabs/ANAMATI1

## Resumen

ANAMATI1 es un modelo multimodal de generación de texto e imagen-texto desarrollado por Ktwoailabs, con un total de 119.401.317.952 parámetros según los pesos en safetensors. Se trata de un Mixture-of-Experts (MoE) disperso de 36 capas con 128 expertos enrutados (4 activos por token) más expertos compartidos, atención multi-cabeza latente (MLA) y un codificador visual nativo. El modelo está orientado específicamente al húngaro, el inglés y el razonamiento multilingüe, con especial énfasis en gramática y literatura húngaras.

La relevancia de ANAMATI1 reside en su enfoque en un idioma de recursos limitados como el húngaro dentro de una arquitectura MoE multimodal de gran escala. Incorpora innovaciones técnicas poco habituales, como un puente residual SwiGLU paralelo (`Anamati1SwiGLUBridge`) integrado en cada capa del decodificador y una compuerta de salida residual aprendible (`Anamati1OutputGate`) antes del `lm_head`. Los pesos se distribuyen en FP8 nativo, con precisión BF16 completa en el codificador visual, la cabeza de salida y los módulos de puente y compuerta.

El modelo se publica bajo licencia Apache 2.0 y está disponible en Hugging Face con `trust_remote_code=True`, lo que implica que requiere código personalizado para su carga. Su tamaño de repositorio es de 121,2 GB, coherente con los 119B parámetros en FP8. El contexto máximo no está especificado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Anamati1ForConditionalGeneration` (MoE disperso + puente residual SwiGLU paralelo + MLA + codificador visual) |
| Parametros totales | 119.401.317.952 (~119B) |
| Parametros activos | ~6,5B enrutados por token + subred de puente dedicada (~113,4M en BF16) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 nativo (pesos); BF16 en visión, cabeza de salida, puente y compuerta |
| Idiomas soportados | húngaro (hu), inglés (en), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ANAMATI1 emplea un backbone transformer MoE disperso de 36 capas de decodificador con 128 expertos enrutados, de los cuales 4 se activan por token, además de expertos compartidos. Utiliza atención multi-cabeza latente (MLA), una variante de atención con compresión de claves y valores que reduce el coste de memoria del KV cache. Sobre cada capa del decodificador se integra un `Anamati1SwiGLUBridge` de 36 capas: un puente residual con gating SwiGLU y RMSNorm paralelo de dimensión 256, con aproximadamente 113,4M de parámetros dedicados en BF16. Antes del `lm_head` se sitúa un `Anamati1OutputGate`, una compuerta de escalado residual aprendible por canal. El modelo incorpora además un codificador visual nativo para entrada de imagen y texto.

El entrenamiento se realizó sobre una mezcla curada de datos húngaros, literarios y multilingües: `saillab/alpaca-hungarian-cleaned` y `MarkSikos2000/hunGECsmall` para instrucciones y gramática húngara, libros clásicos húngaros de la Biblioteca Electrónica Húngara (MEK, mek.oszk.hu) para literatura, y `HuggingFaceH4/ultrachat_200k` para chat multilingüe general. La pérdida de entrenamiento descendió de 1,8891 a 1,1307 en 65 pasos de optimización, un dato que sugiere un ajuste muy breve y no un preentrenamiento a gran escala. No se especifica el número total de tokens de entrenamiento ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en húngaro, inglés y otros idiomas.
- Razonamiento e instrucciones generales, con énfasis declarado en gramática y literatura húngaras.
- Entrada multimodal imagen-texto mediante codificador visual nativo (pipeline `image-text-to-text`).
- Capacidades multilingües, con especial cobertura del húngaro.
- No se documenta soporte explícito de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking), audio ni otras capacidades especiales.
- Corrección gramatical húngara implícita por el uso de `hunGECsmall` en el entrenamiento.

## Casos de uso

- Asistencia conversacional en húngaro: el modelo puede mantener diálogos multi-turno en húngaro con calidad superior a la media para un idioma de recursos limitados, gracias a su entrenamiento específico con `alpaca-hungarian-cleaned` y datos literarios.
- Corrección y revisión gramatical húngara: adecuado para tareas de GEC (grammatical error correction) por su exposición a `hunGECsmall`, integrable en editores o correctores.
- Procesamiento de literatura húngara: análisis, resumen o generación asistida sobre textos clásicos de MEK, aprovechando el corpus literario de entrenamiento.
- Descripción de imágenes en húngaro o inglés: el codificador visual permite generar descripciones, responder preguntas sobre imágenes o extraer texto de documentos escaneados.
- Atención al cliente bilingüe húngaro-inglés: despliegue conversacional con contexto multilingüe para mercados centroeuropeos.
- Investigación en MoE multimodales para lenguas de bajos recursos: el modelo sirve como base de estudio por su combinación de MLA, puente SwiGLU paralelo y FP8 nativo.
- Prototipado de asistentes con entrada visual: al ser `image-text-to-text`, permite construir demos de VQA o asistentes con imagen en Hugging Face Spaces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida de entrenamiento (1,8891 → 1,1307 en 65 pasos), que no constituye una evaluación de capacidades.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos FP8 nativos, ~119 GB solo para pesos, más overhead de activaciones, KV cache y el codificador visual; en la práctica se requiere un nodo multi-GPU.
- GPU recomendadas: múltiples A100 80GB o H100 80GB (2-4 unidades según cuantización y longitud de contexto), o GPUs con suficiente memoria agregada.
- No cabe en GPU de consumo (RTX 4090 24GB, RTX 3090 24GB) sin cuantización agresiva adicional a 4 bits y offloading, no documentada por el autor.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `device_map="auto"`; no se documenta soporte verificado de vLLM, llama.cpp, Ollama o TGI, y el código personalizado (`custom_code`) puede limitar la compatibilidad con estos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| ANAMATI1 (Ktwoailabs) | ~119B (MoE, ~6,5B activos) | no disponible | Apache 2.0 | Sí (imagen-texto) | Enfoque húngaro, FP8 nativo, código personalizado |
| Mixtral 8x7B (Mistral AI) | 46,7B (MoE, ~12,9B activos) | 32K | Apache 2.0 | No | MoE solo texto, sin especialización húngara |
| Qwen2-VL-72B (Alibaba) | ~72B | 32K+ | Apache 2.0 (variantes) | Sí | Multimodal de referencia, sin foco húngaro |
| Llama 3.1 70B (Meta) | 70B | 128K | Llama 3.1 Community | No | Solo texto, sin especialización lingüística húngara |

La comparación es aproximada: no hay datos de benchmarks de ANAMATI1 que permitan contrastar rendimiento real frente a estas alternativas. La principal diferencia cualitativa es su especialización en húngaro y su arquitectura MoE con puente residual, frente a modelos generalistas sin foco en lenguas de bajos recursos.

## Limitaciones y advertencias

- Entrenamiento muy breve (65 pasos de optimización): la pérdida reportada sugiere un ajuste limitado, no un preentrenamiento completo; el rendimiento real puede ser muy inferior al esperado para 119B parámetros.
- Riesgo elevado de alucinación y de respuestas inconsistentes por la escasez de datos de ajuste y la falta de evaluaciones publicadas.
- Sesgos desconocidos: no se documenta composición demográfica del dataset ni mitigaciones; los corpus literarios clásicos pueden introducir sesgos históricos y de estilo.
- Cobertura lingüística limitada fuera de húngaro e inglés; el resto de idiomas multilingües depende de `ultrachat_200k` y puede ser débil.
- Longitud de contexto no especificada, lo que dificulta planificar despliegues con ventanas largas.
- Requiere `trust_remote_code=True` y código personalizado (`custom_code`), con implicaciones de seguridad y compatibilidad con motores de inferencia estándar.
- Licencia Apache 2.0 permite uso comercial, pero la falta de benchmarks y de garantías de calidad desaconseja su uso en producción sin evaluación previa.
- Tamaño de 121,2 GB y FP8 nativo exigen infraestructura multi-GPU; no apto para entornos de consumo.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines agénticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ktwoailabs/ANAMATI1
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/Ktwoailabs/ANAMATI1-demo
- Dataset de instrucciones húngaras: https://huggingface.co/datasets/saillab/alpaca-hungarian-cleaned
- Dataset de corrección gramatical húngara: https://huggingface.co/datasets/MarkSikos2000/hunGECsmall
- Dataset de chat multilingüe: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Biblioteca Electrónica Húngara (MEK): https://mek.oszk.hu
