# akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v5

## Resumen

Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v5 es una variante editada del modelo multimodal Qwen4-35B-A3B-FP8 de Alibaba Qwen, publicada por el usuario akkikiki. No se trata de un fine-tuning: es una edición de pesos en forma cerrada y sin entrenamiento (closed-form LCMV weight edit) aplicada a dos tensores concretos, la capa de salida (`lm_head`) y la proyección de salida de atención de la capa 37 (`model.language_model.layers.37.linear_attn.out_proj`). El objetivo es corregir un problema de fuga lingüística: el modelo base, cuando responde en japonés, intercala con frecuencia caracteres y palabras en chino, inglés, coreano y otros idiomas.

La arquitectura subyacente es un transformer MoE (etiqueta `qwen4_moe`) con capacidades de imagen-texto (`image-text-to-text`), y el checkpoint pesa 60,2 GB con 56.823.261.843 parámetros totales según safetensors. La edición se aplica en BF16 sobre tensores que en el checkpoint FP8 quedan excluidos de la cuantización (`modules_to_not_convert`), por lo que los bytes editados son idénticos a los de la versión BF16 y no se alteran las escalas de cuantización. El modelo carga y ejecuta la decodificación especulativa MTP igual que el base.

La relevancia actual es doble: por un lado, documenta una técnica de steering de pesos sin entrenamiento que reduce drásticamente la contaminación lingüística (del 58,3% al 3,5% de respuestas con chino en el conjunto de preguntas en japonés); por otro, muestra cómo aplicar estas ediciones sobre checkpoints FP8 sin degradar el formato. Es un caso práctico de control de idioma en producción multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (etiqueta `qwen4_moe`), con MTP para decodificación especulativa |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre indica 3B activos; el dato exacto no figura en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (checkpoint publicado); tensores editados en BF16 dentro de `modules_to_not_convert` |
| Idiomas soportados | ja, zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) y capacidad multimodal de imagen a texto. La variante v5 no introduce entrenamiento: parte de la revision `4d35041f` de Qwen/Qwen4-35B-A3B-FP8 y aplica una edición de pesos LCMV (linearly constrained minimum variance) en forma cerrada sobre la capa de salida y la proyección de salida de atención de la capa 37. Esta técnica de weight editing busca proyectar las representaciones para suprimir direcciones asociadas a la generación de tokens en idiomas no deseados, manteniendo las direcciones del japonés.

La edición se construye a partir de conjuntos de preguntas en japonés y se valida sobre conjuntos no usados durante la construcción ("unused"), lo que aporta una medida de generalización. En el checkpoint FP8, ambos tensores editados están en `modules_to_not_convert` y se almacenan en BF16 sin tensores de escala, de modo que la edición se escribe byte a byte idéntica a la versión BF16. No se realizó RLHF, DPO ni fine-tuning; la innovación es puramente de intervención sobre pesos. El modelo conserva la decodificación especulativa MTP del base.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), con cierre correcto de las mismas en el 99,9% de las respuestas evaluadas.
- Procesamiento de imagen y texto (`image-text-to-text`), heredado del modelo base.
- Respuestas en japonés con supresión activa de fugas a chino, inglés, coreano y otros idiomas.
- Conservación del chino y el inglés cuando son intencionados (traducciones, citas, nombres, cadenas de código): 83,3% de acierto en chino intencionado y 92,5% en inglés intencionado.
- Soporte multilingüe declarado: japonés, chino e inglés.
- Capacidad de decodificación especulativa MTP para acelerar la inferencia.
- No se documenta en la información disponible soporte explícito de tool calling ni de agentes multi-paso; debe verificarse contra el modelo base.

## Casos de uso

- Atención al cliente en japonés: el modelo mantiene respuestas íntegramente en japonés (solo 3,5% de respuestas con chino frente al 58,3% del base), lo que evita mezclas de idioma en conversaciones con usuarios japoneses.
- Generación de contenido editorial en japonés: artículos, fichas de producto y textos de marketing donde la presencia de caracteres chinos simplificados (0,0% en v5) o palabras en inglés sueltas (18,2%) resulta inaceptable.
- Traducción y localización: conserva el chino intencionado en el 83,3% de los casos, útil para pipelines que alternan instrucciones en japonés con salidas en chino.
- Asistentes con entrada de imagen: al heredar `image-text-to-text`, puede describir o responder sobre imágenes en japonés sin fugas lingüísticas.
- Evaluación de técnicas de steering: sirve como referencia reproducible para investigadores que estudian edición de pesos sin entrenamiento sobre checkpoints FP8.
- Despliegue en infraestructura FP8: al no tocar las escalas de cuantización, se integra en stacks que ya sirven el modelo base en FP8 con transformers.
- Moderación de idioma en foros o chats: reduce palabras sueltas en otros idiomas al 2,6%, lo que simplifica los filtros posteriores.

