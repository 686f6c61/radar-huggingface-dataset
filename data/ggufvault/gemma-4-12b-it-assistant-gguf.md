# ggufvault/gemma-4-12B-it-assistant-GGUF

## Resumen
`ggufvault/gemma-4-12B-it-assistant-GGUF` es un repositorio de cuantizaciones GGUF estáticas generadas con `llama.cpp` a partir del modelo `google/gemma-4-12B-it-assistant`. Está orientado a despliegue local con Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con cuatro variantes de cuantización K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`) y un tamaño de repositorio de 1,7 GB. La ficha debe leerse con cautela: el repositorio usa el prefijo "12B" heredado del modelo base, pero los metadatos del Hub y la model card indican 422.857.220 parámetros de pesos completos y 423M de parámetros, por lo que no hay coherencia nominal y la arquectura concreta se reduce a denominaciones declaradas sin ficha técnica del autor.

El modelo base declarado es de tipo "any-to-any" y "gemma4_unified_assistant", con licencia Apache 2.0, y el autor incluye figuras de benchmarks supuestamente copiadas de la ficha del modelo base (MMLU Pro, LiveCodeBench v6, GPQA Diamond, MMMU Pro y MRCR v2, entre otros). No se publican en este repositorio datos propios de evaluación tras la cuantización; las cifras de referencia son del modelo pre-cuantizado tal como las reproduce la model card.

Es relevante para desarrolladores que necesitan un GGUF pequeño y fácil de integrar en entornos locales o CI/CD, siempre que validen previamente la procedencia, el tamaño real y las capacidades declaradas, dado que faltan especificaciones esenciales como contexto nativo, idiomas o números de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedAssistantForCausalLM` (`gemma4_unified_assistant`), según la model card; detalles internos no disponibles |
| Parámetros totales | 422.857.220 (metadatos del Hub); la model card declara 423M |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en el repositorio (el benchmark MRCR v2 se referencia a 128k para el modelo base) |
| Tipos de cuantización | `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` (K-Quant estáticas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`llama.cpp`), con metadatos de librería `transformers` |
| Modelo base | `google/gemma-4-12B-it-assistant` |
| Capacidad declarada en tags | `any-to-any`, `gemma4_unified_assistant` |
| Prompt format | Formato Gemma 4 Turn Format; tokens de parada `<turn|>` y `<eos>` |
| Parámetros de generación por defecto | `temperature=1.0`, `top_p=0.95`, `top_k=64` |
| Tamaño del repositorio | 1,7 GB |

## Arquitectura y entrenamiento
La model card identifica la arquitectura como `Gemma4UnifiedAssistantForCausalLM`, con identificador `gemma4_unified_assistant`, y etiqueta el modelo como "any-to-any", lo que en la práctica apunta a un modelo multimodal unificado. No se aportan detalles sobre número de capas, tipo de atención, dimensiones de los estados ocultos, contexto nativo ni mecanismos concretos de atención o decodificación. Tampoco se indican parámetros activos, por lo que no puede confirmarse si existe un diseño Mixture-of-Experts.

