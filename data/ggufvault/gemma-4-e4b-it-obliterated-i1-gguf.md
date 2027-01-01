# ggufvault/gemma-4-E4B-it-OBLITERATED-i1-GGUF

## Resumen

`ggufvault/gemma-4-E4B-it-OBLITERATED-i1-GGUF` es una cuantización en formato GGUF del modelo multimodal `OBLITERATUS/gemma-4-E4B-it-OBLITERATED`, que a su vez deriva de `google/gemma-4-E4B-it`. La ficha corresponde a la edición i1-GGUF con cuantización `IQ4_XS` generada mediante iMatrix y `llama.cpp`, pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El pipeline declarado es `image-text-to-text`, por lo que el modelo procesa texto e imagen (con fichero `mmproj` para la torre de visión).

El modelo cuenta con aproximadamente 8.000 millones de parámetros (7.518.069.290 según los metadatos del Hub) y pertenece a la familia Gemma 4 en su variante E4B ("effective 4B"), con arquitectura `Gemma4ForConditionalGeneration`. La variante OBLITERATED es una versión abliterada, es decir, con eliminación de mecanismos de rechazo (*refusal removal*), lo que cambia el comportamiento de seguridad respecto al modelo original de Google.

Su relevancia práctica es doble: por un lado, ofrece capacidades multimodales (visión y audio según los benchmarks de la familia Gemma 4 recogidos en la model card) en un tamaño que cabe en GPU de consumo; por otro, la cuantización i1 con matriz de importancia (`imatrix`) busca preservar calidad a 4 bits, con un repositorio de 5,9 GB que permite ejecución local con hardware modesto. La licencia declarada en el repositorio es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (transformer multimodal; torre de visión mediante `mmproj`) |
| Parámetros totales | 7.518.069.290 (≈8,00 B según la model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks de la familia incluyen una prueba MRCR v2 a 128k, pero la model card no declara la ventana del modelo) |
| Tipos de cuantización | `IQ4_XS` (edición i1 con iMatrix); los K-quants estáticos (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se ofrecen en el repositorio `ggufvault/gemma-4-E4B-it-OBLITERATED-GGUF` |
| Idiomas soportados | no disponibles (la familia Gemma 4 incluye evaluación MMMLU, pero la model card no lista idiomas de forma explícita) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado, compatible con llama.cpp; acompañado de `mmproj` para visión) |

