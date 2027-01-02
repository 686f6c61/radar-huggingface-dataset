# AdityaKhowal/blenderling

## Resumen

Blenderling es un adaptador LoRA PEFT sobre el modelo multimodal base `thinkingmachines/Inkling-2-Mini`, entrenado por AdityaKhowal para la generación de scripts `bpy` de Blender 3.4 y la reconstrucción Picture→3D. El adaptador se entrenó en la plataforma Tinker combinando SFT multimodal y una fase de refuerzo con PPO/GRPO recortado de 75 pasos optimizado directamente contra la ejecución real de Blender 3.4 en modo headless.

El problema que resuelve es la brecha entre modelos de lenguaje generalistas y la generación de código ejecutable en un dominio de modelado 3D con APIs concretas: el base `Inkling-2-Mini` obtiene un 0 % de ejecución correcta en el conjunto de evaluación, mientras que Blenderling alcanza un 44 % en ejecución de un turno y un 48 % en dos turnos (delta de +0,34), con una puntuación global Bo2 de 3,41 y un 90 % de éxito en Picture→3D. Es relevante porque demuestra un bucle de entrenamiento cerrado (ejecución real como recompensa) a coste cero de API.

El repositorio ocupa 1,5 GB, usa safetensors y licencia Apache-2.0. El contexto, el número de parámetros y los idiomas no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base multimodal `thinkingmachines/Inkling-2-Mini`; la arquitectura interna del base no está disponible |
| Parametros totales | No disponible (el adaptador LoRA se distribuye como safetensors; el repo pesa 1,5 GB) |
| Parametros activos | No aplica (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA/PEFT) |

## Arquitectura y entrenamiento

Blenderling no es un modelo completo, sino un adaptador LoRA de tipo PEFT que se carga sobre `thinkingmachines/Inkling-2-Mini`. El entrenamiento se realizó en Tinker en dos fases: primero un SFT multimodal LoRA con enmascarado de turno 1 (masked turn-1) sobre 3.105 scripts `bpy` verificados de Blender 3.4, pares Picture→3D y trayectorias de reparación visual on-policy con sobremuestreo 2×, sumando 5.450 datums.

La segunda fase aplicó un refuerzo online con PPO/GRPO recortado de 75 pasos, con coste de API de 0 dólares, usando como señal de recompensa la ejecución real de Blender 3.4 headless y un juez VLM 3D (`AdityaKhowal/blenderling-judge`, con correlación reportada de r = 0,89). Esta combinación de ejecución real como recompensa y juez visual puntuado es la innovación principal del adaptador: no se optimiza la probabilidad de texto plausible, sino la de código que efectivamente se ejecuta y produce una escena válida.

## Capacidades

- Generación de scripts `bpy` para Blender 3.4, incluyendo modelos mecánicos y "hero" con mayor complejidad estructural.
- Reconstrucción Picture→3D: a partir de una imagen, genera la escena de Blender correspondiente (90 % de éxito reportado en 10 casos no vistos).
- Reparación visual on-policy: corrige trayectorias de generación que fallan en ejecución visual.
- Multimodalidad heredada del base `Inkling-2-Mini` (entrada de imagen y texto para Picture→3D).
- Generación de código ejecutable en un dominio de API específico, guiada por recompensa de ejecución real.
- Capacidad de tool calling, agentes y modo de razonamiento: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Etiquetas think: no se documenta su uso en la model card.

## Casos de uso