El proceso de entrenamiento del modelo base no se describe en este repositorio. La única información relacionada con datos es la relativa a la calibración de las cuantizaciones K-Quant: el corpus `bartowski_v6` (GGUFVault v6 Hybrid, con mezcla de chat, herramientas, código y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se documenta RLHF, DPO ni innovaciones técnicas del modelo base en la información disponible.

## Capacidades
- Generación de texto en formato conversacional, con plantilla de turnos tipo Gemma 4.
- Capacidad multimodal declarada mediante el tag `any-to-any`: visión, documentos, matemáticas visuales y audio aparecen en las figuras de benchmarks del modelo base, aunque no se detallan modalidades exactas ni límites.
- Razonamiento, matemáticas y código según las tablas de referencia del modelo base (AIME, LiveCodeBench, Codeforces, GPQA).
- Soporte de function calling y tool calling implícito en la etiqueta `gemma4_unified_assistant` y en la mezcla de calibración, pero sin documentación del protocolo en este repositorio.
- Capacidades multilingües: las figuras incluyen MMMLU y CoVoST, pero no se publica la lista de idiomas en este repositorio.
- Modo de razonamiento con etiquetas think según las referencias del modelo base; no se describe su activación en esta ficha.
- Compatibilidad de despliegue con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso
- Asistente local de escritorio: el GGUF `Q4_K_M` (0,39 GB) puede cargarse en LM Studio u Ollama en equipos con poca memoria y usarse para conversaciones multi-turno con el formato de turnos Gemma 4, lo que facilita prototipos sin GPU.
- Ejecución en portátiles sin GPU dedicada: las variantes `Q4_K_M` y `Q5_K_M` requieren aproximadamente 1,0 GB de RAM/VRAM según la model card, por lo que permiten inferencia en CPU en entornos de desarrollo o en contenedores pequeños.
- Integración en pipelines de CI/CD para revisión de código: el tamaño reducido y la compatibilidad con llama.cpp permiten invocar el modelo desde scripts para tareas de resumen, generación de fragmentos de código o comprobaciones automáticas, siempre que se valide su calidad real.
- Automatización con function calling: si el modelo base mantiene el comportamiento de herramientas declarado en sus tags, el GGUF puede servir como backend local para agentes simples en flujos de automatización de oficina o consultas a APIs internas mediante Ollama.
- Procesamiento de documentos y matemáticas visuales: las figuras del modelo base en OmniDocBench y MATH-Vision apuntan a usos de extracción documental y resolución de problemas con imágenes, aunque la cuantización GGUF debe verificarse con pruebas propias en el runtime elegido.
- Evaluación y comparación de cuantizaciones: el repositorio ofrece cuatro K-Quants del mismo modelo, lo que permite medir degradación de calidad y latencia entre `Q8_0` y `Q4_K_M` en un mismo entorno de llama.cpp.
- Chat operativo en Open WebUI o Jan: el formato Gemma 4 y los archivos GGUF permiten desplegar un asistente privado en red local sin exponer datos a servicios externos.

## Benchmarks y rendimiento
Las cifras siguientes son las que la model card reproduce como referencia del modelo base pre-cuantizado; no son mediciones propias de estos GGUF y deben interpretarse con esa cautela. La tabla se limita a las filas relevantes para el modelo 12B Unified y comparadores:

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 E4B | Gemma 3 27B (no think) |
|---|---:|---:|---:|---:|
| MMLU Pro | 77,5 % | 82,6 % | 69,4 % | 67,6 % |
| AIME 2026 no tools | 77,5 % | 88,3 % | 42,5 % | 20,8 % |
| LiveCodeBench v6 | 72,0 % | 77,1 % | 52,0 % | 29,1 % |
| Codeforces ELO | 1659 | 1718 | 940 | 110 |
| GPQA Diamond | 78,8 % | 82,3 % | 58,6 % | 42,4 % |
| Tau2 (media de 3) | 69,0 % | 68,2 % | 42,2 % | 16,2 % |
| BigBench Extra Hard | 53,0 % | 64,8 % | 33,1 % | 19,3 % |
| MMMLU | 83,4 % | 86,3 % | 76,6 % | 70,7 % |
| MMMU Pro | 69,1 % | 73,8 % | 52,6 % | 49,7 % |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,181 | 0,365 |
| MATH-Vision | 79,7 % | 82,4 % | 59,5 % | 46,0 % |
| MedXPertQA MM | 48,7 % | 58,1 % | 28,7 % | no disponible |
| CoVoST | 38,5* | no disponible | 35,54 | no disponible |
| FLEURS (menor es mejor) | 0,069* | no disponible | 0,08 | no disponible |
| MRCR v2 8 needle 128k | 43,4 % | 44,1 % | 25,4 % | 13,5 % |

\* Valores marcados con asterisco en la model card original; no se aclara la nota al pie. No se han publicado mediciones de los GGUF de este repositorio en la información disponible.

## Requisitos de hardware
- Tamaño de archivo por cuantización: `Q8_0` 0,47 GB; `Q6_K` 0,43 GB; `Q5_K_M` 0,41 GB; `Q4_K_M` 0,39 GB.
- Memoria mínima declarada por el autor: aproximadamente 1,1 GB para `Q8_0` y 1,0 GB para `Q6_K`, `Q5_K_M` y `Q4_K_M`.
- VRAM estimada: coherente con los tamaños anteriores más el contexto y buffers de llama.cpp; no se publican cifras detalladas por longitud de contexto.
- GPU recomendadas: no disponibles de forma específica; los requisitos de memoria son lo bastante bajos como para ejecutar en CPU, GPUs de gama de entrada o aceleradores integrados.
- Compatibilidad con consumer GPU: sí, previsiblemente en cualquier GPU con 1-2 GB de VRAM libre, incluidas integradas, siempre que el runtime GGUF lo soporte.
- Opciones de despliegue documentadas: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; también existe una colección aparte de cuantizaciones iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) en `ggufvault/gemma-4-12B-it-assistant-i1-GGUF`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Observaciones |
|---|---:|---|---|---|---|
| `ggufvault/gemma-4-12B-it-assistant-GGUF` | 423M según model card | no disponible | Apache 2.0 | GGUF | Cuatro K-Quants, repo de 1,7 GB, orientado a Ollama/llama.cpp |
| `google/gemma-4-12B-it-assistant` | no disponible en esta ficha | no disponible | Apache 2.0 (heredada) | pesos originales | Modelo base pre-cuantizado; benchmark y arquitectura de referencia |
| `ggufvault/gemma-4-12B-it-assistant-i1-GGUF` | no disponible | no disponible | Apache 2.0 | GGUF iMatrix | Cuantizaciones IQ del mismo base, mencionadas en la model card |
| Gemma 3 27B (no think) | 27B nominal | no disponible | licencia Gemma | no disponible | Referencia de la tabla de benchmarks; mayores requisitos de memoria |

