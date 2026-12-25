# ggufvault/SmolLM3-3B-GGUF

## Resumen

SmolLM3-3B-GGUF es la version cuantizada en formato GGUF del modelo base HuggingFaceTB/SmolLM3-3B, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 3.075 millones de parametros (3,08B) con arquitectura SmolLM3ForCausalLM y una ventana de contexto maxima de 65.536 tokens, orientado a despliegue local en entornos con recursos limitados.

El modelo original procede de Hugging Face (HuggingFaceTB) y esta disponible bajo licencia Apache 2.0, lo que permite uso comercial y modificacion. La version GGUF facilita su ejecucion en runtimes como llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU dedicada en configuraciones de baja cuantizacion.

La relevancia actual radica en que ofrece un equilibrio entre tamano (3B), contexto largo (64K) y soporte multilingue en ocho idiomas (ingles, frances, espanol, italiano, portugues, chino, arabe y ruso), con plantilla de chat ChatML compatible con modos de razonamiento (etiquetas think). El repositorio incluye cuantizaciones estaticas K-Quant: Q8_0, Q6_K, Q5_K_M y Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 3.075.098.624 (3,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | en, fr, es, it, pt, zh, ar, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolLM3ForCausalLM, un transformer causal decoder-only de 3,08B parametros con un contexto maximo de 65.536 tokens. El repo GGUF es una conversion directa del modelo base HuggingFaceTB/SmolLM3-3B mediante llama.cpp, utilizando cuantizacion estatica K-Quant en cuatro variantes (Q8_0, Q6_K, Q5_K_M y Q4_K_M). La plantilla de chat es ChatML (compatible con Qwen y modos de razonamiento con etiquetas think), copiada del modelo original, lista para usar con `--jinja`.

El proceso de cuantizacion emplea como corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid), con una composicion estratificada multi-dominio que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, cubriendo chat multi-turno, llamadas a funciones/herramientas, razonamiento matematico encadenado y fragmentos de codigo. Los parametros de muestreo por defecto del modelo base son temperature=0.6 y top_p=0.95. No se dispone de detalles sobre el numero de tokens de entrenamiento, composicion completa del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 64K tokens.
- Razonamiento y sentido comun (evaluado en HellaSwag, ARC-CF, Winogrande, CommonsenseQA).
- Conocimiento general y comprension (MMLU-CF, MMLU Pro, PIQA, BoolQ).
- Generacion de codigo (HumanEval+, MBPP+) y matematicas (MATH 4-shot, GSM8K 5-shot).
- Soporte de contexto largo, con rendimiento evaluado en Ruler 32k/64k/128k.
- Capacidades multilingues en ocho idiomas: ingles, frances, espanol, italiano, portugues, chino, arabe y ruso.
- Plantilla de chat ChatML compatible con modos de razonamiento (etiquetas think).
- Compatible con tool calling segun la calibracion del modelo original (incluida en el corpus de cuantizacion).

## Casos de uso

- Asistente conversacional local en espanol: el modelo puede mantener dialogos multi-turno con hasta 65.536 tokens de contexto, adecuado para atencion al cliente o asistentes personales ejecutados en portatiles sin GPU dedicada mediante Q4_K_M.
- Generacion de codigo en entornos de desarrollo offline: con HumanEval+ de 30,48 y MBPP+ de 52,91 en el modelo base, puede integrarse en editores o pipelines de CI/CD locales con Ollama o llama.cpp para autocompletado y generacion de funciones.
- Procesamiento de documentos largos: la ventana de 64K tokens (Ruler 64k: 67,85) permite resumir contratos, articulos o informes extensos sin fragmentacion agresiva.
- Traduccion y tareas multilingues en ocho idiomas: util para prototipos de traduccion o clasificacion multilingue en aplicaciones con presupuesto de inferencia reducido.
- Razonamiento matematico en entornos educativos: GSM8K 5-shot de 67,63 y MATH 4-shot de 46,10 permiten resolver problemas paso a paso con la plantilla ChatML y modo de razonamiento.
- Despliegue edge y dispositivos con recursos limitados: las cuantizaciones Q4_K_M y Q5_K_M reducen el peso a unos pocos GB, permitiendo ejecucion en Raspberry Pi, Mini-PC o telefonos via llama.cpp.
- Prototipado rapido de agentes con tool calling: la calibracion incluye datos de llamadas a funciones, y la compatibilidad con LM Studio y Open WebUI facilita experimentar con flujos multi-paso.
- Investigacion academica sobre cuantizacion: el repo permite comparar el efecto de Q8_0 frente a Q4_K_M en tareas de razonamiento y codigo con un modelo de referencia bien documentado.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base SmolLM3-3B antes de cuantizar, copiados de la model card del repositorio.

