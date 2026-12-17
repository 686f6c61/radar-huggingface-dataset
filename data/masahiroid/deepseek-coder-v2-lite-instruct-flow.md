# masahiroid/DeepSeek-Coder-V2-Lite-Instruct-FLOW

## Resumen

DeepSeek-Coder-V2-Lite-Instruct-FLOW es un contenedor de modelo en formato `.gguf.flow` (FLOW-Boost) creado por Masahiro Nakatsugawa (AntenneFrance / n.p.minerva & Co.) a partir del modelo base `deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct` de DeepSeek. No se trata de un modelo entrenado desde cero, sino de un empaquetado optimizado para inferencia out-of-core con streaming desde SSD, pensado para ejecutar un modelo MoE de 16B parametros totales (2.4B activos) en equipos con 16 GB de RAM (Apple Silicon y Windows) manteniendo un uso de memoria acotado en torno a 2,5 GiB.

La propuesta tecnica combina desacoplamiento RAM-NVMe, reordenamiento de bytes en vuelo (byte-shuffle) y descompresion Zstandard, inspirado en el trabajo "LLM in a Flash" de Apple y en filtros sin perdida tipo Blosc o IBM ZipNN. El modelo se distribuye en cuantizacion 2-bit (denominada Pyrite) y requiere el runtime propietario FLOW Studio, con API compatible con OpenAI en `http://localhost:8080/v1`.

Su relevancia radica en demostrar una via practica para ejecutar modelos MoE cuantizados a 2 bits en hardware de consumo con memoria limitada, aunque con la contrapartida de depender de un runtime especifico y no ser directamente compatible con llama.cpp, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, heredada de DeepSeek-Coder-V2-Lite-Instruct |
| Parametros totales | 16B (heredados del modelo base) |
| Parametros activos | 2.4B (heredados del modelo base) |
| Longitud de contexto | 128K tokens (heredada del modelo base; no se especifica en la model card del contenedor) |
| Tipos de cuantizacion | 2-bit (Pyrite, guiada por sensibilidad); contenedor `.gguf.flow` |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base soporta principalmente ingles y chino, mas lenguajes de programacion) |
| Licencia | deepseek-license (etiqueta `license: other` en Hugging Face) |
| Formato de pesos | `.gguf.flow` (FLOW-Boost container); el autor ofrece GGUF estandar en otro repo (`masahiroid/DeepSeek-Coder-V2-Lite-Instruct-Pyrite-2bit-GGUF`) |
| Tamano del repositorio | 6.1 GB |
| Runtime compatible | FLOW Studio (macOS y Windows), con API compatible OpenAI |
| Huella de memoria en ejecucion | ~2.5 GiB de RAM activa (streaming desde SSD) |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-Coder-V2-Lite-Instruct, un transformer con arquitectura Mixture-of-Experts de 16B parametros totales y 2.4B activos por token, disenado principalmente para generacion de codigo y razonamiento tecnico. El contenedor FLOW no modifica los pesos ni el entrenamiento: aplica una capa de empaquetado orientada a streaming out-of-core.

Las innovaciones del contenedor son de infraestructura, no de modelado:

- Desacoplamiento RAM-NVMe: los pesos residen en SSD y se cargan por bloques a memoria, manteniendo el uso de RAM acotado a ~2.5 GiB.
- Byte-shuffle en vuelo combinado con Zstandard: reordena planos de bytes antes de descomprimir, orientado a los pipelines de memoria unificada de Apple Silicon. El autor indica que en pesos 2-bit la compresion efectiva es de ~8-12 %, frente a ~31.5 % en FP16/BF16 sin cuantizar.
- Cuantizacion Pyrite 2-bit guiada por sensibilidad, declarada como "lossless quantized baseline" respecto a su propia referencia 2-bit (coincidencia bit a bit con epsilon = 0.0).

No se aportan datos sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO; esa informacion corresponderia al modelo base DeepSeek-Coder-V2-Lite-Instruct y no se incluye en la model card del contenedor.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion (heredadas del modelo base).
- Razonamiento tecnico y matematico moderado, propio de un modelo de 2.4B parametros activos.
- Relleno de codigo (fill-in-the-middle) y comprension de repositorios, segun las capacidades del modelo base.
- Soporte de contexto largo (hasta 128K tokens en el modelo base).
- Inferencia local con API compatible OpenAI (`http://localhost:8080/v1`) a traves de FLOW Studio.
- Ejecucion con huella de memoria fija (~2.5 GiB) independientemente del tamano del modelo en disco.
- No se documenta soporte explicito de tool calling, function calling, modo thinking, vision ni audio en la informacion proporcionada para este contenedor.

## Casos de uso

