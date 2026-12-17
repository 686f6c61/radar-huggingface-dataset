# BH-Language-AI/lumi-vl-8b-cua-stage3-4mp

## Resumen

Lumi VL 8B CUA Stage-3 4MP es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por BH-Language-AI, orientado a tareas de computer-use (CUA) y GUI-grounding: localizar elementos de interfaz en capturas de pantalla y decidir acciones sobre ellos. El adaptador se entrenó en 800 pasos con imágenes de 4 MP, partiendo del adaptador Stage-2, y añade un dataset de recolección ("harvest") con 2.591 muestras de dominios web y de escritorio.

El modelo es un snapshot experimental y el propio autor lo marca como no recomendado para producción: el rendimiento de Stage-3 es peor que el de Stage-2 en todas las resoluciones evaluadas (48,5 % frente a 51,25 % a 2 MP; 59,75 % frente a 64,5 % a 4 MP en ScreenSpot-Pro con n=400). Se mantiene únicamente por reproducibilidad y ha sido reemplazado por la versión fusionada `lumi-vl-8b-cua-merged`.

Su relevancia es limitada como modelo de uso directo, pero es un caso ilustrativo de entrenamiento por etapas con LoRA para grounding visual: la conclusión del autor es que la mejora al subir a 4 MP proviene de la resolución y no del entrenamiento con datos de recolección, que perjudicó ligeramente al modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + texto) sobre Qwen/Qwen3.5-9B; adaptador LoRA (PEFT) |
| Parametros totales | 9,41 B (modelo base); tamano del adaptador no disponible (repo de 0,5 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262k tokens (modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-9B tiene 9,41 B de parámetros, 32 capas, dimensión oculta de 4096 y una ventana de contexto de 262.000 tokens, con soporte multimodal (visión y texto) en bf16 (aproximadamente 18,8 GB). Sobre él se aplica un adaptador LoRA entrenado en tres etapas; esta es la Stage-3, inicializada desde el adaptador Stage-2.

El entrenamiento consistió en 800 pasos con imágenes de 4 MP y una tasa de aprendizaje de 4e-5. Se añadió el dataset `cua-harvest-data` (privado), con 2.591 muestras procedentes de wiki, documentación, GitHub, Hugging Face, Hacker News, ajustes de Windows, Explorer, Wordpad, Paint y la interfaz del propio harness, con un peso 4×. No se documenta el número total de tokens, la composición completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Grounding de interfaz gráfica: localización de elementos (texto e iconos) en capturas de pantalla mediante predicción de coordenadas dentro de un bounding box.
- Computer-use (CUA): generación de acciones sobre interfaces a partir de instrucciones en lenguaje natural.
- Comprensión visual y de texto combinada, heredada del modelo base multimodal.
- Generación de texto y razonamiento en el modelo base (no evaluados específicamente en el adaptador).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: el adaptador está orientado a CUA, pero no se documenta un bucle de agente propio.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de escritorio: el modelo puede recibir una captura de pantalla y una instrucción (por ejemplo, "comprueba el stock del artículo XHD211 y dime el precio") y devolver la coordenada del elemento relevante, integrándose en un bucle de agente que ejecuta clics.
- Grounding de iconos y controles en aplicaciones de escritorio: útil para localizar ajustes de Windows, controles de Explorer, Wordpad o Paint, dominios presentes en el dataset de entrenamiento.
- Evaluación reproducible de grounding: el repo incluye predicciones por ítem y un scorer público, por lo que sirve como referencia para reproducir resultados de ScreenSpot-Pro.
- Investigación sobre entrenamiento por etapas con LoRA: permite comparar Stage-2 frente a Stage-3 y analizar el efecto del dataset de recolección y de la resolución de entrada.
- Punto de partida para ajuste fino en dominios de escritorio: el adaptador puede servir como inicialización para nuevos entrenamientos con datos específicos de escritorio, que es la dirección recomendada por el autor.
- No recomendado para producción: el propio autor lo desaconseja explícitamente; para uso real debe emplearse `lumi-vl-8b-cua-merged` o la cascada `gama-cascade-sspro`.

## Benchmarks y rendimiento

Resultados en ScreenSpot-Pro reportados en la model card (regla: el punto debe caer dentro del bbox, sin tolerancia):

| Adaptador | 2 MP (n=400) | 4 MP (n=400) |
|---|---|---|
| Stage-2 (recomendado) | 51,25 % | 64,5 % (258/400) |
| Stage-3 (este modelo) | 48,5 % | 59,75 % (239/400) |

Medición independiente del 7.12.2026 sobre el test completo de ScreenSpot-Pro (1.581 ítems, resolución nativa): 64,71 % (1.023/1.581), con 76,05 % en texto (743/977) y 46,36 % en iconos (280/604). En los mismos 400 ítems a 4 MP: 64,25 % (257/400), frente al 64,5 % declarado en la card (diferencia de 1 ítem). Estas cifras corresponden al modelo de la línea CUA y no deben atribuirse a la cascada de tres modelos (85,71 %, 1.355/1.581), publicada por separado como GAMA-Cascade.

## Requisitos de hardware

- VRAM estimada: el modelo base en bf16 ocupa aproximadamente 18,8 GB; con el adaptador LoRA y el procesador de visión, se recomienda al menos 24 GB de VRAM para inferencia en bf16.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; GPUs de 16 GB solo con cuantización, no documentada.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16; en GPUs de 16 GB requeriría cuantización no disponible en la información.
- Opciones de despliegue: transformers con PEFT (el ejemplo de la card usa `AutoModelForCausalLM` y `AutoTokenizer` con `device_map="auto"`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScreenSpot-Pro (4 MP, n=400) | Licencia | Estado |
|---|---|---|---|---|---|
| lumi-vl-8b-cua-stage3-4mp (este) | 9,41 B + LoRA | 262k | 59,75 % | Apache-2.0 | Experimental, reemplazado |
| lumi-vl-8b-cua-stage2 | 9,41 B + LoRA | 262k | 64,5 % | Apache-2.0 | Recomendado por el autor |
| lumi-vl-8b-cua-merged | 9,41 B | 262k | no disponible | Apache-2.0 | Versión fusionada vigente |
| GAMA-Cascade (3 modelos) | 27B + Indeed-UI-32B + KV-Ground-8B | no disponible | 85,71 % (test completo, 1.581 ítems) | no disponible | Sistema en cascada |

## Limitaciones y advertencias

- Modelo experimental y superado: el autor lo marca como no recomendado para producción y lo mantiene solo por reproducibilidad.
- Rendimiento inferior a Stage-2 en todas las resoluciones evaluadas; el dataset de recolección, con exceso de datos web, perjudicó el grounding.
- Riesgo de alucinación en coordenadas: la evaluación exige que el punto caiga dentro del bbox sin tolerancia, y el rendimiento en iconos es notablemente bajo (46,36 % en el test completo).
- Sesgo de dominio: el entrenamiento está sesgado hacia aplicaciones de escritorio concretas (Windows Settings, Explorer, Wordpad, Paint) y fuentes web; el rendimiento fuera de esos dominios no está medido.
- Idiomas soportados no documentados; el ejemplo de uso está en croata.
- Restricciones de licencia: Apache-2.0 para el adaptador y el modelo base, sin restricciones comerciales conocidas, pero el estado experimental desaconseja su uso en producción.
- Los espejos (GitCode, CSDN) pueden estar desactualizados; la única versión oficial es la de Hugging Face.
- El número de 85,71 % pertenece a la cascada GAMA-Cascade, no a este modelo; no debe citarse como rendimiento de este adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-stage3-4mp
- Versión fusionada: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-merged
- Cascada GAMA: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones por ítem (nativo, 1.581): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones por ítem (4 MP, 400): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Benchmark y scorer: https://github.com/gamai-io/cua
- DOI del benchmark: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas: https://doi.org/10.5281/zenodo.24732646
- Dataset de evaluación: https://huggingface.co/datasets/likaixin/ScreenSpot-Pro
