# HoloCode/HoloCode-Arranger-GRPO

## Resumen

HoloCode-Arranger-GRPO es un checkpoint de un modelo de visión-lenguaje especializado en la generación de layouts 3D ejecutables como código Python de Blender. Forma parte del framework HoloCode, un sistema multiagente centrado en código para generar escenas 3D a partir de una imagen de entrada. El modelo se inicializa desde HoloCode-Arranger-SFT, que a su vez parte de Qwen3.5-9B-Base más un ajuste supervisado, y se entrena con GRPO (Group Relative Policy Optimization) sobre 1.993 escenas de los conjuntos SAGE y 3D-FRONT.

La relevancia del modelo radica en su enfoque: en lugar de producir directamente geometría o mallas, genera código de layout de Blender ejecutable con la API `create(name=..., loc=..., rot=..., scale=...)`, usando rotaciones compactas en eje-ángulo (`ROT_MODE=axis_angle`). Esto permite un pipeline reproducible y verificable, donde el layout generado se puede ejecutar y evaluar automáticamente con métricas 3D como IoU, Acc@0.25 y Acc@0.50.

Con 9.409.813.744 parámetros (aproximadamente 9,4 mil millones) y un repositorio de 18,8 GB en safetensors, es un modelo de tamaño medio que puede desplegarse en hardware de gama alta para consumidor con cuantización. La información pública disponible es muy limitada: no se especifican licencia, idiomas ni resultados de benchmarks detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (basado en Qwen3.5-9B-Base, tag `qwen3_5`) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | HoloCode/HoloCode-Arranger-SFT |
| Etapa de entrenamiento | GRPO de parametros completos |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B-Base, un transformer de aproximadamente 9,4 mil millones de parámetros con capacidades de visión-lenguaje (pipeline `image-text-to-text`). Sobre esa base se aplicó un ajuste supervisado (SFT) que da lugar a HoloCode-Arranger-SFT, y posteriormente un entrenamiento con GRPO de parametros completos sobre el fichero `train_grpo_sage_3dfront_2k.jsonl`, que contiene 1.993 escenas procedentes de los conjuntos SAGE y 3D-FRONT.

La innovación principal es el uso de recompensas específicas de la tarea 3D: IoU 3D, precisión a umbrales de 0,25 y 0,50 (Acc@0.25, Acc@0.50) y recompensas de formato y ejecutabilidad. El modelo aprende así a emitir código de layout de Blender válido y ejecutable, con rotaciones en modo eje-ángulo, lo que permite evaluar automáticamente la calidad del layout generado. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF/DPO adicional.

## Capacidades

- Generación de código Python de layout 3D ejecutable en Blender mediante llamadas `create(name=..., loc=..., rot=..., scale=...)`.
- Comprensión de imágenes y texto (visión-lenguaje) para inferir la disposición de objetos de una escena a partir de una imagen de entrada.
- Representación de rotaciones en modo eje-ángulo (`ROT_MODE=axis_angle`), lo que facilita la ejecución directa del código generado.
- Razonamiento multi-paso orientado a la construcción de escenas (componente Arranger dentro de un framework multiagente).
- Generación de layouts evaluables automáticamente mediante métricas 3D (IoU, Acc@0.25, Acc@0.50).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (thinking mode), audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Generación automática de escenas 3D desde imágenes: el modelo recibe una imagen y produce código de layout de Blender que coloca objetos con posición, rotación y escala, adecuado para prototipado rápido de interiores.
- Automatización de pipelines de diseño de interiores: integrado en el framework HoloCode, el Arranger genera layouts que otros agentes del sistema pueden refinar o renderizar, reduciendo el trabajo manual de colocación de objetos.
- Evaluación y benchmarking de generación de escenas: al emitir código ejecutable, permite medir automáticamente IoU y precisión a umbrales 0,25 y 0,50, lo que lo hace útil como componente evaluable en investigación.
- Investigación en RL para tareas estructuradas: el checkpoint GRPO sirve como referencia para estudiar cómo las recompensas basadas en métricas 3D y ejecutabilidad moldean el comportamiento de un modelo de lenguaje.
- Docencia y experimentación con Blender: el código generado es directamente ejecutable en Blender, lo que facilita demostraciones y prácticas sobre generación procedural de escenas.
- Reconstrucción aproximada de disposiciones de muebles a partir de fotografías: útil para aplicaciones de realidad aumentada o planificación de espacios donde se necesita una primera aproximación del layout.
- Base para ajuste fino en dominios específicos: al ser un checkpoint abierto en safetensors, puede reutilizarse como punto de partida para tareas de layout en otros conjuntos de escenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona las métricas usadas como recompensa durante el entrenamiento GRPO (3D IoU, Acc@0.25, Acc@0.50, formato y ejecutabilidad), sin reportar valores numéricos finales.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 19-20 GB solo para los pesos, más overhead de activaciones y del codificador visual; se recomienda al menos 24 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para fp16 con margen ajustado.
- GPU de consumidor: cabe en RTX 4090 con fp16; en GPUs de 16 GB o menos sería necesaria cuantización (no se documentan formatos GGUF oficiales).
- Opciones de despliegue: el repositorio oficial (`HLinChen/holo`) proporciona scripts de inferencia (`scripts/infer_arranger.sh`); no se confirma soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se basa en Qwen3.5-9B-Base, pero no se han publicado comparativas con alternativas de generación de escenas 3D.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoloCode-Arranger-GRPO | 9,4 B | No disponible | Image-to-3D layout (Blender) | No disponible | Hugging Face |
| HoloCode-Arranger-SFT | No disponible | No disponible | Image-to-3D layout (Blender) | No disponible | Hugging Face |
| Qwen3.5-9B-Base | ~9 B | No disponible | Vision-lenguaje general | No disponible | Hugging Face |

## Limitaciones y advertencias

- Información muy escasa: no se documentan licencia, idiomas, contexto ni cuantizaciones, lo que dificulta evaluar su idoneidad para producción.
- Especialización estrecha: el modelo está entrenado para generar layouts de Blender en un formato concreto; su uso fuera de esa tarea no está validado.
- Dependencia del ecosistema HoloCode: requiere seguir las instrucciones del repositorio `HLinChen/holo` para la inferencia y evaluación.
- Riesgo de alucinación: como modelo generativo de código, puede producir layouts no ejecutables o geométricamente inconsistentes; el entrenamiento con recompensas de ejecutabilidad mitiga pero no elimina este riesgo.
- Sesgos: no se documentan sesgos conocidos, pero el entrenamiento sobre SAGE y 3D-FRONT puede limitar la diversidad de estilos y tipos de escena.
- Restricciones de licencia para uso comercial: no disponibles; conviene contactar con el autor antes de un uso comercial.
- Sin benchmarks publicados: no es posible comparar su calidad con alternativas de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HoloCode/HoloCode-Arranger-GRPO
- Checkpoint SFT: https://huggingface.co/HoloCode/HoloCode-Arranger-SFT
- Dataset: https://huggingface.co/datasets/HoloCode/HoloCode
- Página del proyecto: https://holocode3d.github.io/
- Código: https://github.com/HLinChen/holo
- Colección HoloCode: https://huggingface.co/collections/HoloCode/holocode-6b16d5f25cc01b7ef9ff7890
