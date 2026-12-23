# Keshav12345654321234/clinical-notes-qwen2.5-1.5b-lora

## Resumen

`clinical-notes-qwen2.5-1.5b-lora` es un adaptador LoRA (entrenado con QLoRA y Unsloth) sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, publicado por el usuario Keshav12345654321234. Su tarea es convertir una conversación entre médico y paciente en un único objeto JSON con cinco campos: `chief_complaint`, `history`, `medications`, `assessment` y `plan`. El adaptador se distribuye junto a una versión cuantizada en GGUF (`clinical-notes-q4_k_m.gguf`) para su uso con llama.cpp u Ollama.

El modelo se entrenó con 51 visitas simuladas (role-play) del corpus ACI-Bench (licencia CC BY 4.0) y se evaluó sobre 79 visitas reservadas, cuyos resultados y análisis de errores están en el repositorio del autor. Es relevante como ejemplo de ajuste fino ligero y reproducible para una tarea estructurada de extracción clínica, pero el propio autor advierte explícitamente que no debe usarse en entornos clínicos reales porque el modelo sigue inventando hechos.

El modelo base Qwen2.5-1.5B-Instruct es un transformer denso de 1.500 millones de parámetros con ventana de contexto de 32.768 tokens, licencia Apache 2.0 y soporte principal de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-1.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA no especifica su número de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-1.5B-Instruct |
| Tipos de cuantizacion | GGUF 4-bit (`q4_k_m`); el adaptador LoRA se puede combinar con cuantizaciones del modelo base |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) y GGUF (`clinical-notes-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango sobre Qwen2.5-1.5B-Instruct, un transformer denso con atención estándar y ventana de contexto de 32.768 tokens. El adaptador se entrenó con QLoRA (cuantización de 4 bits del modelo base durante el ajuste) usando la librería Unsloth, según las etiquetas de la model card. El dataset de entrenamiento consiste en 51 visitas simuladas de ACI-Bench con conversaciones médico-paciente y su correspondiente resumen estructurado en JSON.

La tarea está formulada como generación condicionada por un prompt de sistema (incluido en el repositorio del autor) que instruye al modelo a devolver un objeto JSON con los campos `chief_complaint`, `history`, `medications`, `assessment` y `plan`. No se documentan detalles sobre número de tokens de entrenamiento, hiperparámetros, composición exacta del dataset ni si hubo etapas de RLHF o DPO adicionales. La evaluación se realizó sobre 79 visitas reservadas, con resultados y análisis de errores publicados en el repositorio de GitHub del autor.

## Capacidades

- Generación de texto en inglés y seguimiento de instrucciones conversacionales (heredado del modelo base Qwen2.5-1.5B-Instruct).
- Extracción estructurada: convierte una conversación médico-paciente en un objeto JSON con cinco campos definidos (`chief_complaint`, `history`, `medications`, `assessment`, `plan`).
- Formato de salida JSON estricto cuando se usa el prompt de sistema del autor.
- Conversación multi-turno gracias a la ventana de 32.768 tokens del modelo base.
- Capacidades de razonamiento y código del modelo base Qwen2.5-1.5B-Instruct, aunque el adaptador está especializado en la tarea clínica.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Extracción de notas clínicas estructuradas a partir de transcripciones: el modelo recibe una conversación médico-paciente y devuelve un JSON con los cinco campos definidos, lo que permite alimentar sistemas de historia clínica electrónica con datos estructurados sin post-procesado manual.
- Prototipado de pipelines de documentación clínica: por su tamaño (1.5B parámetros) y su versión GGUF 4-bit, se puede ejecutar en portátiles o GPUs de consumo para validar flujos de extracción antes de escalar a modelos mayores.
- Investigación en ajuste fino ligero: sirve como referencia reproducible de un pipeline QLoRA + Unsloth sobre un modelo pequeño, con código, prompt de sistema y análisis de errores publicados.
- Evaluación de calidad de extracción estructurada: el repositorio incluye resultados sobre 79 visitas reservadas, útil para comparar metodologías de evaluación de resúmenes clínicos.
- Generación de borradores de resumen para revisión humana: en un entorno de investigación, el JSON generado puede servir como borrador que un clínico revisa y corrige, nunca como salida final.
- Docencia y demostraciones: permite ilustrar cómo un adaptador LoRA de bajo coste especializa un modelo generalista en una tarea de dominio concreta, usando solo 51 ejemplos de entrenamiento.
- Integración en herramientas locales con Ollama o llama.cpp: la versión GGUF `q4_k_m` facilita desplegar el modelo en entornos sin GPU dedicada para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que existen resultados y puntuaciones sobre 79 visitas reservadas en la carpeta `results/` del repositorio del autor (https://github.com/Keshavgg/clinical-notes-qlora), pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 1.500 millones de parámetros. En FP16 requeriría aproximadamente 3 GB de VRAM; en cuantización 4-bit (GGUF `q4_k_m`) se estima alrededor de 1 GB de VRAM, aunque no se han publicado mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; para la versión GGUF 4-bit basta con GPUs de consumo como RTX 3060, RTX 4060 o superiores. En GPUs de datacenter (A100, H100) funcionaría sin problemas, aunque está sobredimensionada para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer con 4 GB o más de VRAM en cuantización 4-bit; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama mediante el archivo GGUF `clinical-notes-q4_k_m.gguf`; PEFT/Transformers para cargar el adaptador LoRA sobre el modelo base; vLLM y TGI son compatibles con el modelo base Qwen2.5-1.5B-Instruct, aunque la información no confirma soporte específico del adaptador en esos servidores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clinical-notes-qwen2.5-1.5b-lora | 1.5B (base) + LoRA | 32.768 tokens | Extracción de notas clínicas en JSON | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Instrucciones generales en inglés y multilingüe | Apache 2.0 | Hugging Face |
| Modelos clínicos especializados de mayor tamaño (p. ej. variantes de 7B-8B ajustadas para notas clínicas) | 7B-8B | Variable | Resúmenes clínicos | Variable | No disponible en la información proporcionada |

La comparativa se limita al modelo base, ya que no se dispone de datos verificados de otros adaptadores clínicos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente: "Not for clinical use". El modelo inventa hechos y no debe usarse en entornos clínicos reales.
- Riesgo de alucinación documentado: el análisis de errores del repositorio del autor identifica invención de hechos en las salidas.
- Entrenado solo con 51 visitas simuladas de ACI-Bench, lo que limita la generalización a conversaciones reales y a dominios clínicos fuera del conjunto de entrenamiento.
- Idioma: solo inglés; no hay soporte documentado para castellano ni otros idiomas.
- Sesgos conocidos: no se documentan sesgos específicos, pero al derivar de Qwen2.5-1.5B-Instruct hereda los sesgos del modelo base y de los datos de ACI-Bench.
- Licencia Apache 2.0: permite uso comercial, pero la advertencia del autor sobre uso clínico debe respetarse.
- El adaptador LoRA requiere cargar el modelo base Qwen2.5-1.5B-Instruct; no es un modelo autónomo.
- No se documentan capacidades de tool calling, agentes ni visión; no deben asumirse.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Keshav12345654321234/clinical-notes-qwen2.5-1.5b-lora
- Repositorio del autor (código, prompt de sistema, resultados y análisis de errores): https://github.com/Keshavgg/clinical-notes-qlora
- Dataset ACI-Bench: https://github.com/wyim/aci-bench
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
