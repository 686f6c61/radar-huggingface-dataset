# ggufvault/gpt-oss-20b-GGUF

## Resumen

`ggufvault/gpt-oss-20b-GGUF` es una conversion a formato GGUF del modelo `openai/gpt-oss-20b`, realizada por el usuario ggufvault mediante `llama.cpp`. El repositorio ofrece pesos cuantizados estaticos en K-Quants (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`) pensados para ejecutar el modelo en local con Ollama, llama.cpp, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter.

El modelo base es un transformer causal de 20,91 mil millones de parametros (`GptOssForCausalLM`, arquitectura `gpt_oss`) con una ventana de contexto maxima de 131.072 tokens y plantilla de chat Harmony de OpenAI. La licencia Apache 2.0 del modelo base se mantiene en esta redistribucion, lo que permite uso comercial sin restricciones adicionales conocidas.

Su relevancia practica radica en que un modelo de ~21B con contexto de 128K cabe en GPU de consumo cuando se cuantiza a 4-5 bits, lo que lo convierte en una opcion viable para despliegues on-premise, agentes locales y pipelines con llamadas a herramientas. La cuantizacion se calibro con un corpus mixto orientado a chat multi-turno, tool calling, razonamiento matematico y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GptOssForCausalLM (`gpt_oss`), transformer causal |
| Parametros totales | 20.914.757.184 (20,91B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix IQ en repositorio separado |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (calibracion `bartowski_v6`); metadatos de libreria `transformers` |

Datos adicionales de publicacion: etiquetas del Hub que indican `mxfp4` y `8-bit` como referencia al formato original del modelo base; plantilla de chat Harmony embebida en `tokenizer.chat_template` (16.714 caracteres, compatible con `--jinja`); tamano del repositorio 67,4 GB; 885 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso identificado en los metadatos como `GptOssForCausalLM` (familia `gpt_oss`) con 20,91B parametros totales y soporte de hasta 131.072 tokens de contexto. No se publica en este repositorio el numero de capas, dimensiones de atencion, ni si existen componentes MoE; la model card no aporta detalle de la arquitectura interna ni del proceso de entrenamiento del modelo base.

Lo que si documenta la conversion es el proceso de cuantizacion: conversion estatica mediante `llama.cpp` a Q8_0, Q6_K, Q5_K_M y Q4_K_M, calibrada con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La mezcla busca una distribucion estratificada entre chat multi-turno, function calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. Las variantes con cuantizacion ponderada mediante iMatrix (IQ4_NL, IQ4_XS, IQ3_M, entre otras) se publican en `ggufvault/gpt-oss-20b-i1-GGUF`.

La plantilla Harmony estructura los mensajes con bloques `<|start|>`, `<|message|>` y `<|end|>`, canales `final` y tokens de parada `<|return|>` y `<|end|>`. Acepta argumentos adicionales como `reasoning_effort`, `builtin_tools` (browser y python) y `model_identity`, lo que sugiere soporte nativo de razonamiento configurable y herramientas integradas.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla Harmony y canales de salida.
- Razonamiento configurable mediante el parametro `reasoning_effort` (por defecto `medium`), con soporte de cadenas de pensamiento.
- Soporte de tool calling y function calling, con renderizado de esquemas JSON a tipos TypeScript en la plantilla.
- Uso de herramientas integradas declaradas en la plantilla: navegador y ejecucion de Python.
- Generacion y asistencia de codigo, reforzada en la calibracion con instrucciones de Python.
- Razonamiento matematico, con datos de GSM8K presentes en el corpus de calibracion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.
- Compatibilidad de despliegue con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, y etiqueta `vllm` y `endpoints_compatible` en el Hub.

## Casos de uso

- Agentes locales con herramientas: el modelo puede orquestar llamadas a funciones definidas por el desarrollador y encadenar varios pasos, aprovechando el soporte de `builtin_tools` (navegador, Python) y el canal de razonamiento configurable.
- Asistente de atencion al cliente en on-premise: permite conversaciones multi-turno de gran longitud gracias a los 131.072 tokens de contexto, sin enviar datos a APIs externas, lo que es relevante para entornos con requisitos de privacidad.
- Generacion asistida de codigo en entornos sin nube: con cuantizacion Q4_K_M o Q5_K_M se pueden ejecutar tareas de autocompletado, explicacion y refactorizacion de codigo en estaciones de trabajo con GPU de consumo.
- Analisis de documentos largos: contratos, informes tecnicos o libros tecnicos completos pueden cargarse en la ventana de 128K para extraccion de informacion, resumen y preguntas y respuestas sobre el texto.
- Automatizacion de pipelines internos con salida estructurada: el soporte de function calling y un esquema JSON definido permiten integrar el modelo en herramientas de automatizacion de flujos internos sin necesidad de adaptadores adicionales.
- Investigacion academica y experimentacion: al estar en GGUF y bajo licencia Apache 2.0, permite reproducir experimentos de cuantizacion (comparar Q8_0 frente a Q4_K_M) y medir el impacto de la precision en tareas concretas.
- Tutoria y resolucion de problemas matematicos: el modelo fue calibrado incluyendo GSM8K y admite razonamiento de esfuerzo variable, lo que facilita ajustar el compromiso entre latencia y calidad en tareas de razonamiento.
- Desarrollo de prototipos con LM Studio u Open WebUI: la plantilla Harmony ya esta embebida y las instrucciones de uso con `--jinja` reducen la friccion para pruebas con interfaz grafica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada.

La unica referencia a evaluacion encontrada es la etiqueta `eval-results` en el Hub y la mencion a GSM8K como parte del corpus de calibracion, pero la model card no incluye puntuaciones de MMLU, HumanEval, GSM8K u otros benchmarks, ni comparaciones cuantitativas entre cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como medicion directa. Como referencia orientativa por tamano de archivo, Q4_K_M de un modelo de ~21B suele ocupar del orden de 11-13 GB, Q5_K_M del orden de 14-16 GB y Q8_0 del orden de 20-22 GB; estos valores no estan confirmados en la model card y deben verificarse descargando los archivos concretos del repositorio (67,4 GB en total).
- Cabe en GPU de consumo: las cuantizaciones Q4_K_M y Q5_K_M son las candidatas habituales para tarjetas con 12-16 GB de VRAM; Q8_0 requiere tarjetas de mayor capacidad o descarga parcial en CPU.
- GPUs recomendadas: no indicadas por el autor. El repositorio no aporta recomedaciones de hardware concretas; la compatibilidad declara es con runtimes (llama.cpp, Ollama, LM Studio, Jan, Open WebUI) y la etiqueta `vllm`.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el tag `vllm` sugiere compatibilidad con vLLM, aunque no se detalla configuracion. La plantilla Jinja requiere `--jinja` en llama.cpp.
- Latencia y throughput: no disponibles.
- Nota de contexto: con 131.072 tokens de contexto, la memoria KV cache puede dominar el consumo en sesiones muy largas; no se publican cifras especificas para cuantizaciones del cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gpt-oss-20b-GGUF | 20,91B | 131.072 tokens | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face, 885 descargas |
| openai/gpt-oss-20b | 20,91B (modelo base) | 131.072 tokens | Apache 2.0 | Pesos originales (mxfp4 / 8-bit segun etiquetas) | Hugging Face |
| ggufvault/gpt-oss-20b-i1-GGUF | 20,91B | 131.072 tokens | Apache 2.0 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M, ...) | Hugging Face |

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de la misma categoria (mismo tamano o misma tarea) en parametros, contexto, rendimiento ni licencia. Tampoco hay resultados de benchmarks que permitan comparar rendimiento frente a alternativas. Los unicos comparables documentados son el modelo base del que deriva y la variante iMatrix del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; es un riesgo general en modelos de lenguaje y debe mitigarse con validacion en produccion.
- Limitaciones de contexto o idioma: no se especifican los idiomas soportados; no hay datos de calidad multilingue. La ventana de 131.072 tokens es el limite maximo, pero no se documenta el comportamiento en longitudes extremas.
- Restricciones de licencia: Apache 2.0 permisiva; permite uso comercial y modificaciones. El codigo y la documentacion de la conversacion pertenecen a ggufvault y el modelo base a OpenAI; conviene conservar avisos de licencia y atribucion.
- Caveat de cuantizacion: los K-Quants estaticos introducen perdida de calidad frente a Q8_0 y frente a los pesos originales; no hay evaluaciones publicadas que cuantifiquen esa perdida en este repositorio.
- Caveat de calibracion: el corpus es una mezcla de chat, tool calling, GSM8K y codigo; el rendimiento en dominios no representados (por ejemplo, idiomas distintos del ingles) puede degradarse de forma no documentada.
- Caveat de formato: el repositorio no incluye archivos de cuantizacion con iMatrix; para IQ4_NL, IQ4_XS e IQ3_M hay que acudir a `ggufvault/gpt-oss-20b-i1-GGUF`.
- Caveat de plantilla: la plantilla Harmony y los tokens de parada `<|return|>` y `<|end|>` deben configurarse correctamente; un cliente que no use `--jinja` o que no aplique la plantilla puede producir salidas mal formateadas.
- Caveat de despliegue: no hay datos de rendimiento ni benchmarks que permitan estimar latencia o throughput en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/gpt-oss-20b-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante iMatrix (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/gpt-oss-20b-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
