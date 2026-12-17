# dxy214/UnboundRun

## Resumen

UnboundRun es un modelo de mundo (*world model*) guiado por motor para *parkour* en primera persona, desarrollado por el autor dxy214 (repositorio de código bajo la organización YeyingLab). El modelo resuelve un problema concreto de generación de vídeo condicionada: convertir una secuencia de observaciones *whitebox* (geometría y visibilidad procedentes de un motor 3D) más un único fotograma RGB de estilo en vídeo RGB coherente en el tiempo, manteniendo la trayectoria y la física del recorrido.

Se trata de un *renderer* causal de dos pasos construido como *fine-tune* de Wan-AI/Wan2.2-TI2V-5B, un modelo de difusión vídeo de aproximadamente 5 000 millones de parámetros. La relevancia actual reside en su enfoque de condicionamiento *whitebox*: en lugar de generar el vídeo desde cero a partir de texto, se apoya en la geometría del motor para garantizar consistencia espacial, lo que lo hace útil para simulación, robótica y generación de datos sintéticos de entornos 3D.

El repositorio ocupa 10,0 GB y contiene el estudiante final de la etapa 3 (`stage3/dit_step500.safetensors`), la tabla de embeddings de prompt de escena fijo (`shared/text_table.pt`) y requiere el VAE causal oficial de Wan2.2 descargado aparte. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (DiT, *diffusion transformer*) causal derivada de Wan2.2-TI2V-5B; renderer de dos pasos con KV cache limpio |
| Parametros totales | No disponible (modelo base Wan2.2-TI2V-5B, ~5B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (generacion en bloques de 4 fotogramas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de video, sin texto libre de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`stage3/dit_step500.safetensors`), PyTorch (`.pt`/`.pth` para VAE y tabla de texto) |

## Arquitectura y entrenamiento

UnboundRun es un modelo de difusión basado en *diffusion transformer* (DiT) que hereda la arquitectura de Wan2.2-TI2V-5B y la especializa mediante *fine-tuning*. El renderer opera de forma causal: procesa la entrada por bloques de cuatro fotogramas, aplica dos pasos de *denoising* por bloque y realiza un *commit* limpio de la caché KV, lo que permite generar vídeo de forma incremental y coherente en el tiempo sin recomputar todo el historial.

El condicionamiento combina dos señales: un flujo de observaciones *whitebox* (geometría y visibilidad del motor 3D, con memoria guiada por visibilidad 3D implementada en el repositorio de código) y un único fotograma RGB de estilo que fija la apariencia. La memoria guiada por visibilidad 3D utiliza geometría opcional del motor proporcionada con la entrada. El repositorio incluye una tabla de embeddings para un prompt de escena fijo (`shared/text_table.pt`), lo que indica que el texto no es una entrada libre sino una condición precomputada. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de vídeo RGB en primera persona condicionada por geometría *whitebox* de un motor 3D.
- Renderizado causal por bloques de cuatro fotogramas con dos pasos de *denoising* y *commit* limpio de KV.
- Transferencia de estilo mediante un único fotograma RGB de referencia.
- Mantenimiento de coherencia temporal y espacial guiado por la memoria de visibilidad 3D del motor.
- Condicionamiento por prompt de escena fijo mediante tabla de embeddings precomputada.
- No dispone de *tool calling*, *function calling* ni capacidades de agente.
- No dispone de modo de razonamiento (*thinking*) ni capacidades de audio.
- Capacidades multilingües: no aplicables (no genera texto libre).

## Casos de uso

- Generación de datos sintéticos para entrenamiento de percepción: el modelo convierte trayectorias de *parkour* simuladas en vídeo RGB realista, permitiendo crear datasets de visión por computador con anotaciones geométricas exactas procedentes del motor.
- Simulación y *world modeling* en robótica: integrado en un bucle de simulación, el renderer produce observaciones visuales coherentes con la física del motor para entrenar políticas de navegación o locomoción.
- Previsualización de videojuegos y prototipado de niveles: a partir de la geometría *whitebox* de un nivel, se genera vídeo con apariencia final para validar *layout*, iluminación y ritmo de cámara antes de producir arte definitivo.
- Investigación en modelos de mundo: sirve como *baseline* reproducible para estudiar condicionamiento geométrico frente a generación puramente generativa en tareas de vídeo de primera persona.
- Cinemáticas y *previz* de *parkour*: con un fotograma de estilo y una trayectoria de cámara, se obtienen secuencias de movimiento en primera persona para *previz* de producción.
- Evaluación de algoritmos de planificación de trayectorias: el vídeo generado permite inspeccionar visualmente si una ruta planificada es viable y estéticamente plausible en un entorno 3D.
- *Fine-tuning* de modelos de vídeo: el checkpoint y los datos emparejados publicados (`YeyingLab/UnboundRun-data`) permiten reproducir el entrenamiento o adaptar el renderer a otros dominios de movimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 10,0 GB y el modelo base es de ~5B parámetros en precisión completa, por lo que se requiere una GPU con al menos ~16-24 GB de VRAM en FP16/BF16, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; por tamaño del modelo base, cabría esperar GPUs de gama alta (A100, H100) o consumer de gama alta (RTX 4090), sin confirmación oficial.
- Compatibilidad con GPU consumer: no confirmada en la información disponible.
- Opciones de despliegue: el repositorio indica que las instrucciones de inferencia están en el código fuente (`github.com/YeyingLab/UnboundRun`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnboundRun | ~5B (base Wan2.2-TI2V-5B) | Vídeo causal por bloques de 4 fotogramas | Whitebox + 1 fotograma RGB | Apache 2.0 | Hugging Face + GitHub |
| Wan2.2-TI2V-5B | ~5B | Texto/imagen a vídeo | Texto e imagen | No disponible en la información | Hugging Face (Wan-AI) |
| Modelos de world model guiados por motor | No disponible | No disponible | Geometría de motor | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en *parkour* en primera persona y en un prompt de escena fijo; no es un generador de vídeo generalista.
- Requiere geometría *whitebox* y memoria de visibilidad 3D del motor; sin esa entrada, el condicionamiento no es posible.
- Depende de un VAE externo (`Wan2.2_VAE.pth`) que debe descargarse del repositorio oficial de Wan y verificarse por SHA-256.
- No se dispone de información sobre sesgos, tasas de alucinación visual o degradación en secuencias largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Wan2.2 y el VAE tienen sus propias condiciones que deben revisarse.
- El repositorio tiene 0 descargas y 0 *likes*, por lo que no hay evidencia comunitaria de estabilidad en producción.
- No se han publicado benchmarks ni métricas de calidad objetivas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/dxy214/UnboundRun
- Paper (arXiv:2612.02942): https://arxiv.org/abs/2612.02942
- Código fuente e instrucciones de inferencia: https://github.com/YeyingLab/UnboundRun
- Página del proyecto y demos: https://yeyinglab.github.io/UnboundRun/
- Dataset de entrenamiento y validación: https://huggingface.co/datasets/YeyingLab/UnboundRun-data
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- VAE oficial de Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/blob/921dbaf3f1674a56f47e83fb80a34bac8a8f203e/Wan2.2_VAE.pth
