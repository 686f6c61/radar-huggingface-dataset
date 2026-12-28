# ggufvault/SmolLM3-3B-i1-GGUF

## Resumen

SmolLM3-3B-i1-GGUF es una distribucion cuantizada en formato GGUF del modelo SmolLM3-3B de HuggingFaceTB, preparada por el usuario ggufvault con el metodo iMatrix (perfiles no lineales IQ4_NL, IQ4_XS e IQ3_M). El modelo base es un transformer decoder-only de 3.075 millones de parametros con una ventana de contexto de 65.536 tokens, disenado para generacion de texto y conversacion en ocho idiomas: ingles, frances, espanol, italiano, portugues, chino, arabe y ruso. La relevancia de esta distribucion radica en que permite ejecutar un modelo de 3B con contexto de 64K en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, manteniendo la plantilla de chat ChatML y los tensores de salida y embedding protegidos en Q8_0.

Frente a los cuantizados K-Quants clasicos (Q8_0, Q6_K, Q5_K_M, Q4_K_M), publicados en otro repositorio del mismo autor, esta edicion i1-GGUF emplea cuantizacion no lineal guiada por una matriz de importancia (imatrix) calibrada con un corpus hibrido que mezcla chat multi-turno, tool calling, razonamiento matematico y codigo. El resultado son ficheros mas compactos para presupuestos de VRAM ajustados, a costa de una perdida de precision mayor que la de las variantes de 4 y 5 bits.

La licencia Apache 2.0 del modelo base se mantiene en la distribucion cuantizada, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.075.098.624 (3,08B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); tensores de salida y embedding en Q8_0 |
| Idiomas soportados | en, fr, es, it, pt, zh, ar, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 3,08B parametros identificado en la model card como SmolLM3ForCausalLM, con una ventana de contexto maxima de 65.536 tokens. La plantilla de conversacion es ChatML (denominada "Qwen / Thinking-Ready" en la model card) heredada de HuggingFaceTB/SmolLM3-3B, lista para usar con la opcion `--jinja` de llama.cpp. Los parametros de muestreo por defecto del `generation_config.json` son temperature=0,6 y top_p=0,95.

La cuantizacion se realiza con llama.cpp aplicando el perfil `sota_protect` sobre cuantizaciones IQ no lineales. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid, chat + tool + code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se detalla en la informacion disponible si el modelo base fue entrenado con RLHF o DPO, ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Ventana de contexto extensa de 64K tokens, con soporte documentado de hasta 128K en el modelo base.
- Razonamiento y sentido comun (evaluado con HellaSwag, ARC, Winogrande, CommonsenseQA).
- Conocimiento general (MMLU, MMLU Pro CF/MCF, PIQA, BoolQ).
- Generacion de codigo (HumanEval+, MBPP+) y matematicas (MATH 4-shot, GSM8K 5-shot).
- Capacidad multilingue en ingles, frances, espanol, italiano, portugues, chino, arabe y ruso; el corpus de calibracion incluye tool calling y codigo, lo que ayuda a preservar esas capacidades tras la cuantizacion.
- Compatibilidad con la familia de plantillas "thinking-ready" de Qwen; la model card no documenta explicitamente el modo thinking, por lo que debe verificarse en tiempo de ejecucion.
- No se ha documentado soporte de vision, audio ni modalidades distintas al texto.

## Casos de uso

