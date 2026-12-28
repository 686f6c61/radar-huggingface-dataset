# ggufvault/gemma-4-31B-it-assistant-GGUF

## Resumen

`ggufvault/gemma-4-31B-it-assistant-GGUF` es un repositorio de cuantizaciones GGUF en formato estático K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp a partir del modelo base `google/gemma-4-31B-it-assistant`. Lo publica el usuario ggufvault, que actúa como cuantizador, no como desarrollador del modelo original. El propósito es habilitar la ejecución local en runtimes como llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPUs de gran memoria.

Un detalle importante: pese al nombre comercial "31B", los metadatos del Hub y la propia model card indican 469.518.852 parámetros (aproximadamente 470M), con arquitectura `Gemma4AssistantForCausalLM` (`gemma4_assistant`). El repo pesa 1,8 GB en total y los ficheros GGUF individuales oscilan entre 0,42 GB (Q4_K_M) y 0,51 GB (Q8_0). La licencia declarada es Apache 2.0.

La relevancia de este repositorio es doble: por un lado ofrece versiones cuantizadas listas para consumo en entornos de escritorio y edge; por otro, la model card reproduce la tabla de benchmarks del modelo base Gemma 4 31B, que sirve como referencia de las capacidades esperadas de la familia (razonamiento, código, visión, audio y contexto largo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4AssistantForCausalLM (`gemma4_assistant`), transformer causal |
| Parametros totales | 469.518.852 (~470M segun metadatos del Hub y model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card de la cuantizacion (la tabla del base incluye evaluacion a 128k) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de la familia Gemma 4 en su variante "assistant", identificada en la arquitectura como `Gemma4AssistantForCausalLM`. La cuantizacion se ha realizado mediante conversion estatica K-Quant con llama.cpp, sin fine-tuning posterior: se trata de una reduccion de precision de los pesos del modelo original `google/gemma-4-31B-it-assistant`.

El proceso de calibracion empleado por ggufvault usa el corpus `bartowski_v6` en su variante "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada busca preservar calidad en conversacion multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. No se documentan detalles sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion disponible.

El formato de prompt es el "Gemma 4 Turn Format", con tokens de parada `<turn|>` y `<eos>`, y roles `system`, `user` y `model`. Los valores por defecto de generacion del modelo base son `temperature=1.0`, `top_p=0.95` y `top_k=64`.

## Capacidades

- Generacion de texto en formato conversacional multi-turno con roles system/user/model.
- Razonamiento y matematicas: la tabla del modelo base reporta AIME 2026 sin herramientas del 89,2% y BigBench Extra Hard del 74,4%.
- Generacion de codigo: LiveCodeBench v6 del 80,0% y Codeforces ELO de 2150 en el modelo base.
- Vision: el modelo base reporta MMMU Pro del 76,9% y MATH-Vision del 85,6%, lo que sugiere soporte multimodal en el modelo original (etiqueta `any-to-any` en los tags del repo).
- Audio: la tabla del base incluye CoVoST y FLEURS para la variante 12B Unified; no se confirma soporte de audio en esta variante concreta.
- Tool calling y function calling: la calibracion incluye datos de herramientas y la tabla del base reporta Tau2 del 76,9%.
- Razonamiento agente multi-paso: Tau2 y HLE with search (26,5% en el base) apuntan a capacidades de agente con busqueda.
- Contexto largo: la tabla del base reporta MRCR v2 8 needle 128k del 66,4%.
- Modo thinking: la comparativa del base incluye una columna "Gemma 3 27B (no think)", lo que indica que la familia Gemma 4 incorpora modo de razonamiento extendido (etiquetas think).
- Capacidades multilingues: MMMLU del 88,4% en el base; la lista concreta de idiomas no esta disponible.

## Casos de uso

- Asistente local en escritorio: con Q4_K_M (0,42 GB) o Q8_0 (0,51 GB) el modelo cabe en cualquier GPU consumer o incluso en CPU, lo que permite desplegar un asistente conversacional offline en LM Studio, Ollama o Jan sin depender de la nube.
- Prototipado de agentes con tool calling: la calibracion incluye datos de function calling y el formato de turnos de Gemma 4 permite integrar el modelo en bucles de agente con llamadas a herramientas en entornos de desarrollo locales.
- Generacion de codigo asistida en IDE: los 470M parametros y el formato GGUF lo hacen adecuado para autocompletado y explicacion de codigo en plugins locales (por ejemplo, continuacion de codigo o generacion de tests) donde la latencia y la privacidad importan mas que la calidad maxima.
- Razonamiento matematico en entornos educativos: la mezcla de calibracion incluye GSM8K y el modelo base destaca en AIME y BigBench Extra Hard, por lo que puede usarse como tutor de matematicas paso a paso en aplicaciones offline.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo, lo que permite medir la degradacion de calidad frente al BF16 en tareas de chat, codigo y matemáticas antes de elegir una cuantizacion para produccion.
- Integracion en pipelines de CI/CD para revision de codigo: al ser un modelo pequeno y determinista en formato de prompt, puede incrustarse en scripts que revisen diffs o generen resumenes de cambios sin coste de API.
- Despliegue en edge o dispositivos con poca memoria: los ficheros de 0,42-0,51 GB y los requisitos de RAM/VRAM de ~1 GB permiten ejecutar el modelo en Raspberry Pi, mini-PCs o portatiles sin GPU dedicada.
- Experimentacion academica con cuantizacion: investigadores pueden reproducir la calibracion `bartowski_v6` y comparar el impacto de K-Quants frente a iQuants (repo i1-GGUF) en un modelo de ~470M.

## Benchmarks y rendimiento

La model card reproduce la tabla de benchmarks del modelo base `google/gemma-4-31B-it-assistant` antes de cuantizar. No se han publicado resultados de benchmarks especificos de las versiones GGUF en la informacion disponible.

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
| MMMU Pro (vision) | 76,9% | 73,8% | 69,1% | 52,6% | 44,2% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,131 | 0,149 | 0,164 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 85,6% | 82,4% | 79,7% | 59,5% | 52,4% | 46,0% |
| MedXPertQA MM | 61,3% | 58,1% | 48,7% | 28,7% | 23,5% | - |
| CoVoST (audio) | - | - | 38,5 | 35,54 | 33,47 | - |
| FLEURS (menor es mejor) | - | - | 0,069 | 0,08 | 0,09 | - |
| MRCR v2 8 needle 128k | 66,4% | 44,1% | 43,4% | 25,4% | 19,1% | 13,5% |

Advertencia: estas cifras corresponden al modelo base de 31B, no al modelo de 470M de parametros que contiene este repositorio. La discrepancia entre el nombre "31B" y los 469.518.852 parametros reales no esta explicada en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun la model card): ~1,1 GB para Q8_0 y Q6_K; ~1,0 GB para Q5_K_M; el Q4_K_M, al ser el mas pequeno (0,42 GB), cabe por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, RTX 4090, etc.). No se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repo es compatible con endpoints (`endpoints_compatible` en los tags).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de ~470M en la informacion proporcionada. La model card solo ofrece comparativa frente a otras variantes de la familia Gemma 4 (31B, 26B A4B, 12B Unified, E4B, E2B) y Gemma 3 27B, todas ellas de mayor tamano que los 470M declarados en este repositorio. Comparar directamente un modelo de 470M con variantes de 12B-31B no seria metodologicamente correcto, por lo que se indica "no disponible".

