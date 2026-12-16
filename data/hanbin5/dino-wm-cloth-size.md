# hanbin5/dino-wm-cloth-size

## Resumen

DINO-WM (world model basado en representaciones de DINOv2) es una colección de checkpoints de modelos del mundo entrenados para predecir la evolución de telas en simulación física (PyFleX). El repositorio, publicado por el usuario hanbin5, agrupa múltiples ejecuciones de entrenamiento que difieren en el tamaño de tela usado durante el entrenamiento, la semilla, el número de épocas y el esquema de tasa de aprendizaje, lo que permite estudiar generalización fuera de distribución (OOD) en tareas de manipulación deformable.

El modelo no predice píxeles directamente: opera sobre tokens congelados de un encoder DINOv2 ViT-S/14 (no incluido en el repositorio) y entrena un predictor, un encoder de acciones y un encoder de estado propioceptivo desde pesos aleatorios. Un decoder entrenado aparte reconstruye observaciones. El contexto temporal es de un frame de historia con frameskip 5 y resolución de 224×224.

Su relevancia radica en que expone sistemáticamente el efecto del tamaño de tela (desde 0,26× hasta 2,48× del área base) sobre el rendimiento del world model, algo poco habitual en repositorios de modelos del mundo. El repositorio ocupa 21,3 GB y contiene checkpoints `.pth` en formato PyTorch, no pesos estándar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model sobre tokens de DINOv2 ViT-S/14 congelado; predictor, encoder de acciones y encoder propioceptivo entrenados desde cero |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1 frame de historia, frameskip 5, resolución 224×224 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pth` (checkpoints por época) y `hydra.yaml` de configuración |

## Arquitectura y entrenamiento

El modelo sigue el paradigma DINO-WM: un encoder visual congelado (DINOv2 ViT-S/14) transforma cada observación en tokens latentes, y sobre ese espacio latente se entrena un predictor que modela la dinámica condicionada por acciones. El predictor, el encoder de acciones y el encoder propioceptivo se inicializan aleatoriamente y se entrenan sobre tokens de DINOv2 precomputados una sola vez. El decoder es idéntico en todos los checkpoints y se entrenó una única vez con frames de los episodios de entrenamiento de tamaño 1,00×.

Los ajustes comunes son: batch 24, frameskip 5, un frame de historia, frames de 224×224, AdamW con tasa 5e-5 para el predictor y 5e-4 para los dos encoders, con autocast TF32 y bf16. Una época equivale a 4.125 pasos de optimizador (una pasada sobre los 1.800 episodios de entrenamiento del tamaño 1,00×), independientemente del conjunto de datos de cada ejecución. Se registran pérdidas de validación sobre 200 episodios retenidos del split 1,00× y sobre los primeros 20 episodios de test de cada tamaño. Los checkpoints se guardan en épocas fijas, no seleccionados por validación.

Las ejecuciones cubren distintos regímenes: `a026a248` (extremos 0,26× y 2,48× más 1,00×), `mid4` (tamaños intermedios 0,60×, 0,80×, 1,25× y 1,60×), `all9` (los nueve tamaños), `ends2` (solo extremos), `ends2k100` y `ends2k400` (extremos con 106 y 404 episodios de 1,00× sustituidos). Los entrenamientos se realizaron en NVIDIA L4 y RTX 3090/3090 Ti.

## Capacidades

- Predicción de dinámica futura de telas deformables en espacio latente DINOv2.
- Modelado condicionado por acciones (encoder de acciones entrenado).
- Modelado de estado propioceptivo (encoder propioceptivo entrenado).
- Reconstrucción de observaciones mediante decoder (entrenado aparte, no incluido en las ejecuciones).
- Evaluación sistemática de generalización OOD por tamaño de tela.
- No soporta generación de texto, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación en world models para manipulación deformable: usar los checkpoints para comparar cómo el tamaño de tela en entrenamiento afecta la predicción de dinámica, aprovechando las ejecuciones `mid4`, `all9` y `ends2` con semillas múltiples.
- Planificación basada en modelo (MPC): el predictor latente permite simular rollouts condicionados por acciones para planificar trayectorias de agarre y arrastre sobre tela.
- Aprendizaje por refuerzo con modelo: usar el world model como entorno latente para entrenar políticas sin interactuar con el simulador PyFleX en cada paso.
- Estudio de escalado de datos OOD: los pares `ends2k100`/`ends2k400` permiten medir el efecto de mezclar episodios del tamaño base en el rendimiento sobre tamaños extremos.
- Reproducibilidad de experimentos: las semillas 0–3 y los checkpoints por época fija permiten reproducir curvas de entrenamiento y validación.
- Evaluación de esquemas de tasa de aprendizaje: comparar `mid4L` (constante) frente a `mid4S` (drop en época 16) sobre el mismo presupuesto de pasos.
- Benchmark de generalización de encoders visuales congelados: usar DINOv2 ViT-S/14 como encoder fijo y medir la calidad de las dinámicas aprendidas en el espacio latente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe pérdidas de validación registradas durante el entrenamiento, pero no incluye valores numéricos de MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 21,3 GB, pero cada checkpoint individual es mucho menor.
- GPU recomendadas: los entrenamientos se realizaron en NVIDIA L4 y RTX 3090/3090 Ti, lo que indica que el modelo cabe en GPUs de gama alta de consumo.
- Cabe en consumer GPU: sí, según la evidencia de entrenamiento en RTX 3090 y RTX 3090 Ti.
- Opciones de despliegue: carga directa de checkpoints `.pth` con PyTorch y la configuración `hydra.yaml`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanbin5/dino-wm-cloth-size | no disponible | 1 frame de historia, frameskip 5, 224×224 | no disponible | no disponible | Hugging Face (checkpoints `.pth`) |
| DINO-WM base (referencia del paper) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Alternativas de world models para manipulación deformable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo específico de dominio (telas en simulación PyFleX); no es un modelo de lenguaje ni de propósito general.
- El encoder DINOv2 ViT-S/14 no está incluido en el repositorio y debe obtenerse por separado.
- El decoder es único y se entrenó solo con frames de episodios de tamaño 1,00×; su fidelidad de reconstrucción fuera de ese régimen no está documentada.
- Los checkpoints se guardan en épocas fijas, no seleccionados por pérdida de validación, por lo que la calidad óptima por ejecución no está garantizada.
- La validación usa siempre los 200 episodios retenidos del split 1,00×, incluso en ejecuciones que no entrenan con episodios de ese tamaño, lo que puede sesgar la comparación entre regímenes.
- La licencia no está especificada, por lo que el uso comercial queda sin aclarar.
- El repositorio ocupa 21,3 GB; descargar todas las ejecuciones puede ser costoso en almacenamiento.
- No hay información sobre sesgos, alucinación ni comportamiento multilingüe porque el modelo no opera en esos dominios.
- Requiere configurar las variables de entorno `DINO_TRAIN` y `DATASET_DIR` y descargar el dataset `hanbin5/cloth-sim` para reproducir el uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hanbin5/dino-wm-cloth-size
- Dataset asociado: https://huggingface.co/datasets/hanbin5/cloth-sim
- Rama con scripts de entrenamiento: https://github.com/jongmin-s-multicore/thread0/tree/hanbin5/ood-pull
- Paper referenciado en tags: arXiv:2605.08567 (no verificado en la información proporcionada)
