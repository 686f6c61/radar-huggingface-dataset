# ggufvault/gemma-4-E2B-GGUF

## Resumen

gemma-4-E2B-GGUF es la version cuantizada en formato GGUF del modelo google/gemma-4-E2B, publicada por el usuario ggufvault el 14 de diciembre de 2026. Se trata de un modelo multimodal de la familia Gemma 4 de Google, con arquitectura `Gemma4ForConditionalGeneration` y aproximadamente 5,12 mil millones de parametros segun la model card del autor (el Hub registra 4.647.450.147 parametros en metadatos de pesos completos). El pipeline declarado es `image-text-to-text`, e incluye proyeccion multimodal (`mmproj`) para procesar imagenes.

El valor practico de este repositorio es que permite ejecutar el modelo en local con llama.cpp, Ollama, LM Studio, Jan o Open WebUI sin necesidad de GPU de datacenter. Se ofrecen cuatro cuantizaciones K-quant estaticas: Q8_0 (4,96 GB), Q6_K (4,51 GB), Q5_K_M (4,29 GB) y Q4_K_M (4,09 GB), calibradas con un corpus hibrido de chat, tool calling, codigo y razonamiento matematico. La licencia Apache 2.0 facilita el uso comercial sin las restricciones tipicas de otros modelos Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal con proyector de vision mmproj) |
| Parametros totales | 5,12B segun model card; 4.647.450.147 segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de ejemplo de Ollama usa `num_ctx 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticas); i-quants disponibles en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |

## Arquitectura y entrenamiento

La arquitectura es `Gemma4ForConditionalGeneration`, una variante multimodal de la familia Gemma 4 que combina un backbone de lenguaje con un codificador/proyector de vision (`mmproj`) para tareas image-text-to-text. El tag `any-to-any` sugiere soporte multimodal amplio, aunque la model card no detalla las modalidades exactas ni la composicion del dataset original de Google.

Los datos de entrenamiento del modelo base no se detallan en la informacion disponible. En cambio, si se especifica el proceso de cuantizacion: calibracion con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, que mezcla chat multi-turno, function/tool calling, chain-of-thought matematico y codigo), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40 --chunk 512` (aproximadamente 20.480 tokens de calibracion). El sistema de turnos usa el formato Gemma 4 con tokens de parada `<turn|>` y `<eos>`, y plantilla `<bos><|turn>system ... <turn|><|turn>user ... <turn|><|turn>model`. Los valores de generacion por defecto son `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Capacidades

- Generacion de texto y procesamiento multimodal image-text-to-text mediante proyector `mmproj`.
- Soporte de tool calling y function calling nativo con runtime que use `--jinja` (llama-server).
- Razonamiento multi-turno y conversaciones con prompt de sistema y turns etiquetados.
- Razonamiento matematico y generacion de codigo, reforzados por la calibracion con GSM8K y Python code instructions.
- Capacidades de chain-of-thought (CoT), segun la composicion del corpus de calibracion.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`), lo que permite integrarlo en clientes como Open WebUI o LM Studio.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local multi-turno: el modelo admite prompts de sistema y turnos etiquetados, y puede servirse mediante `llama-server` con contexto configurable (por ejemplo 8192 tokens) para atencion al cliente o asistentes personales sin conexion a la nube.
- Analisis de imagenes en local: gracias a la proyeccion `mmproj`, se puede usar en la extraccion de descripciones, clasificacion o preguntas sobre imagenes mediante `llama-mtmd-cli`, sin enviar los datos a un servicio externo.
- Generacion de codigo asistida en IDE o pipelines: con 4,09 GB en Q4_K_M y soporte de tool calling, es viable integrarlo en flujos de autocompletado o revision de codigo en GPU de consumo.
- Agentes ligeros con function calling: al soportar `--jinja`, puede empaquetarse detras de endpoints OpenAI compatibles y encadenar llamadas a herramientas en asistentes de escritorio.
- Inferencia en portatiles y equipos sin GPU dedicada: con cuantizaciones Q4_K_M y Q5_K_M por debajo de 4,3 GB, se puede ejecutar con llama.cpp u Ollama en CPU con RAM suficiente.
- Servicios de retaguardia con LM Studio o Jan: util para pruebas de prototipos y demos offline en entornos con politica de datos estricta, aprovechando que la licencia Apache 2.0 no impone restricciones comerciales.
- Educacion y divulgacion: sirve como ejemplo de inferencia multimodal local con pesos GGUF y llama.cpp, con un coste de infraestructura bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas contra modelos similares; solo indica que el corpus de calibracion incorpora esos dominios y que Q8_0 se describe como "practicamente indistinguible de BF16".

## Requisitos de hardware

- VRAM/RAM minima segun la model card: ~6,1 GB para Q8_0, ~5,5 GB para Q6_K, ~5,2 GB para Q5_K_M y ~5,0 GB para Q4_K_M (incluye overhead ademas del tamano de pesos).
- GPU recomendadas: no se especifican en la model card. Por tamano, cualquier GPU con 6-8 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070) deberia aprovisionar las cuantizaciones inferiores; para Q8_0 se recomienda una tarjeta con 8 GB o mas.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas (Q4_K_M y Q5_K_M) y 8 GB (Q8_0).
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` con `--mmproj-auto -ngl 99`), llama-server con `--jinja`, Ollama (via Modelfile), LM Studio, Jan, Open WebUI y llama-swap.
- Latencia y throughput: no disponibles. Los parametros de generacion por defecto (`temperature=1.0`, `top_p=0.95`, `top_k=64`) estan documentados, pero no se aportan mediciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ojo multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E2B-GGUF | ~5,12B (4,65B en metadatos Hub) | no disponible | Si (mmproj) | Apache 2.0 | GGUF en HF, 2073 descargas |
| ggufvault/gemma-4-E2B-i1-GGUF | Mismo modelo base | no disponible | Si | Apache 2.0 | i-quants en repo separado |
| google/gemma-4-E2B | Modelo base | no disponible | Si | Apache 2.0 | Original en HF |

No se dispone de datos sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado idiomas soportados ni datos de evaluacion, por lo que no se conoce su cobertura multilingue real.
- El contexto maximo no aparece documentado; la configuracion de ejemplo de Ollama usa `num_ctx 8192`, pero no debe asumirse como limite real del modelo.
- Existe riesgo de alucinacion propio de los modelos generativos; el repositorio no documenta tasas ni mitigaciones.
- La model card describe Q8_0 como practicamente indistinguible de BF16, pero no aporta perdidas cuantitativas por nivel de cuantizacion.
- El proceso de cuantizacion se basa en un corpus mixto (chat, tool, code, CoT); otras tareas pueden sufrir una degradacion no medida.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan posibles restricciones adicionales derivadas del modelo base de Google.
- Los metadatos de parametros no coinciden: model card indica 5,12B y el Hub 4,65B; conviene verificar la dimension real antes de planificar despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio i-quants: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Archivo Q4_K_M: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF/resolve/main/gemma-4-E2B-Q4_K_M.gguf
- Archivo Q5_K_M: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF/resolve/main/gemma-4-E2B-Q5_K_M.gguf
- Archivo Q6_K: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF/resolve/main/gemma-4-E2B-Q6_K.gguf
- Archivo Q8_0: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF/resolve/main/gemma-4-E2B-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