No se identifican en la información proporcionada otros modelos comparables de la misma familia o tamaño con datos verificables; por tanto, la comparativa se limita a las referencias citadas.

## Limitaciones y advertencias
- Inconsistencia nominal y de parámetros: el nombre del repositorio indica "12B", mientras que el Hub registra 422.857.220 parámetros y la model card declara 423M; antes de producción debe comprobarse el archivo GGUF y la arquitectura real.
- Ausencia de ficha técnica del modelo base: no se documentan contexto nativo, número de capas, idiomas, datos de entrenamiento ni proceso de alineamiento.
- Los benchmarks mostrados corresponden al modelo base pre-cuantizado y no reflejan la degradación de las cuantizaciones K-Quant; hay que validar calidad en la tarea concreta.
- Riesgo de alucinación no cuantificado en este repositorio; al ser un modelo pequeño, es previsible un mayor riesgo en tareas de razonamiento complejo, pero no hay datos propios.
- Capacidades multimodales declaradas por tags (`any-to-any`) no están verificadas en este repositorio ni detalladas para el runtime GGUF; el soporte de visión o audio puede variar entre llama.cpp, Ollama y LM Studio.
- Licencia Apache 2.0 declarada por el repositorio; debe confirmarse que el modelo base y la redistribución cuantizada cumplen las condiciones de atribución correspondientes antes de uso comercial.
- Falta de datos sobre sesgos conocidos, idiomas reales y límites de contexto; cualquier uso en atención al cliente o producción debe someterse a pruebas de regresión y filtros propios.
- Publicación reciente (diciembre de 2026) con 0 likes y 1065 descargas; no hay evidencia comunitaria de validación.
- El repositorio remite a un corpus de calibración externo y a una colección iMatrix separada; el usuario debe verificar que los binarios descargados coinciden con la variante deseada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-assistant
- Cuantizaciones iMatrix: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Archivo GGUF recomendado (Q4_K_M): https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF/resolve/main/gemma-4-12B-it-assistant-Q4_K_M.gguf
- Archivo Q8_0: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF/resolve/main/gemma-4-12B-it-assistant-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibración citados: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca` y `Bartowski calibration_datav5.txt` (referenciados en la model card)
