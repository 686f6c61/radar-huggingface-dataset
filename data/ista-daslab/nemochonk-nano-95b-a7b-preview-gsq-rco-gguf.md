# ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF

## Resumen
NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF es un conjunto de cuantizaciones GGUF no uniformes publicadas por ISTA-DASLab (Deep Algorithms and Systems Lab, Institute of Science and Technology Austria) sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, denominado Mistral 5 Nano Preview. El modelo base es una mezcla de expertos (MoE) híbrida de 95.192.439.439 parámetros totales, con 6,7B activos por token, entrada de imagen y una ventana de contexto de 1M tokens.

El repositorio ofrece cinco builds con bpp (bits por peso) crecientes —IQ2_XXS (2,25), IQ2_XS (2,50), IQ2_S (2,75), IQ3_XXS (3,00) e IQ3_S (3,25)— más el proyector de visión (mmproj) en BF16 o Q8_0 y un borrador MTP para decodificación especulativa. La diferencia respecto a la cuantización uniforme es que se asigna un tipo de cuantización distinto a cada tensor, mediante una búsqueda guiada por gradiente que reparte la precisión según la sensibilidad por tensor sujeto a un presupuesto total de tamaño.

La relevancia de esta publicación es doble: por un lado, permite ejecutar un MoE de ~95B parámetros (con 6,7B activos) en GPUs de consumo o de gama de servidor con 26-39 GB de pesos en VRAM; por otro, documenta dos técnicas nuevas de IST-DASLab, GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization), aplicadas a un modelo multimodal con contexto muy largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 bloques en total; 32 bloques con capa recurrente con compuerta (gated recurrent) y 8 con atención multi-query dispersa; 28 bloques con red feed-forward MoE (512 expertos enrutados, 10 usados por token, 1 experto compartido) |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B por token |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | GSQ-RCO no uniforme por tensor; builds IQ2_XXS (2,25 bpw), IQ2_XS (2,50 bpw), IQ2_S (2,75 bpw), IQ3_XXS (3,00 bpw), IQ3_S (3,25 bpw); token embedding en BF16; mmproj en BF16 o Q8_0; MTP en MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como «other» en el Hub) |
| Formato de pesos | GGUF (llama.cpp); archivos auxiliares mmproj y mtp en GGUF |

Detalles adicionales de los archivos:

| Archivo | bpw | En GPU | Embedding | Tamaño | Notas |
|---|---|---|---|---|---|
| `...-GSQ-RCO-IQ2_XXS.gguf` | 2,25 | 26,51 GB | 1,61 GB | 28,14 GB | El más pequeño |
| `...-GSQ-RCO-IQ2_XS.gguf` | 2,50 | 29,46 GB | 1,61 GB | 31,09 GB | |
| `...-GSQ-RCO-IQ2_S.gguf` | 2,75 | 32,42 GB | 1,61 GB | 34,05 GB | |
| `...-GSQ-RCO-IQ3_XXS.gguf` | 3,00 | 35,38 GB | 1,61 GB | 37,01 GB | |
| `...-GSQ-RCO-IQ3_S.gguf` | 3,25 | 38,34 GB | 1,61 GB | 39,97 GB | El más grande |
| `mmproj-...-BF16.gguf` | n/a | 3,38 GB | n/a | 3,38 GB | Proyector de visión |
| `mmproj-...-Q8_0.gguf` | n/a | 1,83 GB | n/a | 1,83 GB | Proyector de visión a Q8_0 |
| `mtp-...-MXFP4.gguf` | n/a | 3,53 GB | n/a | 3,53 GB | Borrador MTP para decodificación especulativa |

El tamaño total del repositorio es de 179,0 GB. La cifra "En GPU" corresponde a los pesos que llama.cpp coloca en VRAM con `-ngl 99`, es decir, el archivo sin el token embedding; el contexto requiere memoria adicional.

## Arquitectura y entrenamiento
El modelo base es una MoE híbrida que combina capas recurrentes con compuerta y atención multi-query dispersa: de los 40 bloques, 32 mezclan tokens mediante una capa recurrente con compuerta y 8 usan atención multi-query dispersa. Veintiocho bloques incluyen una red feed-forward de mezcla de expertos con 512 expertos enrutados, de los que 10 se activan por token, más un experto compartido. El modelo base se distribuye con pesos densos en FP8 y expertos enrutados en MXFP4. La arquitectura acepta imagen como entrada (pipeline image-text-to-text) mediante un proyector de visión independiente.

La cuantización es post-entrenamiento y no uniforme. GSQ (Gumbel-Softmax Quantization) aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación de Gumbel-Softmax, cerrando buena parte de la brecha entre cuantización escalar y vectorial en el rango de 2 a 3 bits manteniendo formatos escalares estándar como GGUF. RCO (Riemannian Constrained Optimization) asigna uno de K tipos de cuantización a cada uno de los N tensores bajo un presupuesto total de tamaño, reformulando la restricción como una variedad de Riemann suave en el espacio de logits que permite optimizar con gradiente directamente sobre la pérdida de la tarea. En total, la búsqueda asigna un tipo de cuantización a 273 tensores: 56 tensores de expertos enrutados, 56 proyecciones del experto compartido, 160 proyecciones de las capas recurrentes y la cabeza de salida. El token embedding se mantiene en BF16 en todas las builds y llama.cpp lo mantiene en memoria del sistema, por lo que no ocupa VRAM.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base usó RLHF o DPO.

