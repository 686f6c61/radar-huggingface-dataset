# ggufvault/gemma-4-12B-it-assistant-i1-GGUF

## Resumen

Repositorio de cuantizaciones GGUF en formato i1 (iMatrix) del modelo google/gemma-4-12B-it-assistant, publicadas por el usuario ggufvault. Se trata de una variante cuantizada de forma no lineal con proteccion de tensores de salida y embeddings en Q8_0, orientada a inferencia local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repositorio ofrece tres perfiles de cuantizacion: IQ4_NL, IQ4_XS e IQ3_M.

Aunque la nomenclatura del modelo base indica 12B, los metadatos del Hub y la propia model card del repositorio declaran 422.857.220 parametros de pesos completos, con un tamano de repositorio de 1,1 GB y ficheros GGUF de entre 0,38 GB (IQ4_XS) y 0,39 GB (IQ4_NL). La arquitectura declarada es Gemma4UnifiedAssistantForCausalLM, con licencia Apache 2.0 y pipeline de text-generation, y las etiquetas del repositorio incluyen any-to-any y gemma4_unified_assistant, lo que sugiere capacidades multimodales en el modelo base.

Su relevancia actual radica en que permite ejecutar un modelo de la familia Gemma 4 en hardware muy modesto (aproximadamente 1 GB de RAM o VRAM para las cuantizaciones de 4 bits), con una calibracion hibrida que cubre chat multi-turno, tool calling, razonamiento matematico y codigo. El repositorio se actualizo el 28 de diciembre de 2026 y acumula 4353 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedAssistantForCausalLM (gemma4_unified_assistant) |
| Parametros totales | 422.857.220 (segun metadatos del Hub y model card del repositorio) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible en la informacion del repositorio (el benchmark del modelo base evalua MRCR v2 a 128k) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M; calibracion iMatrix con proteccion Q8_0 en salida y embeddings |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien etiquetado como transformers en el Hub) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-12B-it-assistant, con arquitectura Gemma4UnifiedAssistantForCausalLM, orientada a asistencia conversacional y con etiquetas any-to-any que apuntan a entradas y salidas multimodales. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible en la model card proporcionada.

La innovacion destacable de este repositorio es el proceso de cuantizacion: se emplean cuantizaciones no lineales IQ* con iMatrix, calibradas sobre el corpus bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada cubre chat multi-turno, function calling, razonamiento matematico encadenado y fragmentos de codigo. Ademas, se aplica proteccion de tensores (perfil sota_protect) que mantiene en Q8_0 los tensores de salida y embeddings. Los valores por defecto de generacion del modelo fuente son temperature=1.0, top_p=0.95 y top_k=64. El formato de prompt es el Gemma 4 Turn Format, con tokens de parada `<turn|>` y `<eos>`.

## Capacidades

- Generacion de texto y asistencia conversacional con plantilla de turnos propia de Gemma 4.
- Razonamiento matematico y resolucion de problemas: los benchmarks del modelo base incluyen AIME 2026 y GSM8K en la calibracion.
- Generacion de codigo: LiveCodeBench v6 y Codeforces ELO se reportan para el modelo base.
- Tool calling y function calling: la calibracion incluye datos de herramientas y el benchmark Tau2 se reporta para el modelo base.
- Capacidades multimodales declaradas mediante las etiquetas any-to-any y gemma4_unified_assistant: vision (MMMU Pro, MATH-Vision, OmniDocBench) y audio (CoVoST, FLEURS) en las cifras del modelo base.
- Razonamiento de contexto largo: el modelo base reporta MRCR v2 8 needle a 128k.
- Compatibilidad con endpoints y runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se documenta en este repositorio un modo de razonamiento explicito con etiquetas think ni soporte multilingue declarado.

## Casos de uso

- Asistente conversacional local en equipos con poca VRAM: con IQ4_XS (0,38 GB) el modelo cabe en unos 1 GB de memoria, lo que permite desplegar un asistente multi-turno en portatiles sin GPU dedicada mediante Ollama o LM Studio.
- Automatizacion de agentes con tool calling: el formato de turnos de Gemma 4 y la calibracion con datos de function calling permiten integrar el modelo en flujos de agentes que invocan APIs y herramientas encadenadas.
- Generacion y revision de codigo en entornos sin conexion: la calibracion incluye python_code_instructions_18k_alpaca y el modelo base reporta 72,0% en LiveCodeBench v6, lo que lo hace util para autocompletado y explicacion de codigo en IDE locales.
- Resolucion de problemas matematicos paso a paso: la presencia de gsm8k en la calibracion y las cifras de AIME del modelo base lo hacen adecuado para tutoria matematica con razonamiento encadenado.
- Procesamiento de documentos con vision en local: las capacidades multimodales del modelo base (OmniDocBench 1.5 con 0,164 de distancia de edicion, MMMU Pro 69,1%) permiten extraccion y analisis de documentos escaneados siempre que el runtime soporte la entrada de imagen.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita la integracion en productos comerciales sin restricciones adicionales conocidas.
- Prototipado rapido de aplicaciones de IA generativa: el tamano reducido de los ficheros (menos de 0,4 GB) permite descargar y probar el modelo en segundos, ideal para evaluaciones comparativas de cuantizaciones.

