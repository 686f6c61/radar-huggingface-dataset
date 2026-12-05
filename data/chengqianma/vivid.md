# ChengqianMa/VIVID

## Resumen

VIVID es un conjunto de módulos de adaptación para modelos multimodales de vídeo (video-MLLM) desarrollado por Chengqian Ma y colaboradores, presentado en el artículo "VIVID: Beyond Static Multi Image Reasoning with Localized Visual Differences and Textual Entity Dynamics in Video MLLMs". No es un modelo base completo, sino un conjunto de pesos complementarios —un módulo de diferencias visuales (`VisualDeltaModule`), adaptadores LoRA desacoplados por ruta y una puerta de fusión de rutas— que se montan sobre un backbone de lenguaje congelado (en la evaluación publicada, un modelo de 27B de la familia Qwen) para mejorar el razonamiento temporal y de movimiento en vídeo.

El problema que aborda es la limitación de los enfoques que tratan el vídeo como una colección de imágenes estáticas: VIVID modela explícitamente los cambios locales entre fotogramas (diferencias visuales) y la dinámica de entidades textuales a lo largo del tiempo, en lugar de limitarse a muestrear fotogramas uniformemente. Los checkpoints liberados son pequeños (64.083.458 parámetros, 222,4 MiB cada uno) y se entrenaron con muy pocos ejemplos externos (50 para VIVID-Small y 3.600 para VIVID-Large), lo que lo convierte en una propuesta de bajo coste computacional (menos de 0,5 horas de GPU H20 para la variante Small).