- Chat local en portatil: con IQ3_M o IQ4_XS el modelo puede cargarse en GPU de consumo o incluso en CPU via llama.cpp/Ollama, permitiendo asistentes conversacionales sin conexion en un portatil con 8-16 GB de RAM.
- Atencion al cliente en espanol: la ventana de 64K permite mantener conversaciones multi-turno con historial extenso, y la evaluacion en espanol del modelo base (MMLU Global CF 38,51 y MLMM HellaSwag 65,85) es competitiva dentro de la categoria 3B.
- Asistente de programacion integrado en IDE: la cuantizacion se calibro con codigo Python (python_code_instructions_18k_alpaca) y la model card incluye MBPP+ 52,91 y HumanEval+ 30,48 del modelo base, adecuado para autocompletado, explicacion de codigo y generacion de tests.
- Generacion de resumenes de documentos largos: con 64K tokens de contexto y un buen resultado en Ruler 64K (67,85), el modelo puede resumir informes extensos sin troceo adicional.
- Pipeline de agentes con tool calling: la plantilla ChatML y el corpus de calibracion con tool calling hacen viable integrarlo en frameworks de agentes (OpenAI-compatible endpoints, Ollama) para tareas multi-paso.
- Prototipado academico sin GPU dedicada: investigadores que necesiten un modelo multilingue de referencia en 8 idiomas pueden desplegarlo en un servidor CPU para experimentos reproducibles.
- Aplicaciones multilingues europeas: el soporte simultaneo de en, fr, es, it y pt con resultados Hispanicos competitivos (MMLU Global CF 35-38 en esos idiomas) lo hace adecuado para herramientas internas de traduccion y generacion de contenido en equipos internacionales.

## Benchmarks y rendimiento

Los datos proceden del modelo base (antes de cuantizacion) segun la model card; no se han publicado mediciones especificas de los ficheros GGUF i1.

| Categoria | Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3-3.2B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Sentido comun | HellaSwag | 76,15 | 74,19 | 75,52 | 60,52 | 74,37 |
| Sentido comun | ARC-CF (media) | 65,61 | 59,81 | 58,58 | 55,88 | 62,11 |
| Sentido comun | Winogrande | 58,88 | 61,41 | 58,72 | 57,06 | 59,59 |
| Sentido comun | CommonsenseQA | 55,28 | 49,14 | 60,60 | 48,98 | 52,99 |
| Conocimiento | MMLU-CF (media) | 44,13 | 42,93 | 41,32 | 39,11 | 47,65 |
| Conocimiento | MMLU Pro CF | 19,61 | 16,66 | 16,42 | 18,04 | 24,92 |
| Conocimiento | MMLU Pro MCF | 32,70 | 31,32 | 25,07 | 30,39 | 41,07 |
| Conocimiento | PIQA | 78,89 | 78,35 | 78,51 | 75,35 | 77,58 |
| Conocimiento | BoolQ | 78,99 | 73,61 | 75,33 | 74,46 | 74,28 |
| Codigo | HumanEval+ | 30,48 | 34,14 | 25,00 | 43,29 | 54,87 |
| Codigo | MBPP+ | 52,91 | 52,11 | 38,88 | 59,25 | 63,75 |
| Matematicas | MATH (4-shot) | 46,10 | 40,10 | 7,44 | 41,64 | 51,20 |
| Matematicas | GSM8K (5-shot) | 67,63 | 70,13 | 25,92 | 65,88 | 74,14 |
| Contexto largo | Ruler 32K | 76,35 | 75,93 | 77,58 | 70,63 | 83,98 |
| Contexto largo | Ruler 64K | 67,85 | 64,90 | 72,93 | 57,18 | 60,29 |
| Contexto largo | Ruler 128K | 61,03 | 62,23 | 71,30 | 43,03 | 47,23 |

Rendimiento en espanol segun la model card del modelo base:

| Metrica | SmolLM3 3B | Qwen2.5-3B | Llama3.2 3B | Qwen3 1.7B | Qwen3 4B |
|---|---|---|---|---|---|
| MLMM Hellaswag | 65,85 | 58,25 | 59,39 | 52,40 | 61,85 |
| Belebele | 47,00 | 48,88 | 47,00 | 47,56 | 50,33 |
| Global MMLU CF | 38,51 | 35,84 | 35,60 | 34,79 | 41,22 |
| Flores-200 (5-shot) | 48,25 | 50,00 | 44,45 | 46,93 | 50,16 |

## Requisitos de hardware

