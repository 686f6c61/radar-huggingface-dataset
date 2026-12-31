# ggufvault/gemma-4-E4B-it-heretic-i1-GGUF

## Resumen

`gemma-4-E4B-it-heretic-i1-GGUF` es una cuantización en formato GGUF del modelo multimodal `coder3101/gemma-4-E4B-it-heretic`, una variante "abliterada" (sin rechazos) de `google/gemma-4-E4B-it`. La publica el usuario `ggufvault` y está pensada para inferencia local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, incluyendo proyección multimodal (`mmproj`) para entrada de imagen y texto.

El modelo base es un `Gemma4ForConditionalGeneration` de unos 8.000 millones de parámetros según la model card (7.518.069.290 parámetros en los metadatos del Hub), con capacidad image-text-to-text y pipeline "any-to-any". La cuantización emplea iMatrix (i-quants ponderados) con perfiles `IQ4_NL`, `IQ4_XS` e `IQ3_M`, calibrados con un corpus híbrido de chat, tool calling, código y cadena de pensamiento (`bartowski_v6`).

Su relevancia práctica reside en que permite ejecutar un modelo de 8B multimodal con rechazos reducidos (3/100 frente a 99/100 del original según la model card del autor) en hardware de consumo, manteniendo una divergencia KL de 0,0058 respecto al modelo base. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, imagen-texto) |
| Parámetros totales | 8,00B según model card; 7.518.069.290 según metadatos del Hub |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (la tabla de benchmarks referencia pruebas de 128k en la familia Gemma 4) |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (iMatrix / i-quants); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano `ggufvault/gemma-4-E4B-it-heretic-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj` para la torre de visión; librería declarada `transformers` |

## Arquitectura y entrenamiento

La arquitectura es `Gemma4ForConditionalGeneration`, un modelo multimodal de la familia Gemma 4 que procesa texto e imágenes (pipeline `image-text-to-text`, etiqueta `any-to-any`). El repositorio no aporta detalles de la torre de visión, del mecanismo de atención ni del número de capas; la model card solo indica la clase de arquitectura y el tamaño de 8B. El modelo incorpora una plantilla de chat propia, "Gemma 4 Turn Format", con tokens de parada `<turn|>` y `<eos>`, compatible con `--jinja` en llama.cpp.

El entrenamiento original corresponde a `google/gemma-4-E4B-it`; sobre él, `coder3101` aplicó una modificación de tipo "abliteration" (eliminación de direcciones de rechazo) para producir la variante `heretic`, con una divergencia KL de 0,0058 respecto al original y una reducción de rechazos de 99/100 a 3/100 según la model card. La cuantización i1-GGUF se generó con llama.cpp usando matrices de importancia (imatrix) calibradas sobre un corpus híbrido `bartowski_v6` que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de preservar calidad en chat multi-turno, tool calling, matemáticas y código.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Gemma 4 Turn Format.
- Comprensión de imágenes y texto (image-text-to-text) mediante el proyector multimodal `mmproj`.
- Razonamiento matemático y de cadena de pensamiento (la model card declara etiquetas think en la familia Gemma 4).
- Generación de código, con calibración específica sobre instrucciones de Python.
- Soporte de tool calling / function calling, según la plantilla Jinja2 incluida que formatea parámetros de funciones.
- Capacidad multimodal "any-to-any" declarada en las etiquetas del repositorio.
- Modo sin rechazos ("heretic" / "abliterated"): responde a peticiones que el modelo original rechazaría.
- Capacidades de audio de la familia Gemma 4 (CoVoST y FLEURS aparecen en la tabla de benchmarks del modelo base).
- Multilingüismo: no disponible como lista explícita; la tabla de benchmarks incluye MMMLU del modelo base.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede gestionarse en Ollama o LM Studio para conversaciones multi-turno donde el usuario necesita respuestas sin rechazos temáticos, aprovechando la variante heretic.
- Análisis de documentos e imágenes en local: con el fichero `mmproj`, se pueden pasar capturas, diagramas o páginas escaneadas junto a una pregunta de texto para extracción de información, sin enviar datos a la nube.
- Generación de código en entornos de desarrollo: la calibración incluye instrucciones de código Python y la plantilla soporta tool calling, lo que permite integrarlo en asistentes de editor o pipelines de revisión.
- Automatización de tareas con function calling: la plantilla Jinja2 formatea parámetros de herramientas, de modo que el modelo puede invocar funciones en flujos de agentes simples.
- Investigación sobre alineación y seguridad: la variante heretic permite estudiar el efecto de la abliteración comparando respuestas con `google/gemma-4-E4B-it` (KL de 0,0058, rechazos 3/100 frente a 99/100).
- Resolución de problemas matemáticos con razonamiento paso a paso: la calibración incluye GSM8K y la familia Gemma 4 declara modo think, útil para tutores o asistentes de estudio.
- Despliegue en estaciones de trabajo sin GPU dedicada: al ser GGUF cuantizado, puede ejecutarse en CPU con llama.cpp para prototipos y pruebas de concepto.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base antes de la cuantización (copiados en la model card desde `coder3101/gemma-4-E4B-it-heretic` y `google/gemma-4-E4B-it`). No hay benchmarks medidos sobre los ficheros GGUF concretos.

