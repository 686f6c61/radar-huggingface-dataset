# kjarni-ai/Llama-3.1-8B-Instruct

## Resumen

`kjarni-ai/Llama-3.1-8B-Instruct` es un reempaquetado sin modificaciones de `meta-llama/Llama-3.1-8B-Instruct`, el modelo de chat multilingue de 8.000 millones de parametros publicado por Meta en julio de 2024. El autor, kjarni-ai, lo aloja para que la libreria nativa Kjarni (Rust, con bindings en Python, C#, C++, Go y CLI) pueda descargarlo y ejecutarlo en local sin cuenta de Hugging Face ni token. Los pesos safetensors son identicos byte a byte al checkpoint oficial de Meta en la revision `0e9e39f249a16976918f6564b8830bc894c89659`.

La relevancia de esta ficha no esta en el modelo en si, sino en la distribucion: ofrece el mismo Llama 3.1 8B Instruct con una via de ejecucion sin runtime de Python, sin servidor y sin servicio en la nube, ademas de una cuantizacion GGUF Q4_K_M (bartowski) incluida en el repositorio para ejecucion en CPU. El contexto nativo es de 128.000 tokens y Meta soporta oficialmente ocho idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.

El repositorio ocupa 21,0 GB e incluye los pesos safetensors, el GGUF de 4 bits y un `NOTICE`; la carpeta `original/` con el checkpoint PyTorch de Meta se omite. La licencia es la Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), segun el modelo base de Meta |
| Parametros totales | 8.000 millones (8B, segun la model card) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | safetensors (precision original) y GGUF Q4_K_M (`Meta-Llama-3.1-8B-Instruct-Q4_K_M.gguf`, de bartowski) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors y GGUF |
| Libreria / runtime | kjarni (0.8.3 o posterior) |
| Tamano del repositorio | 21,0 GB |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct (revision 0e9e39f249a16976918f6564b8830bc894c89659) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es exactamente el checkpoint oficial de Meta: no hay fine-tuning, destilacion ni cambios en los pesos. La model card de este repositorio no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; para esos detalles remite a la model card de `meta-llama/Llama-3.1-8B-Instruct`. Lo unico verificable aqui es que la arquitectura es la de Llama 3.1 8B Instruct (transformer decoder-only denso, ventana de 128.000 tokens, plantilla de chat instruct) y que el autor declara que todos los archivos son identicos byte a byte a los de Meta salvo el README, el `NOTICE` anadido y el GGUF de 4 bits.

La aportacion tecnica del repositorio es de empaquetado y despliegue: integra el modelo en la libreria Kjarni, que expone una API de chat en Rust, Python, C#, C++, Go y linea de comandos, con opciones `--gpu` / `device="gpu"` para inferencia en GPU y `--gguf` / `quantized=True` para cargar los pesos Q4_K_M en CPU. El GGUF proviene de `bartowski/Meta-Llama-3.1-8B-Instruct-GGUF` en la revision `bf5b95e96dac0462e2a09145ec66cae9a3f12067`, copiado sin cambios, y el repositorio incluye el tag `imatrix`.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat instruct.
- Razonamiento, resolucion de problemas y matematicas basicas a nivel de modelo de 8B.
- Generacion y explicacion de codigo, y asistencia tecnica general.
- Ventana de contexto de 128.000 tokens, apta para documentos largos y conversaciones extensas.
- Multilingue oficial en ocho idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Ejecucion local sin Python, sin servidor y sin servicio en la nube mediante la libreria Kjarni.
- Inferencia en GPU o en CPU con pesos de 4 bits (GGUF Q4_K_M).
- Soporte de tool calling y function calling: no documentado en la model card de este repositorio; depende de las capacidades del checkpoint base de Meta y de la plantilla de chat que aplique Kjarni.
- Modo de razonamiento extendido o etiquetas think: no disponible en este modelo.
- Vision y audio: no soportados (modelo solo de texto).

## Casos de uso