## Benchmarks y rendimiento

Resultados de la model card, evaluados en BF16 con temperatura 0,8, top_p 0,95, thinking effort low, semillas 7 y 8 y hasta 10.240 tokens nuevos. La columna v5 corresponde a esta release.

| Metrica | Base BF16 | v4 BF16 | v5 BF16 |
|---|---|---|---|
| Respuestas en japones con chino (100x2, juez LLM) | 58,3% | 7,0% | 3,5% |
| Preguntas de entidades no usadas (50x2): chino | 54,0% | 7,0% | 4,0% |
| Preguntas generales no usadas (50x2): chino | 81,8% | 17,2% | 9,2% |
| Prompts en ingles pidiendo respuesta en japones (80x2): chino | 71,2% | 11,3% | 10,1% |
| Caracteres chinos simplificados no JIS X 0213 (4 conjuntos) | 46,4% | 0,9% | 0,0% |
| Palabras sueltas en ingles en respuestas japonesas | 68,7% | 20,1% | 18,2% |
| Hangul suelto | 4,2% | 0,4% | 0,2% |
| Espanol/portugues suelto | 2,4% | 0,4% | 1,3% |
| Otras lenguas sueltas | 12,6% | 6,3% | 2,6% |
| Chino intencionado conservado (54x2) | 92,6% | 89,8% | 83,3% |
| Ingles intencionado conservado (40x2) | no disponible | 95,0% | 92,5% |
| Precision factual en las 100 preguntas japonesas | 93,0% | 94,5% | 92,5% |
| Fluidez japonesa (1 a 5, juez LLM) | no disponible | 3,73 | 3,68 |
| Respuestas con particulas repetidas | no disponible | 8,6% | 7,0% |
| Cambio de NLL en ingles vs base | no disponible | +0,001 | +0,001 |
| Cambio de NLL en japones vs base | no disponible | -0,007 | -0,009 |
| Etiqueta think cerrada / respuesta terminada / degenerada | 100,0% / 99,0% / 1,2% | 99,7% / 99,1% / 1,5% | 99,9% / 99,3% / 0,9% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 60,2 GB en FP8; se necesita al menos esa cifra más overhead de activaciones y KV cache, por lo que una GPU de 80 GB es el mínimo práctico para el checkpoint FP8 completo.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para el checkpoint FP8; para cuantizaciones adicionales (no publicadas) podrían usarse GPUs de 48 GB o 24 GB, pero no hay datos al respecto.
- Cabe en GPU de consumo: no en el formato FP8 publicado; requiere cuantización posterior a 4 bits no documentada en la información disponible.
- Opciones de despliegue: transformers (librería declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles. Se menciona que la decodificación especulativa MTP funciona igual que en el modelo base, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v5 | 56.823.261.843 | no disponible | apache-2.0 | Edicion de pesos para evitar fugas de idioma en japones |
| Qwen4-35B-A3B-FP8 (base) | 56.823.261.843 | no disponible | apache-2.0 | Modelo multimodal MoE sin edicion |
| Qwen4-35B-A3B-ja-no-foreign-leak-v5 (BF16) | no disponible | no disponible | apache-2.0 | Misma edicion en BF16 |
| Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4 | no disponible | no disponible | apache-2.0 | Version anterior con mas fugas de chino |

Las alternativas comparables directas son las versiones previas del mismo autor (v1 a v4) y el modelo base. No se dispone de datos de benchmarks estandar para comparar con modelos de otros desarrolladores.

## Limitaciones y advertencias

- La evaluacion de v5 se realizo en BF16; el checkpoint FP8 aplica las mismas ediciones BF16 sobre tensores en `modules_to_not_convert`, pero no se ha medido el rendimiento del checkpoint FP8 de forma independiente.
- El chino intencionado conservado baja del 92,6% (base) al 83,3% (v5): la edicion suprime parte del chino legítimo en traducciones, citas y nombres.
- El ingles intencionado conservado baja del 95,0% (v4) al 92,5% (v5).
- El espanol/portugues suelto sube del 0,4% (v4) al 1,3% (v5), aunque sigue por debajo del base (2,4%).
- La fluidez japonesa baja ligeramente de 3,73 (v4) a 3,68 (v5) y la precision factual de 94,5% a 92,5%.
- Persiste un 7,0% de respuestas con particulas repetidas y un 0,9% de respuestas degeneradas.
- La edicion esta disenada para japones; no hay garantias sobre otros idiomas distintos de ja, zh y en.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; la precision factual medida es de 92,5% en el conjunto de 100 preguntas japonesas.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B-FP8.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Version BF16 de esta release: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v5
- Version v4 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4
- Version v4 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v4
- Version v3 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3
- Version v3 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v3
- Version v2 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2
- Version v2 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2
- Version v1 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
- Version v1 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