- VRAM estimada para IQ3_M: aproximadamente 1,6-1,9 GB solo de pesos; con overhead de contexto y KV cache, 2-4 GB para contextos cortos.
- VRAM estimada para IQ4_XS: aproximadamente 2,0-2,3 GB de pesos; 3-5 GB con contexto 8K-16K.
- VRAM estimada para IQ4_NL: aproximadamente 2,3-2,6 GB de pesos; 4-6 GB con contexto 8K-16K.
- Con contexto de 64K completo, el KV cache eleva el consumo en varios GB por encima del tamano de pesos, por lo que se recomienda GPU con 8 GB o mas o desactivar `--cache-type f16`.
- GPU recomendadas: cualquier RTX 3060 12 GB, RTX 4060 Ti 16 GB o superior puede ejecutar con comodidad; en hardware profesional A100/H100 el modelo es sobredimensionado para su tamano y resulta mas util en despliegues multi-batch.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas usando IQ3_M o IQ4_XS; mediante CPU + RAM es viable en equipos con 8 GB o 16 GB de RAM.
- Despliegue: llama.cpp (`llama-cli`, `llama-server` con `--jinja`), Ollama, LM Studio, Jan y Open WebUI; el repo es compatible con `transformers` como biblioteca de referencia pero el formato principal es GGUF.
- Latencia y throughput especificos de esta cuantizacion: no disponibles en la model card. En una GPU consumer de gama media 3B en 4 bits suele alcanzar decenas de tokens/segundo, pero al no estar publicado en la informacion disponible no se aporta cifra concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato principal | Notas |
|---|---|---|---|---|---|
| SmolLM3-3B-i1-GGUF (este) | 3,08B | 64K | apache-2.0 | GGUF (iMatrix IQ) | Distribucion cuantizada para llama.cpp/Ollama, 8 idiomas |
| HuggingFaceTB/SmolLM3-3B | 3,08B | 64K | apache-2.0 | safetensors | Modelo base de referencia; misma arquitectura y benchmarks |
| ggufvault/SmolLM3-3B-GGUF | 3,08B | 64K | apache-2.0 | GGUF (K-Quants) | Mismo autor, cuantizaciones Q8_0 a Q4_K_M; ficheros mayores con mas fidelidad |
| Qwen2.5-3B | ~3B | 32K | Apache 2.0 (Qwen) | safetensors | Mejor en codigo (HumanEval+ 34,14) y ligeramente superior en GSM8K (70,13) |
| Llama 3.2 3B | ~3B | 128K | Llama 3.2 Community License | safetensors | Mejor en contexto largo (Ruler 128K 71,30) pero peor en matematicas (MATH 7,44) |
| Qwen3-4B-Base | ~4B | no disponible | Apache 2.0 | safetensors | Superior en la mayoria de benchmarks, pero con mas parametros y licencia y terminos propios |

Nota: las cifras comparativas corresponden al modelo base, no a la cuantizacion i1-GGUF; la perdida de precision por cuantizacion IQ3_M o IQ4_XS no esta cuantificada en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion i1 (IQ3_M, IQ4_XS, IQ4_NL) introduce perdida de precision frente a K-Quants; en tareas sensibles como codigo o matematicas la degradacion puede ser notable y no esta medida oficialmente.
- El modelo base alucina en conocimiento factual fuera de dominio, comportamiento habitual en modelos 3B; no debe usarse como fuente de verdad en contextos medicos, legales o financieros.
- Sesgos conocidos del modelo base no estan documentados en la informacion disponible; los datasets de calibracion (OpenHermes, GSM8K, codigo Python) pueden introducir sesgos en estilo y dominio.
- Soporte de contexto de 64K confirmado por arquitectura, pero la calidad en ventanas mayores cae (Ruler 128K 61,03 en el base, sin medicion post-cuantizacion).
- El modo "thinking" solo se insinua mediante la etiqueta "Thinking-Ready" en la model card; no hay garantia de que la cuantizacion preserve el comportamiento en todas las variantes runtime.
- Licencia apache-2.0 permite uso comercial sin restricciones; verificar aun asi las condiciones del modelo base y de los datasets de calibracion empleados.
- No se proporcionan benchmarks post-cuantizacion, por lo que la evaluacion de calidad debe realizarse en el propio entorno antes de poner en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/SmolLM3-3B-i1-GGUF
- Modelo base cuantizado-disponible original: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Modelo base pre-entrenado: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Github llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- Repositorio K-Quants del mismo autor: https://huggingface.co/ggufvault/SmolLM3-3B-GGUF
