# akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v3

## Resumen

Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v3 es una variante del modelo multimodal Qwen4-35B-A3B de Alibaba, publicada por el usuario akkikiki en Hugging Face. No se trata de un fine-tuning: el autor aplica una edicion de pesos sin entrenamiento (weight editing) sobre la capa de salida (`lm_head`) y sobre una capa de atencion tardia para corregir un fallo concreto del modelo base, la fuga de caracteres y palabras chinas en respuestas en japones. El modelo resultante se carga y ejecuta exactamente igual que el modelo base, sin cambios en el codigo de inferencia.

El problema que aborda es medible: segun la model card, en 100 preguntas en japones el modelo base produce un 38,9% de respuestas con caracteres han no pertenecientes a JIS X 0213 (simplificados chinos) y un 54,2% de respuestas con algun contenido chino segun un juez LLM. La version v3 reduce esas cifras al 1,1% y al 9,2% respectivamente en BF16, manteniendo la precision factual en el 86,5% y sin degradar la perplejidad en ingles (cambio de NLL de +0.000).

La relevancia es doble: por un lado demuestra que la edicion de pesos puede corregir sesgos linguisticos sin coste de entrenamiento; por otro, ofrece una receta reproducible para despliegues en produccion donde la mezcla de idiomas en respuestas japonesas es inaceptable. El modelo conserva la licencia Apache 2.0 del base y el pipeline image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), derivada de Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (56,8 mil millones, segun safetensors) |
| Parametros activos | no disponible (el nombre indica 3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal) y FP8 (repo hermano) |
| Idiomas soportados | japones (ja), chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B (revision `849378c8`), un transformer con mezcla de expertos y capacidad de entrada imagen-texto. Sobre esa base no se realiza ningun entrenamiento: la intervencion consiste en una edicion directa de pesos en la capa de salida (`lm_head`) y en una capa de atencion tardia, disenada para suprimir la probabilidad de tokens chinos cuando el contexto es japones, sin alterar la distribucion cuando el contexto es chino o ingles. El autor lo describe como "training-free weight edit" y lo publica en tres iteraciones (v1, v2, v3) mas una variante FP8.

La innovacion tecnica es precisamente la ausencia de fine-tuning: no hay RLHF, DPO ni SFT, y el modelo se carga con el mismo codigo que el base. La model card reporta que el cambio de NLL en respuestas inglesas de referencia es +0.000 y en japones limpias +0.021 (v3 BF16), lo que indica que la edicion preserva la calidad en esos idiomas. La evaluacion se realiza con un harness fijo: temperatura 0.8, top_p 0.95, 1.024 tokens nuevos, thinking effort low, semillas 7 y 8.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text heredado del base).
- Respuestas en japones sin mezcla de caracteres chinos simplificados (reduccion del 38,9% al 1,1% en BF16).
- Respuestas en chino correctas: 100% de prompts chinos respondidos en chino en v3 BF16 (frente a 97,5% del base en la primera semilla).
- Preservacion de chino intencionado (traducciones, citas, nombres, cadenas de codigo): 75,9% de acierto frente a 65,7% del base.
- Modo de razonamiento con etiquetas think, con cierre correcto del bloque en el 92,5% de los casos (BF16).
- Capacidad multilingue limitada a ja, zh y en segun la model card.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Capacidad de vision: heredada del pipeline image-text-to-text del base, sin detalles adicionales.

## Casos de uso

- Atencion al cliente en japones: el modelo evita insertar caracteres chinos simplificados en respuestas a usuarios japoneses, un fallo visible y embarazoso en produccion; la reduccion al 1,1% en BF16 lo hace viable para chatbots publicos.
- Traduccion y localizacion ja-zh: mantiene la calidad en chino intencionado (75,9% en tareas de traduccion, citas y nombres) mientras elimina la fuga no deseada, lo que lo hace adecuado para pipelines de localizacion bidireccional.
- Generacion de contenido editorial en japones: articulos, resumenes y fichas donde la mezcla de kanji simplificados chinos rompe la correccion ortografica; el modelo mantiene el 86,5% de precision factual en entidades locales japonesas.
- Asistentes de documentacion tecnica: al preservar el ingles sin degradacion de NLL (+0.000), puede redactar documentacion bilingue ja-en sin contaminacion cruzada.
- Procesamiento de imagenes con texto en japones: el pipeline image-text-to-text permite OCR y descripcion de capturas o documentos, con salida en japones limpio.
- Evaluacion de modelos y research: sirve como caso de estudio reproducible de edicion de pesos para corregir sesgos linguisticos, con harness y metricas publicadas para replicar.
- Despliegue en entornos con requisitos de licencia permisiva: Apache 2.0 permite uso comercial sin restricciones adicionales.