Otros datos de configuración: plantilla de chat "Gemma 4 Turn Format" (16.317 caracteres, lista para `--jinja`), tokens de parada `<turn|>` y `<eos>`, y valores por defecto de muestreo `temperature=1.0`, `top_p=0.95`, `top_k=64`. Perfil de cuantización con protección de tensores (`sota_protect`) y corpus de referencia `bartowski_v6`.

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4ForConditionalGeneration`, la clase condicional multimodal de la familia Gemma 4, compatible con el pipeline `image-text-to-text`: el modelo acepta texto e imágenes como entrada y genera texto. El repositorio incluye un fichero `mmproj` (proyector multimodal) para que llama.cpp y sus interfaces puedan codificar las imágenes antes de pasarlas al modelo de lenguaje. No se dispone de detalles del número de capas, dimensión de oculto, mecanismo de atención ni de la composición exacta del dataset de preentrenamiento de Google; la model card no los incluye.

La rama OBLITERATED aplica técnicas de *abliteration* sobre el modelo instructivo original, orientadas a eliminar las respuestas de rechazo. La model card no detalla el método exacto, los datos usados ni el grado de eliminación alcanzado. La cuantización i1 sí está documentada: se generó con `llama.cpp` usando una matriz de importancia calibrada sobre `bartowski_v6`, una mezcla estratificada de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir conversación multi-turno, *tool calling*, razonamiento matemático y código. No se menciona entrenamiento con RLHF o DPO específico de esta versión; los datos de entrenamiento de la base son los de Google, no disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en formato multi-turno (plantilla de chat Gemma 4 Turn Format con soporte de turno de sistema).
- Entrada multimodal de imagen y texto (`image-text-to-text`) mediante `mmproj`.
- *Function calling* y *tool calling*, según la plantilla Jinja embebida que formatea parámetros de herramientas.
- Razonamiento y matemáticas: los benchmarks de la familia Gemma 4 incluyen AIME 2026, GPQA Diamond, BBEH y GSM8K como parte del corpus de calibración.
- Generación de código y evaluación en LiveCodeBench v6 y Codeforces ELO en las cifras de la familia.
- Capacidades de audio en la familia Gemma 4 (CoVoST, FLEURS), aunque la model card de esta cuantización no confirma que el GGUF tenga soporte de audio en runtime.
- Multilingüe (MMMLU evaluado en la familia; no hay lista de idiomas declarada).
- Comportamiento "uncensored": eliminación de rechazos por abliteración, lo que modifica el filtrado de seguridad del modelo original.

## Casos de uso

- Asistente local con imágenes: el modelo puede recibir capturas, diagramas o fotos junto con una pregunta de texto gracias al pipeline `image-text-to-text` y al proyector `mmproj`, útil para escritorios o aplicaciones offline en LM Studio u Ollama.
- Documentación técnica en entornos sin GPU dedicada: con `IQ4_XS` y ≈5,9 GB de repositorio, se puede ejecutar en portátiles con GPU de consumo para resumir, explicar o extraer información de documentos con imágenes.
- Prototipado de agentes con herramientas: la plantilla de chat incluye formateo de parámetros de herramientas, lo que permite probar flujos de *tool calling* con llama.cpp y validar antes de pasar a un modelo mayor.
- Investigación sobre seguridad y alineación: al ser una variante abliterada, sirve para estudiar el efecto de la eliminación de rechazos en tasas de cumplimiento, alucinación o daño, comparándola con la base no abliterada.
- Generación de código asistida en local: con soporte de chats multi-turno y una calibración que incluye código Python, es adecuado para autocompletado y explicación de fragmentos en IDEs conectados por API compatible con OpenAI (`endpoints_compatible`).
- Educación y tutoría con material visual: resolver problemas de matemáticas o ciencias a partir de fotografías de ejercicios (benchmarks MATH-Vision y MMMU de la familia sugieren cierta capacidad, con las reservas de un modelo de 4B efectivos).
- Análisis de imágenes médicas o técnicas como apoyo, dado que la model card reporta MedXPertQA MM y OmniDocBench para la familia, siempre con supervisión humana.

## Benchmarks y rendimiento

Los únicos datos disponibles son los de la familia Gemma 4 copiados del modelo base de Google; no hay benchmarks de esta cuantización ni de la variante OBLITERATED en concreto.

| Benchmark | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B |
|---|---|---|---|---|---|---|
| MMLU Pro | 69,4 % | 60,0 % | 67,6 % | 77,2 % | 82,6 % | 85,2 % |
| AIME 2026 (sin herramientas) | 42,5 % | 37,5 % | 20,8 % | 77,5 % | 88,3 % | 89,2 % |
| LiveCodeBench v6 | 52,0 % | 44,0 % | 29,1 % | 72,0 % | 77,1 % | 80,0 % |
| Codeforces ELO | 940 | 633 | 110 | 1659 | 1718 | 2150 |
| GPQA Diamond | 58,6 % | 43,4 % | 42,4 % | 78,8 % | 82,3 % | 84,3 % |
| Tau2 (media de 3) | 42,2 % | 24,5 % | 16,2 % | 69,0 % | 68,2 % | 76,9 % |
| BigBench Extra Hard | 33,1 % | 21,9 % | 19,3 % | 53,0 % | 64,8 % | 74,4 % |
| MMMLU | 76,6 % | 67,4 % | 70,7 % | 83,4 % | 86,3 % | 88,4 % |
| MMMU Pro (visión) | 52,6 % | 44,2 % | 49,7 % | 69,1 % | 73,8 % | 76,9 % |
| OmniDocBench 1.5 (menor mejor) | 0,181 | 0,290 | 0,365 | 0,164 | 0,149 | 0,131 |
| MATH-Vision | 59,5 % | 52,4 % | 46,0 % | 79,7 % | 82,4 % | 85,6 % |
| MedXPertQA MM | 28,7 % | 23,5 % | no disponible | 48,7 % | 58,1 % | 61,3 % |
| CoVoST (audio) | 35,54 | 33,47 | no disponible | 38,5* | no disponible | no disponible |
| FLEURS (menor mejor, audio) | 0,08 | 0,09 | no disponible | 0,069* | no disponible | no disponible |
| MRCR v2, 8 agujas a 128k | 25,4 % | 19,1 % | 13,5 % | 43,4 % | 44,1 % | 66,4 % |

No se han publicado resultados de benchmarks de la cuantización `IQ4_XS` ni de la variante OBLITERATED en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con `IQ4_XS` y ≈8 B de parámetros, el fichero ronda los 4-5 GB de pesos (repositorio de 5,9 GB incluyendo otros ficheros), más KV-cache y el proyector `mmproj`; se necesitan aproximadamente 6-8 GB de VRAM para contexto corto y más si se amplía la ventana de contexto.
- GPU recomendadas: cabe en RTX 4070/4080/4090 y en tarjetas de 8-12 GB o superiores (RTX 3060 12 GB, RTX 4060 Ti 16 GB); en datacenter funciona en A10, L4, A100 o H100, aunque su tamaño hace que sea infrautilizado en GPUs grandes salvo que se desplieguen varias instancias.
- Consumer GPU: sí, es el caso de uso principal, siempre con la cuantización `IQ4_XS` (o incluso cuantizaciones K-quants más pequeñas del repositorio hermano).
- Opciones de despliegue: llama.cpp (motor de referencia), Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con la API de OpenAI (`endpoints_compatible`); el pipeline declarado es `transformers` con ficheros GGUF, por lo que también es utilizable con la integración GGUF de Transformers, aunque vLLM/TGI requerirían pesos sin cuantizar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/gemma-4-E4B-it-OBLITERATED-i1-GGUF` (este) | ≈8 B (E4B) | no disponible | MMLU Pro 69,4 %, MMMU Pro 52,6 % (cifras de la familia) | apache-2.0 (declarada) | GGUF, llama.cpp/Ollama/LM Studio |
| `ggufvault/gemma-4-E4B-it-OBLITERATED-GGUF` | ≈8 B (E4B) | no disponible | no disponible | apache-2.0 (según repositorio) | GGUF con K-quants estáticos (`Q8_0`-`Q4_K_M`) |
| `OBLITERATUS/gemma-4-E4B-it-OBLITERATED` | ≈8 B (E4B) | no disponible | no disponible | apache-2.0 | Pesos sin cuantizar (transformers) |
| `google/gemma-4-E4B-it` | ≈8 B (E4B) | no disponible | MMLU Pro 69,4 %, AIME 42,5 %, MRCR v2 25,4 % | no disponible en la información | Original de Google, base de esta línea |

