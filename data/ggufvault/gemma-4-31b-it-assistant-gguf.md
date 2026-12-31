# ggufvault/gemma-4-31B-it-assistant-GGUF

## Resumen

`ggufvault/gemma-4-31B-it-assistant-GGUF` es un repositorio de cuantizaciones GGUF estáticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp a partir del modelo `google/gemma-4-31B-it-assistant`. Lo publica el usuario ggufvault, no Google, y su propósito es facilitar el despliegue local en runtimes como llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de servidores de inferencia propietarios.

La ficha presenta una discrepancia notable de nomenclatura: el identificador y la model card hablan de un modelo "31B", pero los metadatos del Hub y del propio README cifran los parámetros en 469.518.852 (unos 470 millones) y el tamaño del repositorio en 1,8 GB, con ficheros Q4_K_M de 0,42 GB. También se declara la arquitectura `Gemma4AssistantForCausalLM` (`gemma4_assistant`) y la etiqueta `any-to-any`, aunque el pipeline registrado es `text-generation`. Cualquier evaluador debe verificar el modelo base antes de asumir capacidades multimodales o un tamaño de 31B.

El interés práctico del repositorio radica en que ofrece cuantizaciones listas para consumo con una calibración híbrida documentada (chat, tool calling, código y cadena de razonamiento) y bajo licencia Apache 2.0, lo que simplifica su integración en prototipos y entornos de desarrollo locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4AssistantForCausalLM (`gemma4_assistant`) |
| Parametros totales | 469.518.852 (según metadatos del Hub y README); el nombre del modelo indica "31B", dato contradictorio |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estáticos); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); el repo declara librería `transformers` |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `Gemma4AssistantForCausalLM`, con clave de arquitectura `gemma4_assistant`, derivada del modelo base `google/gemma-4-31B-it-assistant`. No se detalla si se trata de un transformer denso, un MoE o una arquitectura híbrida, ni se documentan el número de capas, la dimensión oculta, el mecanismo de atención ni la ventana de contexto efectiva. Tampoco se indica el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. La etiqueta `any-to-any` sugiere capacidades multimodales de entrada y salida, pero no hay documentación que las respalde en esta ficha.

La única información técnica propia del cuantizador es el proceso de conversión: K-quants estáticos mediante llama.cpp con corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada busca preservar calidad en conversación multiturno, llamadas a funciones, razonamiento matemático y código. Los valores por defecto de muestreo heredados de `generation_config.json` son `temperature=1.0`, `top_p=0.95` y `top_k=64`, con tokens de parada `<turn|>` y `<eos>` y un formato de turnos Gemma 4 (`<bos><|turn>system ... <turn|><|turn>user ... <turn|><|turn>model`).

## Capacidades