- Asistencia de codigo en portatiles de 16 GB: el modelo puede ejecutarse en Macs Apple Silicon de 16 GB o PCs Windows equivalentes sin riesgo de OOM, gracias al streaming desde SSD con huella de ~2.5 GiB. Adecuado para autocompletado y explicacion de fragmentos de codigo en entornos de desarrollo locales.
- Revision de codigo en repositorios medianos: con la ventana de contexto del modelo base (hasta 128K tokens), se pueden pasar varios ficheros o diffs completos para tareas de revision y deteccion de errores, siempre que el runtime FLOW Studio gestione correctamente el contexto largo.
- Generacion de tests unitarios: el modelo base esta orientado a codigo, por lo que puede generar pruebas a partir de funciones existentes en un flujo local sin enviar codigo a la nube.
- Prototipado de agentes locales: la API compatible con OpenAI permite conectar el modelo a frameworks de agentes que esperen un endpoint estandar, aunque el soporte de tool calling depende del modelo base y no esta documentado en el contenedor.
- Educacion y experimentacion con MoE cuantizados: util para investigadores que quieran estudiar el comportamiento de un MoE de 16B/2.4B activos a 2 bits y comparar la calidad frente a cuantizaciones de mayor precision.
- Despliegue en entornos con memoria muy restringida: escenarios donde el limite de RAM es mas critico que la latencia (por ejemplo, estaciones de trabajo compartidas o contenedores con cuotas estrictas), aprovechando el streaming SSD-RAM.
- Evaluacion de la tecnologia FLOW-Boost: como banco de pruebas para medir el rendimiento del byte-shuffle y Zstd en pipelines de memoria unificada de Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otras cuantizaciones del modelo base. Tampoco se documentan cifras de latencia o throughput (tokens por segundo) para el runtime FLOW Studio.

## Requisitos de hardware

- RAM: ~2.5 GiB de memoria activa durante la inferencia, gracias al streaming out-of-core desde SSD.
- Almacenamiento: ~6.1 GB para el contenedor `.gguf.flow` (tamano del repositorio); se recomienda SSD NVMe por el patron de acceso aleatorio del streaming.
- GPU: no se especifica. El runtime FLOW Studio esta orientado a Apple Silicon (memoria unificada) y a Windows; no se documentan requisitos de GPU dedicada.
- Equipos objetivo declarados: Macs Apple Silicon de 16 GB y PCs Windows con 16 GB de RAM.
- No cabe en GPU consumer de forma nativa porque el formato `.gguf.flow` no es compatible con llama.cpp, Ollama ni LM Studio; para esas herramientas el autor remite a `masahiroid/DeepSeek-Coder-V2-Lite-Instruct-Pyrite-2bit-GGUF`.
- Opciones de despliegue: FLOW Studio (macOS DMG firmado y lanzador Windows) con API OpenAI-compatible en `http://localhost:8080/v1`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Runtime |
|---|---|---|---|---|---|
| DeepSeek-Coder-V2-Lite-Instruct-FLOW (este) | 16B totales / 2.4B activos | 128K (heredado) | 2-bit Pyrite en `.gguf.flow` | deepseek-license | FLOW Studio |
| DeepSeek-Coder-V2-Lite-Instruct (original) | 16B totales / 2.4B activos | 128K | FP16/BF16 en safetensors | deepseek-license | vLLM, TGI, transformers |
| DeepSeek-Coder-V2-Lite-Instruct-Pyrite-2bit-GGUF | 16B totales / 2.4B activos | 128K (heredado) | 2-bit Pyrite en GGUF estandar | deepseek-license | llama.cpp, Ollama, LM Studio |
| Qwen2.5-Coder-7B-Instruct | 7B densos | 128K | FP16, GGUF, AWQ, GPTQ | Apache 2.0 | amplio soporte |

La diferencia clave frente al original y al GGUF estandar es el runtime: el `.gguf.flow` solo funciona con FLOW Studio, mientras que las otras dos variantes se integran en el ecosistema habitual de inferencia local. Frente a alternativas densas como Qwen2.5-Coder-7B, este contenedor ofrece una arquitectura MoE con muchos mas parametros totales pero solo 2.4B activos, a costa de una cuantizacion 2-bit mas agresiva.

## Limitaciones y advertencias

- Dependencia total del runtime FLOW Studio: el formato `.gguf.flow` no es compatible con llama.cpp, Ollama, LM Studio, vLLM ni TGI. Para esos entornos hay que usar el GGUF estandar del autor.
- La cuantizacion 2-bit degrada la calidad respecto al modelo base en FP16/BF16; no se publican evaluaciones que cuantifiquen esa perdida.
- La model card declara "lossless" solo respecto a su propia referencia 2-bit (epsilon = 0.0), no respecto al modelo original sin cuantizar.
- Riesgo de alucinacion propio de un modelo de 2.4B parametros activos en tareas de razonamiento complejo o conocimiento factual.
- La licencia deepseek-license impone restricciones de uso comercial; es necesario revisar sus terminos antes de desplegar en produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el runtime FLOW Studio es un proyecto de un autor individual: el soporte y la madurez del ecosistema son limitados.
- La compresion efectiva en 2-bit es baja (~8-12 %), por lo que la ventaja principal es el streaming desde SSD, no el ahorro de almacenamiento.
- No se documentan idiomas soportados en la model card del contenedor; la cobertura multilingue heredada del modelo base no esta verificada para esta cuantizacion.
- El acceso aleatorio a SSD introduce latencia adicional frente a la inferencia en RAM; el rendimiento en tokens por segundo no esta publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/DeepSeek-Coder-V2-Lite-Instruct-FLOW
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct
- GGUF estandar del mismo autor: https://huggingface.co/masahiroid/DeepSeek-Coder-V2-Lite-Instruct-Pyrite-2bit-GGUF
- Runtime FLOW Studio (GitHub): https://github.com/antennefrance/flow-studio
- Releases de FLOW Studio: https://github.com/antennefrance/flow-studio/releases
- Licencia de FLOW Studio: https://github.com/antennefrance/flow-studio/blob/main/LICENSE
- README en japones: https://huggingface.co/masahiroid/DeepSeek-Coder-V2-Lite-Instruct-FLOW/blob/main/README.ja.md
- ORCID del autor: https://orcid.org/0009-0000-3224-0103