## Limitaciones y advertencias

- Modelo abliterado: la eliminación de rechazos puede reducir la seguridad del comportamiento en producción; el impacto exacto sobre la calidad, la tasa de alucinación o el cumplimiento frente a la base de Google no se ha medido en la información disponible.
- Riesgo de alucinación: como el resto de modelos de su tamaño, no dispone de garantías factuales; además, los benchmarks muestran un rendimiento moderado en razonamiento complejo (AIME 42,5 %) y en recuperación en contexto largo (MRCR v2 a 128k de 25,4 % en E4B), lo que limita su uso en tareas de alta precisión.
- Ventana de contexto: no se declara explícitamente en la model card; los cifras de MRCR v2 a 128k corresponden a la familia y no garantizan el comportamiento de esta cuantización.
- Idiomas: la lista de idiomas soportados no está disponible; aunque la familia evalúa MMMLU, conviene validar el castellano antes de producción.
- Cuantización: los resultados de benchmarks no se han reevaluado tras la cuantización `IQ4_XS`; la calibración iMatrix mitiga la pérdida, pero no hay evidencia numérica de esta cuantización frente a los K-quants del repositorio hermano.
- Licencia: el repositorio declara Apache 2.0, pero conviene verificar que los términos aplicables al modelo base de Google y a la versión OBLITERATED sean compatibles con el uso comercial previsto, dado que la model card solo indica `license: apache-2.0` sin detallar restricciones adicionales.
- Audio: aunque la familia Gemma 4 reporta resultados de audio, la model card de esta cuantización no confirma soporte de audio en runtime con `mmproj`.
- Hardware: el pipeline `image-text-to-text` requiere cargar el proyector multimodal; en entornos con poca VRAM esto reduce el contexto efectivo disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-it-OBLITERATED-i1-GGUF
- Modelo base cuantizado: https://huggingface.co/OBLITERATUS/gemma-4-E4B-it-OBLITERATED
- Modelo original de Google: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio con K-quants estáticos: https://huggingface.co/ggufvault/gemma-4-E4B-it-OBLITERATED-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
