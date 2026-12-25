# ggufvault/gemma-4-12B-it-assistant-i1-GGUF

## Resumen

`ggufvault/gemma-4-12B-it-assistant-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato i1 (iMatrix) del modelo `google/gemma-4-12B-it-assistant`, publicado por el usuario ggufvault el 15 de diciembre de 2026. No es un modelo entrenado desde cero: es una distribucion de pesos cuantizados derivada del checkpoint original de Google, pensada para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base pertenece a la familia Gemma 4 y se presenta como un modelo unificado "any-to-any" (texto, vision y audio) con arquitectura `Gemma4UnifiedAssistantForCausalLM` (`gemma4_unified_assistant`). Los metadatos del Hub cifran los pesos en 422.857.220 parametros, aunque la nomenclatura del checkpoint indica 12B; esta discrepancia debe tenerse en cuenta al planificar el despliegue. El repositorio ocupa 1,1 GB en total y los ficheros individuales IQ4_NL, IQ4_XS e IQ3_M rondan los 0,38-0,39 GB, lo que permite ejecutar el modelo integramente en GPU consumer.

Su relevancia actual es practica: ofrece cuantizaciones no lineales IQ* con proteccion de tensores de salida y embeddings (perfil `sota_protect`), calibradas con un corpus hibrido que mezcla chat multi-turno, llamadas a herramientas, codigo y cadenas de razonamiento. La licencia publicada es Apache 2.0, lo que facilita su adopcion en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedAssistantForCausalLM` (`gemma4_unified_assistant`) |
| Parametros totales | 422.857.220 segun metadatos del Hub; el nombre del checkpoint indica 12B (dato contradictorio, no disponible un valor verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo base evalua MRCR v2 a 128k) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (4 bits no lineal, ~4,25-4,50 bpw); IQ3_M (3 bits); series Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano `ggufvault/gemma-4-12B-it-assistant-GGUF` |
| Idiomas soportados | no disponibles (los metadatos no enumeran idiomas; el modelo base reporta resultados MMMLU multilingues) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en safetensors/transformers en el checkpoint original de Google) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `Gemma4UnifiedAssistantForCausalLM`, identificada como `gemma4_unified_assistant`, una variante multimodal de tipo "any-to-any" de la familia Gemma 4 que procesa texto, imagen y audio. No se dispone de informacion detallada sobre el numero de capas, dimension de atencion ni tipos de capas internas del checkpoint cuantizado.

Los datos de entrenamiento del modelo base no se detallan en la informacion disponible, por lo que no es posible indicar numero de tokens, composicion del corpus ni si se aplicaron RLHF o DPO. Si se describe el proceso de calibracion de las cuantizaciones: corpus `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, herramientas, codigo y CoT), construido con `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Las cuantizaciones aplican proteccion de tensores de salida y embeddings con Q8_0 y un perfil `sota_protect`. Los valores por defecto de muestreo del modelo base son `temperature=1.0`, `top_p=0.95` y `top_k=64`. El formato de prompt emplea el turno de Gemma 4 (`<bos><|turn>system`, `<|turn>user`, `<|turn>model`) con tokens de parada `<turn|>` y `<eos>`.

## Capacidades

- Generacion de texto con razonamiento y cadenas de pensamiento (el modelo base reporta resultados en AIME 2026, GPQA Diamond y BigBench Extra Hard).
- Escritura y razonamiento sobre codigo (LiveCodeBench v6, Codeforces ELO).
- Matematicas de nivel de competicion y aritmetica (AIME 2026, GSM8K en calibracion).
- Capacidades multimodales: vision (MMMU Pro, MATH-Vision, OmniDocBench 1.5, MedXPertQA MM) y audio (CoVoST, FLEURS) segun las cifras del modelo base.
- Soporte de llamadas a herramientas y agentes (Tau2 average over 3: 69,0 % en la version 12B Unified).
- Procesamiento de contexto largo (MRCR v2 8 needle a 128k: 43,4 % en la version 12B Unified).
- Capacidades multilingues segun MMMLU (83,4 % en la version 12B Unified), aunque la lista de idiomas no esta publicada en esta ficha.
- Ejecucion local cualificada: los ficheros GGUF son compatibles con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente de desarrollo en local: con IQ4_XS (~0,38 GB) se puede ejecutar en portatiles con 8-16 GB de RAM y obtener ayuda de codigo sin enviar datos a la nube, aprovechando los resultados de LiveCodeBench v6 del modelo base.
- Agente de automatizacion con llamadas a herramientas: el modelo base obtiene 69,0 % en Tau2, por lo que resulta adecuado para orquestar APIs en pipelines internos con la plantilla de turnos de Gemma 4.
- Analisis de documentos e imagenes en escritorio: las capacidades de vision del modelo base (MATH-Vision 79,7 %, MMMU Pro 69,1 %) permiten extraer y razonar sobre capturas, diagramas o PDF escaneados en un entorno sin conexion.
- Atencion al cliente multilingue: el rendimiento MMMLU del 83,4 % y la ventana de contexto larga permiten conversaciones multi-turno con historial extenso, siempre que se valide la lista de idiomas efectiva en produccion.
- Razonamiento matematico y analisis tecnico: los resultados en AIME y GPQA Diamond justifican su uso como asistente de resolucion de problemas en herramientas internas de formacion o evaluacion.
- Evaluacion de cuantizaciones en investigacion: el repositorio es un caso practico para comparar IQ4_NL, IQ4_XS e IQ3_M frente a los K-quants del repo hermano, midiendo degradacion con el corpus de calibracion dado.
- Prototipado rapido en LM Studio u Ollama: la disponibilidad de ficheros de menos de 400 MB permite iterar en un portatil sin GPU dedicada.
- Transcripcion y traduccion de audio en local, si se confirman las capacidades de audio heredadas del modelo base (CoVoST 38,5 y FLEURS 0,069 en la version 12B Unified).

