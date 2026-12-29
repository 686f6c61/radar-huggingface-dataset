# ggufvault/gemma-4-26B-A4B-it-assistant-i1-GGUF

## Resumen

`ggufvault/gemma-4-26B-A4B-it-assistant-i1-GGUF` es un paquete de cuantizaciones GGUF de tipo iMatrix (`IQ4_NL` e `IQ4_XS`) generado por el usuario ggufvault a partir del modelo base `google/gemma-4-26B-A4B-it-assistant`. El modelo base pertenece a la familia Gemma 4 de Google y, segun los metadatos del repositorio, tiene 419.711.492 parametros empaquetados (etiquetado como "420M" en la model card) con arquitectura `Gemma4AssistantForCausalLM` (`gemma4_assistant`), orientada a generacion de texto multimodal ("any-to-any") con soporte de vision y audio segun los benchmarks del modelo original.

La relevancia de este repositorio es practica: ofrece ficheros de 0,38-0,39 GB que permiten ejecutar el modelo en llama.cpp, Ollama, LM Studio, Jan y Open WebUI con un minimo de aproximadamente 1 GB de RAM/VRAM, lo que reduce drasticamente la huella frente a los pesos originales. Se publica bajo licencia Apache 2.0 heredada del modelo base y con proteccion de tensores de salida y embeddings en `Q8_0`.

El repo fue creado el 29 de diciembre de 2026 y, en el momento de redactar esta ficha, registra 0 descargas y 0 likes, por lo que la validacion comunitaria y los datos de calidad tras cuantizacion son todavia inexistentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4AssistantForCausalLM` (`gemma4_assistant`), transformer; no se especifica si es MoE |
| Parametros totales | 419.711.492 (metadatos del Hub); la model card indica "420M" |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada; los benchmarks del modelo base reportan resultados de MRCR v2 a 128k tokens |
| Tipos de cuantizacion | `IQ4_NL` (~4,50 bpw) e `IQ4_XS` (~4,25 bpw), con proteccion de tensores de salida/embeddings en `Q8_0`; perfil `sota_protect` con corpus de referencia `auto`; los K-quants estaticos (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) estan en otro repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el repositorio declara tambien `transformers` como libreria, aunque los ficheros publicados son GGUF |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B-it-assistant`, de la familia Gemma 4. La arquitectura declarada en la model card es `Gemma4AssistantForCausalLM`, correspondiente al identificador `gemma4_assistant`. El tag `any-to-any` sugiere soporte multimodal, y la tabla de benchmarks heredada del modelo base incluye secciones de vision (MMMU Pro, OmniDocBench 1.5, MATH-Vision, MedXPertQA MM) y audio (CoVoST, FLEURS), lo que confirma capacidades de entrada/salida no exclusivamente textuales en el modelo original.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) mas alla de las capacidades observadas en los benchmarks del modelo base.

La cuantizacion se realizo con llama.cpp aplicando un perfil iMatrix con proteccion de tensores (`sota_protect`) y corpus de referencia `auto`, con los tensores de salida y de embeddings cuantizados en `Q8_0` para limitar la degradacion. La model card fija los valores por defecto de muestreo del modelo base: `temperature=1.0`, `top_p=0.95`, `top_k=64`. El formato de prompt es el formato de turnos de Gemma 4, con tokens de parada `<turn|>` y `<eos>`.

## Capacidades

- Generacion de texto en formato conversacional multi-turno con formato de prompt de turnos de Gemma 4 (`<bos><|turn>system ... <turn|> <|turn>user ... <turn|> <|turn>model`).
- Razonamiento y resolucion de problemas matematicos y cientificos, segun los benchmarks del modelo base (AIME 2026, GPQA Diamond, MMLU Pro, BigBench Extra Hard, HLE).
- Generacion y evaluacion de codigo, con resultados reportados en LiveCodeBench v6 y Codeforces ELO del modelo base.
- Capacidades de vision en el modelo base: MMMU Pro, MATH-Vision, OmniDocBench 1.5 y MedXPertQA MM.
- Capacidades de audio en el modelo base: CoVoST y FLEURS (los datos publicados figuran para la variante Unified y las variantes E4B/E2B, no para la variante 26B A4B).
- Razonamiento sobre contextos largos: el modelo base reporta 44,1% en MRCR v2 8 needle 128k.
- Capacidad de agente y uso de herramientas: el modelo base reporta 68,2% en Tau2 (media de 3) y resultados en HLE with search (17,2%), lo que implica soporte de busqueda/herramientas.
- Multilingue: el modelo base reporta 86,3% en MMMLU.
- Idiomas soportados a nivel de ficha: no disponibles.

