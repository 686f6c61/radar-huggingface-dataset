# ggufvault/gemma-4-E2B-i1-GGUF

## Resumen

`ggufvault/gemma-4-E2B-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato iMatrix (i1-GGUF) del modelo multimodal `google/gemma-4-E2B`, publicado por el usuario ggufvault. El modelo base es un modelo de generación de texto a partir de imagen y texto (`image-text-to-text`, etiquetado también como `any-to-any`) con arquitectura `Gemma4ForConditionalGeneration` y aproximadamente 5,12 mil millones de parámetros, según la model card del cuantizador (los metadatos del Hub indican 4.647.450.147 parámetros de pesos completos).

El repositorio ofrece tres cuantizaciones de 4 y 3 bits (`IQ4_NL`, `IQ4_XS` e `IQ3_M`) construidas con llama.cpp y calibradas con un corpus híbrido de chat, tool calling, código y razonamiento matemático. Su relevancia práctica es que permite ejecutar un modelo multimodal de tamaño medio en GPU de consumo con menos de 5 GB de VRAM, usando el runtime de llama.cpp, Ollama, LM Studio o Jan, sin necesidad de infraestructura de servidor.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial y la redistribución, siempre que se respeten las condiciones de la licencia del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal con torre de visión y proyector `mmproj`) |
| Parámetros totales | 5,12B según la model card; 4.647.450.147 según metadatos del Hub (no disponible la discrepancia exacta) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de configuración de Ollama y llama-server usa `num_ctx 8192`) |
| Tipos de cuantización | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); las K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en un repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal `mmproj` |

Tamaños de fichero y requisitos mínimos declarados:

| Cuantización | Fichero | Tamaño | RAM/VRAM mínima | Notas |
|---|---|---:|---:|---|
| IQ4_NL | `gemma-4-E2B.i1-IQ4_NL.gguf` | 4,03 GB | ~4,9 GB | 4 bits no lineal iMatrix; supera a Q4_K_S a tamaño similar |
| IQ4_XS | `gemma-4-E2B.i1-IQ4_XS.gguf` | 3,98 GB | ~4,9 GB | 4 bits compacto iMatrix; recomendado por el autor |
| IQ3_M | `gemma-4-E2B.i1-IQ3_M.gguf` | 3,80 GB | ~4,6 GB | 3 bits iMatrix; supera a Q3_K_M mediante calibración por importancia |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Gemma4ForConditionalGeneration`, que combina un modelo de lenguaje transformer con una torre de visión y un proyector multimodal (`mmproj` en el formato GGUF). El pipeline declarado es `image-text-to-text` y la etiqueta `any-to-any` sugiere soporte de entradas multimodales, aunque no se detallan las modalidades exactas más allá de imagen y texto.

