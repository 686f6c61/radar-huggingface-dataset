# alphaedge-ai/gemma-3-1b-it-aze-32768

## Resumen

`gemma-3-1b-it-aze-32768` es una variante "trimmed" (podada en vocabulario) de `google/gemma-3-1b-it`, publicada por el usuario `alphaedge-ai`. El modelo parte del checkpoint instructivo de 1B parametros de la familia Gemma 3 de Google y reduce su vocabulario de 262.144 a 32.768 tokens mediante la tecnica de trimming descrita por Hugging Face, con el objetivo de especializarlo para el idioma azerbaiyano (`az`).

La poda elimina los tokens poco frecuentes en azerbaiyano, lo que reduce el tamano del modelo un 26,43% (de 999.885.952 a 735.644.800 parametros) y disminuye la huella de memoria, especialmente en la matriz de embeddings y en la cabeza de salida. El resultado es un modelo conversacional de ~736M de parametros, con licencia Gemma, pensado para despliegues ligeros en azerbaiyano donde el ahorro de memoria y el vocabulario reducido compensan la perdida de cobertura multilingue.

Es relevante porque ilustra una tecnica practica de especializacion linguistica de sub-1B sin reentrenamiento completo: se mantiene el comportamiento del modelo base en el idioma objetivo a cambio de degradar el resto de idiomas. El repo ocupa 1,5 GB y esta en formato `safetensors` para `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`), derivado de Gemma 3 1B |
| Parametros totales | 735.644.800 (frente a 999.885.952 del original) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (Gemma 3 1B base soporta hasta 32K, pero no se confirma para esta variante) |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; compatible con cuantizacion posterior via `transformers`/`bitsandbytes`/GGUF, no confirmado por el autor) |
| Idiomas soportados | azerbaiyano (`az`) como idioma objetivo; el resto de idiomas puede degradarse por la poda de vocabulario |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | `safetensors` (libreria `transformers`) |

Datos adicionales del Hub: tamano del repo 1,5 GB, 41 descargas, 0 likes, pipeline `text-generation`, tags `trimmed`, `conversational`, `endpoints_compatible`, `text-generation-inference`.

## Arquitectura y entrenamiento

La arquitectura es la de `gemma3_text`, el backbone de texto decoder-only de Gemma 3 en su variante de 1B parametros. No se ha reentrenado el modelo: la modificacion consiste en una reduccion del vocabulario (trimming) de 262.144 a 32.768 tokens, lo que supone una reduccion del 87,50% en el tamano del vocabulario y del 26,43% en el numero total de parametros. Al recortar el vocabulario se eliminan filas de la matriz de embeddings y de la proyeccion de salida (lm_head), que son las componentes que mas pesan en un modelo de este tamano.

La seleccion de tokens se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientado al azerbaiyano, para determinar que tokens del vocabulario original son relevantes en ese idioma y cuales pueden descartarse. No se proporciona informacion sobre datos de entrenamiento adicionales, RLHF/DPO ni ajuste fino posterior; el modelo hereda el ajuste instructivo del checkpoint `google/gemma-3-1b-it`. La model card cita el informe tecnico de Gemma 3 (arXiv:2503.19786) y el blog de Hugging Face sobre trimming.

## Capacidades

- Generacion de texto conversacional en azerbaiyano, con plantilla de chat (`apply_chat_template`) heredada de Gemma 3 IT.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 1B parametros y por la poda de vocabulario.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base, aunque potencialmente degradadas por la reduccion de vocabulario fuera del azerbaiyano.
- Capacidades multilingues: reducidas; el autor advierte explicitamente de que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens poco usados en el idioma seleccionado.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible. El tag `gemma3_text` indica que es la parte de texto; no se declara vision.

## Casos de uso

- Asistentes conversacionales en azerbaiyano en entornos con memoria limitada: el modelo ocupa ~736M parametros y un vocabulario de 32.768 tokens, lo que reduce el coste de embeddings y permite desplegarlo en GPUs de gama media o incluso en CPU con cuantizacion.
- Clasificacion y etiquetado de texto en azerbaiyano: generacion de resumenes cortos, extraccion de entidades o reformulacion de consultas en pipelines de procesamiento de lenguaje natural para ese idioma.
- Traduccion asistida azerbaiyano-ingles en flujos internos: util como modelo ligero de apoyo, aunque la calidad fuera del azerbaiyano puede degradarse por la poda.
- Generacion de respuestas en bots de atencion al cliente para mercados de habla azerbaiyana, aprovechando la plantilla de chat y el ajuste instructivo heredado.
- Prototipado rapido de aplicaciones de IA generativa en azerbaiyano: el modelo cabe en `transformers` con `device_map="auto"` y es adecuado para pruebas de concepto y demos.
- Investigacion sobre trimming y especializacion linguistica: sirve como referencia reproducible para estudiar el impacto de reducir el vocabulario en modelos sub-1B y comparar con el modelo base.
- Despliegue en entornos con `text-generation-inference` y endpoints compatibles: el tag `endpoints_compatible` sugiere compatibilidad con infraestructura de inferencia gestionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas en azerbaiyano; solo aporta estadisticas de tamano y vocabulario.

## Requisitos de hardware

- VRAM estimada para inferencia en `float16`/`bfloat16`: aproximadamente 1,5-2 GB para los pesos (735M parametros) mas overhead de activaciones y cache KV; en `int8` alrededor de 1 GB; en `int4` por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; en servidor, A100, H100 o L4 funcionan sin problema, aunque el modelo esta sobredimensionado para esas GPUs.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM; tambien es viable en CPU con cuantizacion.
- Opciones de despliegue: `transformers` (soporte nativo segun la model card), `text-generation-inference` (tag `text-generation-inference`), endpoints compatibles; no se confirma soporte de `vLLM`, `llama.cpp` u `Ollama` en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-aze-32768` | 735.644.800 | 32.768 | no disponible | Gemma | Especializado en azerbaiyano via trimming |
| `google/gemma-3-1b-it` | 999.885.952 | 262.144 | no disponible en la informacion | Gemma | Modelo base, multilingue completo |
| Otras variantes trimmed de Gemma 3 1B | no disponible | no disponible | no disponible | Gemma | No se aportan datos de comparacion |

La comparativa directa mas relevante es con el modelo base `google/gemma-3-1b-it`: misma arquitectura y mismo ajuste instructivo, pero con un 26,43% menos de parametros y un vocabulario 87,50% menor, a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de vocabulario elimina tokens poco frecuentes en azerbaiyano; el rendimiento en otros idiomas puede degradarse de forma significativa, tal como advierte el autor.
- Riesgo de alucinacion inherente a un modelo de 1B parametros; no se han publicado evaluaciones que cuantifiquen este riesgo.
- Sesgos conocidos: no se documentan sesgos especificos en la model card; al derivar de Gemma 3, hereda los sesgos del modelo base.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial. El modelo no esta afiliado ni respaldado por Google.
- El modelo no ha sido reentrenado tras el trimming; no hay garantia de que el ajuste instructivo se mantenga intacto tras eliminar el 87,50% del vocabulario.
- No se confirma la longitud de contexto efectiva de esta variante; conviene validarla antes de usarla en produccion con contextos largos.
- El repositorio tiene muy poca traccion (41 descargas, 0 likes) y no hay evidencia de validacion externa ni de benchmarks publicados.
- No se confirma soporte de tool calling, agentes ni modos especiales; no asumir estas capacidades sin pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-aze-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
