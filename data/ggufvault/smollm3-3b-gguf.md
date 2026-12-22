# ggufvault/SmolLM3-3B-GGUF

## Resumen

SmolLM3-3B-GGUF es la version cuantizada en formato GGUF del modelo SmolLM3-3B de Hugging Face (HuggingFaceTB), un modelo de lenguaje causal de 3.075 millones de parametros disenado para generacion de texto y conversacion. La cuantizacion la ha realizado el usuario ggufvault mediante llama.cpp, ofreciendo los formatos estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M, listos para su uso en entornos locales como Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base emplea la arquitectura SmolLM3ForCausalLM con una ventana de contexto maxima de 65.536 tokens, lo que lo situa en una categoria poco habitual para su tamano: modelos de 3B con contexto largo real. Soporta ocho idiomas (ingles, frances, espanol, italiano, portugues, chino, arabe y ruso) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que ofrece un equilibrio entre tamano reducido (ejecutable en GPU de consumo), contexto largo (64K) y soporte multilingue amplio, con un formato de pesos optimizado para inferencia local. El repositorio ocupa 10,2 GB e incluye plantilla de chat ChatML compatible con modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3ForCausalLM (transformer causal) |
| Parametros totales | 3.075.098.624 (3,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); ademas existe un repo separado con IQ4_NL, IQ4_XS, IQ3_M (iQuants) |
| Idiomas soportados | en, fr, es, it, pt, zh, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base SmolLM3-3B utiliza la arquitectura SmolLM3ForCausalLM, un transformer causal estandar con 3,08B de parametros y ventana de contexto de 65.536 tokens. La model card del repositorio cuantizado no detalla la composicion del dataset de preentrenamiento ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base HuggingFaceTB/SmolLM3-3B y no se reproducen aqui.

La cuantizacion se ha realizado con llama.cpp mediante K-Quants estaticos. El corpus de calibracion empleado es `bartowski_v6` en su variante GGUFVault v6 Hybrid, que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada cubre conversacion multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo, lo que busca minimizar la degradacion de capacidades tras la cuantizacion en esos dominios concretos. La plantilla de chat es ChatML (compatible con Qwen y con modo thinking), copiada del modelo base y lista para `--jinja` en llama.cpp. Los valores por defecto de muestreo del `generation_config.json` son temperature=0.6 y top_p=0.95.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 65.536 tokens.
- Razonamiento y conocimiento general (evaluado en MMLU, HellaSwag, ARC, PIQA, BoolQ, OpenBookQA).
- Razonamiento matematico (GSM8K, MATH) y generacion de codigo (HumanEval+, MBPP+).
- Soporte de tool calling / function calling: la calibracion incluye function calling y la plantilla ChatML es compatible con flujos de herramientas.
- Modo thinking: la plantilla de chat esta marcada como "Thinking-Ready" y admite etiquetas think para razonamiento explicito.
- Capacidades multilingues en ocho idiomas: ingles, frances, espanol, italiano, portugues, chino, arabe y ruso.
- Procesamiento de contexto largo real, con rendimiento evaluado en Ruler a 32K, 64K y 128K.
- Compatibilidad con runtimes de inferencia local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente conversacional local en espanol: el modelo gestiona dialogos multi-turno con contexto de hasta 64K tokens, adecuado para integrarse en una aplicacion de escritorio o web autoalojada sin dependencia de APIs externas.
- Generacion de codigo en pipelines de desarrollo: soporta function calling y puede integrarse en herramientas tipo copiloto o scripts de CI/CD para autocompletar, explicar o refactorizar fragmentos de codigo, ejecutandose en una GPU de consumo.
- Analisis de documentos largos: con 65.536 tokens de contexto, permite resumir, extraer informacion o responder preguntas sobre contratos, informes tecnicos o articulos extensos en una sola pasada.
- Atencion al cliente automatizada: la combinacion de contexto largo, multilingue y tool calling permite construir agentes que consultan bases de datos o APIs internas durante la conversacion.
- Razonamiento matematico asistido: util para tutoria o resolucion paso a paso de problemas (GSM8K 67,63 en el modelo base), con modo thinking para explicitar el razonamiento.
- Despliegue en entornos con privacidad estricta: al ejecutarse en local con GGUF y llama.cpp, los datos no salen del equipo, lo que encaja en sectores regulados (sanidad, legal, administracion publica).
- Prototipado rapido de aplicaciones de IA generativa: el formato GGUF y la compatibilidad con Ollama y LM Studio permiten levantar un endpoint de generacion en minutos para validar ideas antes de pasar a modelos mayores.
- Traduccion y procesamiento multilingue: cubre ocho idiomas, incluido espanol, frances, italiano y portugues, para tareas de traduccion, clasificacion o extraccion en entornos europeos.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo base SmolLM3-3B antes de la cuantizacion, copiados de su model card. No hay benchmarks especificos del modelo cuantizado publicados en la informacion disponible.

