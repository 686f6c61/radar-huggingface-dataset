# amitkumariitm/DiffusionDrive-OpenScene-Mini-Head

## Resumen

DiffusionDrive-OpenScene-Mini-Head es un ajuste fino (fine-tuning) del cabezal de trayectorias del modelo DiffusionDrive, desarrollado originalmente por HUST Vision Lab, realizado por el usuario amitkumariitm. Se trata de un checkpoint especializado en planificación de trayectorias para conducción autónoma, entrenado de forma supervisada sobre el conjunto de datos OpenScene Mini (derivado de OpenScene v1.1 y nuPlan). El backbone de percepción y los anclajes (anchors) del modelo base permanecen congelados; únicamente se han actualizado los pesos del cabezal de difusión.

El modelo resuelve la tarea de predecir trayectorias futuras de un vehículo autónomo a partir de observaciones de percepción, un problema central en la planificación basada en aprendizaje dentro de pipelines de conducción autónoma. Su relevancia radica en que demuestra una mejora medible de precisión en el benchmark open-loop de cuatro segundos: la ADE en test baja de 1,4337 m (modelo base) a 0,5104 m (epoch-3), una reducción de 0,9233 m.

El checkpoint se distribuye como un diccionario de estados completo en formato safetensors con las claves nativas del modelo, lo que facilita su carga directa en el código de inferencia original de DiffusionDrive. El tamaño del repositorio es de 0,2 GB y contiene aproximadamente 60,7 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal de difusión (diffusion head) sobre backbone congelado de DiffusionDrive; transformer de difusión para planificación de trayectorias |
| Parametros totales | 60.749.775 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de percepción/planificación, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica / no disponible |
| Licencia | no disponible en el Hub (la model card referencia Apache 2.0 del upstream; los datos derivados de OpenScene/nuPlan tienen términos CC BY-NC-SA 4.0 y uso no comercial) |
| Formato de pesos | safetensors (diccionario de estados completo con claves nativas) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de los pesos del cabezal de trayectorias de DiffusionDrive, un modelo de planificación basado en difusión. En este enfoque, el planificador genera trayectorias candidatas mediante un proceso de difusión en lugar de predecir una única salida determinista, lo que permite modelar la multimodalidad del comportamiento de conducción. El backbone de percepción, que procesa las observaciones del entorno, y los anclajes de trayectoria se mantienen fijos respecto al modelo base hustvl/DiffusionDrive; solo se entrenan los pesos del cabezal.

El entrenamiento fue supervisado sobre OpenScene Mini (derivado de OpenDriveLab/OpenScene v1.1 y nuPlan de Motional). Los artefactos de entrenamiento (training.json y scores.json) acompañan al checkpoint. El autor seleccionó la epoch 3 como mejor checkpoint según la ADE de validación. No se dispone de información sobre el número de tokens, la composición detallada del dataset fuera de OpenScene Mini, ni sobre uso de RLHF/DPO (no procede en esta tarea). No se reportan innovaciones técnicas adicionales más allá del propio pipeline de difusión de DiffusionDrive.

## Capacidades

- Predicción de trayectorias futuras de conducción en ventanas de cuatro segundos.
- Evaluación open-loop con métricas ADE (Average Displacement Error) y FDE (Final Displacement Error).
- Razonamiento multimodal implícito: el modelo parte de un backbone de percepción congelado que procesa observaciones del entorno.
- Generación de trayectorias multimodales mediante difusión (aunque el benchmark reportado evalúa Top-1).
- Inferencia reproducible con el script `code/run.sh infer` y el dataset procesado correspondiente.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes conversacionales ni capacidades multilingües.

## Casos de uso

- Planificación de trayectorias en investigación sobre conducción autónoma: el modelo puede generar trayectorias candidatas para evaluación offline en el benchmark open-loop de cuatro segundos, usando las métricas ADE/FDE reportadas como referencia.
- Evaluación comparativa de algoritmos de planificación: al partir de un checkpoint con pesos nativos y script de inferencia, permite comparar el ajuste fino frente al modelo base sobre el mismo dataset procesado.
- Estudio de estrategias de fine-tuning de cabezales de difusión: sirve para analizar cómo evoluciona la ADE por epoch (epoch-1: 0,6076 m; epoch-2: 0,5690 m; epoch-3: 0,5583 m en validación) con backbone congelado.
- Prototipado de sistemas de planificación basados en difusión: el checkpoint puede integrarse en pipelines experimentales que ya usen la arquitectura DiffusionDrive para sustituir el cabezal preentrenado por el ajustado.
- Análisis de dominio y transferencia: permite investigar cómo se transfiere un modelo preentrenado a un subconjunto de datos (OpenScene Mini) y cuantificar la caída o mejora en test (ADE base 1,4337 m frente a 0,5104 m en epoch-3).
- Reproducción de resultados académicos: el autor proporciona training.json, scores.json y las imágenes metrics.png y scenes.png para replicar el entrenamiento y visualizar trayectorias de ejemplo.

