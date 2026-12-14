# keio-csg/tsumiki-9b-lora

## Resumen

TSUMIKI-9B es un adaptador LoRA (r=32, alpha=64) desarrollado por el Keio Computer Science Group (keio-csg) sobre el modelo base Qwen/Qwen3.5-9B. Está especializado en la generación de layouts de circuitos integrados analógicos para el proceso SKY130, un nodo de código abierto de SkyWater Technology de 130 nm. El adaptador se destila a partir de trayectorias verificadas del modelo hermano TSUMIKI-27B, de mayor tamaño, lo que permite reducir los requisitos de hardware manteniendo un rendimiento competitivo en tareas de automatización de diseño electrónico (EDA).

El modelo aborda un problema concreto del sector: la escasez de herramientas de automatización para diseño analógico, un área donde las metodologías de síntesis digital no están tan extendidas. TSUMIKI genera código de layout, lo compila con herramientas EDA y verifica el resultado mediante simulación eléctrica, cerrando el bucle de diseño de forma automática. El adaptador se publica bajo licencia Apache-2.0 y está pensado para ejecutarse en una única GPU de consumo mediante vLLM con soporte de LoRA.

La relevancia del proyecto radica en su enfoque de evaluación: incluye un benchmark público de 253 tareas distribuidas en 154 familias disjuntas, con verificación mediante simulación ngspice y máscaras de layout. El adaptador ocupa 0,7 GB en el repositorio y se distribuye en formato safetensors compatible con la librería PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B) con adaptador LoRA |
| Parametros totales | 9B (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | no disponible |
| Longitud de contexto | 16384 tokens (configurado en el quickstart con `--max-model-len 16384`) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3.5-9B) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-9B, un transformer denso de 9.000 millones de parámetros, mediante LoRA con rango 32 y alpha 64. El adaptador se ha destilado a partir de trayectorias verificadas generadas por TSUMIKI-27B sobre el proceso SKY130, lo que transfiere el conocimiento de un modelo mayor a uno más pequeño y desplegable en una sola GPU de consumo. El entrenamiento se centra en la generación de código de layout analógico, su compilación con herramientas EDA y la verificación del resultado mediante simulación eléctrica con ngspice y comprobación de máscaras de layout.

El proyecto incluye un compilador, un verificador y un benchmark de 253 tareas con 154 familias disjuntas, lo que permite evaluar el modelo en condiciones controladas. La verificación se realiza con un verificador de máscara plana ("flat mask-only verifier") y con simulación RC-PEX mediante ngspice. El repositorio de código asociado está etiquetado como v3.0 (commit 208901a) en GitHub. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de código de layout de circuitos integrados analógicos para el proceso SKY130.
- Compilación y verificación automática de layouts mediante herramientas EDA y simulación ngspice.
- Razonamiento multi-paso orientado a tareas de diseño: el modelo opera en bucles de hasta 5 rondas con verificación intermedia.
- Generación de código en general, heredada del modelo base Qwen3.5-9B.
- Capacidad conversacional y de generación de texto (pipeline text-generation).
- Soporte de despliegue como módulo LoRA en vLLM con `--enable-lora`.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Automatización de layout analógico en SKY130: el modelo genera código de layout para celdas y subsistemas, lo compila con las herramientas EDA del proyecto y verifica el resultado con ngspice, reduciendo el trabajo manual en el diseño de circuitos analógicos.
- Prototipado rápido de celdas estándar analógicas: con una tasa de éxito best-of-4 del 80,6% en el track Easy (108 circuitos), el modelo es adecuado para generar borradores de layout que un ingeniero revisa y refina.
- Verificación eléctrica automatizada: el track Electrical RC-PEX alcanza un 80,0% best-of-4 con simulación ngspice, lo que permite integrar el modelo en pipelines de comprobación eléctrica previa a la fabricación.
- Diseño jerárquico de subsistemas: el track Subsystem-16 (58-110 dispositivos) obtiene un 37,5% best-of-4, útil para explorar particiones y estructuras jerárquicas en bloques de mayor complejidad.
- Investigación en EDA y agentes de código: el benchmark público de 253 tareas y el código del compilador y verificador permiten reproducir experimentos y comparar estrategias de generación y verificación.
- Despliegue en estaciones de trabajo con una sola GPU: al ser un adaptador LoRA de 0,7 GB sobre un modelo de 9B, puede servirse con vLLM en una GPU de consumo, lo que facilita su uso en entornos académicos y de prototipado.
- Generación de código asistida en flujos de diseño electrónico: combinado con el modelo base, puede emplearse para tareas generales de código en scripts de automatización de EDA.

