# Gogul99/robomamba-dino-llama-act

## Resumen
RoboMamba-DINO-LLaMA-ACT es una política de aprendizaje por imitación multitarea para manipulación robótica, publicada por el usuario Gogul99 en Hugging Face. Combina cuatro componentes: un backbone visual DINOv2 preentrenado, un backbone de lenguaje TinyLlama-1.1B, un modelo de secuencia RoboMamba (Mamba selectivo bidireccional con dimensión de modelo 768) y un decodificador de acciones basado en Action Chunking with Transformers (ACT) con CVAE (latent dim 16, 8 chunks). El resultado es un modelo que mapea observaciones visuales e instrucciones en lenguaje natural a secuencias de acciones de un brazo Franka Emika.

El modelo se entrena sobre 110 episodios de manipulación con un robot Franka (100 episodios del dataset DROID más 10 demostraciones de competición de pick), totalizando 35.878 frames repartidos en 57 tareas de manipulación distintas. La convergencia se alcanza tras 70.000 pasos de optimizador (aproximadamente 62,4 épocas), con una pérdida L1 de reconstrucción de acciones que baja de 0,6418 a 0,0631.

Es relevante porque ejemplifica la tendencia de 2025-2026 de combinar backbones fundacionales (DINOv2 para visión, TinyLlama para instrucciones) con arquitecturas de espacio de estados (Mamba) y decodificadores de chunking de acciones para políticas robóticas multitarea, todo bajo licencia Apache 2.0. El repositorio ocupa 14,7 GB, lo que sugiere pesos en precisión completa o mixta junto con los backbones incluidos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: DINOv2 (visión) + TinyLlama-1.1B (lenguaje) + RoboMamba bidireccional (secuencia, d_model=768) + ACT con CVAE (decodificador de acciones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 14,7 GB; probablemente safetensors o binarios PyTorch) |

## Arquitectura y entrenamiento
La arquitectura es un pipeline multimodal de cuatro etapas. DINOv2 extrae representaciones visuales de las observaciones de cámara; TinyLlama-1.1B procesa la instrucción en lenguaje natural; RoboMamba, un modelo de espacio de estados selectivo (SSM) bidireccional con dimensión de modelo 768, fusiona y modela la secuencia temporal de representaciones; y finalmente un decodificador ACT con CVAE (latent dim 16) genera chunks de 8 acciones. El uso de Mamba bidireccional en lugar de un transformer causal para la parte secuencial es la innovación principal: permite modelar dependencias pasadas y futuras dentro de la ventana de observaciones con coste lineal en la longitud de secuencia.

El entrenamiento es de imitación supervisada (behavior cloning) sobre 110 episodios de Franka Emika: 100 episodios del dataset DROID y 10 demostraciones de competición de pick, con 35.878 frames y 57 tareas. Se ejecutan 70.000 pasos de optimizador (~62,4 épocas) hasta que la pérdida L1 de reconstrucción de acciones cae de 0,6418 a 0,0631. No se menciona RLHF, DPO ni ajuste por refuerzo; es puramente imitación supervisada con el objetivo auxiliar CVAE propio de ACT. La model card menciona una imagen Docker para despliegue, aunque el enlace no aparece en la información disponible.

