# aimlapi/NemoChonk-Nano-95B-A7B-Uncensored-GGUF

## Resumen

NemoChonk Nano 95B A7B Uncensored GGUF es una version cuantizada en formato GGUF del modelo Mistral 5 Nano Preview de Mistral AI, publicada por el usuario aimlapi en Hugging Face. Se trata de un modelo MoE (mixture of experts) de 95.200 millones de parametros totales con 6.700 millones activos por token, disenado para procesar texto e imagen con una ventana de contexto de hasta 1.048.576 tokens (1M). La variante Uncensored busca eliminar los mecanismos de rechazo del modelo base, orientandose a casos de uso donde se requiere menor filtrado de respuestas.

El modelo original pertenece a la familia Mistral 5 y se distribuye como preview bajo la licencia mistral-5-ecosystem-open-weight-license. Segun los datos de la model card, obtiene una puntuacion de 35,7 en el Artificial Analysis Intelligence Index v5.0.2, por encima de alternativas como Inkling 2 Small (30,7) o Qwen3.8-Flash-Next (28,2). La relevancia de esta publicacion radica en que ofrece pesos cuantizados para despliegue local o en infraestructura propia, aunque en el momento de la consulta el repositorio no contiene todavia los archivos GGUF definitivos ni metricas de rechazo o calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Mistral 5 |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | GGUF (niveles especificos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (cuantizado); pesos originales en safetensors en el repo de Mistral |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE): 95,2B parametros totales de los cuales 6,7B se activan por token, lo que reduce el coste computacional por inferencia en comparacion con un modelo denso del mismo tamano. La ventana de contexto alcanza 1.048.576 tokens y admite entrada multimodal de texto e imagen. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

La model card menciona que el modelo soporta un parametro `reasoning_effort` con valores `low`, `high` y `max`, lo que indica un modo de razonamiento configurable (equivalente a un thinking mode). Tambien se indica que Mistral recomienda su fork de vLLM para servirlo, con tokenizer, config y load format especificos de Mistral, ademas de parsers de razonamiento y tool calling. La variante Uncensored de aimlapi es un fine-tuning del modelo base orientado a reducir rechazos; no se detallan los datos ni el procedimiento de ese fine-tuning.

## Capacidades

- Generacion de texto en contexto de hasta 1M tokens.
- Procesamiento multimodal: entrada de texto e imagen.
- Razonamiento configurable mediante `reasoning_effort` (low, high, max).
- Soporte de tool calling / function calling, con parser especifico de Mistral en vLLM.
- Soporte de agentes y razonamiento multi-paso (indicado por el tool-call parser y el modo de razonamiento).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Variante Uncensored: orientada a reducir rechazos, aunque no se publican metricas de rechazo ni de calidad.

## Casos de uso

- Atencion al cliente automatizada: con 1M tokens de contexto, el modelo puede mantener conversaciones multi-turno muy largas o procesar historiales completos de tickets sin truncar, lo que resulta adecuado para soporte de nivel 2 con documentacion extensa adjunta.
- Generacion de codigo en produccion: el soporte de tool calling y de parsers de Mistral en vLLM permite integrarlo en pipelines de CI/CD para generacion de parches, revision de codigo o llamadas a herramientas externas.
- Analisis de documentos extensos: la ventana de 1M tokens permite resumir o consultar contratos, informes tecnicos o libros completos en una sola pasada, con entrada opcional de imagenes de graficos o paginas escaneadas.
- Agentes autonomos multi-paso: el modo de razonamiento configurable y el soporte de function calling lo hacen apto para agentes que planifican y ejecutan llamadas a APIs en varios pasos.
- Despliegue con requisitos de menor filtrado: la variante Uncensored se orienta a aplicaciones de investigacion o generacion creativa donde los rechazos del modelo base resultan problematicos, siempre que se cumpla la licencia.
- Evaluacion comparativa en infraestructura propia: al ofrecerse en GGUF, permite ejecutar el modelo en entornos con GPU consumer o servidores modestos para benchmarking y prototipado antes de pasar a la API gestionada.
- Procesamiento de imagenes con texto asociado: la entrada multimodal permite tareas de descripcion, extraccion de informacion o QA sobre imagenes combinadas con contexto textual largo.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son del modelo base (no del fine-tuning Uncensored) y provienen de Mistral, sin reevaluacion por parte de aimlapi:

| Modelo | Parametros total / activo | Artificial Analysis Intelligence Index v5.0.2 |
|---|---|---|
| Mistral 5 Nano Preview (Max) | 95,2B / 6,7B | 35,7 |
| Inkling 2 Small | 594B / 17B | 30,7 |
| Qwen3.8-Flash-Next | 125B / 6B | 28,2 |
| Qwen4 35B A3B (xhigh) | 35B / 3B | 24,7 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para los pesos originales, Mistral recomienda una H100 o H200. Con cuantizacion GGUF, el requisito depende del nivel de cuantizacion, que no se detalla en la informacion proporcionada.
- GPU recomendadas: H100 o H200 para los pesos originales segun la model card; para GGUF, no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible; depende del nivel de cuantizacion GGUF publicado.
- Opciones de despliegue: fork de vLLM de Mistral (recomendado para los pesos originales), con `--tokenizer-mode mistral --config-format mistral --load-format mistral --reasoning-parser mistral --tool-call-parser mistral --enable-auto-tool-choice --max-model-len 1048576`. Para GGUF, no se indica el runtime recomendado en la informacion disponible.
- Latencia y throughput: no disponibles.
- Parametros de muestreo recomendados: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`.

## Comparativa con modelos similares

| Modelo | Parametros total / activo | Contexto | Indice AA v5.0.2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B (Mistral 5 Nano) | 95,2B / 6,7B | 1M | 35,7 (base, Max) | mistral-5-ecosystem-open-weight-license | Pesos originales en Mistral; GGUF Uncensored en aimlapi (en subida) |
| Inkling 2 Small | 594B / 17B | no disponible | 30,7 | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | 28,2 | no disponible | no disponible |
| Qwen4 35B A3B | 35B / 3B | no disponible | 24,7 | no disponible | no disponible |

Los datos de contexto, licencia y disponibilidad de los modelos comparables no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- La variante Uncensored elimina o reduce los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado, sesgado o peligroso; no se han publicado metricas de rechazo ni de calidad para esta variante.
- Riesgo de alucinacion: no se dispone de evaluaciones especificas de factualidad para el modelo base ni para el fine-tuning.
- Idiomas soportados: no disponibles en la informacion proporcionada, por lo que no se puede garantizar el rendimiento en castellano u otros idiomas.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y puede imponer condiciones para uso comercial; debe revisarse el texto completo antes de desplegar en produccion.
- Estado del repositorio: en el momento de la consulta los archivos GGUF estan "en subida" y las metricas de rechazo y calidad "llegaran con ellos"; el repositorio registra 0 descargas y 2 likes.
- El modelo base es una version preview de Mistral, lo que implica que puede cambiar y que no se garantiza su estabilidad a largo plazo.
- No se detallan los niveles de cuantizacion disponibles ni el runtime recomendado para GGUF, lo que dificulta planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimlapi/NemoChonk-Nano-95B-A7B-Uncensored-GGUF
- Pesos originales (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Modelo en AI/ML API: https://aimlapi.com/models/mistralai-mistral-5-nano
- Catalogo Uncensored de AI/ML API: https://aimlapi.com/uncensored-ai
- API de AI/ML API: https://aimlapi.com/models
- Discord: https://discord.gg/pnv9K7D3Dg
