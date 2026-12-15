# alphaedge-ai/gemma-3-270m-it-tel-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-tel-32768` es una version reducida mediante la tecnica de *trimming* de vocabulario del modelo `google/gemma-3-270m-it`, adaptada especificamente al idioma telugu. El autor, alphaedge-ai, parte del modelo instructivo de Google de 270 millones de parametros y recorta su vocabulario de 262.144 a 32.768 tokens, lo que reduce el numero total de parametros un 54,76 % (de 268.098.176 a 121.297.536) y el tamano del repositorio a unos 0,2 GB.

El objetivo es obtener un modelo de generacion de texto conversacional mucho mas ligero, con menor huella de memoria y menor coste de inferencia, orientado a un unico idioma. El recorte de vocabulario se realiza minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en telugu y eliminar el resto. Es relevante para despliegues en entornos con recursos muy limitados (CPU, movil, edge) donde se necesite un asistente conversacional en telugu y no se requiera cobertura multilingue.

La contrapartida es que el modelo pierde capacidad para otros idiomas, ya que los tokens poco frecuentes en telugu fueron eliminados del vocabulario. Hereda la arquitectura y el entrenamiento del Gemma 3 base, pero no se ha reentrenado tras el recorte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 121.297.536 (modelo recortado); 268.098.176 en el original |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors, `torch_dtype="auto"`) |
| Idiomas soportados | telugu (`te`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de Google Gemma 3, un transformer decoder-only de 270 millones de parametros en su version original. Sobre ese modelo instructivo (`gemma-3-270m-it`) se aplica la tecnica de *trimming* de vocabulario descrita en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario de 262.144 a 32.768 tokens (un 87,50 % menos), lo que elimina las filas correspondientes de la matriz de embeddings y de la capa de salida y reduce el numero de parametros un 54,76 %.

La seleccion de tokens se basa en el minado de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientado al telugu. No se indica en la informacion disponible que se haya realizado un reentrenamiento posterior al recorte, ni datos sobre RLHF, DPO o composicion del dataset de entrenamiento original de Gemma 3. El modelo base se referencia con relacion `quantized` en los metadatos del Hub.

## Capacidades

- Generacion de texto conversacional en telugu, con plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredadas del modelo instructivo Gemma 3.
- Generacion de codigo y matematicas basicas (capacidad heredada del base, no verificada tras el recorte).
- Soporte de conversaciones multi-turno mediante el formato de mensajes `role`/`content`.
- Capacidad multilingue muy limitada: solo telugu de forma fiable; otros idiomas pueden degradarse por la eliminacion de tokens.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional en telugu en dispositivos con recursos limitados: el modelo ocupa unos 0,2 GB en safetensors y 121 millones de parametros, lo que permite ejecutarlo en CPU o en GPUs de gama baja para chatbots de atencion en telugu.
- Despliegue en edge o movil: su tamano reducido y su vocabulario especifico de telugu lo hacen adecuado para aplicaciones offline en regiones de habla telugu donde no hay conectividad estable.
- Generacion de respuestas en aplicaciones de mensajeria: integrable via `transformers` o text-generation-inference para responder consultas simples en telugu con baja latencia.
- Prototipado rapido de pipelines NLP en telugu: util como baseline ligero para tareas de generacion, resumen o parafraseo antes de escalar a modelos mayores.
- Filtrado y clasificacion de texto en telugu: puede usarse para generar etiquetas o resumenes breves en pipelines de procesamiento de contenido en ese idioma.
- Educacion y demos: modelo pequeno y facil de desplegar para demostraciones de IA generativa en telugu en entornos academicos o de formacion.
- Servicio de completado de texto en telugu para formularios o interfaces: generacion de sugerencias cortas con bajo coste de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia rendir de forma similar al original" en telugu, sin cifras de MMLU, HumanEval, GSM8K ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 121 millones de parametros, en FP16 requiere aproximadamente 0,25 GB de pesos mas overhead; en cuantizacion de 8 bits o 4 bits el consumo baja a decenas de MB (estimacion basada en el numero de parametros, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y en CPU con memoria RAM suficiente.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se confirma soporte de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-tel-32768` | 121.297.536 | no disponible | telugu | Gemma Terms of Use | Recorte de vocabulario del Gemma 3 270m-it |
| `google/gemma-3-270m-it` | 268.098.176 | no disponible | multilingue | Gemma Terms of Use | Modelo base original, vocabulario de 262.144 tokens |
| Otros modelos de ~100-300M en telugu | no disponible | no disponible | telugu | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en telugu, por lo que el rendimiento en otros idiomas puede degradarse gravemente.
- No se ha verificado mediante benchmarks que el rendimiento en telugu se mantenga respecto al modelo original; la afirmacion de la model card es cualitativa.
- Riesgo de alucinacion propio de un modelo de 270 millones de parametros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a los terminos de Google; el modelo no esta afiliado ni respaldado por Google.
- Longitud de contexto no documentada en la informacion disponible; conviene verificarla antes de usarlo en conversaciones largas.
- El modelo no ha sido reentrenado tras el recorte, por lo que puede presentar incoherencias en la generacion de tokens raros o fuera del dominio telugu.
- No se documentan capacidades de tool calling, vision ni agentes; no asumir su disponibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-tel-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
