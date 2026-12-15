# ggufvault/gemma-4-31B-it-assistant-i1-GGUF

## Resumen

`ggufvault/gemma-4-31B-it-assistant-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo base `google/gemma-4-31B-it-assistant`, publicado por el usuario ggufvault. A pesar del nombre del repositorio, los metadatos del Hub y la model card indican que el checkpoint cuantizado contiene 469.518.852 parametros (aproximadamente 470M) y utiliza la arquitectura `Gemma4AssistantForCausalLM` (`gemma4_assistant`). El repositorio ofrece tres variantes de cuantizacion no lineal con proteccion de tensores de salida y embeddings en `Q8_0`: `IQ4_NL`, `IQ4_XS` e `IQ3_M`, generadas con llama.cpp mediante calibracion iMatrix.

El modelo esta pensado para despliegue local en entornos con recursos limitados: Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Su relevancia actual radica en que permite ejecutar un asistente conversacional de la familia Gemma 4 en hardware de consumo, con un peso de archivo de unos 0,41 GB por cuantizacion de 4 bits. La model card declara compatibilidad con el pipeline `text-generation` y etiquetas `any-to-any`, ademas de una licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4AssistantForCausalLM (`gemma4_assistant`) |
| Parametros totales | 469.518.852 (~470M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix, proteccion Q8_0 en salida y embeddings) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4AssistantForCausalLM`, una variante de la familia Gemma 4 orientada a tareas de asistente. La model card no detalla la estructura interna (atencion, capas, mecanismos de normalizacion) ni el proceso de entrenamiento del modelo base: no se especifican numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documenta si el modelo emplea decodificacion especulativa, atencion lineal u otras innovaciones.