## Capacidades
- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento y matemáticas: los benchmarks del repositorio incluyen AIME25 y GPQA-Diamond.
- Generación y edición de código: se evalúa en LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1.
- Entrada de imagen (image-text-to-text) mediante el proyector mmproj en BF16 o Q8_0.
- Ventana de contexto de 1M tokens, adecuada para documentos largos y conversaciones extensas.
- Decodificación especulativa mediante el borrador MTP en MXFP4 (`mtp-...-MXFP4.gguf`).
- Cuantización selectiva por tensor: cada tensor puede tener un tipo de cuantización distinto dentro de la misma build.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explícita; los benchmarks de Terminal-Bench y DeepSWE sugieren evaluación en tareas de agente, pero no se confirman las capacidades.

## Casos de uso
- Atención al cliente automatizada: con 1M tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial muy largo, políticas de empresa y documentos adjuntos en la misma ventana; la MoE con 6,7B activos reduce el coste por token frente a un denso de 95B.
- Análisis de documentos extensos con imágenes: el proyector de visión permite pasar capturas, diagramas o páginas escaneadas junto con texto, y la ventana de 1M tokens permite procesar informes completos sin fragmentar en trozos.
- Asistente de código en pipelines de CI/CD: los benchmarks de LiveCodeBench, Terminal-Bench y DeepSWE indican evaluación orientada a tareas de programación y terminal; puede integrarse en revisión de código o generación de parches si el harness de despliegue soporta tool calling.
- Inferencia de matemáticas y razonamiento en local: las builds IQ2_XXS (26,51 GB en GPU) e IQ2_XS (29,46 GB) permiten ejecutar el modelo en una RTX 4090 de 24 GB solo si se descarga parte de los pesos a CPU; en una A100 40GB o H100 80GB caben sin problema.
- Prototipado de agentes multimodales: la combinación de entrada de imagen, contexto de 1M tokens y borrador MTP para decodificación especulativa permite probar agentes que razonan sobre capturas de pantalla y texto largo.
- Evaluación de técnicas de cuantización: el repositorio sirve como referencia reproducible de GSQ y RCO, comparando cinco niveles de bpw sobre el mismo modelo para medir el impacto de la precisión mixta.

## Benchmarks y rendimiento
El repositorio menciona que se han evaluado el modelo base y las cuantizaciones GSQ-RCO en AIME25, GPQA-Diamond, LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1, y referencia una figura de barras comparativa, pero no se proporcionan valores numéricos en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (solo pesos, con `-ngl 99`, sin token embedding): 26,51 GB (IQ2_XXS), 29,46 GB (IQ2_XS), 32,42 GB (IQ2_S), 35,38 GB (IQ3_XXS) y 38,34 GB (IQ3_S). El token embedding de 1,61 GB queda en memoria del sistema. El contexto añade memoria adicional no cuantificada en la información.
- Para visión, sumar 3,38 GB (mmproj BF16) o 1,83 GB (mmproj Q8_0). Para decodificación especulativa, sumar 3,53 GB del borrador MTP.
- GPU recomendadas: A100 40GB u H100 80GB para las builds IQ2_XXS a IQ3_S sin descarga a CPU. En una A100 80GB o H100 80GB también caben el contexto y el mmproj.
- GPU de consumo: una RTX 4090 de 24 GB no puede alojar completa ninguna de las builds (la más pequeña requiere 26,51 GB); requeriría descargar capas a CPU o usar una GPU de 48 GB o más (por ejemplo, RTX A6000 o RTX 6000 Ada).
- Despliegue: llama.cpp (formato GGUF, con `-ngl 99` para colocar capas en GPU); el campo `library_name` del Hub es `gguf`. vLLM, Ollama y TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos/token | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO (este) | 95,2B | 6,7B | 1M | mistral-5-ecosystem-open-weight-license | GGUF (5 builds) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B | 6,7B | 1M | mistral-5-ecosystem-open-weight-license | FP8 (densos) / MXFP4 (expertos) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no identifica otros modelos de la misma categoría (MoE multimodal de ~95B con contexto de 1M tokens) más allá del modelo base sobre el que se cuantiza.

## Limitaciones y advertencias
- Las cuantizaciones de 2,25 a 3,25 bpw introducen pérdida de precisión respecto al modelo base; el repositorio no publica cifras de degradación por benchmark en la información disponible.
- El repositorio completo ocupa 179,0 GB; hay que descargar solo la build deseada y los archivos auxiliares correspondientes.
- La licencia es mistral-5-ecosystem-open-weight-license (etiquetada como «other» en el Hub): es necesario revisar `LICENSE.md` antes de usar en producción o de forma comercial; las condiciones no están descritas en la información disponible.
- Idioma: los idiomas soportados figuran como no disponibles; no se puede confirmar el rendimiento en castellano.
- Riesgo de alucinación: no documentado en la información disponible.
- Sesgos: no documentados en la información disponible.
- El token embedding se mantiene en BF16 y reside en memoria del sistema, por lo que la latencia puede verse afectada según la velocidad de memoria CPU.
- Tool calling y uso como agente no están confirmados en la información disponible, solo evaluados indirectamente vía Terminal-Bench y DeepSWE.
- El tamaño total de parámetros (95.192.439.439) corresponde a los metadatos del Hub; los archivos GGUF cuantizan 94,39B pesos del modelo de lenguaje, sin contar el proyector de visión ni el borrador MTP.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- Organización IST-DASLab en GitHub: https://github.com/IST-DASLab
- Licencia: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/blob/main/LICENSE.md
