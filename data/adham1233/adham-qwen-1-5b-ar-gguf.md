# adham1233/adham-qwen-1.5b-ar-GGUF

## Resumen

adham-qwen-1.5b-ar-GGUF es un modelo de lenguaje conversacional derivado de Qwen2.5-1.5B-Instruct, afinado y convertido a formato GGUF por el usuario adham1233 mediante Unsloth. El sufijo "ar" del identificador sugiere un ajuste orientado al arabe, aunque la model card no documenta el conjunto de datos ni el procedimiento de entrenamiento empleado. El modelo cuenta con 1.543.714.304 parametros totales y se distribuye en cuantizaciones Q8_0 y F16, con un repositorio de 7,4 GB.

Su relevancia practica radica en que empaqueta un modelo pequeno (1,5B) en GGUF listo para llama.cpp y Ollama, lo que permite ejecucion local en hardware modesto. Al estar construido sobre Qwen2.5, hereda la arquitectura transformer de Qwen y su tokenizador, pero no se ha publicado informacion sobre la licencia, los idiomas efectivamente soportados tras el ajuste ni los resultados de evaluacion.

El modelo esta pensado para despliegue en entornos con recursos limitados y para experimentacion rapida con llama-cli o llama-mtmd-cli, incluyendo un Modelfile de Ollama incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, F16 |
| Idiomas soportados | no disponibles (el identificador sugiere arabe) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso de 1,5 mil millones de parametros desarrollado por Alibaba. Sobre esa base, el autor realizo un ajuste fino y la conversion a GGUF con Unsloth, una libreria de entrenamiento optimizada que acelera el fine-tuning de modelos LLM. La model card indica que el entrenamiento fue "2x faster with Unsloth", pero no detalla el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, arquitectura hibrida, etc.). La unica informacion operativa es el formato de uso: llama-cli o llama-mtmd-cli con el flag --jinja para plantillas de chat, y la inclusion de un Modelfile para Ollama.

## Capacidades

- Generacion de texto conversacional en modo chat, con soporte de plantillas Jinja.
- Razonamiento y respuesta a instrucciones heredados de Qwen2.5-1.5B-Instruct.
- Generacion de codigo y matematicas basicas (capacidades de la base Qwen2.5, no verificadas tras el ajuste).
- Soporte de tool calling / function calling: no confirmado en la model card; depende de la plantilla Jinja y de la base.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles; el sufijo "ar" sugiere enfasis en arabe, pero no se especifica.
- Capacidades especiales (vision, audio, modo thinking): no disponibles. El uso de llama-mtmd-cli es generico y no implica vision en este modelo.

## Casos de uso

- Despliegue local en portatiles y equipos de escritorio: al estar en GGUF con cuantizacion Q8_0, el modelo puede ejecutarse con llama.cpp u Ollama en CPU o en GPU consumer, sin necesidad de infraestructura en la nube.
- Prototipado de asistentes conversacionales en arabe: el identificador sugiere un ajuste para arabe; seria adecuado para experimentar con chatbots de bajo coste, siempre que se valide la calidad del ajuste.
- Integracion en aplicaciones con Ollama: el Modelfile incluido permite levantar el modelo con `ollama run` y exponerlo como endpoint local para pruebas de integracion.
- Generacion de texto en entornos con restricciones de memoria: con 1,5B de parametros y cuantizacion Q8_0, el modelo cabe en GPUs de 4-8 GB de VRAM, lo que lo hace util para demos y pruebas de concepto.
- Filtrado y clasificacion de texto en pipelines ligeros: un modelo de 1,5B puede usarse para tareas de etiquetado o resumen rapido en lotes, aunque sin datos de benchmark no se puede garantizar su precision.
- Educacion y experimentacion con fine-tuning: al estar construido con Unsloth y publicado en GGUF, sirve como ejemplo reproducible de ajuste y conversion de un modelo Qwen2.5 pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en Q8_0 (1,5B parametros a ~8 bits) y ~3,1 GB en F16, mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3050, RTX 4060, RTX 4090, A100 o H100 son validas, aunque las de gama alta estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4-8 GB de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli), Ollama (Modelfile incluido), y potencialmente vLLM o TGI si se convierte a safetensors, aunque no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adham-qwen-1.5b-ar-GGUF | 1,54B | no disponible | no disponible | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 (segun Qwen) | safetensors y GGUF oficiales |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | safetensors y GGUF |
| Gemma-2-2B-it | 2,6B | 8.192 tokens | Gemma Terms of Use | safetensors y GGUF |

La comparativa se basa en datos publicos de los modelos base; para el modelo de adham1233 no hay informacion de licencia ni de contexto, por lo que la comparacion es parcial.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; habria que contactar con el autor o verificar la licencia heredada de Qwen2.5.
- Sin datos de evaluacion: no hay benchmarks que confirmen la calidad del ajuste ni si el rendimiento en arabe es superior al de la base.
- Riesgo de alucinacion: inherente a modelos de 1,5B; la ventana de contexto pequena (no documentada) limita el razonamiento multi-paso.
- Idiomas no documentados: el sufijo "ar" sugiere arabe, pero no se especifica si el ajuste degrada el rendimiento en otros idiomas.
- Modelo con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- La model card no documenta el dataset de entrenamiento, lo que impide evaluar sesgos o riesgos de contaminacion.
- El repositorio ocupa 7,4 GB, lo que sugiere que incluye multiples cuantizaciones o archivos auxiliares; conviene revisar los archivos antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/adham1233/adham-qwen-1.5b-ar-GGUF
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Qwen2.5-1.5B-Instruct (modelo base, referencia): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- llama.cpp (repositorio): https://github.com/ggerganov/llama.cpp