Lo que si se documenta es el proceso de cuantizacion: las variantes `IQ*` se generaron con llama.cpp usando calibracion iMatrix sobre un corpus hibrido denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de cuantizacion aplica proteccion de tensores (`sota_protect`) con `Q8_0` en las capas de salida y embeddings. La configuracion de generacion por defecto del modelo base es `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Capacidades

- Generacion de texto conversacional en formato de turnos Gemma 4 (`<|turn>system`, `<|turn>user`, `<|turn>model`), con tokens de parada `<turn|>` y `<eos>`.
- El modelo base esta etiquetado como `any-to-any`, lo que sugiere soporte multimodal (texto, vision y audio) en el checkpoint original; no obstante, la model card de la cuantizacion no detalla que modalidades sobreviven al proceso GGUF.
- La calibracion incluye datos de chat multi-turno, llamadas a funciones/herramientas, razonamiento matematico encadenado y codigo, lo que indica que el modelo base esta entrenado para esos dominios.
- Soporte de tool calling y function calling: inferido de la composicion del corpus de calibracion y de la etiqueta `any-to-any`; no se documenta el formato exacto de llamada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Asistente conversacional local en portatil: con un archivo de 0,41 GB y un requisito minimo de ~1,0 GB de RAM/VRAM, el modelo puede ejecutarse en CPU o en GPU integrada mediante Ollama o llama.cpp para prototipos de chatbot personal.
- Integracion en LM Studio o Jan para pruebas de prompting: permite iterar sobre el formato de turnos Gemma 4 y la configuracion de muestreo (`temperature=1.0`, `top_p=0.95`, `top_k=64`) sin coste de API.
- Backend de bajo consumo en Open WebUI: al ser compatible con el endpoint de Ollama, puede conectarse a interfaces web de chat para uso interno de un equipo pequeno.
- Generacion de codigo asistida en entornos sin GPU dedicada: el corpus de calibracion incluye `python_code_instructions_18k_alpaca`, lo que sugiere capacidad para completar y explicar fragmentos de codigo en tareas sencillas.
- Razonamiento matematico basico: la inclusion de `openai/gsm8k` en la calibracion apunta a que el modelo conserva capacidad para resolver problemas aritmeticos de varios pasos, util en tutoria o validacion de calculos.
- Evaluacion comparativa de cuantizaciones: el repositorio permite comparar `IQ4_NL`, `IQ4_XS` e `IQ3_M` sobre el mismo checkpoint base para medir la perdida de calidad frente a los K-quants estandar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) disponibles en el repositorio hermano.
- Despliegue en contenedores o dispositivos edge: el tamano reducido del GGUF facilita empaquetar el modelo en imagenes Docker o en hardware con menos de 2 GB de memoria disponible.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados copiada del modelo base `google/gemma-4-31B-it-assistant` como referencia previa a la cuantizacion. No se han publicado resultados de benchmarks especificos para las cuantizaciones `IQ4_NL`, `IQ4_XS` e `IQ3_M` de este repositorio.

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
| MRCR v2 8 needle 128k | 66,4% | 44,1% | 43,4% | 25,4% | 19,1% | 13,5% |

Advertencia: la tabla corresponde a los modelos base de la familia Gemma 4, no al checkpoint cuantizado de 470M de este repositorio. Los resultados reales tras la cuantizacion a 4 y 3 bits no estan documentados.

## Requisitos de hardware

- VRAM/RAM minima estimada: ~1,0 GB para `IQ4_NL` e `IQ4_XS` (archivos de 0,41 GB), segun la tabla de la model card. Para `IQ3_M` el dato de tamano y memoria no aparece completo en la informacion disponible.
- GPU recomendadas: no se especifican modelos concretos. Dado el perfil de ~470M de parametros y 0,41 GB de pesos, el modelo cabe en cualquier GPU de consumo con al menos 1 GB de VRAM libre, incluidas GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060 y superiores, asi como en GPU integradas modernas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 1 GB o mas de VRAM, y tambien en ejecucion solo CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card. No se menciona soporte para vLLM ni TGI.
- Latencia y throughput estimados: no disponible. No se publican mediciones de tokens por segundo ni de tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-31B-it-assistant-i1-GGUF (este) | ~470M | no disponible | apache-2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion iMatrix con proteccion Q8_0 |
| ggufvault/gemma-4-31B-it-assistant-GGUF | no disponible | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estandar del mismo modelo base |
| google/gemma-4-31B-it-assistant | no disponible (nombre sugiere 31B) | no disponible | apache-2.0 | safetensors (formato original) | Modelo base sin cuantizar |

La comparativa con modelos de terceros de la misma categoria no esta disponible en la informacion proporcionada. Conviene senalar la discrepancia entre el nombre del repositorio (que sugiere 31B) y los metadatos reales (~470M): el modelo cuantizado aqui es sustancialmente menor que el checkpoint base al que hace referencia el nombre.

## Limitaciones y advertencias

- Discrepancia de nomenclatura: el repositorio se llama `gemma-4-31B-it-assistant-i1-GGUF` pero los parametros reales son ~470M. Cualquier evaluacion debe usar los metadatos del Hub y no el nombre del archivo.
- Perdida de calidad por cuantizacion: las variantes IQ4 e IQ3 introducen error de cuantizacion; no se han publicado benchmarks del checkpoint cuantizado para medir la degradacion frente al modelo base.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad ni de tasas de alucinacion para este checkpoint.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados en la model card.
- Restricciones de licencia: la licencia declarada es Apache 2.0, permisiva para uso comercial, pero debe verificarse contra la licencia del modelo base `google/gemma-4-31B-it-assistant`, que no se detalla en la informacion disponible.
- Compatibilidad de modalidades: aunque el modelo base esta etiquetado como `any-to-any`, no se especifica si las capacidades de vision o audio se conservan tras la cuantizacion GGUF.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.
- Formato de prompt: requiere respetar el formato de turnos Gemma 4 con tokens `<turn|>` y `<eos>`; un formato incorrecto puede degradar la calidad de las respuestas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-assistant
- Repositorio hermano con K-quants estandar: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo IQ4_XS recomendado: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF/resolve/main/gemma-4-31B-it-assistant.i1-IQ4_XS.gguf
- Archivo IQ4_NL: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF/blob/main/gemma-4-31B-it-assistant.i1-IQ4_NL.gguf
- Archivo IQ3_M: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF/blob/main/gemma-4-31B-it-assistant.i1-IQ3_M.gguf
