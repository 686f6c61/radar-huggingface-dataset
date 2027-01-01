# ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF

## Resumen

Esta ficha describe `ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF`, una reedición cuantizada en formato GGUF (variante `IQ4_XS` con calibración mediante imatrix) del modelo `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, que a su vez es una modificación de tipo «abliterated/uncensored» del modelo multimodal `google/gemma-4-E4B-it`. La publicación corre a cargo del usuario `ggufvault` y está pensada para ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base emplea la arquitectura `Gemma4ForConditionalGeneration`, maneja entradas de texto, imagen y audio (`any-to-any`, `image-text-to-text`) y dispone de unos 7,5 mil millones de pesos según los metadatos del Hub (la model card declara 8,00B). La cuantización `IQ4_XS` reduce el tamaño del repositorio a 5,9 GB, lo que permite desplegarlo en GPU de consumo con cuantizaciones de 4 bits.

Su relevancia radica en que combina la familia Gemma 4 en su variante «eficiente» E4B con una intervención de reducción de rechazos (la model card reporta 3/100 rechazos frente a 99/100 del modelo original, con una divergencia KL de 0,0076). El paquete cuantizado se publica bajo licencia Apache 2.0 y con un chat template Jinja de formato turno de Gemma 4 embebido en el GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (familia E, variante E4B); clase HF `Gemma4ForConditionalGeneration`, multimodal texto-imagen-audio |
| Parametros totales | 7.518.069.290 segun metadatos del Hub; la model card declara «8.00B» |
| Parametros activos | No disponible (la model card no describe parametros activos ni confirma arquitectura MoE) |
| Longitud de contexto | No disponible como valor nominal; los benchmarks de la card citan evaluacion MRCR v2 con 8 agujas a 128k |
| Tipos de cuantizacion | Esta reedicion: `IQ4_XS` con imatrix y proteccion de tensores (output/embedding en `Q8_0`); Q8_0, Q6_K, Q5_K_M y Q4_K_M publicados en otra reedicion del mismo autor |
| Idiomas soportados | No disponible (la card no enumera idiomas; se evalua multilingue en MMMLU, sin listado explicito) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gguf`, `quantized`, `llama.cpp`), compatible con Ollama, LM Studio, Jan y llama.cpp |

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4ForConditionalGeneration`, lo que corresponde a la clase multimodal de la familia Gemma 4, que integra codificadores de imagen y audio ademas del modelo de lenguaje. La model card, sin embargo, ofrece pocos detalles de implementacion: no especifica tipo de atencion, numero de capas, dimensiones de cabezas ni detalles del codificador de vision o audio. Los metadatos del Hub indican 7.518.069.290 pesos totales, mientras que la card redondea a 8,00B.

El modelo base (`llmfan46/...-ultra-uncensored-heretic`) es una modificacion de tipo «heretic/abliterated» con etiquetas `ara`, `decensored` y `uncensored`, orientada a reducir la tasa de rechazos. La card reporta una divergencia KL de 0,0076 respecto al original y un descenso de rechazos de 99/100 a 3/100. No se documenta el procedimiento exacto de entrenamiento ni si se aplico RLHF/DPO adicional. En cuanto a la cuantizacion, el autor `ggufvault` indica que se uso un corpus de calibracion `bartowski_v6` (mezcla híbrida de chat, herramientas, codigo y chain-of-thought, compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`) con proteccion de tensores `sota_protect`. El template de chat de formato turno de Gemma 4 (16.804 caracteres, con soporte `--jinja`) se copia del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de turnos de Gemma 4 (tokens de parada `<turn|>` y `<eos>`).
- Razonamiento y matematicas: la evaluacion AIME 2026 sin herramientas y GSM8K figuran como referencias de la familia.
- Codigo: evaluaciones LiveCodeBench v6 y Codeforces ELO en la card.
- Capacidades multimodales: `image-text-to-text` y `any-to-any` segun etiquetas; la card reporta evaluaciones de vision (MMMU Pro, OmniDocBench, MATH-Vision) y audio (CoVoST, FLEURS), aunque no se confirma si la version cuantizada preserva el codificador de audio o vision funcional.
- Uso de herramientas y agentes: evaluacion Tau2 sobre tres tareas y simulacion de function calling; la plantilla Jinja soporta formateo de parametros de herramientas.
- Multilingue: evaluacion MMMLU (76,6% para E4B); no se enumera el conjunto de idiomas.
- Modo de pensamiento: la comparativa de la card incluye la columna «Gemma 3 27B (no think)», lo que sugiere soporte de razonamiento extendido en la familia aunque no se detalla en esta ficha.

