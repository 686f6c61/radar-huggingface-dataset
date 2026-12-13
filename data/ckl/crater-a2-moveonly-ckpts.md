# CKL/crater-a2-moveonly-ckpts

## Resumen

Crater-a2-moveonly-ckpts es una colección de checkpoints de investigación publicada por el usuario CKL sobre el modelo base Ministral 3 3B Base 2512 de Mistral AI. No se trata de un modelo afinado para uso general, sino de los pesos intermedios de una etapa concreta de un linaje de entrenamiento denominado "Halo", orientado a un juego de artillería por turnos llamado Crater. El repositorio contiene únicamente pesos (weights only), sin estado del optimizador, registros ni datos de entrenamiento.

La receta descrita por el autor sitúa al estudiante partiendo del modelo base y entrenándose sobre partidas de un profesor mediante prompts de completación simple. La etapa publicada corresponde a `A2_moveonly_sft`, una rama de ablación que imita únicamente los movimientos del profesor. El linaje completo incluye etapas de SFT, etapas de autojuego con GRPO ambiental de Halo y una etapa de control entrenada contra una recompensa aleatoria.

El interés de esta publicación es fundamentalmente metodológico: documenta un experimento de imitación y aprendizaje por refuerzo sobre un transformer denso de 3B parámetros, con manifiesto de ficheros y hashes para reproducibilidad. No hay evaluación publicada, ni idiomas declarados, ni pipeline definido, por lo que no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Ministral 3 3B Base 2512) |
| Parametros totales | 3B (aproximado, segun el modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Ministral 3 3B Base 2512 (revision `6f9c4b12a95b139af68670a6713616b757923735`), un transformer denso de aproximadamente 3B parámetros. Sobre él se aplica un entrenamiento de ajuste supervisado (SFT) en la etapa `A2_moveonly_sft`, en la que el estudiante imita los movimientos de un profesor en el juego Crater mediante prompts de completación simple. El linaje completo, según la model card, combina etapas de SFT con etapas de autojuego que emplean el GRPO ambiental de Halo con una recompensa de pago, más una etapa de control entrenada contra una recompensa aleatoria.

No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en sentido clásico. El repositorio incluye un `MANIFEST.json` que lista cada fichero con su tamaño, su hash sha256 y el modelo padre, y organiza los pesos en carpetas `ckpt/step-NNNN/`, una por cada paso del optimizador guardado. No se incluyen el estado del optimizador, registros, datos ni elementos de evaluación, lo que limita la reproducibilidad del experimento a los pesos finales de cada paso.

## Capacidades

- Generación de texto por completación, heredada del modelo base Ministral 3 3B.
- Imitación de movimientos en el juego de artillería por turnos Crater (etapa `A2_moveonly_sft`).
- Capacidad potencial de razonamiento multi-paso en el contexto del juego, sujeta a las etapas de autojuego del linaje (no incluidas en este repositorio).
- Soporte de tool calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponibles (el modelo base las posee, pero no se declaran para estos checkpoints).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en imitación de políticas: los checkpoints permiten analizar cómo evoluciona la imitación de los movimientos del profesor a lo largo de los pasos del optimizador, comparando los distintos `ckpt/step-NNNN/`.
- Estudio de ablaciones en aprendizaje por refuerzo: la rama `A2_moveonly_sft` sirve como brazo de comparación frente a otras variantes del linaje Halo, especialmente frente a la etapa de control con recompensa aleatoria.
- Reproducción de experimentos: el `MANIFEST.json` con hashes sha256 y el modelo padre permite verificar la integridad de los pesos y reconstruir la cadena de entrenamiento.
- Punto de partida para fine-tuning propio: al ser pesos safetensors sobre una base Apache 2.0, un investigador puede continuar el entrenamiento desde un paso concreto.
- Docencia y divulgación: ilustra el flujo SFT → autojuego con GRPO → control en un entorno de juego acotado, útil para explicar estas técnicas con un caso concreto.
- Análisis de dinámica de entrenamiento: la estructura por pasos facilita estudiar la estabilidad del entrenamiento y la degradación o mejora de la política a lo largo del tiempo.
- No se recomienda su uso en atención al cliente, generación de código en producción ni tareas generales de NLP, dado que no está ajustado para uso general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB en fp16 para 3B parámetros, y alrededor de 2 GB en cuantización de 4 bits (estimación basada en el tamaño del modelo base, no confirmada para estos checkpoints).
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 sin cuantizar; RTX 4090 y RTX 3090 para fp16 con margen; RTX 4060 Ti de 16 GB o superiores para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y con 4-6 GB en cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama, siempre que se conviertan los pesos safetensors al formato correspondiente; el repositorio no incluye GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CKL/crater-a2-moveonly-ckpts | 3B (aprox.) | no disponible | Apache 2.0 | Hugging Face, pesos safetensors |
| mistralai/Ministral-3-3B-Base-2512 | 3B (aprox.) | no disponible | Apache 2.0 | Hugging Face, modelo base |
| Mistral 7B Base | 7B | 8k-32k segun version | Apache 2.0 | Hugging Face |

La comparación con Mistral 7B es solo orientativa por categoría de tamaño y licencia; no se dispone de datos de rendimiento de los checkpoints de Crater para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Son checkpoints de investigación, no un modelo afinado para uso general; el autor lo indica explícitamente.
- No se publican datos de evaluación, por lo que se desconoce su rendimiento real en cualquier tarea.
- No se incluyen el estado del optimizador, registros, datos ni elementos de evaluación, lo que impide reproducir el entrenamiento por completo.
- No se declaran idiomas soportados; el comportamiento multilingüe es incierto.
- Riesgo de alucinación: no evaluado; al ser un modelo de completación entrenado en un dominio acotado, es probable que genere texto incoherente fuera del contexto del juego.
- Sesgos conocidos: no documentados; hereda los del modelo base Ministral 3 3B, no analizados en esta publicación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al tratarse de pesos de investigación sin evaluación, su uso en producción no está respaldado por el autor.
- El tamaño del repositorio (69,3 GB) refleja múltiples checkpoints por paso, lo que exige espacio de almacenamiento considerable.
- No apto para tool calling, agentes ni tareas de código en producción sin una evaluación previa.

## Enlaces

- Hugging Face: https://huggingface.co/CKL/crater-a2-moveonly-ckpts
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