- Generación automática de escenas de Blender a partir de descripciones textuales: el adaptador produce scripts `bpy` que se ejecutan en Blender headless, útil para pipelines de contenido donde se requiere una escena inicial reproducible sin interacción manual.
- Picture→3D en pipelines de diseño de producto: con un 90 % de éxito Picture→3D, se puede tomar una fotografía de referencia y decodificar una escena de Blender editable para ajustes posteriores por un artista.
- Prototipado mecánico en un entorno de ingeniería: los resultados Bo2 de 4,53 en la categoría Mechanical indican que el modelo es adecuado para generar ensamblajes mecánicos simples, que luego se validan con el juez VLM 3D `blenderling-judge`.
- Data augmentation para otros modelos 3D: dado que el adaptador genera scripts verificados por ejecución, puede usarse como generador de dataset sintético de pares texto→script `bpy` para entrenar o evaluar modelos propios.
- Automatización en pipelines de renderizado/CI: las trayectorias corregidas on-policy permiten integrar el generador en un bucle donde los scripts fallidos se reenvían al modelo con la traza de error de Blender para su reparación.
- Evaluación de modelos 3D con recompensa ejecutable: el par `blenderling` + `blenderling-judge` se puede usar como referencia de comparación para medir la calidad de otros generadores de scripts `bpy` sobre prompts no vistos.

## Benchmarks y rendimiento

Resultados sobre 50 prompts no vistos y 10 casos Picture→3D no vistos, publicados en la model card:

| Modelo | T1 Exec | T2 Exec | Overall Bo2 | Hero Bo2 | Mechanical Bo2 | Picture → 3D (10) |
|---|---:|---:|---:|---:|---:|---:|
| Base `Inkling-2-Mini` | 0 % | 0 % | 0,00 | 0,00 | 0,00 | 0 % |
| Blenderling (75-step GRPO v2) | 44 % | 48 % (delta +0,34) | 3,41 | 3,33 | 4,53 | 90 % · 4,10 (pico 8,0) |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el base `Inkling-2-Mini` ni para el adaptador; el repo pesa 1,5 GB en safetensors y el peso del adaptador se suma al del modelo base al cargar.
- GPU recomendadas para el adaptador: no disponible; el requisito depende íntegramente del modelo base.
- Cabe en GPU de consumo: no disponible; no se puede determinar sin los parámetros del base.
- Opciones de despliegue: al ser un adaptador PEFT/LoRA en safetensors, debería cargarse con librerías PEFT sobre el base; vLLM, llama.cpp, Ollama o TGI no se documentan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Ejecución T1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Blenderling | LoRA sobre `Inkling-2-Mini` | No disponible (1,5 GB de pesos) | No disponible | 44 % | Apache-2.0 | HF: AdityaKhowal/blenderling |
| Base `Inkling-2-Mini` | Modelo base multimodal | No disponible | No disponible | 0 % | Licencia del base: no disponible | Referencia de base_model |
| `blenderling-judge` | Juez VLM 3D | No disponible | No disponible | No disponible | No disponible | HF: AdityaKhowal/blenderling-judge |

No se dispone de información sobre otros modelos comparables en el mismo dominio (generación de scripts `bpy`) en la documentación consultada.

## Limitaciones y advertencias

- El modelo base obtiene 0 % en ejecución; todo el rendimiento del adaptador depende del base `Inkling-2-Mini`, cuya ficha técnica y licencia no están detalladas en la información proporcionada.
- Los benchmarks son sobre 50 prompts y 10 casos Picture→3D no vistos; el tamaño de la muestra es reducido y no se reportan intervalos de confianza.
- La ejecución de T1 (44 %) y T2 (48 %) indica que más de la mitad de generaciones siguen sin ejecutarse correctamente, incluso tras dos turnos.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del dominio de Blender 3.4; el adaptador está entrenado específicamente sobre la API `bpy` de esa versión.
- El uso de una recompensa basada en juez VLM (r = 0,89) introduce el riesgo de sobreoptimizar la puntuación del juez, no de la calidad real de la escena; conviene validar manualmente el resultado en producción.
- Licencia Apache-2.0 en el adaptador, pero la licencia y restricciones del modelo base deben verificarse antes de uso comercial.
- No hay versiones cuantizadas publicadas ni datos de latencia, por lo que el despliegue en GPU de consumo queda sin cuantificar.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/AdityaKhowal/blenderling
- Juez VLM 3D: https://huggingface.co/AdityaKhowal/blenderling-judge
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Plataforma de entrenamiento: https://thinkingmachines.ai
- Sampler URI de Tinker: `tinker://ab321095-58c3-5537-b20c-83911692e8bb:train:0/sampler_weights/blender3d-flagship-grpo-v2`
