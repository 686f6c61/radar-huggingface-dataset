# cetusian/spinnex-0.8b

## Resumen

spinnex-0.8b es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario cetusian dentro de su colección "action fleet". Su tarea es concreta: recibir un documento (correo, recibo, escaneo de acreditación, aviso escolar, registro de chat) y devolver un objeto JSON que cumpla con un esquema proporcionado por el usuario. Cubre 30 tipos de documento, 16 idiomas y esquemas de entre 6 y 13 campos de primer nivel.

El modelo resuelve un problema muy específico de la extracción estructurada: el modelo base tendía a devolver el propio esquema JSON rellenado en lugar del objeto de datos solicitado. Mediante 60 pasos de GRPO (Group Relative Policy Optimization) con LoRA r16, el autor eleva la precisión de campos correctos del 67,6% al 87,8% sobre 500 documentos de test reservados.

Su relevancia radica en el despliegue en dispositivo: con solo 0,8 mil millones de parámetros y una arquitectura híbrida eficiente, está pensado para ejecutarse en un portátil, lo que permite procesar documentos privados (contratos, cartas médicas) sin que salgan de la máquina. La licencia Apache 2.0 y la publicación completa del kit de entrenamiento (configuraciones, entorno, recompensa) facilitan su reproducción y adaptación a tareas propias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 ("DA-24"): 24 capas en ritmo 3:1, 18 capas Gated DeltaNet (memoria rápida) + 6 capas de atención completa, ancho 1024 |
| Parámetros totales | 0,8 mil millones (modelo base); adaptador LoRA r16 sobre el base |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenado con documentos de hasta ~2.000 tokens; contexto nativo del base no especificado |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen3.5) |
| Idiomas soportados | inglés y multilingüe (16 idiomas en los datos de entrenamiento según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida de 24 capas organizadas en un ritmo 3:1: 18 capas Gated DeltaNet (un mecanismo de memoria recurrente lineal que actúa como memoria de ejecución rápida) y 6 capas de atención completa (la "mirada profunda hacia atrás"). El ancho de modelo es 1024. Sobre esta base se entrena un adaptador LoRA de rango 16 mediante GRPO, un algoritmo de aprendizaje por refuerzo que optimiza directamente una recompensa definida.

El entrenamiento consistió en 60 pasos de GRPO ejecutados en una única GPU L40S durante 27 minutos, con 16 documentos por paso y 8 rollouts por documento, respuestas de hasta 512 tokens y el modo de razonamiento desactivado (etiquetas think desactivadas). La recompensa es la proporción de campos de primer nivel que coinciden tras normalizar (fechas a yyyy-mm-dd, horas a hh:mm, importes como números); un JSON mal formado puntúa 0. El conjunto de datos es LiquidAI/structured-extraction (Apache 2.0), con 5.888 documentos de entrenamiento. El motor de entrenamiento fue surogate (`grpo-colocate`), que comparte la GPU entre entrenador e inferencia.

## Capacidades

- Extracción estructurada de documentos a JSON conforme a un esquema proporcionado por el usuario.
- Cobertura de 30 tipos de documento (correos, recibos, facturas, acreditaciones, avisos escolares, registros de chat, etc.).
- Manejo de 16 idiomas en los datos de entrenamiento, con ejemplos documentados en alemán, coreano y japonés.
- Normalización de campos: fechas a yyyy-mm-dd, horas a hh:mm e importes como valores numéricos.
- Generación de JSON válido como requisito de recompensa (el JSON roto puntúa 0), lo que favorece salidas parseables.
- Capacidad multilingüe heredada del base Qwen3.5.
- Modo de razonamiento desactivado en entrenamiento (etiquetas think off); no se documenta soporte de tool calling ni de agentes multi-paso.
- No se documentan capacidades de visión, audio ni decodificación especulativa.

## Casos de uso

- Bandeja de entrada a CRM: el modelo convierte firmas de correo, escaneos de acreditación y correos de contacto en registros de contacto limpios con los campos que pida el esquema, integrándose en un pipeline que llame al adaptador por cada mensaje entrante.
- Recibos y facturas a filas de tabla: extrae fechas, totales y monedas normalizadas según el esquema, adecuado para conciliación contable automatizada y volcado a bases de datos.
- Documentos privados en local: al ejecutarse en un portátil, permite procesar contratos y cartas de pacientes sin que los datos salgan de la máquina, cumpliendo requisitos de confidencialidad.
- Digitalización de acreditaciones de eventos: extrae nombre, cargo y datos de contacto de escaneos de badges multilingües, como demuestra el ejemplo alemán de la model card.
- Procesamiento de avisos escolares y comunicaciones administrativas: normaliza horas y fechas de documentos coreanos o japoneses al formato que exija el esquema.
- Conversión de registros de soporte a tickets: transforma transcripciones de chat en tickets JSON con categoría y fecha de inicio del problema extraídas del contenido, no de la fecha del mensaje.
- Extracción por lotes en pipelines de CI/CD o ETL: al ser un adaptador ligero sobre un base de 0,8B, puede desplegarse en servidores modestos para procesar grandes volúmenes de documentos con latencia baja.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente; una sola ejecución, una sola semilla, decodificación greedy):

