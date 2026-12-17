# BH-Language-AI/lumi-vl-8b-cua-dpo

## Resumen

`lumi-vl-8b-cua-dpo` es un adaptador LoRA de tipo PEFT, publicado por BH-Language-AI, que se aplica sobre el modelo multimodal Qwen/Qwen3.5-9B (9,41 B parámetros, 32 capas, hidden 4096, contexto de 262k tokens, visión y texto en bf16 ≈ 18,8 GB). El adaptador está orientado a computer-use agents (CUA) y GUI grounding: localizar elementos de interfaz (iconos, texto, controles) a partir de una captura de pantalla y una instrucción en lenguaje natural. El entrenamiento se realizó con DPO (Direct Preference Optimization) sobre 274 pares de casos difíciles, con `chosen` igual a la anotación de referencia (ground truth) y `rejected` igual a los fallos del modelo; beta 0,1, learning rate 5e-6 y 137 pasos.

El modelo es un snapshot experimental y el propio autor indica que no está recomendado para producción: la línea de producción usa la etapa 2 (`BH-Language-AI/lumi-vl-8b-cua`) a 4 MP, con 64,5 % en ScreenSpot-Pro sobre 400 muestras. La cadena completa de entrenamiento reportada es base 2,5 % → etapa 1 39 % → etapa 2 a 2 MP 51,25 % → etapa 2 a 4 MP 64,5 %. Este adaptador DPO reporta 60,0 % (72/120 muestras a 4 MP), inferior a la etapa 2, y el autor concluye que hacer DPO sobre un conjunto pequeño de etiquetas de benchmark no ayuda. Su relevancia actual es principalmente metodológica y de reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión + texto) de Qwen3.5-9B; adaptador LoRA/PEFT sobre el modelo base |
| Parametros totales | 9,41 B (modelo base); adaptador LoRA de ~0,5 GB en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262k tokens (modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en bf16) |
| Idiomas soportados | no disponible (el repo no declara idiomas; el modelo base Qwen3.5-9B es multilingüe) |
| Licencia | Apache-2.0 (adaptador sobre base Apache-2.0) |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Libreria | peft |
| Dimension del repo | 0,5 GB |
| Base model | Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3.5-9B, un transformer multimodal de 9,41 B parámetros con 32 capas, dimensión oculta 4096, ventana de contexto de 262k tokens y entrada de visión más texto; en bf16 ocupa aproximadamente 18,8 GB. El adaptador LoRA se entrenó con DPO sobre 274 pares de preferencia construidos a partir de casos difíciles de GUI grounding: la respuesta elegida (`chosen`) es la anotación de referencia y la rechazada (`rejected`) es un fallo del modelo. Hiperparámetros reportados: beta 0,1, learning rate 5e-6 y 137 pasos de optimización.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, el rango y alpha del LoRA ni si hubo etapas previas de SFT o RLHF. El autor señala explícitamente que el DPO sobre un conjunto pequeño de etiquetas de benchmark no mejora el rendimiento, y que este snapshot queda para reproducibilidad, sustituido por `BH-Language-AI/lumi-vl-8b-cua-merged`. La evaluación asociada a la línea CUA se publica con predicciones por ítem y scorer en el repositorio GitHub `gamai-io/cua` y con DOI en Zenodo.

## Capacidades

- GUI grounding: localiza puntos o bounding boxes de elementos de interfaz (texto e iconos) a partir de una captura de pantalla y una instrucción.
- Razonamiento multimodal sobre imágenes y texto, heredado del modelo base Qwen3.5-9B.
- Generación de texto y respuesta a instrucciones en conversación multi-turno mediante `apply_chat_template`.
- Uso como componente de agentes de computer use: la salida de grounding alimenta acciones sobre la interfaz.
- Soporte multilingüe heredado del base (no declarado en la model card del adaptador).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Automatización de escritorio y navegador (RPA con visión): el adaptador recibe una captura y una instrucción del tipo "pulsa el botón de guardar" y devuelve la coordenada del elemento; se integra en un bucle de agente que ejecuta clics y verifica el resultado.
- Evaluación y reproducibilidad de benchmarks de GUI grounding: el repo publica predicciones por ítem y el scorer, lo que permite replicar los resultados de ScreenSpot-Pro (60,0 % sobre 120 muestras a 4 MP) y auditar la metodología.
- Investigación en DPO para tareas de grounding: sirve como caso de estudio negativo (DPO sobre 274 pares no mejora la etapa 2) para diseñar experimentos de preferencia con conjuntos mayores o con datos sintéticos.
- Extracción de elementos de interfaz en capturas de alta resolución: el modelo trabaja a 2 MP y 4 MP; la etapa 2 a 4 MP alcanza 64,5 %, lo que lo hace útil para pantallas HiDPI donde el grounding a baja resolución falla.
- Prototipado de asistentes que señalan elementos en pantalla: por ejemplo, un asistente de soporte que muestra al usuario dónde está el control relevante en una aplicación interna.
- Generación de datos de entrenamiento: las predicciones del adaptador sobre capturas reales pueden servir como ejemplos negativos o como punto de partida para anotación humana en pipelines de datos de CUA.
- Integración en cascadas de modelos: el autor documenta una cascada de tres modelos (27B + Indeed-UI-32B + KV-Ground-8B) con 85,71 % en ScreenSpot-Pro; este adaptador de 8B puede actuar como etapa rápida de la cascada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Muestras / condiciones |
|---|---|---|
| ScreenSpot-Pro (este adaptador, DPO) | 60,0 % (72/120) | 120 muestras a 4 MP |
| ScreenSpot-Pro (etapa 2, `lumi-vl-8b-cua`) | 64,5 % (258/400) | 400 muestras a 4 MP |
| ScreenSpot-Pro (etapa 2, medición independiente) | 64,71 % (1.023/1.581) | test completo, resolución nativa; text 76,05 % (743/977), icon 46,36 % (280/604) |
| ScreenSpot-Pro (etapa 2, 400 ítems a 4 MP, medición independiente) | 64,25 % (257/400) | diferencia de 1 ítem respecto a la cifra de la card |
| Cadena de entrenamiento | base 2,5 % → etapa 1 39 % → etapa 2 @2 MP 51,25 % → etapa 2 @4 MP 64,5 % | cifras reportadas por el autor |
| Cascada GAMA-Cascade (tres modelos) | 85,71 % (1.355/1.581) | no pertenece a esta card |