| Categoria | Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Razonamiento | HellaSwag | **76,15** | 74,19 | 75,52 | 60,52 | 74,37 |
| Razonamiento | ARC-CF (media) | **65,61** | 59,81 | 58,58 | 55,88 | 62,11 |
| Razonamiento | Winogrande | 58,88 | **61,41** | 58,72 | 57,06 | 59,59 |
| Razonamiento | CommonsenseQA | 55,28 | 49,14 | **60,60** | 48,98 | 52,99 |
| Conocimiento | MMLU-CF (media) | 44,13 | 42,93 | 41,32 | 39,11 | **47,65** |
| Conocimiento | MMLU Pro CF | 19,61 | 16,66 | 16,42 | 18,04 | **24,92** |
| Conocimiento | MMLU Pro MCF | 32,70 | 31,32 | 25,07 | 30,39 | **41,07** |
| Conocimiento | PIQA | **78,89** | 78,35 | 78,51 | 75,35 | 77,58 |
| Conocimiento | OpenBookQA | 40,60 | 40,20 | 42,00 | 36,40 | **42,40** |
| Conocimiento | BoolQ | **78,99** | 73,61 | 75,33 | 74,46 | 74,28 |
| Codigo | HumanEval+ | 30,48 | 34,14 | 25,00 | 43,29 | **54,87** |
| Codigo | MBPP+ | 52,91 | 52,11 | 38,88 | 59,25 | **63,75** |
| Matematicas | MATH (4-shot) | 46,10 | 40,10 | 7,44 | 41,64 | **51,20** |
| Matematicas | GSM8K (5-shot) | 67,63 | 70,13 | 25,92 | 65,88 | **74,14** |
| Contexto largo | Ruler 32k | 76,35 | 75,93 | 77,58 | 70,63 | **83,98** |
| Contexto largo | Ruler 64k | 67,85 | 64,90 | **72,93** | 57,18 | 60,29 |
| Contexto largo | Ruler 128k | 61,03 | 62,23 | **71,30** | 43,03 | 47,23 |

Resultados multilingues del modelo base:

| Idioma | Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Frances | MLMM HellaSwag | **63,94** | 57,47 | 57,66 | 51,26 | 61,00 |
| Frances | Belebele | 51,00 | 51,55 | 49,22 | 49,44 | **55,00** |
| Frances | Global MMLU (CF) | 38,37 | 34,22 | 33,71 | 34,94 | **41,80** |
| Frances | Flores-200 (5-shot) | 62,85 | 61,38 | 62,89 | 58,68 | **65,76** |
| Espanol | MLMM HellaSwag | **65,85** | 58,25 | 59,39 | 52,40 | 61,85 |
| Espanol | Belebele | 47,00 | 48,88 | 47,00 | 47,56 | **50,33** |
| Espanol | Global MMLU (CF) | 38,51 | 35,84 | 35,60 | 34,79 | **41,22** |
| Espanol | Flores-200 (5-shot) | 48,25 | 50,00 | 44,45 | 46,93 | **50,16** |
| Aleman | MLMM HellaSwag | **59,56** | 49,99 | 53,19 | 46,10 | 56,43 |
| Aleman | Belebele | 48,44 | 47,88 | 46,22 | 48,00 | **53,44** |
| Aleman | Global MMLU (CF) | 35,10 | 33,19 | 32,60 | 32,73 | **38,70** |
| Aleman | Flores-200 (5-shot) | **56,60** | 50,63 | 54,95 | 52,58 | 50,48 |
| Italiano | MLMM HellaSwag | **62,49** | 53,21 | 54,96 | 48,72 | 58,76 |
| Italiano | Belebele | 46,44 | 44,77 | 43,88 | 44,00 | **48,78** |
| Italiano | Global MMLU (CF) | 36,99 | 33,91 | 32,79 | 35,37 | **39,26** |