| Categoria | Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3-3.2B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Razonamiento y sentido comun | HellaSwag | 76,15 | 74,19 | 75,52 | 60,52 | 74,37 |
| | ARC-CF (media) | 65,61 | 59,81 | 58,58 | 55,88 | 62,11 |
| | Winogrande | 58,88 | 61,41 | 58,72 | 57,06 | 59,59 |
| | CommonsenseQA | 55,28 | 49,14 | 60,60 | 48,98 | 52,99 |
| Conocimiento | MMLU-CF (media) | 44,13 | 42,93 | 41,32 | 39,11 | 47,65 |
| | MMLU Pro CF | 19,61 | 16,66 | 16,42 | 18,04 | 24,92 |
| | MMLU Pro MCF | 32,70 | 31,32 | 25,07 | 30,39 | 41,07 |
| | PIQA | 78,89 | 78,35 | 78,51 | 75,35 | 77,58 |
| | OpenBookQA | 40,60 | 40,20 | 42,00 | 36,40 | 42,40 |
| | BoolQ | 78,99 | 73,61 | 75,33 | 74,46 | 74,28 |
| Codigo y matematicas | HumanEval+ | 30,48 | 34,14 | 25,00 | 43,29 | 54,87 |
| | MBPP+ | 52,91 | 52,11 | 38,88 | 59,25 | 63,75 |
| | MATH (4-shot) | 46,10 | 40,10 | 7,44 | 41,64 | 51,20 |
| | GSM8K (5-shot) | 67,63 | 70,13 | 25,92 | 65,88 | 74,14 |
| Contexto largo | Ruler 32k | 76,35 | 75,93 | 77,58 | 70,63 | 83,98 |
| | Ruler 64k | 67,85 | 64,90 | 72,93 | 57,18 | 60,29 |
| | Ruler 128k | 61,03 | 62,23 | 71,30 | 43,03 | 47,23 |

Resultados multilingues del modelo base (seleccion):

| Idioma | Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Frances | MLMM Hellaswag | 63,94 | 57,47 | 57,66 | 51,26 | 61,00 |
| | Belebele | 51,00 | 51,55 | 49,22 | 49,44 | 55,00 |
| | Global MMLU (CF) | 38,37 | 34,22 | 33,71 | 34,94 | 41,80 |
| | Flores-200 (5-shot) | 62,85 | 61,38 | 62,89 | 58,68 | 65,76 |
| Espanol | MLMM Hellaswag | 65,85 | 58,25 | 59,39 | 52,40 | 61,85 |
| | Belebele | 47,00 | 48,88 | 47,00 | 47,56 | 50,33 |
| | Global MMLU (CF) | 38,51 | 35,84 | 35,60 | 34,79 | 41,22 |
| | Flores-200 (5-shot) | 48,25 | 50,00 | 44,45 | 46,93 | 50,16 |
| Aleman | MLMM Hellaswag | 59,56 | 49,99 | 53,19 | 46,10 | 56,43 |
| | Belebele | 48,44 | 47,88 | 46,22 | 48,00 | 53,44 |
| | Global MMLU (CF) | 35,10 | 33,19 | 32,60 | 32,73 | 38,70 |
| | Flores-200 (5-shot) | 56,60 | 50,63 | 54,95 | 52,58 | 50,48 |
| Italiano | MLMM Hellaswag | 62,49 | 53,21 | 54,96 | 48,72 | 58,76 |
| | Belebele | 46,44 | 44,77 | 43,88 | 44,00 | 48,78 |
| | Global MMLU (CF) | 36,99 | 33,91 | 32,79 | 35,37 | 39,26 |

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (3,08B parametros):
  - Q8_0: aproximadamente 3,5-4 GB de VRAM mas overhead de contexto.
  - Q6_K: aproximadamente 2,8-3,2 GB.
  - Q5_K_M: aproximadamente 2,4-2,8 GB.
  - Q4_K_M: aproximadamente 2,0-2,4 GB.
  - Con contexto de 64K tokens, el overhead de KV cache puede anadir varios GB adicionales; para contextos largos se recomienda al menos 8 GB de VRAM.