Las cuantizaciones de este repositorio se han generado con llama.cpp mediante cuantización iMatrix ponderada, con protección de tensores (`sota_protect`) y corpus de referencia `bartowski_v6`. El corpus de calibración es un mix híbrido de chat multi-turno, llamadas a herramientas, razonamiento matemático y código, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de calibración fueron `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens de calibración.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición de su dataset original, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline `image-text-to-text` indica capacidad de responder a partir de imágenes y texto combinados.
- Generación de código: el corpus de calibración incluye instrucciones de código Python, lo que sugiere soporte razonable en tareas de programación.
- Razonamiento matemático: el corpus de calibración incluye GSM8K, orientado a problemas matemáticos de varios pasos.
- Tool calling / function calling: el corpus de calibración incluye datos de llamadas a herramientas y la model card menciona `--jinja` para tool calling nativo en llama-server.
- Conversaciones multi-turno: el formato de prompt Gemma 4 Turn Format con turnos `system`, `user` y `model` y tokens de parada `<turn|>` y `<eos>`.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explícita, aunque el corpus de calibración incluye CoT y tool calling.

## Casos de uso

- Asistente multimodal local en escritorio: el modelo puede procesar imágenes y texto en un equipo con GPU de consumo de 6-8 GB de VRAM usando IQ4_XS (~3,98 GB de pesos), respondiendo preguntas sobre capturas, documentos escaneados o fotografías sin enviar datos a la nube.
- Atención al cliente con contexto largo: con `num_ctx 8192` configurado en los ejemplos del autor, el modelo puede gestionar conversaciones multi-turno con historial extenso, aunque la longitud máxima real de contexto no está confirmada en la información disponible.
- Generación de código asistida en IDE: el modelo puede integrarse en flujos de autocompletado o generación de fragmentos de código mediante llama-server con endpoint compatible con OpenAI, aprovechando el entrenamiento de calibración con instrucciones de código Python.
- Automatización con tool calling: usando `llama-server --jinja`, el modelo puede emitir llamadas a funciones en formato nativo, adecuado para agentes locales que consultan APIs o bases de datos.
- Procesamiento de documentos con OCR y extracción de información: al ser `image-text-to-text`, puede extraer datos estructurados de imágenes de facturas, formularios o tickets en un pipeline local.
- Prototipado de investigación en multimodalidad: investigadores que necesitan evaluar un modelo multimodal de ~5B en hardware limitado pueden usar estas cuantizaciones para experimentar con prompts, calibración y comparativas de calidad frente a K-quants.
- Despliegue en dispositivos con poca memoria: con IQ3_M (~3,80 GB, mínimo ~4,6 GB de RAM/VRAM), el modelo cabe en portátiles con GPU integrada o en mini-PC, permitiendo demos y aplicaciones offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas de calidad entre cuantizaciones; solo afirma cualitativamente que IQ4_NL supera a Q4_K_S, que IQ3_M supera a Q3_K_M y que IQ4_XS es el mejor equilibrio calidad/tamaño del repositorio.

## Requisitos de hardware

- VRAM/RAM mínima estimada para inferencia: ~4,9 GB con IQ4_NL o IQ4_XS; ~4,6 GB con IQ3_M, según la tabla del autor.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con al menos 6 GB de VRAM (por ejemplo, RTX 2060, RTX 3060, RTX 4060) debería poder cargar las cuantizaciones de 4 bits con margen para el contexto y el proyector `mmproj`.
- GPU de gama alta (A100, H100, RTX 4090): el modelo cabe holgadamente y permitiría contextos mayores y mayor throughput, aunque no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: sí, en GPUs con 6-8 GB de VRAM usando IQ4_XS o IQ3_M.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama (mediante Modelfile), LM Studio, Jan, Open WebUI (conexión compatible con OpenAI) y llama-swap.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- El repositorio ocupa 11,8 GB en total, pero cada cuantización individual pesa entre 3,80 y 4,03 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E2B (i1-GGUF, este repo) | ~5,12B | no disponible | Sí (image-text-to-text) | apache-2.0 | GGUF en Hugging Face |
| gemma-4-E2B-GGUF (K-quants estándar) | ~5,12B | no disponible | Sí | apache-2.0 | GGUF en Hugging Face (repositorio separado del mismo autor) |
| google/gemma-4-E2B (modelo base) | ~5,12B | no disponible | Sí | apache-2.0 | Pesos originales en Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (multimodales de ~5B) en la información proporcionada, ni de datos de rendimiento que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser una cuantización del modelo base, hereda los sesgos de `google/gemma-4-E2B`.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente en tareas de razonamiento complejo o con imágenes ambiguas.
- Limitaciones de contexto e idioma: la longitud máxima de contexto no está confirmada (los ejemplos usan 8192 tokens) y no se especifican los idiomas soportados.
- Restricciones de licencia: la licencia declarada es Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E2B` antes de redistribuir o desplegar en producción.
- Caveats de cuantización: las cuantizaciones de 3 y 4 bits introducen pérdida de calidad frente a los pesos originales; IQ3_M es la opción más agresiva y puede degradar tareas sensibles como matemáticas o código.
- Dependencia del proyector multimodal: para usar la capacidad de visión es necesario cargar el `mmproj` correspondiente; la model card menciona `--mmproj-auto` en llama-mtmd-cli, pero no detalla el fichero exacto en el repositorio.
- Discrepancia de parámetros: la model card indica 5,12B y los metadatos del Hub 4.647.450.147; conviene verificar el tamaño real antes de planificar presupuestos de memoria.
- El repositorio tiene 0 likes y 3569 descargas en el momento de la consulta, lo que indica una adopción limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero IQ4_NL: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF/resolve/main/gemma-4-E2B.i1-IQ4_NL.gguf
- Fichero IQ4_XS: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF/resolve/main/gemma-4-E2B.i1-IQ4_XS.gguf
- Fichero IQ3_M: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF/resolve/main/gemma-4-E2B.i1-IQ3_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