## Benchmarks y rendimiento

Benchmark open-loop de cuatro segundos reportado por el autor (Top-1, distancia XY media sobre semillas 42 y 43; ventanas solapadas):

| Split | Modelo | Ventanas | ADE (m) | FDE (m) |
|---|---|---:|---:|---:|
| validación | base | 281 | 0,7698 | 2,0448 |
| validación | velocity | 281 | 1,4591 | 3,4865 |
| validación | epoch-1 | 281 | 0,6076 | 1,6063 |
| validación | epoch-2 | 281 | 0,5690 | 1,4573 |
| validación | epoch-3 | 281 | 0,5583 | 1,3795 |
| test | base | 201 | 1,4337 | 4,6005 |
| test | velocity | 201 | 0,8864 | 2,0782 |
| test | epoch-3 | 201 | 0,5104 | 1,7007 |

Cambio en ADE de test (ajustado menos base): 0,5104 - 1,4337 = -0,9233 m (valor negativo favorable al ajuste). La epoch-3 fue seleccionada por ADE de validación. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K no aplican a esta tarea) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con ~60,7 millones de parámetros y un repositorio de 0,2 GB, el checkpoint en fp32 rondaría los 0,24 GB de pesos, aunque el consumo real depende del backbone de percepción congelado y del proceso de difusión.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible de forma explícita; el tamaño reducido de los parámetros del cabezal sugiere que sí, pero no hay confirmación en la model card.
- Opciones de despliegue: el autor indica usar `code/run.sh infer` con el archivo safetensors y el dataset procesado correspondiente; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (test ADE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusionDrive-OpenScene-Mini-Head (epoch-3) | 60.749.775 | no aplica | 0,5104 m (FDE 1,7007 m) | no disponible en Hub; upstream Apache 2.0 y datos CC BY-NC-SA 4.0 / nuPlan no comercial | Hugging Face (0 descargas, 0 likes) |
| hustvl/DiffusionDrive (base) | no disponible | no aplica | 1,4337 m (FDE 4,6005 m) | Apache 2.0 (según referencia del autor) | Hugging Face |
| Baseline de velocidad ("velocity") | no disponible | no aplica | 0,8864 m (FDE 2,0782 m) | no aplica | dentro del benchmark del autor |

No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: la model card indica explícitamente "Research only" y "No driving safety claims"; no debe usarse en sistemas de conducción reales.
- Licencia y datos: los datos derivados de OpenScene v1.1 Mini y nuPlan incluyen términos CC BY-NC-SA 4.0 y el acuerdo no comercial de nuPlan, lo que restringe el uso comercial. La licencia del propio checkpoint no está declarada en el Hub.
- Privacidad: las imágenes del dataset pueden contener personas y vehículos identificables.
- Evaluación limitada: los resultados son open-loop y offline; las ventanas se solapan y el solapamiento con el preentrenamiento es desconocido, lo que puede inflar las métricas.
- Riesgo de sobreajuste al dominio: el ajuste se realizó sobre un único subconjunto (OpenScene Mini) con backbone congelado; la generalización a otros escenarios o datasets no está verificada.
- Sin información sobre sesgos, alucinación o multilingüismo (no aplica a esta tarea de planificación).
- Repositorio sin descargas ni likes en el momento de la consulta; sin pipeline declarado en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amitkumariitm/DiffusionDrive-OpenScene-Mini-Head
- Modelo base: https://huggingface.co/hustvl/DiffusionDrive
- Revisión específica del modelo base referenciada: https://huggingface.co/hustvl/DiffusionDrive/tree/8e3cc29cfdb5aa1a4c0818012f9a250d5153bc71
- Dataset OpenScene: https://huggingface.co/datasets/OpenDriveLab/OpenScene
- Términos y citación de OpenScene: https://github.com/OpenDriveLab/OpenScene#license-and-citation
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Términos de uso de nuPlan: https://www.nuscenes.org/terms-of-use
- nuPlan: https://www.nuscenes.org/nuplan