| Métrica | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|
| MMLU Pro | 85,2% | 82,6% | 69,4% | 60,0% | 67,6% |
| AIME 2026 sin herramientas | 89,2% | 88,3% | 42,5% | 37,5% | 20,8% |
| LiveCodeBench v6 | 80,0% | 77,1% | 52,0% | 44,0% | 29,1% |
| Codeforces ELO | 2150 | 1718 | 940 | 633 | 110 |
| GPQA Diamond | 84,3% | 82,3% | 58,6% | 43,4% | 42,4% |
| Tau2 (media de 3) | 76,9% | 68,2% | 42,2% | 24,5% | 16,2% |
| HLE sin herramientas | 19,5% | 8,7% | - | - | - |
| HLE con búsqueda | 26,5% | 17,2% | - | - | - |
| BigBench Extra Hard | 74,4% | 64,8% | 33,1% | 21,9% | 19,3% |
| MMMLU | 88,4% | 86,3% | 76,6% | 67,4% | 70,7% |
| MMMU Pro | 76,9% | 73,8% | 52,6% | 44,2% | 49,7% |
| OmniDocBench 1.5 (menor mejor) | 0,131 | 0,149 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 85,6% | 82,4% | 59,5% | 52,4% | 46,0% |
| MedXPertQA MM | 61,3% | 58,1% | 28,7% | 23,5% | - |
| CoVoST | - | - | 35,54 | 33,47 | - |
| FLEURS (menor mejor) | - | - | 0,08 | 0,09 | - |
| MRCR v2 8 needles 128k | 66,4% | 44,1% | 25,4% | 19,1% | 13,5% |

| Métrica de la variante heretic | Este modelo (base) | Modelo original |
|---|---|---|
| Divergencia KL | 0,0058 | 0 (por definición) |
| Rechazos | 3/100 | 99/100 |

## Requisitos de hardware

- VRAM estimada para inferencia (sin cuantizar, BF16, ~8B): en torno a 16 GB; con IQ4_NL/IQ4_XS, aproximadamente 4,5-5,5 GB para los pesos, más overhead de contexto KV y el proyector `mmproj` (que añade varios cientos de MB a 1-2 GB según precisión).
- Con IQ3_M: aproximadamente 3,5-4,5 GB de pesos, apto para GPU de 6-8 GB con contexto moderado.
- GPU recomendadas para producción: A100 40/80 GB, H100, L40S o RTX A6000 para lotes grandes y contexto largo; RTX 4090/4080 para uso individual con cuantizaciones IQ4.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB con IQ3_M o IQ4_XS y contexto reducido, y en 12-16 GB con IQ4_NL y contexto amplio; también en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`--jinja` para la plantilla de chat), Ollama, LM Studio, Jan, Open WebUI; el repositorio está marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño total del repositorio: 17,5 GB, al contener múltiples ficheros de cuantización y el `mmproj`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ggufvault/gemma-4-E4B-it-heretic-i1-GGUF` (este) | 8,00B | no disponible | Apache 2.0 | GGUF en HF, llama.cpp/Ollama | Variante heretic con imatrix y multimodal |
| `coder3101/gemma-4-E4B-it-heretic` | 8,00B | no disponible | Apache 2.0 | Pesos completos en HF | Modelo base sin cuantizar |
| `google/gemma-4-E4B-it` | 8,00B | no disponible | Apache 2.0 | Pesos completos en HF | Modelo original con alineación de seguridad (99/100 rechazos) |
| `ggufvault/gemma-4-E4B-it-heretic-GGUF` | 8,00B | no disponible | Apache 2.0 | GGUF en HF | K-quants estáticos (Q8_0 a Q4_K_M) |
| Gemma 4 E2B | ~2B | no disponible | no disponible | HF | Alternativa menor: MMLU Pro 60,0%, MMMU Pro 44,2% |

## Limitaciones y advertencias

- La variante heretic está diseñada para reducir rechazos (3/100 frente a 99/100); esto implica una menor protección frente a contenido sensible y debe evaluarse con cuidado antes de exponerla a usuarios finales.
- Riesgo de alucinación inherente a modelos de 8B en tareas complejas de razonamiento: en los benchmarks de la familia Gemma 4, el E4B obtiene 42,5% en AIME 2026 y 69,4% en MMLU Pro, muy por debajo de los modelos de 26B y 31B.
- La longitud máxima de contexto no está documentada en la model card del repositorio; no debe asumirse 128k sin verificarlo en la configuración de llama.cpp.
- Idiomas soportados no especificados; aunque participa en MMMLU, no hay lista oficial de idiomas en la información disponible.
- La cuantización IQ3_M puede degradar tareas de razonamiento y visión; para uso sensible se recomienda IQ4_NL o superiores.
- La licencia Apache 2.0 cubre los pesos redistribuidos, pero las condiciones de uso derivadas del modelo original de Google deben revisarse si se despliega en producción.
- No hay resultados de benchmarks medidos sobre estos ficheros GGUF; las cifras mostradas corresponden al modelo base pre-cuantización.
- La plantilla de chat require `--jinja` en llama.cpp; sin ella, el formato multi-turno y el tool calling pueden fallar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que supone poca validación comunitaria de los ficheros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-it-heretic-i1-GGUF
- Modelo base (heretic): https://huggingface.co/coder3101/gemma-4-E4B-it-heretic
- Modelo original: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de K-quants estáticos: https://huggingface.co/ggufvault/gemma-4-E4B-it-heretic-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