Regla de evaluación declarada: el punto predicho debe caer dentro del bounding box, sin tolerancia. Las predicciones por ítem están publicadas en `BH-Language-AI/gama-cascade-sspro`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base en bf16 ocupa ≈ 18,8 GB; con el adaptador LoRA añadido, alrededor de 19-20 GB en inferencia. En cuantización de 8 bits, ≈ 10-11 GB; en 4 bits, ≈ 6-7 GB (estimación a partir del tamaño del base; no confirmada en la información disponible).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bf16; RTX 4090 (24 GB) cabe en bf16 con margen ajustado y en cuantización de 8/4 bits con holgura.
- Consumer GPU: sí, en RTX 4090/3090 en bf16 o cuantizado; en GPUs de 12-16 GB solo con cuantización.
- Despliegue: el ejemplo de la card usa `transformers` con `AutoModelForCausalLM.from_pretrained(..., device_map="auto", torch_dtype="auto")` y PEFT. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Entrada de imagen a 2 MP y 4 MP: el coste de visión crece con la resolución; el autor reporta mejoras de 51,25 % a 2 MP a 64,5 % a 4 MP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro | Licencia | Estado |
|---|---|---|---|---|---|
| `lumi-vl-8b-cua-dpo` (este) | 9,41 B base + LoRA | 262k | 60,0 % (120 muestras, 4 MP) | Apache-2.0 | experimental, sustituido |
| `lumi-vl-8b-cua` (etapa 2) | 9,41 B base | 262k | 64,5 % (400 muestras, 4 MP) | Apache-2.0 | recomendado para producción por el autor |
| `lumi-vl-8b-cua-merged` | 9,41 B base | 262k | no disponible | Apache-2.0 | versión fusionada que sustituye a este snapshot |
| GAMA-Cascade (27B + Indeed-UI-32B + KV-Ground-8B) | varios | no disponible | 85,71 % (1.581 muestras) | no disponible | sistema en cascada, no un único modelo |

No se dispone de comparativas con otros modelos de GUI grounding en la información proporcionada.

## Limitaciones y advertencias

- Snapshot experimental: el autor indica explícitamente que no está recomendado para producción y que queda solo para reproducibilidad; la versión vigente es `lumi-vl-8b-cua-merged`.
- DPO sobre 274 pares no mejora el rendimiento: el resultado de 60,0 % es inferior al 64,5 % de la etapa 2 sin DPO, por lo que el adaptador no debe usarse como mejora de la línea base.
- Brecha texto/icono: en la medición independiente de la etapa 2, el rendimiento en texto es 76,05 % frente a 46,36 % en iconos; el grounding de iconos es el punto débil.
- Resolución: el rendimiento depende de la resolución de entrada (2 MP frente a 4 MP); a resoluciones menores cae de forma notable.
- Evaluación con regla estricta (punto dentro del bbox, sin tolerancia) y conjuntos pequeños (120 muestras para este adaptador), lo que implica alta varianza en las cifras.
- Riesgo de alucinación en coordenadas: el modelo puede devolver puntos plausibles pero incorrectos sobre interfaces no vistas; se recomienda verificación en bucle.
- Idiomas: no declarados en la card; el ejemplo de uso está en croata/bosnio/serbio, lo que sugiere entrenamiento con instrucciones en esa lengua, pero no se documenta cobertura multilingüe.
- Licencia Apache-2.0 en adaptador y base: permite uso comercial, pero el estado experimental y la falta de benchmarks generales desaconsejan su uso en producción sin validación propia.
- Los espejos (GitCode/AtomGit, CSDN) pueden no reflejar las actualizaciones de la card, incluida la corrección del tokenizer del 2026-12-05; la única versión oficial es la de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-dpo
- Versión fusionada que sustituye a este snapshot: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-merged
- Repositorio de la cascada y predicciones: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones por ítem (resolución nativa, 1.581 ítems): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones por ítem (4 MP, 400 ítems): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Repositorio de evaluación CUA: https://github.com/gamai-io/cua
- DOI del benchmark ScreenSpot-Pro: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas: https://doi.org/10.5281/zenodo.24732646
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
