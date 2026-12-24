# litert-community/NVIDIA-Nemotron-3.5-Lightning-30B-A3B

## Resumen

NVIDIA Nemotron 3.5 Lightning 30B-A3B es un modelo de lenguaje de proposito general orientado a razonamiento y conversacion, desarrollado por NVIDIA. Esta ficha corresponde a la conversion realizada por la comunidad litert-community para ejecutarse con LiteRT-LM, el runtime de Google AI Edge para modelos de lenguaje en dispositivo.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 30B de parametros totales y 3B activos, lo que permite un coste de inferencia por token reducido pese al tamano total del modelo. Se distribuye en un unico archivo `.litertlm` de 20,6 GB con cuantizacion mixta int4 y una ventana de contexto efectiva de 4096 tokens en esta conversion.

Su relevancia actual reside en que permite ejecutar un modelo de razonamiento de 30B en hardware de consumo de gama alta (Apple Silicon de 64-128 GB de memoria unificada) con un rendimiento medido de 84,1 tokens por segundo en un M5 Max, sin necesidad de GPU de datacenter. Soporta modo de razonamiento (thinking mode) con etiquetas think y function calling nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; pesos cuantizados a int4 mixto |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 4096 tokens en esta conversion LiteRT-LM |
| Tipos de cuantizacion | Mixta int4 (archivo `mixed_int4_ekv4096.litertlm`) |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 (licencia "other" segun Hugging Face) |
| Formato de pesos | LiteRT-LM (`.litertlm`), 20,6 GB |

## Arquitectura y entrenamiento

El modelo base es una arquitectura de mezcla de expertos con 30B de parametros totales y 3B activos por token, lo que reduce el coste computacional de la inferencia respecto a un denso de tamano equivalente. La version publicada en este repositorio no es el checkpoint original de NVIDIA, sino una cuantizacion mixta int4 realizada por litert-community y empaquetada en el formato `.litertlm` para el runtime LiteRT-LM 0.21.0.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del corpus, si hubo RLHF/DPO ni innovaciones tecnicas internas de la arquitectura del modelo original. Si se documenta que el modelo soporta un modo de razonamiento opcional (etiquetas think) que emite el razonamiento en un canal separado antes de la respuesta final.

## Capacidades

- Generacion de texto y conversacion multi-turno en seis idiomas (ingles, espanol, frances, aleman, italiano y japones).
- Razonamiento explicito mediante modo de razonamiento con etiquetas think, activable o desactivable por configuracion.
- Function calling / tool calling nativo: LiteRT-LM 0.21.0 ejecuta funciones Python pasadas como `tools` y devuelve los resultados al modelo. En las pruebas del autor, el modelo invoco correctamente la funcion en dos de tres preguntas que la requerian, tanto con razonamiento activado como desactivado.
- Seguimiento de instrucciones en tareas de explicacion y resumen, como demuestra el ejemplo de la model card sobre dispersion de Rayleigh.
- No dispone de capacidades de vision ni audio: el modelo es solo de texto.
- Sin datos disponibles sobre soporte de agentes multi-paso mas alla del bucle tool calling basico del runtime.

## Casos de uso

- Asistente local en macOS: el modelo puede ejecutarse en la GPU de un Apple M4 Max o M5 Max con LiteRT-LM, ofreciendo un asistente de texto privado sin conexion a la nube, con una ventana de 4096 tokens adecuada para preguntas y respuestas puntuales.
- Automatizacion con herramientas mediante function calling: integrar funciones Python (consultas a bases de datos, calculo, acceso a APIs) pasadas como `tools` a `create_conversation` para que el modelo decida cuando invocarlas y con que argumentos.
- Razonamiento paso a paso desactivable por coste: activar o desactivar las etiquetas think segun la tarea, usando razonamiento en problemas complejos y respuestas directas en consultas simples para ahorrar tokens.
- Generacion de resumenes y explicaciones tecnicas en varios idiomas: el soporte de seis idiomas permite redactar explicaciones de conceptos cientificos o tecnicos (como el ejemplo de la dispersion de Rayleigh) en espanol, frances, aleman, italiano o japones.
- Prototipado de chatbots de dominio especifico en contexto corto: con 4096 tokens de ventana, es adecuado para FAQ, soporte de producto o asistencia con documentacion reducida, donde no se necesita un contexto largo.
- Evaluacion de runtimes en dispositivo: sirve como banco de pruebas para medir rendimiento de un MoE de 30B en hardware de consumo con LiteRT-LM, con cifras de partida de 84,1 tokens por segundo en M5 Max y 22-23 GB de memoria consumida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

