# alphaedge-ai/gemma-3-270m-it-kir-16384

## Resumen

`alphaedge-ai/gemma-3-270m-it-kir-16384` es una version podada (trimmed) del modelo instructivo `google/gemma-3-270m-it`, optimizada para el idioma kirguis (codigo ISO `ky`) mediante reduccion del vocabulario. El proceso de trimming, descrito en el blog de Hugging Face sobre trimming, elimina los tokens poco frecuentes en kirguis y conserva unicamente los 16.384 tokens mas relevantes, lo que reduce el tamano del modelo un 58,67 % respecto al original.

El modelo pasa de 268.098.176 parametros a 110.811.776 parametros, y de un vocabulario de 262.144 tokens a 16.384 (una reduccion del 93,75 %). Esta pensado para despliegues con restricciones de memoria donde el kirguis sea el idioma principal, manteniendo un rendimiento cercano al modelo base en ese idioma a cambio de sacrificar cobertura multilingue.

Es relevante para desarrolladores que necesitan un modelo conversacional pequeno y ligero para kirguis, con una huella de memoria muy reducida y compatible con el ecosistema `transformers` y `text-generation-inference`. No obstante, al eliminar tokens de otros idiomas, su uso fuera del kirguis sera limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer decoder-only, `gemma3_text`) |
| Parametros totales | 110.811.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base es cuantizable, pero no se detallan formatos) |
| Idiomas soportados | kirguis (`ky`) |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de la familia Gemma 3, un transformer decoder-only. No se ha reentrenado desde cero: es una version podada del modelo instructivo `google/gemma-3-270m-it`, en la que se ha reducido el vocabulario de 262.144 a 16.384 tokens mediante la tecnica de trimming. Para seleccionar los tokens a conservar se utilizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

El proceso de trimming elimina las filas correspondientes a los tokens descartados en la matriz de embeddings de entrada y en la capa de proyeccion de salida (LM head), reduciendo el numero total de parametros. Segun la model card, el modelo podado deberia rendir de forma similar al original en kirguis, pero puede degradarse en otros idiomas porque se han eliminado tokens poco usados en el idioma objetivo. No se detallan datos sobre el entrenamiento original de Gemma 3 270M (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en kirguis (modelo `-it`, ajustado para instrucciones).
- Plantilla de chat soportada via `apply_chat_template` con roles `user`/assistant.
- Razonamiento basico y respuesta a instrucciones heredados del modelo base Gemma 3 270M.
- Soporte de generacion autoregresiva con `max_new_tokens` configurable.
- Compatible con `text-generation-inference` y `endpoints_compatible`.
- Capacidad multilingue muy limitada: el vocabulario se ha restringido a kirguis, por lo que otros idiomas pueden degradarse notablemente.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Chat conversacional en kirguis en entornos con poca memoria: el modelo ocupa aproximadamente 0,2 GB en el repositorio, lo que permite desplegarlo en dispositivos con recursos muy limitados manteniendo respuestas en kirguis.
- Generacion de texto en aplicaciones moviles o edge: con 110,8 M de parametros, cabe en GPUs de consumo y en CPUs, adecuado para asistentes locales en kirguis.
- Prototipado rapido de pipelines de NLP en kirguis: sirve como base ligera para pruebas de generacion de texto y evaluacion de prompts antes de escalar a modelos mayores.
- Fine-tuning especifico en kirguis: al tener un vocabulario reducido y un tamano pequeno, el ajuste fino es mas economico en computo y memoria que con el modelo original.
- Clasificacion o etiquetado asistido de textos en kirguis: mediante prompts de few-shot para tareas de extraccion o resumen en ese idioma.
- Despliegue con `text-generation-inference`: el tag `endpoints_compatible` facilita integrarlo en endpoints gestionados de Hugging Face o en infraestructura propia con TGI.
- Educacion e investigacion sobre trimming de vocabulario: el modelo sirve como ejemplo practico de reduccion de vocabulario y su impacto en el rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2-0,5 GB en precision completa (fp32/fp16) segun el tamano del repositorio (0,2 GB); menos aun con cuantizacion a 8 o 4 bits.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3090, GPUs de gama media y tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en dispositivos edge.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI); no se confirma soporte de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-kir-16384 | 110,8 M | 16.384 | no disponible | Gemma Terms of Use | Hugging Face |
| google/gemma-3-270m-it | 268,1 M | 262.144 | no disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos podados para kirguis | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base `google/gemma-3-270m-it`: el podado reduce parametros un 58,67 % y vocabulario un 93,75 %, a costa de cobertura multilingue. No se dispone de datos de benchmarks para comparar rendimiento numerico.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del kirguis: al eliminar tokens no kirguises del vocabulario, la generacion en otros idiomas puede ser deficiente.
- Riesgo de alucinacion: como modelo pequeno (110,8 M de parametros), la probabilidad de generar contenido incorrecto o incoherente es mayor que en modelos de mayor tamano.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; hereda los del modelo base Gemma 3.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial. El modelo no esta afiliado ni respaldado por Google.
- Longitud de contexto no especificada en la model card; conviene verificar la configuracion del modelo base antes de usarlo en produccion.
- No se documentan capacidades de tool calling, agentes ni vision; no asumir su disponibilidad.
- El modelo tiene pocas descargas (35) y 0 likes, lo que indica poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-kir-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