## Benchmarks y rendimiento

Los valores siguientes provienen del modelo base `google/gemma-4-12B-it-assistant` antes de cuantizar, segun la model card del repositorio.

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 E4B | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 77,2 % | 82,6 % | 69,4 % | 67,6 % |
| AIME 2026 no tools | 77,5 % | 88,3 % | 42,5 % | 20,8 % |
| LiveCodeBench v6 | 72,0 % | 77,1 % | 52,0 % | 29,1 % |
| Codeforces ELO | 1659 | 1718 | 940 | 110 |
| GPQA Diamond | 78,8 % | 82,3 % | 58,6 % | 42,4 % |
| Tau2 (media de 3) | 69,0 % | 68,2 % | 42,2 % | 16,2 % |
| HLE no tools | 5,2 % | 8,7 % | no disponible | no disponible |
| BigBench Extra Hard | 53,0 % | 64,8 % | 33,1 % | 19,3 % |
| MMMLU | 83,4 % | 86,3 % | 76,6 % | 70,7 % |
| MMMU Pro | 69,1 % | 73,8 % | 52,6 % | 49,7 % |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,181 | 0,365 |
| MATH-Vision | 79,7 % | 82,4 % | 59,5 % | 46,0 % |
| MedXPertQA MM | 48,7 % | 58,1 % | 28,7 % | no disponible |
| CoVoST | 38,5 | no disponible | 35,54 | no disponible |
| FLEURS (menor es mejor) | 0,069 | no disponible | 0,08 | no disponible |
| MRCR v2 8 needle 128k | 43,4 % | 44,1 % | 25,4 % | 13,5 % |

No se han publicado resultados de benchmarks para las versiones cuantizadas IQ4_NL, IQ4_XS o IQ3_M en la informacion disponible; los valores anteriores son de referencia previa a la cuantizacion.

## Requisitos de hardware

- VRAM/RAM minima estimada por fichero: IQ4_XS ~1,0 GB, IQ4_NL ~1,0 GB (tabla del autor); IQ3_M no indica minimo, aunque su tamano es inferior a IQ4_XS.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM (GTX 1650 4 GB, RTX 3060 6-12 GB, RTX 4060, RTX 4090) es suficiente para las cuantizaciones IQ4; para las series K-quant mas grandes del repo hermano se recomienda RTX 3060 12 GB o superior.
- Cabe en GPU consumer: si, incluso en GPU de gama de entrada; tambien es viable en CPU con 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el modelo base puede servirse con transformers o frameworks equivalentes.
- Latencia y throughput: no disponibles; dependeran fuertemente del backend (CPU frente a GPU) y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 12B Unified (este repositorio, cuantizado) | 12B nominales (422.857.220 en metadatos) | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 12B Unified (original) | 12B nominales | 128k probados en MRCR | Apache 2.0 | Safetensors en Hugging Face |
| Gemma 4 E4B | 4B efectivos | no disponible | Apache 2.0 | Hugging Face |
| Gemma 4 26B A4B (MoE) | 26B totales, 4B activos | no disponible | Apache 2.0 | Hugging Face |
| Gemma 3 27B (no think) | 27B | no disponible | Gemma License (no confirmada en esta informacion) | Hugging Face |

Comparado con el original, el repositorio cuantizado reduce el peso a 0,38-0,39 GB con posible perdida de precision, pero permite despliegue local en hardware modesto. Frente a E4B, la version 12B Unified obtiene mejores resultados en todos los benchmarks reportados (por ejemplo, GPQA Diamond 78,8 % frente a 58,6 % y LiveCodeBench v6 72,0 % frente a 52,0 %) a cambio de mayor consumo. Frente a Gemma 3 27B, supera ampliamente en razonamiento y codigo.

## Limitaciones y advertencias

- Se ha observado una discrepancia entre el nombre del checkpoint (12B) y los parametros reportados en los metadatos del Hub (422.857.220). Conviene verificar el tamano real antes de dimensionar el despliegue.
- Las cuantizaciones IQ* de 3 y 4 bits introducen perdida de precision frente a los pesos originales, especialmente en tareas de razonamiento largo; no se han publicado evaluaciones cuantizadas.
- Riesgo de alucinacion inherente a los modelos generativos; el modelo base obtiene solo 5,2 % en HLE no tools, lo que indica limitaciones en conocimiento enciclopedico profundo.
- La lista de idiomas soportados no esta publicada en este repositorio; debe validarse el comportamiento multilingue antes de usarlo en produccion.
- No se indican sesgos conocidos en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base por si existieran condiciones adicionales no reflejadas en esta ficha.
- El rendimiento en contexto largo a 128k (43,4 % en MRCR v2) indica perdida de precision significativa respecto a ventanas cortas, por lo que no se recomienda asumir recuperacion fiable de informacion en ventanas muy extensas sin validacion.
- El repositorio contiene tres variantes IQ; elegir una requiere evaluar el equilibrio tamano-calidad en el caso de uso concreto, ya que no se aportan metricas por cuantizacion.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-assistant
- Repositorio de K-quants: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero IQ4_XS: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF/resolve/main/gemma-4-12B-it-assistant.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF/resolve/main/gemma-4-12B-it-assistant.i1-IQ4_NL.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion `teknium/OpenHermes-2.5`: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset `openai/gsm8k`: https://huggingface.co/datasets/openai/gsm8k
- Dataset `iamtarun/python_code_instructions_18k_alpaca`: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