Unicos datos de rendimiento proporcionados por el autor:

| Metrica | Valor | Hardware / configuracion |
|---|---|---|
| Velocidad de generacion | 84,1 tokens/s | Apple M5 Max 64 GB, LiteRT-LM 0.21.0, prompt de 1024 tokens, respuesta de 256, contexto 2048, decodificacion greedy |
| Memoria consumida (inferencia) | 23,0 GB | Apple M5 Max 64 GB |
| Memoria consumida (`run.py`) | 22 GB | Apple M4 Max 128 GB |
| Prompt mas largo respondido correctamente | 3.639 tokens | pruebas del autor con contexto de 4096 |
| Tamano del archivo de pesos | 20,6 GB | archivo `.litertlm` int4 mixto |

## Requisitos de hardware

- VRAM/memoria unificada estimada: en torno a 22-23 GB con el archivo int4 mixto, segun las mediciones del autor.
- GPU recomendadas: Apple M4 Max (128 GB) y Apple M5 Max (64 GB) son los unicos equipos probados. No se probaron GPU bajo Linux ni telefonos.
- Cabe en GPU de consumo: si, en Apple Silicon de 64 GB o mas de memoria unificada. No hay datos de ejecucion en RTX 4090 ni otras GPU dedicadas.
- Opciones de despliegue: LiteRT-LM 0.21.0; el modelo esta empaquetado exclusivamente en formato `.litertlm` y no se ofrecen variantes GGUF, safetensors ni compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 84,1 tokens/s en modo greedy sobre M5 Max. No se probo muestreo con temperatura (NVIDIA recomienda temperature 1,0 y top-p 0,95).
- Notas de ejecucion: el backend CPU solo se verifico como funcional en Linux x86-64 (sin prueba de velocidad); en macOS el backend GPU es el recomendado. Debe mantenerse desactivada la cache de GPU de LiteRT-LM (`cache_dir=":nocache"`), ya que reutilizarla puede producir respuestas incorrectas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (esta conversion) | 30B totales, 3B activos | 4096 | `.litertlm` / LiteRT-LM | openmdw-1.1 | Hugging Face, litert-community |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B BF16 (original) | 30B totales, 3B activos | no disponible | BF16 / no especificado | no disponible | Hugging Face, nvidia |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion disponible es entre esta conversion cuantizada y el checkpoint BF16 original de NVIDIA, del que no se detallan contexto ni benchmarks.

## Limitaciones y advertencias

- Ventana de contexto limitada a 4096 tokens: un razonamiento largo con etiquetas think puede agotarla antes de emitir la respuesta. El prompt mas largo validado fue de 3.639 tokens.
- Solo texto: no procesa imagenes, audio ni video.
- Cache de GPU: mantenerla desactivada es obligatorio segun el autor, ya que reutilizar programas compilados de ejecuciones previas puede causar respuestas incorrectas.
- Modo de muestreo sin probar: la model card indica que el muestreo con temperatura y top-p (recomendaciones de NVIDIA: temperature 1,0, top-p 0,95) no se probo con este archivo; el script de ejemplo usa decodificacion greedy.
- Compatibilidad de hardware limitada: solo verificado en macOS sobre Apple Silicon con LiteRT-LM 0.21.0; no hay pruebas en Linux con GPU ni en telefonos. La ruta CPU en Linux solo se comprobo como funcional.
- Licencia openmdw-1.1: no es una licencia permisiva estandar tipo Apache 2.0; debe revisarse el texto en openmdw.ai antes de uso comercial.
- Riesgo de alucinacion: no se documentan evaluaciones de calidad ni de fidelidad, por lo que no hay garantia sobre tasas de alucinacion.
- Sesgos: no se dispone de informacion sobre sesgos conocidos en la documentacion proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una conversion reciente, comunitaria, sin validacion amplia por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Lightning-30B-A3B
- Modelo base (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