- Generación de texto conversacional en formato de turnos Gemma 4, con soporte de mensaje de sistema, usuario y modelo.
- Razonamiento y matemáticas: la calibración incluye GSM8K, y la tabla de benchmarks del modelo base reporta resultados en AIME 2026 y GPQA Diamond, aunque corresponden al modelo base completo, no a esta cuantización.
- Generación de código: la calibración incorpora instrucciones de código Python y la tabla de referencia incluye LiveCodeBench v6 y Codeforces ELO.
- Tool calling y function calling: la mezcla de calibración incluye ejemplos de herramientas y la tabla de referencia reporta Tau2.
- Capacidades multimodales declaradas mediante la etiqueta `any-to-any` (visión y audio en la tabla de referencia del base), si bien no se documenta su disponibilidad efectiva en estos GGUF ni en el pipeline `text-generation`.
- Capacidades multilingües: no disponible; no se enumeran idiomas soportados.
- Modo de razonamiento extendido: la tabla comparativa del base incluye una columna "Gemma 3 27B (no think)", lo que sugiere un modo de pensamiento, pero no se documenta en esta cuantización.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: el formato de turnos Gemma 4 y los ficheros Q4_K_M de 0,42 GB permiten ejecutar un asistente de chat en CPU o en GPU de gama baja mediante Ollama o llama.cpp, con contexto de sistema configurable.
- Automatización de soporte con tool calling: la calibración híbrida incluye ejemplos de llamadas a funciones, de modo que el modelo puede emitir llamadas estructuradas en flujos de atención al cliente integrados con APIs internas.
- Generación asistida de código en el editor: la inclusión de `python_code_instructions_18k_alpaca` en la calibración favorece la retención de sintaxis y patrones de código, útil para autocompletado y explicación de fragmentos en LM Studio o Jan.
- Resolución de problemas matemáticos paso a paso: la presencia de GSM8K en el corpus de calibración apunta a un ajuste orientado a razonamiento aritmético, adecuado para tutores educativos o validación de cálculos en pipelines de datos.
- Prototipado de agentes multi-paso en local: la combinación de tool calling y cadena de razonamiento en la calibración permite construir agentes que encadenan varias llamadas a herramientas sin depender de servicios en la nube.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece cuatro niveles K-quant más el repositorio i1-GGUF con iQuants ponderados, lo que facilita estudios de degradación de calidad frente a tamaño en entornos de investigación.
- Despliegue en entornos con requisitos de privacidad: el formato GGUF y los runtimes locales permiten ejecutar el modelo sin salida de datos a terceros, relevante en sectores regulados.

## Benchmarks y rendimiento

La model card incluye la tabla de referencia del modelo base `google/gemma-4-31B-it-assistant`, copiada antes de la cuantización. No hay mediciones específicas de las cuantizaciones GGUF de este repositorio.

| Benchmark | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 12B Unified | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|---|
| MMLU Pro | 85,2 % | 82,6 % | 77,2 % | 69,4 % | 60,0 % | 67,6 % |
| AIME 2026 sin herramientas | 89,2 % | 88,3 % | 77,5 % | 42,5 % | 37,5 % | 20,8 % |
| LiveCodeBench v6 | 80,0 % | 77,1 % | 72,0 % | 52,0 % | 44,0 % | 29,1 % |
| Codeforces ELO | 2150 | 1718 | 1659 | 940 | 633 | 110 |
| GPQA Diamond | 84,3 % | 82,3 % | 78,8 % | 58,6 % | 43,4 % | 42,4 % |
| Tau2 (media de 3) | 76,9 % | 68,2 % | 69,0 % | 42,2 % | 24,5 % | 16,2 % |
| HLE sin herramientas | 19,5 % | 8,7 % | 5,2 % | - | - | - |
| HLE con búsqueda | 26,5 % | 17,2 % | - | - | - | - |
| BigBench Extra Hard | 74,4 % | 64,8 % | 53,0 % | 33,1 % | 21,9 % | 19,3 % |
| MMMLU | 88,4 % | 86,3 % | 83,4 % | 76,6 % | 67,4 % | 70,7 % |
| MMMU Pro (visión) | 76,9 % | 73,8 % | 69,1 % | 52,6 % | 44,2 % | 49,7 % |
| OmniDocBench 1.5 (menor es mejor) | 0,131 | 0,149 | 0,164 | 0,181 | 0,290 | 0,365 |
| MATH-Vision (visión) | 85,6 % | 82,4 % | 79,7 % | 59,5 % | 52,4 % | 46,0 % |
| MedXPertQA MM (visión) | 61,3 % | 58,1 % | 48,7 % | 28,7 % | 23,5 % | - |
| FLEURS (menor es mejor, audio) | - | - | 0,069* | 0,08 | 0,09 | - |
| MRCR v2 8 needles 128k (contexto largo) | 66,4 % | 44,1 % | 43,4 % | 25,4 % | 19,1 % | 13,5 % |

*Fila de audio: CoVoST solo reporta 38,5* en Gemma 4 12B Unified, 35,54 en E4B y 33,47 en E2B.

