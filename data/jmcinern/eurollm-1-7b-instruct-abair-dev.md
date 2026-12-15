# jmcinern/EuroLLM-1.7B-Instruct-abair-dev

## Resumen

`jmcinern/EuroLLM-1.7B-Instruct-abair-dev` es un espejo (mirror) sin modificaciones del modelo `utter-project/EuroLLM-1.7B-Instruct`, publicado bajo licencia Apache 2.0 y alojado en Hugging Face por el usuario `jmcinern`. Su proposito declarado en la model card es servir como copia de referencia para despliegues de desarrollo y staging del proyecto ABAIR sin consumir cuota de tokens en el repositorio upstream.

El modelo subyacente es un transformer decoder-only de 1.656.850.432 parametros (aproximadamente 1,7 mil millones), disenado por el proyecto EuroLLM para generacion de texto y conversacion instructiva, con soporte declarado de ingles (`en`) y gaélico irlandes (`ga`). Al tratarse de un espejo fiel, sus capacidades tecnicas, arquitectura y rendimiento son identicos a los del modelo original; este repositorio no anade fine-tuning ni cambios en los pesos.

Su relevancia practica es de infraestructura: permite a equipos que trabajan con lenguas minoritarias europeas (en este caso, gaélico irlandes) disponer de un punto de descarga estable y trazable del checkpoint instructivo de 1,7B, con pesos en formato safetensors y arquitectura compatible con llama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tipo Llama, segun el tag `llama` del Hub) |
| Parametros totales | 1.656.850.432 (~1,7B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos se distribuyen en safetensors en precision completa (repo de 3,3 GB) |
| Idiomas soportados | Ingles (`en`) y gaélico irlandes (`ga`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio es un espejo sin modificaciones de `utter-project/EuroLLM-1.7B-Instruct`, por lo que la arquitectura corresponde a la del modelo upstream: un transformer decoder-only de 1,7B de parametros, etiquetado en el Hub con la arquitectura `llama`. No se dispone en la informacion proporcionada de detalles sobre numero de capas, dimensiones ocultas, cabezas de atencion ni mecanismos de atencion concretos.

Tampoco se documentan en este repositorio los datos de entrenamiento del modelo original: no hay informacion disponible sobre el volumen de tokens, la composicion del dataset, ni sobre si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. La unica indicacion sobre el proceso de ajuste es el sufijo `-Instruct` en el nombre del modelo base, que implica una fase de instruccion posterior al preentrenamiento. Para obtener estos detalles seria necesario consultar la model card del repositorio upstream `utter-project/EuroLLM-1.7B-Instruct`.

## Capacidades

- Generacion de texto en ingles y gaélico irlandes, con formato instructivo (pares instruccion-respuesta).
- Conversacion multi-turno en modo chat, segun la naturaleza `-Instruct` del checkpoint.
- Razonamiento basico y respuesta a preguntas, limitado por el tamano de 1,7B de parametros.
- Generacion de codigo y matematicas: no disponible de forma explicita en la informacion proporcionada; cabe esperar capacidades limitadas por el tamano del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a los idiomas declarados (`en`, `ga`); no se declara soporte de castellano ni de otras lenguas europeas en este repositorio.
- Capacidades especiales (vision, audio, modo de razonamiento extendido): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de staging para el proyecto ABAIR: el repositorio existe precisamente para servir como copia de desarrollo sin consumir cuota del upstream; se usaria como checkpoint de referencia en entornos de prueba de TTS/ASR o pipelines de lengua irlandesa.
- Generacion de texto en gaélico irlandes: el modelo cubre `ga` de forma declarada, lo que lo hace util para tareas de redaccion, resumen o respuesta a preguntas en esa lengua, un caso poco cubierto por modelos generalistas.
- Prototipado de asistentes conversacionales bilingues ingles-irlandes: con 1,7B de parametros puede ejecutarse en una unica GPU consumer para validar flujos de chat multi-turno antes de escalar a modelos mayores.
- Fine-tuning ligero sobre datos propios: al estar bajo Apache 2.0 y en safetensors, es viable aplicar LoRA o QLoRA para adaptar el modelo a dominios especificos (administracion publica, educacion en irlandes) sin restricciones de licencia.
- Evaluacion comparativa de modelos pequenos: sirve como baseline de 1,7B en pruebas de calidad linguistica frente a otros modelos europeos de tamano similar.
- Generacion aumentada por recuperacion (RAG) en entornos con recursos limitados: su tamano permite desplegarlo junto a un indice vectorial en una sola maquina, aunque la longitud de contexto no esta documentada en este repositorio y habria que verificarla en el upstream.
- Entornos de CI/CD para validacion de prompts: al ser un espejo fijo y trazable, puede fijarse por revision para tests de regresion de prompts sin depender de cambios en el repositorio original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio es un espejo minimo que remite a la documentacion del modelo upstream; no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB segun longitud de contexto y batch.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 2 GB de pesos.
- VRAM estimada con cuantizacion de 4 bits: alrededor de 1 GB de pesos, aunque la cuantizacion no viene incluida en el repositorio y habria que generarla.
- GPU recomendadas: cualquier GPU consumer moderna con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; en datacenter, A100, H100 o L4 lo ejecutan con holgura y permiten mayor throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6 GB o mas en fp16, y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: al estar en safetensors con arquitectura tipo Llama, es compatible con vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama (mediante importacion de GGUF) y Transformers de Hugging Face. La cuantizacion a GGUF no esta publicada en este repositorio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; para un modelo de 1,7B en una RTX 4090 cabe esperar decenas de tokens por segundo, pero no hay mediciones publicadas en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jmcinern/EuroLLM-1.7B-Instruct-abair-dev` (este) | 1,7B | no disponible | en, ga | Apache 2.0 | Hugging Face (espejo) |
| `utter-project/EuroLLM-1.7B-Instruct` (upstream) | 1,7B | no disponible en esta ficha | en, ga y otras lenguas europeas segun upstream | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1,2B | 128K (segun documentacion publica de Meta) | multilingue | Llama 3.2 Community License | Hugging Face / Meta |
| Qwen2.5 1.5B Instruct | 1,5B | 32K (segun documentacion publica de Alibaba) | multilingue | Apache 2.0 | Hugging Face |

Nota: los datos de contexto y licencia de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; se incluyen solo como referencia orientativa. La comparativa de rendimiento no esta disponible porque no hay benchmarks publicados en este repositorio.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: cualquier limitacion del modelo upstream aplica integramente; no hay mejoras ni ajustes propios.
- Tamano de 1,7B: capacidad de razonamiento, matematicas y codigo limitada en comparacion con modelos de 7B o superiores; riesgo de alucinacion notable en tareas factuales.
- Cobertura linguistica restringida a `en` y `ga` en la declaracion del repositorio; no se declara soporte de castellano, por lo que su uso en espanol no esta garantizado.
- Longitud de contexto no documentada en este repositorio; debe consultarse el modelo upstream antes de disenar aplicaciones con prompts largos.
- La licencia Apache 2.0 permite uso comercial sin restricciones relevantes, pero se recomienda conservar la atribucion al proyecto EuroLLM y al upstream.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa de este espejo concreto.
- No se publican cuantizaciones GGUF ni versiones optimizadas en este repositorio; quien necesite despliegue ligero debera generarlas.
- El nombre del repositorio sugiere un uso interno de ABAIR para desarrollo; no hay garantia de mantenimiento continuo ni de sincronizacion con el upstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jmcinern/EuroLLM-1.7B-Instruct-abair-dev
- Modelo base (upstream): https://huggingface.co/utter-project/EuroLLM-1.7B-Instruct
- Proyecto EuroLLM (organizacion en Hugging Face): https://huggingface.co/utter-project
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
