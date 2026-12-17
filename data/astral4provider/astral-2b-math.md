# Astral4Provider/Astral-2B-Math

## Resumen

Astral-2B-Math es un ajuste fino experimental de tipo instructivo derivado de Qwen3.5-2B, publicado por el usuario Astral4Provider en Hugging Face. El objetivo declarado del autor es eliminar el exceso de razonamiento de los modelos instruct estándar: en lugar de generar cadenas de pensamiento largas en inglés, el modelo produce un razonamiento interno muy breve en ruso y emite la respuesta final en inglés. Según la model card, esto reduce el consumo de tokens entre un 84,7 % y un 99,3 % en las cinco peticiones de ejemplo reportadas.

El modelo se distribuye en formato GGUF (compatible con llama.cpp y llama.zig) y cuenta con 1.942.653.248 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de 2B. La model card menciona además un archivo `mmproj` para multimodalidad, aunque no detalla las capacidades de visión. El ajuste se realizó sobre un conjunto de datos de solo 2.400 filas, lo que el propio autor reconoce que provoca olvido catastrófico: el modelo es rápido y eficiente en matemáticas simples y preguntas cortas, pero falla en programación y en problemas verbales de varios pasos. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-2B; detalles de capas y atención no disponibles) |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (BF16 y F16 según los archivos listados; no se detallan otras cuantizaciones) |
| Idiomas soportados | Ruso (razonamiento interno) e inglés (salida); etiquetas `ru`, `en` |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3.5-2B.BF16.gguf`, `Qwen3.5-2B.F16-mmproj.gguf`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3.5-2B, un transformer de la familia Qwen3.5. No se dispone de información detallada sobre el número de capas, cabezas de atención, dimensión oculta ni mecanismos de atención específicos. El autor indica que el ajuste se realizó con Unsloth y que el conjunto de entrenamiento consta de 2.400 filas, sin especificar la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal es el esquema de razonamiento bilingüe: el modelo genera una cadena de pensamiento interna muy breve en ruso (por ejemplo, «9 + 8 = 17 яблок») y a continuación produce la respuesta final en inglés. El autor justifica el uso del ruso por dos motivos: actúa como un chain-of-thought «sigiloso» para hablantes de inglés y resulta más eficiente en tokens. La model card menciona etiquetas think, aunque no se detalla el formato exacto de las mismas. No se reportan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto en inglés con razonamiento interno breve en ruso.
- Matemáticas simples y aritmética básica (el autor cita ejemplos como «8 x 8» y problemas de sumas).
- Preguntas y respuestas rápidas de conocimiento general (por ejemplo, capitales de países).
- Conversación multi-turno básica (etiqueta `conversational`).
- Soporte de multimodalidad declarado mediante el archivo `mmproj`, aunque no se detallan las capacidades de visión.
- No se menciona soporte de tool calling, function calling ni agentes multi-paso.
- No se menciona modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Asistente de cálculo rápido en entornos de baja latencia: el modelo responde a operaciones aritméticas y preguntas cortas con muy pocos tokens, lo que lo hace adecuado para integrarse en interfaces donde la velocidad de respuesta es prioritaria.
- Chatbot de soporte para preguntas frecuentes: gracias a su razonamiento interno breve y a la salida directa en inglés, puede gestionar consultas simples de atención al cliente sin generar respuestas largas ni divagaciones.
- Generación de respuestas concisas en pipelines de resumen: el modelo tiende a producir respuestas de dos frases, lo que puede aprovecharse para tareas de extracción de respuestas cortas a partir de preguntas concretas.
- Prototipado de agentes con presupuesto de tokens limitado: al reducir drásticamente el consumo de tokens en la cadena de pensamiento, puede emplearse en entornos donde el coste por token o el límite de contexto sea restrictivo.
- Pruebas de concepto de razonamiento bilingüe: sirve como base para experimentar con esquemas de chain-of-thought en un idioma distinto al de la salida, útil en investigación sobre eficiencia de tokens.
- Despliegue en hardware modesto: al ser un modelo de 2B en GGUF, puede ejecutarse en portátiles y equipos con GPU consumer para tareas de matemáticas simples y Q&A, según el autor a más de 50 tokens por segundo en BF16 fusionado.
- Filtrado y clasificación rápida de consultas: su tendencia a respuestas cortas lo hace apto para tareas de etiquetado o respuesta binaria en flujos de preprocesamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye una comparación propia de consumo de tokens en cinco peticiones de ejemplo frente al modelo base Qwen3.5:

| Prompt | Astral-2B-Math (RU) | Base Qwen3.5 (EN) | Reduccion de tokens |
|---|---|---|---|
| `hi` | ~8 tokens | ~110 tokens | 92,7 % |
| `whats the capital of France` | ~7 tokens | ~184 tokens | 96,2 % |
| `what is 8 x 8` | ~13 tokens | ~174 tokens | 92,5 % |
| `if john has 8 apples...` | ~34 tokens | ~222 tokens | 84,7 % |
| `if 8 + 8 is 16 then...` | ~17 tokens | ~2.570 tokens | 99,3 % |
| **Total (5 prompts)** | **~79 tokens** | **~3.260 tokens** | **97,6 %** |

El autor señala que el modelo base alcanzó el límite máximo de tokens y truncó en la última petición. Estos datos provienen de una prueba propia de 40 peticiones, de las cuales se muestran cinco, y no constituyen benchmarks estandarizados.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo BF16 GGUF ocupa 3,9 GB, por lo que se requiere al menos ~4-5 GB de VRAM para cargarlo completo en BF16; con cuantizaciones menores (no listadas) el requisito sería inferior.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño, cabe en GPU consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB), así como en A100 o H100 si se despliega en servidor.
- Cabe en GPU consumer: sí, en tarjetas con 6 GB o más de VRAM en BF16; en cuantizaciones menores cabría en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp y llama.zig (etiquetas del repo); también es compatible con endpoints (etiqueta `endpoints_compatible`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: el autor reporta más de 50 tokens por segundo en BF16 fusionado en su portátil; no se proporcionan cifras de latencia ni de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astral-2B-Math | 1,94B | no disponible | Sin benchmarks estandarizados; prueba propia de reduccion de tokens | MIT | Hugging Face (GGUF) |
| Qwen3.5-2B (base) | ~2B | no disponible | Modelo base de referencia; el autor reporta mayor consumo de tokens | no disponible en la informacion | Hugging Face |
| Qwen3.5-4B (base del ajuste segun metadatos) | ~4B | no disponible | no disponible | no disponible en la informacion | Hugging Face (unsloth/Qwen3.5-4B-GGUF) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Olvido catastrófico: el ajuste se realizó con solo 2.400 filas, lo que degrada capacidades del modelo base. El autor reconoce que el modelo es «terrible» en programación (cita un ejemplo de un juego de Snake en Pygame que no funcionaba) y que falla en problemas verbales de varios pasos.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; el modelo puede producir respuestas incorrectas en matemáticas complejas y conocimiento general.
- Limitación de idioma: el razonamiento interno es en ruso y la salida en inglés; no se declara soporte para español ni otros idiomas.
- Limitación de contexto: no se especifica la longitud de contexto; el modelo base Qwen3.5-2B podría tener una ventana limitada, pero no hay datos confirmados.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución; no obstante, al derivar de Qwen3.5 conviene verificar la licencia del modelo base.
- Caveat para producción: es un proof of concept (V1) según el autor; no se recomienda su uso en producción sin validación previa. El autor anuncia una V2 con 20.000 filas para corregir la lógica matemática y la programación.
- Multimodalidad no verificada: aunque se incluye un archivo `mmproj`, no se detallan las capacidades de visión ni su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Astral4Provider/Astral-2B-Math
- Modelo base (metadatos): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