La relevancia actual reside en que demuestra mejoras medibles sobre el muestreo uniforme en tres benchmarks de vídeo (MotionBench, Video-MME y TempCompass) con un coste de entrenamiento mínimo, y publica registros completos de evaluación por pregunta (8.104 preguntas) junto con checksums y procedencia criptográfica de los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Módulos de adaptación sobre backbone transformer congelado: `VisualDeltaModule` + `LoRALinear` desacoplado por ruta + puerta de fusión de rutas |
| Parámetros totales | 64.083.458 (módulos VIVID); la puerta de fusión tiene 82.164 parámetros |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del backbone; en la evaluación se usan `K_f = 8` fotogramas lectores) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (tensores puros, cargables con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

VIVID no entrena un modelo multimodal desde cero: congela un backbone de lenguaje multimodal (en los experimentos, un modelo de 27B de la familia Qwen) y añade tres componentes entrenables. El primero es el `VisualDeltaModule`, que calcula y codifica diferencias visuales localizadas entre fotogramas para capturar movimiento en lugar de apariencia estática. El segundo son adaptadores `LoRALinear` desacoplados por ruta ("pathway-decoupled"), que permiten especializar rutas separadas para distintas señales (visual y textual) sin interferencias. El tercero es una puerta de fusión de rutas (`neural_pathway_gate.pt`, λ_ψ) que combina ambas rutas de forma regularizada; se calibró mediante validación cruzada de 5 pliegues sobre 1.000 vídeos externos disjuntos de múltiples dominios.

El entrenamiento es extremadamente ligero: VIVID-Small se entrenó con 50 ejemplos estrictamente externos en menos de 0,5 horas de GPU H20, y VIVID-Large con 3.600 ejemplos. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La innovación principal es el modelado explícito de la dinámica temporal mediante diferencias visuales localizadas y dinámica de entidades textuales, junto con la separación de rutas y su fusión controlada por una puerta calibrada.

## Capacidades

- Respuesta a preguntas sobre vídeo (video-question-answering) con opciones múltiples y razonamiento temporal.
- Comprensión de movimiento y dirección de objetos (por ejemplo, dirección de desplazamiento de un balón).
- Razonamiento sobre cambios locales entre fotogramas mediante el módulo de diferencias visuales.
- Seguimiento de la dinámica de entidades textuales a lo largo del vídeo.
- Integración con backbones multimodales existentes mediante LoRA, sin reentrenar el modelo base.
- Fusión adaptativa de rutas visual y textual mediante puerta neuronal calibrada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; el foco es vídeo y texto.

## Casos de uso

- Análisis deportivo automatizado: el modelo puede responder preguntas sobre dirección y trayectoria de objetos (por ejemplo, un balón) en secuencias de vídeo, gracias a su módulo de diferencias visuales que captura movimiento entre fotogramas.
- Moderación y análisis de contenido en vídeo: detección de cambios relevantes entre fotogramas y descripción de la dinámica de entidades para clasificar o resumir secuencias.
- Asistentes de vídeo para accesibilidad: generación de descripciones de la evolución temporal de una escena para personas con discapacidad visual, apoyándose en el razonamiento temporal del modelo.
- Investigación en razonamiento temporal: banco de pruebas reproducible para comparar estrategias de muestreo de fotogramas frente al muestreo uniforme, usando los registros de evaluación publicados.
- Análisis de vigilancia y tráfico: seguimiento de la dirección y el estado de entidades (vehículos, personas) en secuencias, con preguntas de opción múltiple sobre movimiento.
- Prototipado de bajo coste en investigación académica: al requerir menos de 0,5 horas de GPU H20 para la variante Small, es viable iterar sobre adaptadores en entornos con recursos limitados.
- Evaluación comparativa de video-MLLM: los registros por pregunta (8.104 preguntas) permiten reproducir y auditar resultados de forma independiente.

## Benchmarks y rendimiento

Resultados publicados en la model card con `K_f = 8` fotogramas lectores sobre un backbone congelado de 27B compartido:

| Método | MotionBench (4.017) | Video-MME (2.700) | TempCompass (1.387) | Global (8.104) |
|---|---|---|---|---|
| Muestreo uniforme | 59,80 % | 56,96 % | 75,13 % | 61,48 % |
| VideoStreaming (adaptado) | 60,09 % | 58,41 % | 74,98 % | 62,08 % |
| VIVID-Small (50 ejemplos) | 62,73 % | 60,67 % | 77,43 % | 64,56 % |
| VIVID-Large (3.600 ejemplos) | 62,88 % | 61,00 % | 77,58 % | 64,77 % |

Ablación de componentes (tabla 3, agrupada sobre las 8.104 preguntas):

| Variante | MotionBench | Video-MME | TempCompass | Global (8.104) |
|---|---|---|---|---|
| Muestreo uniforme | 59,80 % | 56,96 % | 75,13 % | 61,48 % |
| Solo delta visual | 60,17 % | 56,59 % | 74,91 % | 61,50 % |
| Ensemble de entidades congelado | 60,04 % | 57,56 % | 75,78 % | 61,91 % |
| Delta visual + LoRA | 62,56 % | 59,33 % | 77,94 % | 64,12 % |
| Doble ruta (igual) | 62,81 % | 60,78 % | 76,64 % | 64,50 % |
| Doble ruta (con puerta) | 62,96 % | 60,52 % | 77,29 % | 64,60 % |
| VIVID-Large | 62,88 % | 61,00 % | 77,58 % | 64,77 % |

## Requisitos de hardware

- VRAM para los módulos VIVID: unos 222,4 MiB por checkpoint (64,08 M de parámetros en FP32/FP16 según almacenamiento) más 325,5 KiB de la puerta de fusión.
- VRAM total: dominada por el backbone congelado de 27B; no disponible una cifra oficial, pero un modelo de 27B en FP16 requiere del orden de 54 GB solo en pesos, por lo que no cabe en GPU de consumo sin cuantización.
- GPU recomendadas: la evaluación se realizó en GPU H20; para el backbone de 27B se requiere una GPU de centro de datos (A100 80 GB, H100, H20) o cuantización agresiva.
- GPU de consumo: los adaptadores VIVID son ligeros, pero el backbone de 27B no cabe en RTX 4090 (24 GB) sin cuantización; con cuantización a 4 bits podría ser viable, aunque no se documenta soporte oficial.
- Despliegue: el repositorio oficial proporciona `scripts/infer_demo.py` y una instalación editable (`pip install -e .`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (Global) | Licencia |
|---|---|---|---|---|---|
| VIVID-Large | Adaptador sobre backbone 27B | 64,08 M (módulos) | no disponible | 64,77 % (8.104) | Apache 2.0 |
| Muestreo uniforme (baseline) | Estrategia de muestreo | — | — | 61,48 % (8.104) | — |
| VideoStreaming (adaptado) | Estrategia de streaming | — | — | 62,08 % (8.104) | no disponible |

No se dispone de comparación con otros adaptadores de vídeo de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere un backbone multimodal externo (en la evaluación, un modelo de 27B de la familia Qwen) y no se documenta compatibilidad con otros backbones.
- El entrenamiento se basa en muy pocos ejemplos (50 y 3.600), lo que puede limitar la generalización a dominios no representados.
- Las mejoras absolutas son moderadas (en torno a 3 puntos porcentuales en el global frente al muestreo uniforme), por lo que conviene validar en el dominio objetivo.
- La model card no documenta sesgos conocidos, riesgo de alucinación ni comportamiento multilingüe.
- No se especifican restricciones adicionales de licencia; Apache 2.0 permite uso comercial, pero el backbone subyacente puede tener su propia licencia que debe verificarse.
- Los pesos están en formato `.pt` (PyTorch puro), no en safetensors ni GGUF, lo que limita su integración directa con herramientas de inferencia habituales.
- No se documentan requisitos de contexto, cuantización ni latencia para producción.

## Enlaces

- Hugging Face: https://huggingface.co/ChengqianMa/VIVID
- Repositorio GitHub: https://github.com/step-out/VIVID
- Artículo (arXiv preprint, 2026): referencia en la cita de la model card, sin URL directa disponible
- Contacto: machengqian25@stu.pku.edu.cn