## Casos de uso

- Desarrollo local con llama.cpp u Ollama: el archivo `IQ4_XS` de aproximadamente 5,9 GB cabe en una GPU de consumo con 8-12 GB de VRAM, permitiendo inferencia offline sin servidores externos y con control total de los datos.
- Chat y asistencia conversacional multilingue: el modelo evalua 76,6% en MMMLU y soporta multi-turno con template nativo, por lo que es adecuado para prototipado de asistentes en varios idiomas.
- Analisis de documentos e imagenes (OCR y comprension visual): la familia evalúa OmniDocBench 1.5 (0.181 de distancia de edicion) y MMMU Pro (52,6% para E4B); util para extraer texto de screenshots o tablas si la imagen se preserva tras la cuantizacion.
- Generacion de codigo asistida: LiveCodeBench v6 de 52,0% y Codeforces ELO 940 en E4B, suficiente para autocompletado y generacion de funciones simples en pipelines locales (por ejemplo, extensiones de CI o scripts de datos).
- Tareas de agentes con herramientas: Tau2 de 42,2% en E4B y soporte de function calling mediante la plantilla Jinja, adecuado para prototipar asistentes que llaman a APIs REST en entornos de pruebas.
- Generacion creativa sin filtros: la variante «heretic» reduce los rechazos (3/100 en la card), por lo que se usa para redaccion de ficcion, role-play o escritura creativa en escenarios donde los filtros de seguridad de los modelos base resultan problematicos.
- Evaluacion etica y de seguridad de sistemas: investigadores que necesitan un modelo con cableado de rechazo reducido para estudiar sesgos, contenido sensible o auditoria de filtros.

## Benchmarks y rendimiento

Los datos publicados en la model card son referidos a la familia Gemma 4 y, segun el autor, copiados del modelo base (pre-cuantizacion). Se incluyen como referencia de la capacidad esperada del modelo base.

| Metrica | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|
| MMLU Pro | 85,2% | 82,6% | 69,4% | 60,0% | 67,6% |
| AIME 2026 sin herramientas | 89,2% | 88,3% | 42,5% | 37,5% | 20,8% |
| LiveCodeBench v6 | 80,0% | 77,1% | 52,0% | 44,0% | 29,1% |
| Codeforces ELO | 2150 | 1718 | 940 | 633 | 110 |
| GPQA Diamond | 84,3% | 82,3% | 58,6% | 43,4% | 42,4% |
| Tau2 (media de 3) | 76,9% | 68,2% | 42,2% | 24,5% | 16,2% |
| BigBench Extra Hard | 74,4% | 64,8% | 33,1% | 21,9% | 19,3% |
| MMMLU | 88,4% | 86,3% | 76,6% | 67,4% | 70,7% |
| MMMU Pro | 76,9% | 73,8% | 52,6% | 44,2% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,131 | 0,149 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 85,6% | 82,4% | 59,5% | 52,4% | 46,0% |
| CoVoST | - | - | 35,54 | 33,47 | - |
| FLEURS (menor es mejor) | - | - | 0,08 | 0,09 | - |
| MRCR v2 8 needle 128k | 66,4% | 44,1% | 25,4% | 19,1% | 13,5% |

