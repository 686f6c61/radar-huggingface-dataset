# mega-chen/cup-stack-act-v2-60k

## Resumen

`mega-chen/cup-stack-act-v2-60k` es una política de robótica basada en ACT (Action Chunking Transformer) entrenada con LeRobot 0.4.4 para la tarea de apilado de vasos en simulación, dentro del proyecto de curso Physical AI 2026. El autor, `mega-chen`, la denomina Policy B y la presenta como la iteración posterior a la recolección de datos adicional que completó la cobertura de posiciones de objeto en el conjunto de datos v2.

El modelo resuelve una tarea de manipulación de un solo brazo (`HCIS-CupStacking-EvalAligned-SingleArm-v0`) mediante aprendizaje por imitación sobre 123 episodios (95.325 frames a 60 fps) de demostraciones generadas por una máquina de estados scriptada. Con aproximadamente 51,7 millones de parámetros, dos cámaras (front y wrist a 480×640) y un estado de 9 dimensiones, produce acciones de 8 dimensiones en bloques de 100 pasos.

Su relevancia es acotada: no es un modelo de lenguaje ni un modelo generalista, sino un checkpoint de investigación para evaluar el efecto de una recolección de datos dirigida (top-up) sobre el rendimiento de una política ACT. La ficha se centra en sus especificaciones técnicas y en sus limitaciones explícitas, ya que la model card no publica métricas de evaluación verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone visual ResNet18 |
| Parametros totales | 51.673.736 (~51,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de acción de chunk_size=100, n_action_steps=100 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (política robótica; el texto de tarea se ignora) |
| Licencia | other |
| Formato de pesos | safetensors (model.safetensors, más procesadores en safetensors y JSON) |

Detalles adicionales de configuración:

| Parametro | Valor |
|---|---|
| Dimensión del modelo | dim_model=512 |
| Cabezas de atención | n_heads=8 |
| Dimensión feedforward | dim_feedforward=3200 |
| Capas encoder / decoder | 4 / 1 |
| Dropout | 0,1 |
| VAE | habilitado, latent_dim=32, kl_weight=10,0 |
| Cámaras de entrada | 2 (front y wrist), 480×640×3 |
| Entrada de estado | observation.state, 9 dimensiones (7 articulaciones de brazo + 2 de pinza) |
| Salida | action, 8 dimensiones |
| Normalización | MEAN_STD para visión, estado y acción |
| Precisión | use_amp=false, use_peft=false |
| Checkpoint | 060000 (checkpoints/060000/pretrained_model) |
| Librería | lerobot 0.4.4 |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder con un backbone visual ResNet18 (pesos ImageNet1K_V1) que codifica dos vistas de cámara y un vector de estado de 9 dimensiones. El encoder tiene 4 capas y el decoder 1, con dim_model=512, 8 cabezas y dim_feedforward=3200. El modelo incluye un VAE con latent_dim=32 y kl_weight=10,0, y predice bloques de 100 acciones (chunk_size=100, n_action_steps=100), lo que reduce el error de acumulación típico de las políticas paso a paso.

El entrenamiento se realizó sobre el dataset `mega-chen/cup-stack-eval-v1` en su revisión v2 (123 episodios, 95.325 frames, 775 frames por episodio a 60 fps), que combina 117 episodios de v1 con 6 episodios de top-up dirigidos a cubrir una celda de pose de objeto no representada (blue_cup en x [8,95, 9,00] × y [6,48, 6,53]). El optimizador fue AdamW con learning rate 1e-5 (también en el backbone), weight decay 1e-4 y grad clip norm 10,0; batch size 8, 4 workers, semilla 1000. Se ejecutaron 60.000 pasos (aproximadamente 5,0 épocas), con save_freq=10000 y log_freq=100. La pérdida de entrenamiento pasó de 10,791 en el paso 100 a 0,038 al final (mínimo 0,036; 0,128 en 10k pasos y 0,057 en 30k). El tiempo de pared fue de 1:22:15, a unos 12,16 pasos por segundo. No se usó aumento de imagen ni W&B, y push_to_hub quedó desactivado.

## Capacidades

- Generación de acciones de manipulación de 8 dimensiones a partir de observaciones de estado y dos cámaras.
- Predicción en bloques de 100 acciones (action chunking), con 100 pasos de acción por chunk.
- Condicionamiento multimodal: estado propioceptivo de 9 dimensiones más imágenes front y wrist de 480×640.
- Ejecución de una tarea concreta de apilado de vasos en simulación, en el entorno `HCIS-CupStacking-EvalAligned-SingleArm-v0`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No tiene capacidades multilingües: el texto de tarea o instrucciones se ignora explícitamente.
- No dispone de modo de pensamiento, visión general, audio ni otras capacidades fuera de la política de manipulación.

## Casos de uso

- Evaluación comparativa de iteraciones de datos: el modelo sirve para medir el efecto de añadir 6 episodios de top-up (Policy B, dataset v2) frente a la línea base Policy A (dataset v1) en la misma tarea de apilado de vasos.
- Reproducción de experimentos de aprendizaje por imitación: con el checkpoint 060000 y la configuración de LeRobot 0.4.4 se puede replicar el entrenamiento de 60.000 pasos sobre el dataset v2 y verificar la curva de pérdida documentada.
- Estudio de cobertura de datos en robótica: el caso de la celda blue_cup con 0 episodios y su corrección a 6 episodios es un ejemplo concreto para analizar cómo la cobertura de pose afecta a una política ACT.
- Integración en el entorno de evaluación del curso: el modelo está pensado para ejecutarse en `HCIS-CupStacking-EvalAligned-SingleArm-v0` dentro del entorno de evaluación Physical AI 2026.
- Análisis de action chunking: permite estudiar el efecto de chunk_size=100 y n_action_steps=100 sobre la estabilidad de la política en tareas de manipulación de precisión.
- Docencia y formación en physical AI: como política de 51,7 M de parámetros con dos cámaras y estado de 9 dimensiones, es un ejemplo manejable para explicar arquitecturas ACT y su pipeline de preprocesado y postprocesado en LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados de evaluación se reportan en el informe del proyecto del curso y en el repositorio de GitHub enlazado, y que no se incluyen cifras de rendimiento no verificadas. El único dato cuantitativo de entrenamiento disponible es la evolución de la pérdida (10,791 en el paso 100; 0,128 en 10k; 0,057 en 30k; 0,038 final, mínimo 0,036) y el tiempo de pared de 1:22:15 a 12,16 pasos por segundo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 51,7 M de parámetros en safetensors y un repositorio de 0,2 GB, el peso del modelo es reducido, pero no se documenta el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. La model card no especifica GPU de entrenamiento ni de inferencia.
- Compatibilidad con GPU de consumo: no disponible; no se indica si cabe en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: LeRobot 0.4.4 (librería declarada), con los ficheros config.json, model.safetensors, policy_preprocessor.json, policy_postprocessor.json y train_config.json. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible para inferencia. Durante el entrenamiento se registraron 12,16 pasos por segundo con batch size 8, use_amp=false y use_peft=false.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / chunk | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mega-chen/cup-stack-act-v2-60k (Policy B) | 51.673.736 | chunk_size=100, n_action_steps=100 | cup-stack-eval-v1 v2, 123 episodios | other | Hugging Face, checkpoint 060000 |
| mega-chen/cup-stack-act-v1-60k (Policy A) | no disponible en la información proporcionada | no disponible | cup-stack-eval-v1 v1, 117 episodios | other | Hugging Face, revisión a1fea90a8c0f9207991fda65e684ac617adad8d2 |
| Otras políticas ACT de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con Policy A, la línea base previa al top-up de datos. No se proporcionan cifras de rendimiento de ninguna de las dos, por lo que la comparativa se limita a parámetros, configuración y tamaño del dataset.

## Limitaciones y advertencias

- Sesgos conocidos: entrenada con 123 demostraciones generadas por una máquina de estados scriptada, con una caja de posición de evaluación fija y un rango de iluminación fijo; el comportamiento queda sesgado a esas condiciones.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones erróneas fuera de la distribución de estados y poses vistas en entrenamiento.
- Limitaciones de contexto o idioma: el texto de tarea e instrucciones se ignora; la política se condiciona únicamente a estado y observaciones de cámara. No hay soporte multilingüe.
- Restricciones de licencia: licencia "other"; la model card no detalla términos de uso comercial, por lo que debe consultarse antes de cualquier uso fuera del proyecto del curso.
- Uso previsto restringido: solo simulación, tarea de apilado de vasos `HCIS-CupStacking-EvalAligned-SingleArm-v0`; no está destinada a despliegue en robots reales ni a tareas fuera de distribución.
- Caveat de producción: no se publican métricas de evaluación verificadas en la model card; cualquier decisión de uso debe basarse en el informe del proyecto y en el repositorio de GitHub.
- El dataset externo de comparación `etracs14/phyai26-cs` no está incluido en el repositorio ni en los datos de entrenamiento.
- El modelo tiene 13 descargas y 0 likes en el Hub, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mega-chen/cup-stack-act-v2-60k
- Policy A (línea base v1): https://huggingface.co/mega-chen/cup-stack-act-v1-60k
- Dataset de entrenamiento: https://huggingface.co/datasets/mega-chen/cup-stack-eval-v1
- Repositorio GitHub: https://github.com/MegaChenTW/PHYAI-final (rama b_B123015003)
- Dataset externo de comparación (no incluido): https://huggingface.co/datasets/etracs14/phyai26-cs
