# HoloCode/HoloCode-Arranger-SFT

## Resumen

HoloCode Arranger (SFT) es un modelo vision-lenguaje especializado en la generación de layouts 3D a partir de imágenes, desarrollado por HoloCode como parte del framework multiagente "HoloCode: A Code-Centric Multi-Agent Framework for Image-to-3D Scene Generation". Se trata de un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Qwen/Qwen3.5-9B-Base, con 9.409.813.744 parámetros totales (aproximadamente 9,4 mil millones).

El modelo resuelve un problema concreto: traducir una imagen de una escena interior a código Python ejecutable de Blender que define la disposición de los objetos (posición, rotación y escala). La salida sigue el formato `create(name=..., loc=..., rot=..., scale=...)` con rotaciones compactas en modo eje-ángulo (`ROT_MODE=axis_angle`), lo que permite reconstruir escenas 3D directamente en Blender sin postprocesado manual.

Es relevante dentro del ecosistema de generación imagen-a-3D porque aborda la fase de "arranging" (organización espacial de objetos) mediante código, un enfoque que encaja con pipelines de agentes y automatización de escenas. El checkpoint forma parte de una colección junto a una variante entrenada con GRPO, y se apoya en un dataset propio de 234.645 escenas procedentes de SAGE y 3D-FRONT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (derivada de Qwen/Qwen3.5-9B-Base); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo: 18,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base y se somete a un ajuste fino supervisado de parámetros completos (full-parameter SFT). El entrenamiento se realiza sobre `train_sage_3dfront.jsonl`, un conjunto de 234.645 escenas construidas a partir de SAGE y 3D-FRONT. La tarea de entrenamiento es la generación de código Python de Blender que describe el layout de la escena, con rotaciones representadas en modo eje-ángulo para compactar la salida.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas adicionales como RLHF o DPO en esta etapa. La model card referencia un checkpoint posterior entrenado con GRPO (HoloCode/HoloCode-Arranger-GRPO), lo que sugiere que el pipeline completo combina SFT y refuerzo, pero las características de esa etapa no se detallan aquí. Tampoco se documentan innovaciones arquitectónicas propias más allá de la herencia del modelo base.

## Capacidades

- Generación de código Python ejecutable para Blender que define layouts 3D de escenas interiores.
- Comprensión de imágenes (pipeline image-text-to-text) para extraer la disposición de objetos de una escena.
- Representación de rotaciones mediante eje-ángulo (`ROT_MODE=axis_angle`) en la salida de código.
- Integración en un framework multiagente code-centric (HoloCode) para generación imagen-a-3D.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente para este checkpoint.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Generación automática de escenas en Blender: dada una imagen de referencia de un interior, el modelo produce el código de layout que coloca cada objeto con su posición, rotación y escala, listo para ejecutarse en Blender.
- Prototipado rápido de entornos 3D para videojuegos o simulación: a partir de una foto o render, se obtiene una primera disposición de mobiliario que sirve como base editable por un artista.
- Automatización de pipelines de diseño de interiores: el modelo genera layouts coherentes con la imagen de entrada, que luego pueden revisarse o refinarse en herramientas de modelado.
- Investigación en generación imagen-a-3D: como componente "Arranger" dentro del framework HoloCode, sirve para estudiar la fase de organización espacial separada de la generación de mallas.
- Evaluación de layouts 3D: el repositorio de código permite ejecutar inferencia y evaluación de layouts directamente con `scripts/infer_arranger.sh`, útil para benchmarking de métodos de scene arrangement.
- Generación de datos sintéticos de escenas: los layouts producidos pueden servir para poblar datasets de entrenamiento o pruebas de sistemas de percepción 3D.
- Docencia y demostraciones de IA generativa 3D: al emitir código Blender legible, el modelo facilita explicar y depurar el proceso de generación de escenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 9,4 mil millones de parámetros, en precisión completa (fp16/bf16) se requieren aproximadamente 19 GB solo para pesos, más memoria para activaciones y el codificador visual.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría esperar GPUs de datacenter como A100 o H100 para fp16 sin cuantizar.
- ¿Cabe en GPU de consumo? No confirmado. En fp16 probablemente no en tarjetas de 16 GB; con cuantización a 8 bits o 4 bits podría ser viable en GPUs de 24 GB o más, pero no hay datos oficiales.
- Opciones de despliegue: el autor indica usar el repositorio HLinChen/holo y el script `scripts/infer_arranger.sh`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables suficientes en la información proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| HoloCode-Arranger-SFT | 9,4 B | no disponible | no disponible | Imagen-a-layout 3D (código Blender) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Idiomas soportados no documentados; el modelo está orientado a la generación de código, no a conversación general multilingüe.
- Riesgo de alucinación en la generación de código: puede producir llamadas `create(...)` con objetos, posiciones o escalas inconsistentes con la imagen de entrada.
- El modelo está especializado en layouts de escenas interiores (SAGE + 3D-FRONT); su rendimiento fuera de ese dominio (exteriores, escenas no domésticas) es incierto.
- Dependencia del formato exacto de salida (`ROT_MODE=axis_angle`, API de Blender): cambios en la API o en el formato pueden romper la ejecución del código generado.
- Sin datos publicados de benchmarks, sesgos o evaluaciones de robustez; no se recomienda su uso en producción sin validación propia.
- El checkpoint es una etapa SFT intermedia; el autor publica una variante GRPO que podría ofrecer mejor rendimiento, por lo que este modelo no representa necesariamente el estado final del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HoloCode/HoloCode-Arranger-SFT
- Página del proyecto: https://holocode3d.github.io/
- Código: https://github.com/HLinChen/holo
- Dataset: https://huggingface.co/datasets/HoloCode/HoloCode
- Checkpoint GRPO: https://huggingface.co/HoloCode/HoloCode-Arranger-GRPO
- Colección HoloCode: https://huggingface.co/collections/HoloCode/holocode-6b16d5f25cc01b7ef9ff7890
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