Advertencia: estos resultados corresponden al modelo base sin cuantizar; no debe asumirse que las cuantizaciones Q4_K_M o Q5_K_M reproduzcan estas cifras, y tampoco están verificados frente a los metadatos de parámetros de este repositorio.

## Requisitos de hardware

- VRAM estimada según los ficheros publicados: ~1,1 GB de RAM/VRAM mínimos para Q8_0 (0,51 GB) y Q6_K (0,47 GB); ~1,0 GB para Q5_K_M (0,44 GB); Q4_K_M ocupa 0,42 GB. Estas cifras son coherentes con un modelo de ~470 M de parámetros y entran en conflicto con una lectura de "31B".
- GPU recomendadas: no disponible; el tamaño declarado de los pesos permite ejecución en cualquier GPU consumer (RTX 3060, RTX 4090), en iGPU y en CPU con llama.cpp.
- Cabe en GPU consumer: sí, con margen amplio según los tamaños de fichero; incluso en dispositivos de gama de entrada y en Apple Silicon.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y, según la etiqueta `endpoints_compatible`, endpoints compatibles con la API de Hugging Face.
- Latencia y throughput: no disponible; no se publican cifras de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks propios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gemma-4-31B-it-assistant-GGUF (esta ficha) | 469.518.852 según metadatos; "31B" en el nombre | no disponible | Heredados del base; sin mediciones de la cuantización | apache-2.0 | Hugging Face, GGUF Q8_0 a Q4_K_M |
| google/gemma-4-31B-it-assistant | no disponible en esta información | no disponible | Tabla de referencia incluida en esta ficha | no disponible en esta información | Hugging Face, pesos originales |
| ggufvault/gemma-4-31B-it-assistant-i1-GGUF | mismo base | no disponible | no disponible | no disponible en esta información | Hugging Face, iQuants ponderados |
| Alternativas de ~500 M de parámetros | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con modelos densos de tamaño similar no resulta posible con los datos disponibles: el repositorio mezcla un identificador de 31B con metadatos de 470 M y no publica evaluaciones de la cuantización.

## Limitaciones y advertencias

- Discrepancia de tamaño sin resolver: el nombre del modelo indica 31B, pero los metadatos del Hub y el README indican 469.518.852 parámetros y ficheros de 0,42 a 0,51 GB. Hay que verificar el modelo base antes de usarlo en producción.
- Ambigüedad de arquitectura: se desconoce si es denso, MoE o híbrido, y no se documenta la longitud de contexto.
- Capacidades multimodales no confirmadas: la etiqueta `any-to-any` y los benchmarks de visión y audio provienen del modelo base; no hay pruebas de que las cuantizaciones GGUF expongan esas modalidades, y el pipeline registrado es `text-generation`.
- Riesgo de alucinación: no hay evaluaciones de fidelidad ni mediciones de la cuantización; los K-quants de 4 bits pueden degradar tareas sensibles a precisión (matemáticas, código).
- Idiomas: no se enumeran idiomas soportados; el comportamiento multilingüe es desconocido.
- Licencia: Apache 2.0 en este repositorio de cuantización; deben revisarse los términos del modelo base `google/gemma-4-31B-it-assistant`, cuyo licenciamiento no se detalla en la información disponible.
- Tokens de parada: es necesario configurar `<turn|>` y `<eos` correctamente, junto con el formato de turnos Gemma 4, o las respuestas se truncarán o se desbordarán en conversaciones multiturno.
- Fecha de creación (2026-12-15) y actualización (2026-12-29) recientes, con 1120 descargas y 0 likes: el repositorio carece de validación comunitaria significativa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-assistant
- Cuantizaciones iQuant: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero Q4_K_M: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF/resolve/main/gemma-4-31B-it-assistant-Q4_K_M.gguf
- Fichero Q5_K_M: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF/resolve/main/gemma-4-31B-it-assistant-Q5_K_M.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF/resolve/main/gemma-4-31B-it-assistant-Q6_K.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF/resolve/main/gemma-4-31B-it-assistant-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