## Limitaciones y advertencias

- Discrepancia de tamano: el nombre del repositorio sugiere un modelo de 31B, pero los metadatos del Hub y la model card indican 469.518.852 parametros (~470M). Hay que verificar el modelo base antes de asumir capacidades equivalentes a las de la tabla de benchmarks.
- Los benchmarks publicados corresponden al modelo base de 31B, no a esta cuantizacion de 470M; no deben extrapolarse.
- La cuantizacion introduce degradacion de calidad respecto al BF16 original, especialmente en Q4_K_M; no se publican evaluaciones cuantitativas de esa perdida.
- Riesgo de alucinacion: no se documenta en la model card; en modelos pequenos de ~470M el riesgo suele ser alto, pero no hay datos disponibles.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base `google/gemma-4-31B-it-assistant` (la model card declara apache-2.0, aunque las condiciones de Gemma suelen tener terminos adicionales; no se detalla en la informacion disponible).
- El repositorio no incluye evaluaciones de seguridad, red teaming ni filtros de contenido.
- La calibracion se realizo con un corpus en ingles (`bartowski_v6`, OpenHermes, GSM8K, python_code_instructions), lo que puede sesgar el rendimiento hacia el ingles.
- No se especifica la longitud de contexto soportada por la cuantizacion; la tabla del base evalua a 128k, pero el modelo de 470M podria tener una ventana distinta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-assistant
- Repositorio de iQuants (iMatrix): https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero Q4_K_M recomendado: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF/resolve/main/gemma-4-31B-it-assistant-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF/resolve/main/gemma-4-31B-it-assistant-Q8_0.gguf
