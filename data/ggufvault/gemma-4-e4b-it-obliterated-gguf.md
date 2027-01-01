# ggufvault/gemma-4-E4B-it-OBLITERATED-GGUF

## Resumen

`gemma-4-E4B-it-OBLITERATED-GGUF` es una redistribución en formato GGUF de cuantización estática de un modelo multimodal de la familia Gemma 4, concretamente la variante E4B "instruction-tuned" (it) en su versión OBLITERATED, una modificación que elimina los mecanismos de rechazo (refusal-removal / abliterated). El paquete GGUF lo publica el usuario `ggufvault` a partir del modelo base `OBLITERATUS/gemma-4-E4B-it-OBLITERATED`, que a su vez deriva de `google/gemma-4-E4B-it`.

Se distribuye con cuantizaciones de tipo K (`Q6_K`, `Q5_K_M`, `Q4_K_M`) generadas con `llama.cpp` e incluye el fichero `mmproj` necesario para la torre de visión, por lo que el modelo conserva capacidad `image-text-to-text`. La arquitectura es `Gemma4ForConditionalGeneration`, con aproximadamente 7.518 millones de parámetros según los metadatos del Hub (la model card indica "8.00B"). Está pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

La relevancia de esta publicación radica en que ofrece una versión multimodal y sin restricciones de rechazo en un formato directamente consumible por herramientas de inferencia locales, con licencia Apache-2.0 declarada en el repositorio. Conviene señalar que se trata de una cuantización de terceros sobre un derivado comunitario, no de una publicación oficial de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal texto+visión) |
| Parametros totales | 7.518.069.290 según metadatos del Hub (la model card declara 8.00B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (la referencia upstream evalúa MRCR v2 a 128k, pero no se confirma la ventana nominal de esta variante) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (GGUF estáticos); cuantizaciones ponderadas IQ iMatrix en repositorio separado |
| Idiomas soportados | no disponible (los metadatos del Hub no listan idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (más `mmproj` para visión); el modelo base en Transformers |

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4ForConditionalGeneration`, esto es, un modelo generativo condicional de la familia Gemma 4 con capacidad multimodal imagen-texto. El repositorio no detalla la composición interna (número de capas, dimensión oculta, mecanismo de atención, uso de atención lineal o híbrida), por lo que esos datos no están disponibles. La cuantización se realizó con `llama.cpp` en modo estático, y el corpus de calibración empleado fue `bartowski_v6` (denominado "GGUFVault v6 Hybrid: Chat + Tool + Code + CoT"), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se documenta en esta ficha información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, fases de RLHF o DPO), ya que la model card del repositorio GGUF no lo incluye.

La innovación diferencial de esta variante es la eliminación de rechazos ("abliteration" / OBLITERATED) heredada de `OBLITERATUS/gemma-4-E4B-it-OBLITERATED`, que modifica los pesos para reducir la probabilidad de respuestas de negativa ante peticiones sensibles. Se incluye además una plantilla de chat propia del linaje Gemma 4 ("Gemma 4 Turn Format"), embebida en el GGUF y compatible con `--jinja`, con tokens de parada `<turn|>` y `<eos>`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Comprensión de imágenes junto con texto (pipeline `image-text-to-text`, con fichero `mmproj`).
- Razonamiento matemático y de código (la referencia upstream evalúa AIME, LiveCodeBench, Codeforces y GSM8K dentro del corpus de calibración).
- Capacidad de tool calling / function calling implícita en la plantilla de chat Jinja (define macros de formato de parámetros) y en la composición del corpus de calibración.
- Capacidades multilingües: no disponibles en los metadatos del Hub; la referencia upstream reporta MMMLU y MMMLU Pro, lo que sugiere cobertura multilingüe, pero no se especifican idiomas.
- Comportamiento "sin rechazos" por la modificación OBLITERATED, orientado a reducir respuestas de negativa.
- Compatible con despliegue en `llama.cpp`, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- **Asistente local de escritorio con visión:** integrar el modelo en Ollama o LM Studio para analizar capturas de pantalla, diagramas o fotografías junto con instrucciones en texto, sin envío de datos a terceros.
- **Procesado de documentos con OCR descriptivo:** aprovechar la torre de visión para extraer y resumir información de formularios o recibos en entornos donde no se permite salida a la nube.
- **Generación de código asistida en IDE local:** con cuantización Q5_K_M o Q6_K, servir un asistente de autocompletado y explicación de código en un portátil o estación con GPU consumer.
- **Investigación en seguridad de modelos:** estudiar el efecto de la eliminación de rechazos comparando esta variante OBLITERATED con el modelo oficial `google/gemma-4-E4B-it` en tareas de red-teaming y evaluación de sesgos.
- **Pipelines de agentes con tool calling:** la plantilla de chat incluye macros de función, lo que permite conectar el modelo a herramientas externas mediante el servidor de `llama.cpp` o `Ollama` con soporte de herramientas.
- **Prototipado de asistentes de atención al cliente sin filtros corporativos estrictos:** para pruebas internas de flujo conversacional, siempre que se asuma la ausencia de filtros de seguridad del modelo.
- **Evaluación comparativa de cuantizaciones:** el repositorio ofrece tres niveles (Q4_K_M, Q5_K_M, Q6_K) que permiten medir el compromiso calidad/memoria en un mismo modelo.

## Benchmarks y rendimiento

Los datos disponibles en la model card corresponden a las cifras del modelo base `google/gemma-4-E4B-it`, copiadas como referencia previa a la cuantización. No se han publicado resultados de benchmarks específicos para la versión cuantizada GGUF ni para la variante OBLITERATED.

| Benchmark | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|
| MMLU Pro | 69.4% | 60.0% | 67.6% |
| AIME 2026 no tools | 42.5% | 37.5% | 20.8% |
| LiveCodeBench v6 | 52.0% | 44.0% | 29.1% |
| Codeforces ELO | 940 | 633 | 110 |
| GPQA Diamond | 58.6% | 43.4% | 42.4% |
| Tau2 (media de 3) | 42.2% | 24.5% | 16.2% |
| BigBench Extra Hard | 33.1% | 21.9% | 19.3% |
| MMMLU | 76.6% | 67.4% | 70.7% |
| MMMU Pro (visión) | 52.6% | 44.2% | 49.7% |
| OmniDocBench 1.5 (menor es mejor) | 0.181 | 0.290 | 0.365 |
| MATH-Vision | 59.5% | 52.4% | 46.0% |
| MedXPertQA MM | 28.7% | 23.5% | no disponible |
| CoVoST (audio) | 35.54 | 33.47 | no disponible |
| FLEURS (audio, menor es mejor) | 0.08 | 0.09 | no disponible |
| MRCR v2 8 needle 128k | 25.4% | 19.1% | 13.5% |

Nota: estas cifras provienen del modelo base sin cuantizar y sin la modificación OBLITERATED; el impacto de la cuantización y de la eliminación de rechazos en el rendimiento no está medido en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia:** aproximadamente 5,3 GB en Q4_K_M, 5,8 GB en Q5_K_M y 6,6 GB en Q6_K (cálculo estimado sobre 7.518 millones de parámetros y bits por peso; la model card no publica cifras). Añadir el margen del `mmproj` de visión.
- **GPU recomendadas:** RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para holgura; A100 y H100 no son necesarias para este tamaño y resultan sobredimensionadas.
- **Cabe en consumer GPU:** sí; entra en GPUs de 8 GB con Q4_K_M y en 12 GB con Q6_K sin desbordar a CPU.
- **Opciones de despliegue:** llama.cpp, Ollama, LM Studio, Jan, Open WebUI (según la model card); también servidor de `llama.cpp` con `--jinja` para tool calling.
- **Latencia y throughput:** no disponible; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Capacidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it-OBLITERATED-GGUF (este) | ~7.5B (metadatos Hub) | no disponible | Texto y visión (mmproj) | apache-2.0 (según el repositorio) | GGUF en Hugging Face |
| google/gemma-4-E4B-it (oficial) | ~8B | no disponible | Texto y visión | no verificada en la fuente | Hugging Face |
| Gemma 4 E2B (oficial) | no disponible | no disponible | Texto y visión | no verificada en la fuente | Hugging Face |
| Gemma 3 27B (no think) | 27B | 128k (según benchmarks MRCR) | Texto y visión | no verificada en la fuente | Hugging Face |

No hay datos publicados de la variante OBLITERATED cuantizada frente a las versiones oficiales, por lo que la comparación se limita a parámetros, linaje y licencia declarada.

## Limitaciones y advertencias

- **Ausencia de filtros de rechazo:** la modificación OBLITERATED reduce las negativas de seguridad, lo que implica un riesgo alto de producir contenido dañino, ilegal o éticamente problemático sin aviso; no es apta para despliegue público sin capa de moderación externa.
- **Riesgo de alucinación:** propio de modelos de este tamaño; el impacto de la cuantización K-quant también puede degradar la coherencia en tareas exigentes.
- **Licencia contradictoria:** el repositorio declara Apache-2.0, pero el modelo base deriva de Google Gemma 4, cuyos términos de uso originales no se verifican en la información disponible. Antes de uso comercial conviene confirmar la licencia efectiva del linaje completo.
- **Sin datos de contexto nominal:** la ventana de contexto oficial del modelo no se indica; no se debe asumir 128k por los benchmarks upstream.
- **Idiomas no especificados:** no hay lista confirmada de idiomas ni garantía de calidad multilingüe fuera del inglés.
- **Repositorio comunitario:** no es una publicación oficial de Google; la procedencia de pesos y la calidad de la cuantización dependen del autor.
- **Compatibilidad de tool calling:** depende de la plantilla Jinja embebida; funciona con `llama.cpp --jinja` y Ollama actuales, pero puede fallar en versiones antiguas.
- **Calibración específica:** el corpus de calibración está orientado a chat, tool, código y CoT; el rendimiento en dominios no cubiertos (documentos médicos, legales, etc.) no está garantizado.

## Enlaces

- GGUF en Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-it-OBLITERATED-GGUF
- Modelo base OBLITERATED: https://huggingface.co/OBLITERATUS/gemma-4-E4B-it-OBLITERATED
- Modelo oficial upstream: https://huggingface.co/google/gemma-4-E4B-it
- Cuantizaciones IQ alternativas: https://huggingface.co/ggufvault/gemma-4-E4B-it-OBLITERATED-i1-GGUF
- Repositorio del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