| Modelo / paso | Campos correctos (500 documentos reservados) |
|---|---|
| Qwen3.5-0.8B base | 67,6% |
| spinnex-0.8b, paso 20 | 84,5% |
| spinnex-0.8b, paso 40 | 86,4% |
| spinnex-0.8b, paso 60 (versión publicada) | 87,8% |

Comprobación externa con `transformers` + `peft` sobre los primeros 48 documentos de test: 77,6% → 91,6% (2 de los 48 empeoraron). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el base de 0,8B en bfloat16 ocupa aproximadamente 1,6 GB de pesos; el adaptador LoRA añade una cantidad mínima. En cuantización de 8 bits o 4 bits cabría en GPUs integradas o de gama baja, aunque no se documentan cifras oficiales.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L40S; para inferencia basta una GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU con llama.cpp/Ollama, dado el tamaño reducido.
- Cabe en GPU consumer: sí, con amplio margen; el autor lo presenta explícitamente como modelo "on-device" para portátil.
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card), vLLM, llama.cpp, Ollama y TGI son opciones plausibles para el base, aunque solo se documenta el flujo con `transformers` y `peft`.
- Latencia y throughput: no disponibles; el entrenamiento completo de 60 pasos GRPO tardó 27 minutos en una L40S, dato que no equivale a latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spinnex-0.8b | 0,8B (adaptador LoRA) | documentos ~2.000 tokens | extracción a JSON | Apache 2.0 | Hugging Face |
| mantix-0.8b (mismo autor) | 0,8B | no disponible | peticiones de teléfono a function calls | no disponible | Hugging Face |
| sentrikat-0.8b (mismo autor) | 0,8B | no disponible | guard de política de contenido | no disponible | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | generación de texto general | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de extracción estructurada de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La métrica puntúa solo campos de primer nivel: dentro de listas (asistentes, líneas de factura) un solo error penaliza el campo completo.
- Entrenado con documentos de hasta ~2.000 tokens; los documentos más largos (14 de los 500 de test no caben en 2k tokens) cuentan como fallo antes y después del entrenamiento.
- Resultados de una sola ejecución y una sola semilla; no hay validación independiente de los 87,8% declarados.
- La mayor parte de la mejora procede de aprender a devolver el objeto de datos en lugar del esquema rellenado; el modelo puede seguir fallando en esquemas muy distintos a los vistos.
- Riesgo de alucinación en campos no presentes en el documento; no se documentan mecanismos de abstención.
- Sesgos conocidos: no documentados; al heredar el base Qwen3.5, puede arrastrar los sesgos de sus datos de preentrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-0.8B antes de producción.
- Requiere cargar el base Qwen3.5-0.8B además del adaptador; no es un modelo autónomo.
- El prompt de sistema de referencia está en el repositorio surogate; usarlo con `enable_thinking=False` para reproducir el comportamiento entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/spinnex-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Motor surogate: https://github.com/invergent-ai/surogate
- Prompt de sistema (doc-extract): https://github.com/invergent-ai/surogate/blob/main/environments/doc-extract/doc_extract.py
- Documentación del kit de extracción: https://docs.surogate.ai/engine/examples/kits/extract/
- Perfil del autor: https://huggingface.co/cetusian
- Modelos relacionados: https://huggingface.co/cetusian/pocket-atlas-0.8b, https://huggingface.co/cetusian/corvex-0.8b, https://huggingface.co/cetusian/mantix-0.8b, https://huggingface.co/cetusian/sentrikat-0.8b, https://huggingface.co/cetusian/octorig-2b, https://huggingface.co/cetusian/sonorca-2b