## Capacidades
- Manipulación robótica multitarea: genera trayectorias de acciones para un brazo Franka Emika en 57 tareas de pick-and-place y manipulación.
- Condicionamiento por lenguaje natural: acepta instrucciones textuales procesadas por TinyLlama-1.1B para seleccionar la tarea.
- Percepción visual: usa DINOv2 para representar observaciones de cámara sin necesidad de entrenar el backbone visual desde cero.
- Action chunking: predice bloques de 8 acciones por inferencia, lo que reduce la frecuencia de replanificación y suaviza la ejecución.
- Modelado de secuencia bidireccional: RoboMamba permite atender contexto pasado y futuro dentro de la ventana de observaciones.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso
- Manipulación de laboratorio con Franka: desplegar la política para ejecutar tareas de pick-and-place sobre objetos vistos en DROID, usando la instrucción en lenguaje para seleccionar la tarea entre las 57 entrenadas.
- Investigación en imitación multitarea: servir como baseline reproducible (Apache 2.0) para comparar decodificadores ACT frente a difusión o flow matching sobre el mismo conjunto de datos.
- Evaluación de backbones visuales: sustituir DINOv2 por otro encoder y medir el impacto en la pérdida L1 de acciones, dado que el pipeline está modularizado.
- Estudio de SSM en robótica: analizar si RoboMamba bidireccional aporta ventajas frente a transformadores causales en tareas de horizonte largo con observaciones densas.
- Prototipado de políticas condicionadas por lenguaje: usar TinyLlama-1.1B para probar instrucciones compuestas en un entorno controlado antes de escalar a datasets mayores.
- Docencia y reproducción: el repositorio incluye pesos y una imagen Docker, lo que facilita reproducir el entrenamiento en un curso de aprendizaje por imitación.
- Integración en simulación: cargar la política en un simulador compatible con Franka (por ejemplo, MuJoCo o Isaac) para validar trayectorias antes de pasar al robot físico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la pérdida L1 de reconstrucción de acciones, que baja de 0,6418 a 0,0631 tras 70.000 pasos. No hay tasas de éxito en tareas, comparaciones con ACT puro, Diffusion Policy ni otros baselines.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El repo pesa 14,7 GB, lo que sugiere que los pesos incluyen DINOv2, TinyLlama-1.1B y RoboMamba; en FP16 cabría en GPUs de 24 GB o más, pero es una estimación, no un dato del autor.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de los componentes (TinyLlama-1.1B y DINOv2), una RTX 4090 (24 GB) o A100 (40/80 GB) serían candidatas razonables, pero no está confirmado.
- ¿Cabe en GPU de consumo? Probablemente sí en RTX 3090/4090 si se carga en FP16 o cuantizado, aunque no hay confirmación del autor.
- Opciones de despliegue: la model card menciona una imagen Docker (enlace no incluido en la información). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para una política robótica con decodificador ACT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboMamba-DINO-LLaMA-ACT | no disponible | no disponible | DINOv2 + TinyLlama + Mamba + ACT/CVAE | Apache 2.0 | Hugging Face (Gogul99) |
| ACT (Zhao et al., 2023) | ~80M (típico) | no aplica | Transformer + CVAE sobre observaciones | MIT (repo original) | GitHub / HF |
| Diffusion Policy (Chi et al., 2023) | ~ variables | no aplica | Difusión sobre acciones | MIT | GitHub / HF |
| OpenVLA (2024) | 7B | 2048 tokens | Prismatic VLM + acciones discretizadas | Apache 2.0 / Llama | HF |

La comparación es cualitativa: no hay datos de rendimiento del modelo de Gogul99 frente a estos baselines. OpenVLA es el comparable más cercano en filosofía (VLM para acciones), pero con 7B parámetros y entrenamiento sobre Open X-Embodiment, mientras que este modelo usa TinyLlama-1.1B y un dataset mucho menor (110 episodios).

## Limitaciones y advertencias
- Dataset muy pequeño: 110 episodios y 35.878 frames, insuficiente para generalización robusta fuera de las 57 tareas entrenadas.
- Sin evaluación de tasa de éxito: la pérdida L1 no garantiza buen desempeño en el robot real; puede haber sobreajuste a las demostraciones.
- Sesgos de dominio: entrenado con DROID (entornos y objetos específicos) y 10 demos de competición; probablemente falla ante cambios de iluminación, cámara u objetos no vistos.
- Riesgo de alucinación de acciones: al ser una política de imitación, puede generar trayectorias plausibles pero incorrectas en estados fuera de distribución.
- Idiomas: no se documenta qué idiomas entiende TinyLlama en este contexto; las instrucciones de entrenamiento probablemente sean en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los backbones (DINOv2, TinyLlama) tienen sus propias licencias que conviene verificar antes de producción.
- Sin información sobre cuantización ni formatos alternativos: el despliegue en hardware limitado requeriría convertir los pesos manualmente.
- Repositorio con 0 descargas y 1 like: no hay evidencia de validación por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Gogul99/robomamba-dino-llama-act
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