- Asistente de chat local en escritorio: integrado en una aplicacion nativa mediante Kjarni (Rust, C#, C++, Go o Python) sin levantar un servidor HTTP ni depender de la nube; el modelo se descarga en el primer uso y se ejecuta en GPU o en CPU con el GGUF Q4_K_M.
- Procesamiento de documentos largos: con 128.000 tokens de contexto se pueden pasar contratos, informes o expedientes completos y pedir resumenes, extraccion de clausulas o preguntas y respuestas sobre el texto sin trocear en exceso.
- Atencion al cliente multilingue en local: al soportar ingles, aleman, frances, italiano, portugues, espanol, hindi y tailandes, permite desplegar un asistente de primer nivel que responde en el idioma del usuario sin enviar datos a terceros.
- Generacion de codigo y explicaciones tecnicas en herramientas de desarrollo: el ejemplo de la propia model card (explicar que es una tabla hash en una frase) ilustra el uso como asistente de consulta dentro de un IDE o una CLI, con la ventaja de no requerir conexion.
- Prototipado e investigacion sin cuenta: al no necesitar token de Hugging Face ni Python, es util en entornos restringidos, laboratorios con red limitada o maquinas donde no se quiere instalar el stack de PyTorch.
- Clasificacion y extraccion de informacion en pipelines internos: llamadas programaticas desde Go, C# o C++ a la API de chat para etiquetar tickets, resumir incidencias o normalizar texto en varios idiomas dentro de un backend existente.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye a la vez los pesos safetensors y el GGUF Q4_K_M, lo que permite medir calidad y velocidad entre precision completa y 4 bits en el mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni similares y remite a la model card de `meta-llama/Llama-3.1-8B-Instruct` para las evaluaciones de Meta.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica que el modelo completo ocupa aproximadamente 16 GB y que los pesos de 4 bits usan una fraccion de esa memoria. No se detallan cifras exactas por cuantizacion.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; la model card indica que es mejor ejecutarlo en GPU y que con pesos de 4 bits funciona en CPU.
- GPU de consumo: no se confirma compatibilidad con tarjetas concretas (RTX 4090, etc.) en la documentacion proporcionada; por el tamano declarado de 16 GB, los pesos completos no caben en GPUs de consumo de 8-12 GB, mientras que el GGUF Q4_K_M esta pensado para reducir esa huella.
- Opciones de despliegue: libreria Kjarni 0.8.3 o posterior (CLI `kjarni chat -m llama3.1-8b-instruct`, API en Python, Rust, C#, C++ y Go), con soporte de GPU (`--gpu`, `device="gpu"`) y de GGUF (`--gguf`, `quantized=True`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card, aunque el GGUF Q4_K_M es un formato compatible con el ecosistema llama.cpp.
- Latencia y throughput: no disponibles. La model card solo afirma que los pesos de 4 bits generan mas rapido en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas oficiales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/Llama-3.1-8B-Instruct | 8B | 128.000 | 8 (en, de, fr, it, pt, hi, es, th) | Llama 3.1 Community License | HF, runtime Kjarni |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 | 8 | Llama 3.1 Community License | HF oficial, requiere cuenta y token |
| bartowski/Meta-Llama-3.1-8B-Instruct-GGUF | 8B | 128.000 | 8 | Llama 3.1 Community License | HF, solo GGUF cuantizados |

El contenido de los pesos es identico en los tres casos; las diferencias estan en el empaquetado, el runtime y los formatos incluidos. No se dispone de datos de benchmarks propios ni de comparaciones con otros modelos de 8B en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en esta model card; al ser el checkpoint de Meta sin cambios, hereda los sesgos y las evaluaciones de seguridad del modelo original, que no se reproducen aqui.
- Riesgo de alucinacion: presente como en cualquier LLM de 8B; la model card no aporta tasas ni evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: el contexto maximo es de 128.000 tokens y el soporte multilingue oficial se limita a los ocho idiomas listados; el rendimiento fuera de ellos no esta garantizado.
- Restricciones de licencia: Llama 3.1 Community License, con obligacion de cumplir la Acceptable Use Policy de Meta (`USE_POLICY.md`). Cualquier uso, incluido el comercial, debe respetar ambas; no es una licencia permisiva tipo Apache o MIT.
- Afiliacion: Kjarni y este alojamiento no estan afiliados ni respaldados por Meta.
- Dependencia del runtime: el flujo documentado depende de Kjarni 0.8.3 o posterior; no se documentan instrucciones para otros runtimes en esta model card.
- Descarga inicial: el modelo se descarga en el primer uso y el repositorio ocupa 21,0 GB, lo que exige espacio en disco y ancho de banda considerables.
- Tool calling y agentes: no confirmados en la documentacion de este repositorio; conviene validarlos contra el checkpoint base antes de usarlos en produccion.
- El recuento de parametros del repositorio figura como no verificado; el dato de 8B procede de la model card y del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Llama-3.1-8B-Instruct
- Modelo base oficial: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- GGUF de origen (bartowski): https://huggingface.co/bartowski/Meta-Llama-3.1-8B-Instruct-GGUF
- Web de Kjarni: https://kjarni.ai
- Guia de uso: https://kjarni.ai/blog/local-llm-python-without-ollama/
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Cliente Go: https://github.com/kjarni-ai/kjarni-go