## Benchmarks y rendimiento

Resultados publicados en la model card (4 ejecuciones × hasta 5 rondas, verificador de máscara plana):

| Track | First-Shot | Single-Run (5r) | Best-of-4 (5r) |
|---|---:|---:|---:|
| Leaf-164 Easy (108 circuitos, 39 familias) | 23,6% | 56,5% | 80,6% (87/108) |
| Leaf-164 Medium (36 circuitos, 12 familias) | 24,3% | 61,1% | 86,1% (31/36) |
| Leaf-164 Electrical RC-PEX (20 circuitos, ngspice) | 28,8% | 61,3% | 80,0% (16/20) |
| Leaf-164 Pooled (164 circuitos, 71 familias) | 24,4% | 58,1% | 81,7% (134/164) (16,3 llamadas/resuelto) |
| Subsystem-16 Hierarchical (58-110 dispositivos) | — | — | 37,5% (6/16) |
| Blind-Elec-26 (26 circuitos RC-PEX congelados por SHA-256) | — | — | 80,8% (21/26) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,7 GB; el modelo base Qwen3.5-9B requiere la VRAM correspondiente a sus 9B parámetros.
- En precisión completa (BF16), el modelo base necesita aproximadamente 18 GB de VRAM, por lo que cabe en GPUs como A100 40GB, H100 o RTX 4090 (24 GB).
- Con cuantización (por ejemplo, 8 bits o 4 bits), el modelo base puede caber en GPUs de consumo con 12-16 GB de VRAM; no se detallan cuantizaciones específicas en la información disponible.
- Despliegue recomendado: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules tsumiki-9b=keio-csg/tsumiki-9b-lora --max-model-len 16384`, según el quickstart de la model card.
- Al ser un adaptador PEFT, también puede cargarse con la librería `peft` sobre el modelo base en frameworks compatibles; no se documentan opciones para llama.cpp u Ollama.
- No se publican datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSUMIKI-9B (este modelo) | 9B + LoRA r=32 | 16384 | Layout analógico SKY130 | Apache-2.0 | Hugging Face (adaptador) |
| TSUMIKI-27B | 27B + LoRA | no disponible | Layout analógico SKY130 | Apache-2.0 | Hugging Face (`keio-csg/tsumiki-27b-lora`, `keio-csg/tsumiki-27b-fp8`) |
| Qwen3.5-9B (modelo base) | 9B | no disponible | Propósito general | no disponible en la información | Hugging Face (`Qwen/Qwen3.5-9B`) |

No se dispone de datos de rendimiento comparativos entre TSUMIKI-9B y TSUMIKI-27B en la información proporcionada, más allá de que el adaptador de 9B se destila a partir de trayectorias verificadas del de 27B. No se identifican otros modelos especializados en layout analógico SKY130 en la información disponible.

## Limitaciones y advertencias

- El adaptador está especializado en SKY130 y en tareas de layout analógico; su rendimiento en tareas generales depende del modelo base y no está evaluado en la información disponible.
- La tasa de éxito en diseño jerárquico de subsistemas es baja (37,5% best-of-4 en Subsystem-16), por lo que no es fiable para bloques de gran complejidad sin revisión humana.
- El first-shot es bajo (23,6-28,8% según el track), lo que indica que el modelo rara vez acierta al primer intento y depende de bucles de verificación y reintento.
- Riesgo de alucinación en la generación de código de layout: los resultados deben verificarse siempre con las herramientas EDA y la simulación ngspice incluidas en el proyecto.
- No se documentan sesgos conocidos ni limitaciones idiomáticas en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener sus propias condiciones que deben verificarse por separado.
- El adaptador requiere cargar el modelo base completo; no es un modelo autónomo y su despliegue depende de la infraestructura de vLLM o PEFT.
- No se detallan los datos de entrenamiento ni los idiomas soportados, lo que limita la evaluación de su comportamiento fuera del dominio de EDA.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/keio-csg/tsumiki-9b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 27B (LoRA): https://huggingface.co/keio-csg/tsumiki-27b-lora
- Variante 27B (FP8): https://huggingface.co/keio-csg/tsumiki-27b-fp8
- Dataset de benchmark SKY130 (253 tareas): https://huggingface.co/datasets/keio-csg/tsumiki-sky130-bench
- Repositorio de código, compilador y verificador: https://github.com/Keio-CSG/tsumiki
- Release v3.0: https://github.com/Keio-CSG/tsumiki/releases/tag/v3.0
- Paper (arXiv:2612.03056): https://arxiv.org/abs/2612.03056