## Casos de uso

- Asistente conversacional local en equipos de sobremesa: con 0,38-0,39 GB por fichero GGUF y un minimo de ~1 GB de RAM/VRAM, el modelo puede ejecutarse integramente en CPU o en GPU consumer mediante llama.cpp, Ollama o LM Studio, sin depender de servicios en la nube.
- Integracion en aplicaciones de escritorio tipo LM Studio, Jan u Open WebUI: los ficheros GGUF son directamente cargables por estas interfaces, lo que permite desplegar un asistente de chat con formato de turnos Gemma 4 sin infraestructura adicional.
- Prototipado rapido con llama.cpp `llama serve`: el repositorio documenta el arranque mediante `llama serve -hf`, util para exponer una API local compatible y probar prompts antes de escalar a despliegues mayores.
- Evaluacion comparativa de cuantizaciones: al coexistir `IQ4_NL` e `IQ4_XS` en el mismo repositorio y los K-quants en otro, el modelo sirve para medir el impacto de perfiles iMatrix frente a K-quants en tareas de codigo y matematicas (LiveCodeBench, AIME) sobre el mismo modelo base.
- Clasificacion y generacion de texto en pipelines ligeros: dado el tamano reducido (~420M parametros), encaja en tareas de etiquetado, resumen o reescritura con presupuesto de memoria muy bajo, como contenedores o dispositivos edge.
- Flujos con contexto largo moderado: el modelo base mantiene 44,1% en MRCR v2 a 128k, lo que permite usarlo en tareas de recuperacion de informacion en documentos extensos, siempre que el contexto del runtime configurado lo admita (el contexto del modelo cuantizado no se documenta en el repositorio).
- Uso como asistente multimodal en el modelo base: las capacidades de vision y audio descritas en los benchmarks aplican al modelo original; el repositorio GGUF no detalla si los ficheros cuantizados conservan los proyectores multimodales.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del repositorio, que los copia del modelo base `google/gemma-4-26B-A4B-it-assistant` y son anteriores a la cuantizacion. No corresponden a los ficheros GGUF publicados.

| Benchmark | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 12B Unified | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|---|
| MMLU Pro | 85,2% | 82,6% | 77,2% | 69,4% | 60,0% | 67,6% |
| AIME 2026 no tools | 89,2% | 88,3% | 77,5% | 42,5% | 37,5% | 20,8% |
| LiveCodeBench v6 | 80,0% | 77,1% | 72,0% | 52,0% | 44,0% | 29,1% |
| Codeforces ELO | 2150 | 1718 | 1659 | 940 | 633 | 110 |
| GPQA Diamond | 84,3% | 82,3% | 78,8% | 58,6% | 43,4% | 42,4% |
| Tau2 (media de 3) | 76,9% | 68,2% | 69,0% | 42,2% | 24,5% | 16,2% |
| HLE no tools | 19,5% | 8,7% | 5,2% | - | - | - |
| HLE with search | 26,5% | 17,2% | - | - | - | - |
| BigBench Extra Hard | 74,4% | 64,8% | 53,0% | 33,1% | 21,9% | 19,3% |
| MMMLU | 88,4% | 86,3% | 83,4% | 76,6% | 67,4% | 70,7% |
| MMMU Pro | 76,9% | 73,8% | 69,1% | 52,6% | 44,2% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,131 | 0,149 | 0,164 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 85,6% | 82,4% | 79,7% | 59,5% | 52,4% | 46,0% |
| MedXPertQA MM | 61,3% | 58,1% | 48,7% | 28,7% | 23,5% | - |
| CoVoST | - | - | 38,5 | 35,54 | 33,47 | - |
| FLEURS (menor es mejor) | - | - | 0,069 | 0,08 | 0,09 | - |
| MRCR v2 8 needle 128k (media) | 66,4% | 44,1% | 43,4% | 25,4% | 19,1% | 13,5% |

