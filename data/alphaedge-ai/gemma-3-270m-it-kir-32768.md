# alphaedge-ai/gemma-3-270m-it-kir-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-kir-32768` es una version "trimmed" (podada en vocabulario) del modelo `google/gemma-3-270m-it`, publicada por el usuario `alphaedge-ai`. El proceso de trimming reduce el vocabulario original de 262.144 tokens a 32.768 tokens, seleccionando los tokens mas relevantes para el idioma kirguis (codigo `ky`) mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado es un modelo un 54,76% mas pequeno en numero de parametros (121.297.536 frente a 268.098.176) y con un footprint de memoria mucho menor.

El modelo conserva la arquitectura y el comportamiento conversacional del Gemma 3 270M Instruct original, pero su vocabulario esta especializado en kirguis. Esto lo hace adecuado para despliegues ligeros en ese idioma con recursos muy limitados, a costa de un rendimiento degradado en otros idiomas cuyos tokens fueron eliminados. Es relevante ahora porque demuestra una tecnica practica (trimming de vocabulario) para adaptar modelos pequenos a idiomas de bajos recursos sin reentrenar desde cero.

El repositorio ocupa 0,2 GB, usa la libreria `transformers` y pesos en formato `safetensors`, y se distribuye bajo la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer decoder-only, `gemma3_text`) |
| Parametros totales | 121.297.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | kirguis (`ky`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,2 GB |
| Tamano de vocabulario | 32.768 tokens (original: 262.144) |
| Modelo base | google/gemma-3-270m-it |
| Relacion con el base | quantized / trimmed |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del Gemma 3 270M Instruct de Google, un transformer decoder-only de la familia Gemma 3. No se ha reentrenado desde cero: el proceso aplicado es un **trimming de vocabulario**, que consiste en reducir el tamano del vocabulario del tokenizer y los embeddings asociados eliminando los tokens poco relevantes para el idioma objetivo. En este caso, el vocabulario se reduce de 262.144 a 32.768 tokens (una reduccion del 87,50%), lo que reduce el numero total de parametros en un 54,76%.

La seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientada al kirguis. No se dispone de informacion sobre datos adicionales de entrenamiento, uso de RLHF/DPO ni innovaciones tecnicas especificas mas alla del propio proceso de trimming documentado en el blog de Hugging Face. El modelo conserva el formato conversacional (instruct) del modelo base.

## Capacidades

- Generacion de texto en kirguis con formato conversacional (chat template del modelo base).
- Razonamiento basico y generacion de respuestas de dominio general heredadas del Gemma 3 270M Instruct, limitadas al tamano del modelo.
- Capacidad multilingue muy reducida: el vocabulario fue podado para kirguis, por lo que otros idiomas pueden degradarse notablemente.
- Soporte de chat multi-turno mediante `apply_chat_template`.
- Compatible con `text-generation-inference` y endpoints compatibles segun los tags del Hub.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- **Chat conversacional en kirguis en dispositivos con poca memoria**: con solo 121M de parametros y 0,2 GB de repo, el modelo puede ejecutarse en CPU o GPUs de gama baja para asistentes conversacionales basicos en kirguis.
- **Prototipado rapido de aplicaciones en kirguis**: util para validar pipelines de generacion de texto en ese idioma antes de escalar a modelos mayores, gracias a su bajo coste de inferencia.
- **Generacion de texto en entornos embebidos o edge**: el reducido footprint permite integrarlo en aplicaciones locales con recursos restringidos donde no cabe un modelo de varios miles de millones de parametros.
- **Investigacion sobre trimming de vocabulario**: sirve como caso de estudio reproducible para evaluar el impacto de reducir el vocabulario en el rendimiento de modelos pequenos para idiomas de bajos recursos.
- **Sistemas de respuesta corta y autocompletado en kirguis**: adecuado para tareas de generacion breve (respuestas, sugerencias, resumenes cortos) en un unico idioma.
- **Evaluacion comparativa de modelos ligeros**: referencia para comparar el rendimiento de un modelo podado frente al Gemma 3 270M original en tareas en kirguis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo "deberia rendir de forma similar al original" con 32.768 tokens, pero no aporta metricas numericas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 121M de parametros en float32 serian aproximadamente 0,5 GB; en float16/bfloat16 alrededor de 0,25 GB; en cuantizacion de 8 bits aproximadamente 0,12-0,15 GB (estimacion a partir del numero de parametros, no confirmada en la model card).
- **GPU recomendadas**: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- **Cabe en consumer GPU**: si, en practicamente cualquier GPU consumer e incluso en CPU y dispositivos edge.
- **Opciones de despliegue**: `transformers` (documentado en la model card), `text-generation-inference` (tag del Hub) y endpoints compatibles; no se documentan soportes especificos para vLLM, llama.cpp u Ollama en la informacion disponible.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-kir-32768 | 121.297.536 | 32.768 | no disponible | Gemma | Podado para kirguis |
| google/gemma-3-270m-it | 268.098.176 | 262.144 | no disponible | Gemma | Modelo base, multilingue |
| Otros modelos podados para idiomas de bajos recursos | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas comparables en la informacion |

## Limitaciones y advertencias

- **Rendimiento degradado en otros idiomas**: la model card advierte explicitamente de que los tokens no comunes en kirguis fueron eliminados, por lo que el modelo puede no funcionar bien fuera de ese idioma.
- **Riesgo de alucinacion**: al derivar de un modelo de solo 270M de parametros, la probabilidad de respuestas incorrectas o inventadas es alta, especialmente en tareas de razonamiento o conocimiento factual.
- **Capacidad limitada por tamano**: 121M de parametros implican una capacidad de razonamiento, codigo y matematicas muy restringida.
- **Longitud de contexto no documentada**: no se especifica la ventana de contexto en la informacion disponible.
- **Licencia**: el uso esta sujeto a los Gemma Terms of Use; es necesario revisar sus condiciones para uso comercial. El modelo no esta afiliado ni respaldado por Google.
- **Sesgos**: no se documentan sesgos especificos, pero al heredar el comportamiento del modelo base y entrenarse/minarse sobre datos web, puede arrastrar sesgos presentes en esos datos.
- **Datos de evaluacion ausentes**: no hay benchmarks publicados que confirmen el rendimiento real tras el trimming.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/alphaedge-ai/gemma-3-270m-it-kir-32768)
- [Modelo base: google/gemma-3-270m-it](https://huggingface.co/google/gemma-3-270m-it)
- [Dataset: lbourdois/fineweb-2-trimming](https://huggingface.co/datasets/lbourdois/fineweb-2-trimming)
- [Blog: Introduction to Trimming](https://huggingface.co/blog/lbourdois/introduction-to-trimming)
- [Paper: Gemma 3 Technical Report (arXiv:2503.19786)](https://arxiv.org/abs/2503.19786)
- [Gemma Terms of Use](https://ai.google.dev/gemma/terms)
