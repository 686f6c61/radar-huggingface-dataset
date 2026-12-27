# amir1381T/qwen3-0.6b-persian-sft-lora

## Resumen

El modelo `amir1381T/qwen3-0.6b-persian-sft-lora` es un adaptador LoRA de ajuste fino supervisado (SFT) en persa (farsi) sobre el modelo base `Qwen/Qwen3-0.6B`, publicado por el usuario `amir1381T` en Hugging Face. No es un modelo completo, sino un adaptador PEFT (formato `adapter_model.safetensors` y `adapter_config.json`) que se carga junto con el modelo base para mejorar la calidad de las respuestas en persa.

El adaptador se entrenó sobre un subconjunto limpio y sin fugas de 2.500 ejemplos en persa del dataset `amiralifirouzi/Persian-SFT-102K` (split `fa`), usando `trl` (`SFTTrainer`) y `peft` en una GPU Tesla T4 de Google Colab. El objetivo es específico y relevante para la comunidad: existe poca oferta de modelos pequeños de 0,6B con instrucciones de calidad en persa, y un adaptador ligero de ~5M de parámetros entrenables permite obtener mejoras medibles en generación de texto persa sin redimensionar el modelo base.

El repo tiene un tamaño de 0,0 GB indicado en la metadata y aún no presenta pipeline declarado ni licencia explícita. El autor reporta mejoras en pérdida y perplejidad en test respecto al baseline, además de evaluaciones humanas en persa e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3-0.6B (PEFT) |
| Parametros totales | 5.046.272 parametros entrenables (0,8395% del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP16 (principal) y 4-bit QLoRA NF4 (variante reportada) |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango `r=8`, `alpha=16` y `dropout=0.05`, aplicado sobre el modelo base Qwen3-0.6B. Se entrenó con `SFTTrainer` de TRL y la librería `peft` sobre una GPU Tesla T4. La configuración de cuantización usada para entrenar la variante QLoRA fue NF4 de 4 bits, y las dos variantes principales de arquitectura reportadas en la model card son el adaptador FP16 (`fa`) y una variante FP16 con replay en inglés (`fa_replay`).

Los datos de entrenamiento provienen de un subconjunto de 2.500 ejemplos en persa del dataset `amiralifirouzi/Persian-SFT-102K`, descrito por el autor como limpio y sin fugas (`leakage-free`). No se detalla el número total de tokens, la composición exacta del dataset, ni si se emplearon técnicas adicionales como RLHF, DPO o decodificación especulativa.

## Capacidades

- Generación de texto en persa e inglés como resultado del ajuste supervisado sobre instrucciones.
- Mejora en ajuste a instrucciones (instruction tuning) para el modelo base Qwen3-0.6B en el agente lingüístico persa.
- Capacidad multilingüe limitada a `fa` y `en` según la metadata.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni reasoning multi-paso.
- No se documentan modos especiales como thinking mode ni etiquetas think en la información proporcionada.

## Casos de uso

- Ajuste de un chatbot de atención al cliente en persa: el adaptador se carga sobre Qwen3-0.6B para mejorar la calidad de las respuestas en persa con un coste de VRAM adicional mínimo, lo que permite ejecutar el modelo en GPUs de consumo.
- Generación de texto en persa para redes sociales y contenidos breves: el modelo base de 0,6B junto con el adaptador ofrece una alternativa ligera para generar textos cortos o resumir contenidos, adecuada para entornos con recursos limitados.
- Pruebas de investigación sobre ajuste fino de eficiencia de parámetros (PEFT): el repositorio incluye artefactos y CSVs comparativos que sirven como referencia reproducible para estudiar técnicas LoRA/QLoRA sobre modelos de menos de 1B.
- Evaluación de calidad lingüística en persa: el adaptador puede utilizarse como caso base en investigación sobre evaluación humana en persa comparando baseline frente a modelos ajustados.
- Despliegue en entornos de borde o prototipos: con VRAM de inferencia en torno a 1,55 GiB en FP16 sobre T4 y 1,10 GiB en QLoRA NF4, el modelo se puede ejecutar en GPU modestas para experimentos y demos.
- Mantenimiento de un asistente educativo de bajo coste en persa: el adaptador permite construir asistentes sencillos sin depender de infraestructura de gran escala, siempre que se valide la calidad de las respuestas en producción.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (evaluación sobre conjunto de test retenido y evaluación humana):

| Sistema | Loss en test retenido | PPL en test retenido | VRAM pico (T4) | Media humana persa | Media humana ingles |
|---|---|---|---|---|---|
| Baseline (Qwen3-0.6B) | 1,8416 | 6,31 | 1,55 GiB (inferencia) | 2,13 / 5,00 | 5,00 / 5,00 |
| FP16 LoRA (`fa`) | 1,3937 | 4,03 | 1,55 GiB | 3,38 / 5,00 | 3,67 / 5,00 |
| FP16 LoRA (`fa_replay`) | 1,3917 | 4,02 | 1,56 GiB | 2,88 / 5,00 | 3,83 / 5,00 |
| 4-bit QLoRA (`fa`, NF4) | 1,4499 | 4,26 | 1,10 GiB | — | — |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la información disponible. Los valores de evaluación humana corresponden a la rúbrica reportada por el autor y no a benchmarks públicos estandarizados.

## Requisitos de hardware

- VRAM estimada de inferencia: 1,55 GiB en FP16 sobre Tesla T4 para el baseline y el adaptador FP16; 1,10 GiB en QLoRA 4-bit NF4.
- GPU recomendadas: el autor reporta entrenamiento y evaluación en una Tesla T4 de Google Colab; cualquier GPU con al menos ~2 GiB de VRAM libre debería ser suficiente en FP16.
- Cabe en GPU de consumo: sí, en GPUs consumer con al menos 2 GiB de VRAM dedicada en FP16, y en torno a 1,1 GiB en QLoRA NF4.
- Opciones de despliegue: PEFT + transformers; no se documenta compatibilidad explícita con vLLM, llama.cpp, Ollama ni TGI. El formato `adapter_model.safetensors` requiere cargar el modelo base Qwen3-0.6B y aplicar el adaptador mediante `peft`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-0.6B (base) | 0,6B | no disponible en la informacion | no disponible | Hugging Face |
| amir1381T/qwen3-0.6b-persian-sft-lora (adaptador) | 5,05M entrenables (0,84% del base) | heredado del base, no disponible | no disponible | Hugging Face (0 descargas, 1 like) |

Otros adaptadores o modelos similares de 0,6B ajustados en persa no aparecen en la información disponible. No disponible.

## Limitaciones y advertencias

- Licencia no especificada en la model card ni en la metadata; queda pendiente verificar los términos de uso del modelo base Qwen3-0.6B antes de emplearlo en producción.
- Riesgo de alucinación inherente a los modelos de 0,6B, especialmente en contextos largos o dominios especializados.
- El ajuste se hizo con 2.500 ejemplos en persa; la cobertura de tareas, estilos y dominios puede ser reducida.
- El adaptador reduce la media de evaluación humana en inglés (de 5,00 a 3,67 con la variante `fa`), lo que indica cierta degradación de la calidad en inglés respecto al baseline.
- No se documentan configuraciones de inferencia, prompts recomendados ni límites de contexto; la longitud efectiva depende del modelo base.
- La model card procede del propio autor, sin revisión independiente; los resultados de benchmarks y evaluación humana no son comparables con benchmarks públicos estandarizados.
- El repositorio no tiene pipeline declarado, licencia visible ni descargas registradas; conviene validar la reproducibilidad de los pesos y los artefactos antes de integrarlo.
- No consta soporte explícito de tool calling ni de agentes, por lo que no debe asumirse en integraciones que dependan de esas funcionalidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amir1381T/qwen3-0.6b-persian-sft-lora
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset amiralifirouzi/Persian-SFT-102K: https://huggingface.co/datasets/amiralifirouzi/Persian-SFT-102K
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio PEFT: https://github.com/huggingface/peft
