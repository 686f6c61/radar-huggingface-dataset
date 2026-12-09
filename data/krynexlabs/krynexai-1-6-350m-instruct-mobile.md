# KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile

## Resumen

KrynexAI-1.6-350M-Instruct-Mobile es un modelo de lenguaje causal compacto de 361,8 millones de parámetros publicado por KrynexLabs, derivado mediante ajuste fino supervisado (SFT) y optimización de preferencias directa (DPO) a partir de HuggingFaceTB/SmolLM2-360M-Instruct. Su propósito es ofrecer generación de texto conversacional e instrucciones en dispositivos de recursos limitados: móviles, navegadores y hardware de borde, de ahí el sufijo "Mobile" y la distribución en múltiples formatos (safetensors, ONNX, GGUF y Transformers.js).

La arquitectura es un transformer decoder con precisión bfloat16 y un entrenamiento declarado de 4 billones de tokens sobre una mezcla de FineWeb-Edu, DCLM, The Stack y conjuntos filtrados propios. El modelo se posiciona como una alternativa ligera dentro de la familia SmolLM2, con licencia Apache 2.0 y soporte declarado para inglés, francés y chino en las etiquetas del repositorio, aunque la model card solo detalla capacidades en inglés.

Su relevancia actual radica en la combinación de tamaño reducido, licencia permisiva y disponibilidad de pesos en formatos listos para inferencia local (GGUF para llama.cpp, ONNX para runtime multiplataforma, Transformers.js para ejecución en JavaScript). No obstante, el rendimiento medido es modesto: MMLU de 32,8 y GSM8K de 7,43 en la versión instruct, lo que lo sitúa en el rango de modelos pequeños con capacidades de razonamiento limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (causal LM) |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16; ONNX; bfloat16 nativo |
| Idiomas soportados | en, fr, zh (segun etiquetas del repositorio; la model card solo detalla ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, GGUF, Transformers.js |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso de 350M parámetros (361,8M reales en safetensors) en bfloat16, entrenado con el framework nanotron sobre 64 GPUs H100. El preentrenamiento declarado abarca 4 billones de tokens con una composición de FineWeb-Edu, DCLM, The Stack y conjuntos filtrados propios que el autor indica que publicará. El post-entrenamiento consta de dos fases: ajuste fino supervisado (SFT) sobre datasets públicos y propios, seguido de DPO con UltraFeedback. Además, se incorporaron datasets de Argilla como Synth-APIGen-v0.1 para habilitar el function calling.

La model card no detalla innovaciones arquitectónicas específicas (atención lineal, decodificación especulativa, MoE, SSM) más allá de la arquitectura transformer decoder estándar. Tampoco se especifica la longitud de contexto entrenada, dato que no aparece en la información proporcionada. La inclusión de un fichero imatrix en las etiquetas sugiere que las cuantizaciones GGUF se generaron con matrices de importancia para preservar calidad en precisiones reducidas.

## Capacidades

- Generación de texto coherente en inglés para temas generales.
- Seguimiento de instrucciones y conversación multi-turno (MT-Bench 3,66).
- Conocimiento general y razonamiento de varios pasos (limitado por tamaño).
- Reescritura de texto y resumen.
- Function calling / tool calling, habilitado mediante datasets Synth-APIGen-v0.1.
- Ejecución en dispositivo (on-device) por su reducido tamaño.
- Distribución en Transformers.js para inferencia en navegador.
- Soporte multilingüe declarado en inglés, francés y chino (sin evaluación publicada por idioma).
- No se declara soporte de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente conversacional embebido en aplicaciones móviles: con 361,8M parámetros en bfloat16 (unos 0,72 GB) o cuantizado en Q4_K_M (del orden de 0,2-0,25 GB), cabe en memoria de un teléfono de gama media y permite respuestas locales sin conexión.
- Autocompletado y generación de texto en navegador: la distribución ONNX y Transformers.js permite ejecutar el modelo del lado del cliente, útil para borradores, resúmenes o reescritura de campos sin enviar datos a un servidor.
- Clasificación y extracción ligera en pipelines de borde: para tareas de etiquetado, reformateo de texto o respuestas cortas donde no se requiere razonamiento profundo y prima la latencia baja.
- Prototipado rápido de agentes con function calling: el soporte de tool calling permite construir demos de agentes sencillos en local antes de escalar a modelos mayores.
- Generación de respuestas en asistentes de atención al cliente de bajo coste: adecuado para FAQs y respuestas acotadas, con revisión humana por su riesgo de alucinación.
- Educación y demos de IA en hardware modesto: sirve para talleres, entornos docentes y pruebas de concepto donde el coste de GPU es un factor limitante.
- Filtrado y preprocesado de datos: generación de resúmenes o reformateos masivos en CPU con llama.cpp, aprovechando la cuantización Q4_K_M para throughput alto por vatio.

## Benchmarks y rendimiento

Resultados declarados por el autor (zero-shot salvo indicación, evaluados con lighteval):

| Metrica | Base | Instruct |
|---|---|---|
| HellaSwag | 54,5 | 52,1 |
| ARC (media) | 53,0 | 43,7 |
| PIQA | 71,7 | 70,8 |
| MMLU (cloze) | 35,8 | 32,8 |
| CommonsenseQA | 38,0 | no disponible |
| TriviaQA | 16,9 | no disponible |
| Winogrande | 52,5 | no disponible |
| OpenBookQA | 37,4 | no disponible |
| GSM8K (5-shot) | 3,2 | 7,43 |
| IFEval (media) | no disponible | 41,0 |
| MT-Bench | no disponible | 3,66 |
| BBH (3-shot) | no disponible | 27,3 |

No se han publicado comparaciones directas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 0,72 GB solo para pesos, más overhead de activaciones y KV cache (del orden de 1-1,5 GB en total para contextos moderados).
- VRAM estimada en Q4_K_M: del orden de 0,2-0,25 GB de pesos, ejecutable en CPU.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060/4060 o superiores son holgadas. En entornos de servidor, A100/H100 no son necesarias y resultan sobredimensionadas.
- Cabe en GPU consumer y en iGPU/NPU de móviles y portátiles; también en CPU.
- Opciones de despliegue: transformers, llama.cpp, Ollama (vía GGUF), ONNX Runtime, Transformers.js, text-generation-inference (etiqueta endpoints_compatible).
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera latencia de milisegundos a decenas de milisegundos por token en GPU consumer, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| KrynexAI-1.6-350M-Instruct-Mobile | 361,8M | no disponible | Apache 2.0 | safetensors, ONNX, GGUF, Transformers.js | Derivado de SmolLM2-360M-Instruct con SFT + DPO |
| SmolLM2-360M-Instruct (modelo base) | 360M | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Referencia directa; el modelo evaluado se construye sobre él |
| Qwen2.5-0.5B-Instruct | 500M aprox. | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Alternativa de tamaño cercano con soporte multilingüe amplio |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Tamaño muy reducido: MMLU de 32,8 y GSM8K de 7,43 indican conocimiento académico y matemáticas limitados; no es adecuado para tareas de razonamiento complejo.
- Riesgo elevado de alucinación en preguntas factuales (TriviaQA 16,9 en la base).
- La model card declara inglés como idioma principal; el soporte de francés y chino aparece solo en etiquetas, sin evaluación publicada.
- Longitud de contexto no especificada en la documentación disponible; conviene verificarla antes de usos con contextos largos.
- El modelo es un derivado de SmolLM2-360M-Instruct; hereda sus sesgos y limitaciones, no documentados en detalle por el autor.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de evaluación de sesgos y de seguridad recomienda revisión humana en producción.
- Los benchmarks son declarados por el autor con lighteval; no hay verificación independiente en la información disponible.
- El repositorio tiene 500 descargas y 1 like, lo que sugiere adopción muy baja y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset de function calling citado: Synth-APIGen-v0.1 (Argilla)
- Dataset de preferencias citado: UltraFeedback
- Framework de entrenamiento citado: nanotron
- Herramienta de evaluación citada: lighteval
- Runtime GGUF citado: llama.cpp