## Requisitos de hardware

- VRAM estimada para inferencia (modelo base de 3,08B parametros, sin contar cache KV):
  - Q8_0: aproximadamente 3,5-3,8 GB de pesos.
  - Q6_K: aproximadamente 2,7-3,0 GB.
  - Q5_K_M: aproximadamente 2,3-2,5 GB.
  - Q4_K_M: aproximadamente 1,9-2,1 GB.
  - La cache KV para 64K tokens puede anadir varios GB dependiendo del backend y precisions.
- GPU recomendadas: A100, H100 o L4 para inferencia batched o de alto throughput; RTX 4090 o RTX 3090 como referencia consumer de gama alta.
- Cabe en GPU consumer: si, en tarjetas con 4-8 GB de VRAM para Q4_K_M y Q5_K_M, y en 8-12 GB para Q8_0 con contexto moderado. Tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (los mencionados en la model card); tambien cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependen del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| SmolLM3-3B-GGUF (este repo) | 3,08B | 64K | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Multilingue en 8 idiomas, ChatML + etiquetas think |
| Qwen2.5-3B | ~3B | no disponible en la fuente | no disponible | safetensors y GGUF comunitarios | Referencia en la tabla de benchmarks; HumanEval+ 34,14 |
| Llama3.2-3B | ~3,2B | no disponible en la fuente | no disponible | safetensors y GGUF comunitarios | Mejor en Ruler 32k-128k segun los datos citados |
| Qwen3-4B-Base | ~4B | no disponible en la fuente | no disponible | safetensors y GGUF comunitarios | Lidera MMLU, codigo y matematicas en la comparativa |

Segun los datos del modelo base, SmolLM3-3B destaca en HellaSwag (76,15), ARC-CF (65,61) y BoolQ (78,99) frente a Qwen2.5-3B y Llama3.2-3B, mientras que Qwen3-4B-Base lidera en conocimiento, codigo y matematicas a costa de mayor tamano.

## Limitaciones y advertencias

- Alucinaciones: como todo LLM de 3B parametros, puede generar contenido plausible pero incorrecto, especialmente en tareas de conocimiento factual (MMLU-CF 44,13).
- Rendimiento inferior en codigo y matematicas frente a Qwen3-4B-Base (HumanEval+ 30,48 frente a 54,87), lo que limita su uso en tareas exigentes.
- La cuantizacion introduce perdida adicional de precision respecto al modelo base; el grado de degradacion no esta documentado en la model card.
- Idiomas: aunque soporta ocho idiomas, el rendimiento fuera de ingles puede variar y no se han publicado datos para arabe, ruso, portugues o chino.
- Contexto: aunque la ventana es de 64K, la degradacion en Ruler 64k (67,85) y 128k (61,03) sugiere que el uso intensivo a longitudes maximas no mantiene la calidad de contextos cortos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo cuantizado debe heredar las condiciones del modelo base; verificar obligaciones de atribucion.
- Calibracion: las cuantizaciones se generaron con un corpus especifico (bartowski_v6) que puede no representar dominios muy especializados.
- La plantilla ChatML utilizada esta copiada del modelo base; cambios manuales en prompts pueden alterar el comportamiento del modo de razonamiento.
- Localizacion: la model card esta en ingles; terminos como "Q-Quant" o "thinking" aparecen sin traducir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/SmolLM3-3B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Modelo base upstream: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Repo alternativo i1-GGUF (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/SmolLM3-3B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