## Benchmarks y rendimiento

Las cifras siguientes corresponden al modelo base google/gemma-4-12B-it-assistant antes de la cuantizacion, copiadas de su model card. No se han publicado resultados de benchmarks especificos de las cuantizaciones i1 en la informacion disponible.

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|---|
| MMLU Pro | 77,2% | 82,6% | 85,2% | 69,4% | 60,0% | 67,6% |
| AIME 2026 no tools | 77,5% | 88,3% | 89,2% | 42,5% | 37,5% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% | 52,0% | 44,0% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 940 | 633 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% | 58,6% | 43,4% | 42,4% |
| Tau2 (media de 3) | 69,0% | 68,2% | 76,9% | 42,2% | 24,5% | 16,2% |
| HLE no tools | 5,2% | 8,7% | 19,5% | - | - | - |
| BigBench Extra Hard | 53,0% | 64,8% | 74,4% | 33,1% | 21,9% | 19,3% |
| MMMLU | 83,4% | 86,3% | 88,4% | 76,6% | 67,4% | 70,7% |
| MMMU Pro | 69,1% | 73,8% | 76,9% | 52,6% | 44,2% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,131 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 59,5% | 52,4% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | 28,7% | 23,5% | - |
| CoVoST | 38,5 | - | - | 35,54 | 33,47 | - |
| FLEURS (menor es mejor) | 0,069 | - | - | 0,08 | 0,09 | - |
| MRCR v2 8 needle 128k | 43,4% | 44,1% | 66,4% | 25,4% | 19,1% | 13,5% |

## Requisitos de hardware

- RAM o VRAM minima estimada: aproximadamente 1,0 GB para IQ4_NL (0,39 GB de fichero) e IQ4_XS (0,38 GB de fichero).
- Ficheros disponibles: IQ4_NL 0,39 GB (~4,50 bpw), IQ4_XS 0,38 GB (~4,25 bpw); IQ3_M se lista en la tabla de cuantizaciones, aunque su tamano no aparece en la informacion proporcionada.
- GPU recomendadas: al tratarse de un modelo de 423 millones de parametros con cuantizacion de 4 bits, cabe en cualquier GPU consumer con 2 GB o mas de VRAM; no se requiere A100 ni H100. No disponible informacion de recomendaciones especificas del autor.
- Cabe en GPU consumer: si, en modelos como GTX 1650, RTX 3050, RTX 4060 o superiores; tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Los cuantizados K estandares (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en otro repositorio del mismo autor, ggufvault/gemma-4-12B-it-assistant-GGUF.
- Latencia y throughput: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Este repositorio (gemma-4-12B-it-assistant i1-GGUF) | 422,86M | no disponible | Benchmarks del base: MMLU Pro 77,2%, LiveCodeBench v6 72,0% | apache-2.0 | GGUF iQuant (IQ3_M, IQ4_NL, IQ4_XS) |
| gemma-4-12B-it-assistant-GGUF (K-quants del mismo autor) | 422,86M | no disponible | Benchmarks del base identicos; calidad de cuantizacion distinta | apache-2.0 | GGUF K-quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Gemma 4 E4B (modelo base de la misma familia) | no disponible | no disponible | MMLU Pro 69,4%, LiveCodeBench v6 52,0% | no disponible | no disponible |
| Gemma 3 27B (no think) | no disponible | no disponible | MMLU Pro 67,6%, LiveCodeBench v6 29,1% | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 3 y 4 bits introduce perdida de calidad respecto al modelo base; no se han publicado mediciones de la degradacion exacta en estas cuantizaciones.
- La model card no documenta sesgos conocidos, idiomas soportados ni restricciones de uso adicionales; la licencia declarada es Apache 2.0, sin restricciones comerciales conocidas.
- Riesgo de alucinacion habitual en modelos de lenguaje: no se han publicado tasas de factualidad especificas para este repositorio.
- Discrepancia de nomenclatura: el nombre del modelo indica 12B pero los parametros declarados son 422,86M; conviene verificar el modelo base antes de asumir la escala real.
- El soporte multimodal (vision y audio) depende de que el runtime elegido (llama.cpp, Ollama, LM Studio) soporte los proyectores correspondientes; los ficheros GGUF listados no detallan proyectores multimodales.
- La informacion de longitud de contexto del modelo cuantizado no se proporciona; el benchmark MRCR v2 a 128k corresponde al modelo base y no garantiza el comportamiento tras cuantizar.
- El repositorio es una cuantizacion de terceros (ggufvault), no una publicacion oficial de Google; la trazabilidad de la calibracion depende del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-assistant
- Repositorio hermano con K-quants: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero IQ4_XS: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF/resolve/main/gemma-4-12B-it-assistant.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF/resolve/main/gemma-4-12B-it-assistant.i1-IQ4_NL.gguf