No se han publicado resultados de benchmarks propios de los ficheros GGUF `IQ4_NL` e `IQ4_XS` en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,0 GB minima segun la model card, tanto para `IQ4_NL` (0,39 GB) como para `IQ4_XS` (0,38 GB), incluyendo el overhead del runtime.
- Cabe en practicamente cualquier GPU consumer actual y en CPU: con 0,4 GB de pesos, incluso iGPU y equipos con 8 GB de RAM ejecutan el modelo; en GPU consumer discretas (GTX 1660, RTX 3060, RTX 4090) la carga es trivial y el cuello de botella sera el contexto y el numero de capas offload.
- GPU de datacenter (A100, H100) no necesarias por tamano; solo tendrian sentido para servir muchas instancias concurrentes.
- Opciones de despliegue documentadas: llama.cpp, Ollama, LM Studio, Jan y Open WebUI. No se mencionan vLLM ni TGI en la model card.
- Latencia y throughput: no disponibles; no hay mediciones publicadas para estos ficheros GGUF.
- El repositorio separado `ggufvault/gemma-4-26B-A4B-it-assistant-GGUF` ofrece K-quants (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) para quienes prefieran mayor precision a mayor tamano.
- Descarga recomendada en la model card: `IQ4_XS` (0,38 GB), descrita como el mejor equilibrio de precision, velocidad y memoria de este repositorio. La model card describe `IQ4_NL` como "recomendado" en su propia fila, por lo que ambas variantes se presentan como recomendadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gemma-4-26B-A4B-it-assistant-i1-GGUF (esta ficha, IQ4) | 419.711.492 (metadatos) | no disponible | heredado del base: 82,6% | Apache 2.0 | HF, GGUF, llama.cpp/Ollama/LM Studio |
| ggufvault/gemma-4-26B-A4B-it-assistant-GGUF (K-quants) | igual al base | no disponible | no medido | Apache 2.0 | HF, GGUF |
| google/gemma-4-26B-A4B-it-assistant (modelo base) | no disponible | benchmark a 128k | 82,6% | Apache 2.0 | HF, transformers |
| Gemma 4 12B Unified (referencia de la tabla del base) | no disponible | 128k (MRCR) | 77,2% | no disponible | no disponible |
| Gemma 3 27B (no think) | no disponible | no disponible | 67,6% | no disponible | no disponible |

La comparativa con modelos de la misma categoria (cuantizaciones GGUF de un mismo modelo base) se limita, en la informacion proporcionada, a los dos repositorios del propio ggufvault y al modelo original de Google. No hay datos suficientes para comparar con cuantizaciones de terceros ni con modelos de tamano equivalente de otros autores.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni datos de evaluacion de sesgo para estos ficheros; al ser una cuantizacion de 4 bits, la degradacion respecto al base no esta medida.
- No hay resultados de benchmarks publicados para `IQ4_NL` ni `IQ4_XS`; se desconoce la perdida real de precision frente al modelo base en codigo, matematicas o vision.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no existen señales de validacion por parte de la comunidad.
- El repositorio declara `transformers` como libreria, pero publica unicamente ficheros GGUF; para usar en transformers haria falta el modelo base o una conversion adicional.
- La ficha no detalla el manejo de capacidades multimodales (vision, audio) en los ficheros GGUF; los benchmarks multimodales son del modelo base y podrian no reflejarse igual tras cuantizacion o en runtimes sin los proyectores.
- La longitud de contexto del modelo cuantizado no se documenta; el benchmark del base usa 128k pero el runtime debe configurarse explicitamente.
- Idiomas soportados no disponibles a nivel de ficha; el modelo base reporta 86,3% en MMMLU, pero no hay lista de idiomas ni garantias por lengua.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia y las condiciones del modelo base de Google; no se incluye informacion adicional sobre terminos especificos de Gemma.
- El modelo base muestra resultados flojos en HLE no tools (8,7%) y HLE with search (17,2%), lo que anticipa limitaciones en razonamiento avanzado con conocimiento.
- Riesgo de alucinacion inherente a modelos de ~420M parametros, no mitigado por la cuantizacion; se recomienda validacion en tareas criticas.
- No se han documentado mediciones de latencia ni throughput; el rendimiento dependera enteramente del runtime y del hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/gemma-4-26B-A4B-it-assistant-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- K-quants estaticos del mismo autor: https://huggingface.co/ggufvault/gemma-4-26B-A4B-it-assistant-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- Fichero IQ4_NL: https://huggingface.co/ggufvault/gemma-4-26B-A4B-it-assistant-i1-GGUF/resolve/main/gemma-4-26B-A4B-it-assistant.i1-IQ4_NL.gguf
- Fichero IQ4_XS: https://huggingface.co/ggufvault/gemma-4-26B-A4B-it-assistant-i1-GGUF/resolve/main/gemma-4-26B-A4B-it-assistant.i1-IQ4_XS.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