Adicionalmente, la card reporta para la variante «heretic»: KL divergence de 0,0076 y 3/100 rechazos (frente a 99/100 del original). No se han publicado resultados de benchmarks medidos directamente sobre el archivo GGUF cuantizado `IQ4_XS`.

## Requisitos de hardware

- VRAM estimada: el repositorio `IQ4_XS` ocupa 5,9 GB en disco; en inferencia se añaden overhead de contexto KV-cache, que depende de la longitud de contexto configurada (a 128k serían necesarios varios GB adicionales; a 8k suele bastar con 8-10 GB totales para una cuantizacion 4-bit de este tamaño).
- GPU recomendadas: GeForce RTX 3060 12 GB, RTX 4070 12 GB o RTX 4090 24 GB para cuantizacion 4-bit con contexto moderado; L40S/A6000/H100 para produccion si se requiere contexto largo.
- Cabe en GPU de consumo: si, en GPUs con al menos 8 GB para contexto reducido y cuantizaciones 4-bit, aunque con contexto largo conviene 12 GB o mas.
- Opciones de despliegue: llama.cpp (motor de cuantizacion), Ollama, LM Studio, Jan y Open WebUI; la model card no menciona vLLM, TGI ni TensorRT-LLM para esta reedicion GGUF.
- Latencia y throughput: no disponibles. No se han publicado mediciones de tokens por segundo en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF (este) | 7,5B segun Hub (card: 8,00B) | No disponible nominal; evaluado a 128k en MRCR v2 | MMLU Pro 69,4%, LiveCodeBench 52,0%, Tau2 42,2% (familia E4B) | Apache 2.0 | Hugging Face, GGUF `IQ4_XS`, 3.536 descargas |
| llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic | ~8B | Igual que E4B base | Mismos datos de la familia | Apache 2.0 | Hugging Face, pesos completos (base de esta cuantizacion) |
| google/gemma-4-E4B-it | ~8B | Igual que E4B (128k evaluado) | Mismos datos de la familia; rechazos 99/100 | Gemma (requiere aceptar condiciones) | Hugging Face, Google AI |
| gemma-4-E2B-it | Menor que E4B (no disponible detalle) | Evaluado a 128k en MRCR v2 | MMLU Pro 60,0%, LiveCodeBench 44,0% | Gemma | Hugging Face |

## Limitaciones y advertencias

- La variante «heretic/abliterated» elimina gran parte del cableado de rechazo (3/100 en la card); no es un modelo alineado para produccion con publico general y aumenta el riesgo de generar contenido dañino, sesgado o no conforme a politicas.
- La cuantizacion `IQ4_XS` introduce perdida de precision adicional sobre la divergencia ya introducida por la modificacion heretic; no hay mediciones publicadas de su impacto en tareas especificas.
- Riesgo de alucinacion elevado en tareas abiertas, como es habitual en modelos de la gama 8B, y mayor si se usa con contexto muy largo (la familia E4B obtiene 25,4% en MRCR v2 8 needle 128k).
- No se enumeran los idiomas oficialmente soportados; el rendimiento fuera de los idiomas dominantes puede degradarse sin aviso.
- Capacidades multimodales declaradas por etiquetas (`image-text-to-text`, `any-to-any`), pero no esta documentado si el codificador de vision/audio funciona correctamente tras la cuantizacion GGUF y conversion a `Gemma4ForConditionalGeneration`.
- La licencia Apache 2.0 se aplica a la redistribucion de esta cuantizacion, pero el modelo base proviene de la familia Gemma; conviene revisar las condiciones originales de Google para uso comercial antes de desplegarlo.
- El tamaño de contexto efectivo no se documenta en la info disponible; usar 128k de contexto sin verificar el comportamiento real puede provocar degradacion.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- Modelo base (heretic): https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- Upstream original: https://huggingface.co/google/gemma-4-E4B-it
- Reedicion GGUF con cuantizaciones estaticas: https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Gamme 4 E2B de referencia (mencionada en la comparativa): https://huggingface.co/google/gemma-4-E2B-it
- Activos de imagen del autor: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