- GPU recomendadas:
  - Consumer: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 (holgada para todas las cuantizaciones).
  - Profesional: A100, H100, L40S, aunque el modelo es sobredimensionado para estas GPUs en terminos de capacidad.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4_K_M o Q5_K_M con contexto moderado; para contexto completo de 64K se recomienda 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien compatible con transformers si se usa el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento (MMLU-CF) | Disponibilidad |
|---|---|---|---|---|---|---|
| SmolLM3-3B-GGUF | 3,08B | 65.536 | Apache 2.0 | GGUF | 44,13 (base) | Hugging Face |
| Qwen2.5-3B | 3B | 32.768 (segun modelo base) | Apache 2.0 | safetensors, GGUF | 42,93 | Hugging Face |
| Llama 3.2 3B | 3,2B | 128.000 | Llama 3.2 Community License | safetensors, GGUF | 41,32 | Hugging Face, Meta |
| Qwen3-4B-Base | 4B | 32.768 | Apache 2.0 | safetensors, GGUF | 47,65 | Hugging Face |

SmolLM3-3B destaca en contexto largo (Ruler 64k: 67,85 frente a 64,90 de Qwen2.5-3B) y en razonamiento multilingue (MLMM Hellaswag en espanol: 65,85 frente a 58,25 de Qwen2.5-3B y 59,39 de Llama 3.2 3B). En cambio, Qwen3-4B-Base supera a SmolLM3-3B en la mayoria de metricas de conocimiento y codigo, y Qwen2.5-3B es ligeramente superior en GSM8K (70,13 frente a 67,63). La ventaja de SmolLM3-3B-GGUF es la combinacion de contexto de 64K, licencia Apache 2.0 sin restricciones y disponibilidad en cuantizaciones ligeras para ejecucion local.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; como modelo entrenado con datos web, es previsible que herede sesgos de genero, raza y origen cultural.
- Riesgo de alucinacion: presente, como en cualquier modelo de 3B; en tareas de conocimiento factual (MMLU-CF 44,13) el margen de error es notable.
- Limitaciones de contexto: aunque la ventana es de 65.536 tokens, el rendimiento en Ruler 128k cae a 61,03, lo que sugiere degradacion mas alla de 64K; no se recomienda superar el contexto declarado.
- Limitaciones de idioma: los ocho idiomas soportados tienen calidad desigual; el espanol rinde bien en comprension (MLMM Hellaswag 65,85) pero Flores-200 5-shot es 48,25, inferior a Qwen2.5-3B (50,00).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales conocidas.
- Caveats para produccion: el modelo cuantizado puede degradar ligeramente respecto al base en tareas sensibles a precision numerica (matematicas, codigo); se recomienda validar en el dominio concreto antes de desplegar. La cuantizacion Q4_K_M es la mas agresiva de las ofrecidas y la que mayor perdida puede introducir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del proceso de cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/SmolLM3-3B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Modelo base upstream: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Repositorio de iQuants (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/SmolLM3-3B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