## Benchmarks y rendimiento

| Metrica | Base BF16 | v3 BF16 | Base FP8 | v3 FP8 | Baseline SFT (LoRA, FP8) |
|---|---|---|---|---|---|
| Respuestas ja con algun chino (juez LLM) ↓ | 54,2% | 9,2% | 57,8% | 9,9% | 2,0% |
| Respuestas ja con caracteres chinos no JIS ↓ | 38,9% | 1,1% | 37,2% | 0,5% | 2,0% |
| Respuestas ja solo con chino en caracteres compartidos ↓ | 16,8% | 8,1% | 21,1% | 9,3% | 0,0% |
| Precision factual en 100 preguntas ja ↑ | 88,0% | 86,5% | 84,5% | 84,0% | 39,5% (70,5% sin thinking) |
| Prompts zh respondidos en zh ↑ | 97,5% / 99,4% | 100,0% / 100,0% | 97,5% / 99,4% | 97,5% / 98,8% | — / 98,8% |
| Chino intencionado correcto ↑ | 65,7% | 75,9% | 72,2% | 75,9% | 57,4% |
| Cambio de NLL en ingles ↓ | — | +0.000 | — | +0.000 | +0.39 |
| Cambio de NLL en japones limpio ↓ | — | +0.021 | — | +0.019 | — |
| Cierre de etiquetas think ↑ | 93,5% | 92,5% | 91,5% | 91,0% | 49,5% |
| Respuestas degeneradas ↓ | 1,5% | 1,0% | 0,0% | 1,0% | 15% |

En prompts held-out (no usados para construir la edicion): preguntas de entidades japonesas nuevas, 11,6% con chino (base 44,2%); tareas generales ja, 21,6% (base 76,8%); prompts en ingles con instruccion "responde en japones", 19,1% (base 68,4%).

## Requisitos de hardware

- VRAM estimada: el repo pesa 113,7 GB en BF16; en FP8 se reduce aproximadamente a la mitad (~57 GB). No se dispone de cifras oficiales de consumo en inferencia.
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16; para FP8, H100, L40S o A100 80 GB.
- Consumer GPU: no cabe en RTX 4090 (24 GB) en BF16 ni FP8 sin cuantizacion adicional; requeriria GGUF de 4-8 bits no publicados en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada), endpoints_compatible segun tags; vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,8B | no disponible | Apache 2.0 | Hugging Face | Fuga de chino en japones: 54,2% |
| Qwen4-35B-A3B-steered v3 | 56,8B | no disponible | Apache 2.0 | Hugging Face | Fuga reducida al 9,2% |
| Baseline SFT (LoRA, FP8) | no disponible | no disponible | no disponible | Hugging Face | Fuga 2,0%, pero precision factual 39,5% y 15% de degeneracion |
| Qwen4-35B-A3B-FP8-steered v3 | 56,8B | no disponible | Apache 2.0 | Hugging Face | Variante cuantizada, fuga 9,9% |

## Limitaciones y advertencias

- El modelo sigue produciendo algun chino en japones: 9,2% de respuestas en BF16 y 9,9% en FP8 segun juez LLM; no es una solucion perfecta.
- La precision factual baja ligeramente respecto al base (86,5% frente a 88,0% en BF16), lo que puede afectar tareas que dependen de recall de entidades.
- El chino intencionado se conserva en el 75,9% de los casos, pero un 24,1% de tareas que requieren chino (traducciones, citas, nombres) pueden fallar.
- La edicion esta disenada para el par ja-zh; el comportamiento en otros idiomas no esta documentado.
- El cambio de NLL en japones limpio es de +0.021, una degradacion pequena pero no nula.
- Riesgo de alucinacion: no evaluado en la model card; el base es un modelo generativo y conserva ese riesgo.
- Sesgos: no documentados; el modelo hereda los del base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.
- La model card no especifica longitud de contexto, parametros activos ni datos de entrenamiento del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8 v3: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v3
- Version v2 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2
- Version v1 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- README en japones: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v3/blob/main/README_ja.md
