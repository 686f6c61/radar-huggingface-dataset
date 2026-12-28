# Donghyun99/COVE

## Resumen

COVE (acrónimo de la propuesta "Learning to Orchestrate Vision Foundation Models for Multi-Task Dense Prediction") es un modelo de visión por computador para predicción densa multitarea desarrollado por Donghyun Han, Yuseok Bae, Jung Uk Kim y Hyung-Il Kim, presentado en AAAI 2027. Su planteamiento consiste en mantener congelados tres modelos fundacionales de visión (SAM, DINOv2 y V-JEPA 2.1) y entrenar únicamente los módulos que componen y enrutan sus características, tarea a tarea y token a token.

El checkpoint publicado en Hugging Face (`pascal/`) resuelve de forma simultánea cinco tareas densas sobre imágenes de 512×512: segmentación semántica (21 clases), *human parsing* (7 clases), detección de saliencia, estimación de normales de superficie y detección de contornos. Los pesos entrenables del checkpoint ocupan 144,8 M de parámetros (0,6 GB en el repositorio), mientras que los expertos congelados se descargan por separado desde sus fuentes originales.

Es relevante porque propone una alternativa de bajo coste de entrenamiento al ajuste completo de modelos fundacionales de visión: en lugar de reentrenar cientos de millones de parámetros por tarea, aprende un mecanismo de orquestación ligero que reutiliza representaciones ya preentrenadas y las combina de forma específica para cada tarea. El modelo se publica con licencia MIT.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con orquestación de características de modelos fundacionales congelados (SAM, DINOv2, V-JEPA 2.1) y enrutado por tarea y por token |
| Parámetros totales | 144,8 M en los módulos entrenables del checkpoint `pascal/`; los expertos congelados (SAM, DINOv2, V-JEPA 2.1) no están incluidos y se suman aparte |
| Parámetros activos | No aplica (no es un modelo MoE clásico; el enrutado es por tarea y token sobre características de expertos congelados) |
| Longitud de contexto | No aplica (modelo de visión; entrada fija de 512×512 píxeles RGB) |
| Tipos de cuantización | No disponible (el checkpoint se distribuye en safetensors; la model card solo menciona entrenamiento e inferencia en bf16) |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje natural) |
| Licencia | MIT (código y pesos); los expertos congelados y el dataset de entrenamiento tienen sus propias licencias |
| Formato de pesos | `model.safetensors` (pesos EMA de los módulos entrenables) + `config.json` |

## Arquitectura y entrenamiento

COVE congela tres modelos fundacionales de visión —SAM, DINOv2 y V-JEPA 2.1— y entrena exclusivamente los módulos encargados de componer y enrutar sus características. El enrutado es específico por tarea y por token, de modo que cada predicción densa (segmentación semántica, *human parsing*, saliencia, normales de superficie y contornos) recibe una combinación distinta de las representaciones extraídas de los expertos. El checkpoint `pascal/` contiene los pesos EMA de esos módulos entrenables (144,8 M de parámetros).

El entrenamiento se realizó sobre PASCAL-Context con AdamW (learning rate 5e-4, weight decay 0,01), batch global de 32, un 10 % de *warmup* seguido de decaimiento coseno hasta 5e-6 en un calendario de 31.200 pasos, EMA de 0,9998, precisión bf16 y entradas de 512×512. La model card menciona un componente denominado Counterfactual Credit Assignment con κ = λ_cf = 0,5, que actúa como mecanismo de asignación de crédito entre tareas y expertos. El autor advierte explícitamente de que estos pesos se reentrenaron con el código publicado y no son el checkpoint exacto que respalda las tablas del artículo; la época se seleccionó por rendimiento multitarea agregado en el split de validación.

## Capacidades

- Segmentación semántica densa con 21 clases sobre imágenes de 512×512.
- *Human parsing* con 7 clases (descomposición de regiones del cuerpo y prendas).
- Predicción de mapas de saliencia como probabilidad por píxel.
- Estimación de normales de superficie como vectores unitarios por píxel.
- Detección de contornos (*boundary detection*) como probabilidad por píxel.
- Inferencia multitarea en una única pasada: un mismo forward devuelve las cinco salidas simultáneamente.
- Ejecución en bf16 con `torch.autocast` sobre GPU CUDA.
- Orquestación de tres expertos congelados (SAM, DINOv2, V-JEPA 2.1) sin necesidad de ajustarlos.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de texto; es un modelo exclusivamente visual.

## Casos de uso

- Segmentación semántica para anotación automática de datasets: el modelo devuelve un mapa de 21 clases sobre imágenes de 512×512, útil como preetiquetado en pipelines de curación de datos antes de una revisión humana.
- Análisis de personas en imagen para *retail* o moda: la salida de *human parsing* con 7 clases permite separar pelo, cara, brazos, piernas y prendas sin entrenar un modelo específico.
- Extracción de contornos para retoque y composición: el mapa de *boundary detection* sirve como máscara de bordes en herramientas de edición, volcado a máscara mediante `sigmoid()` sobre la salida.
- Reconstrucción y análisis geométrico básico: la estimación de normales de superficie proporciona orientación local por píxel, aplicable a preprocesado de escenas antes de un pipeline 3D o de *relighting*.
- Predicción de saliencia para tráfico visual y redes sociales: la probabilidad de saliencia por píxel permite priorizar regiones en miniaturas, *crops* inteligentes o evaluación de creatividades.
- Investigación en predicción densa multitarea: al mantener congelados los expertos y entrenar solo 144,8 M de parámetros, el modelo es una línea base accesible para comparar estrategias de orquestación de características con el código y los scripts de evaluación publicados.
- Evaluación reproductible en PASCAL-Context: el repositorio incluye `scripts/evaluate.sh` y una API en Python para cargar el checkpoint desde `hf://Donghyun99/COVE/pascal` y ejecutar inferencia sobre imágenes propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de métricas (mIoU, F-measure, RMSE de normales, etc.) y remite al PDF del artículo para las tablas del paper, advirtiendo además de que el checkpoint publicado no es exactamente el evaluado en dichas tablas.

## Requisitos de hardware

- El checkpoint entrenable ocupa 0,6 GB en safetensors (144,8 M de parámetros). A ellos hay que sumar la memoria de los tres expertos congelados (SAM, DINOv2 y V-JEPA 2.1), cuyos pesos no se incluyen en el repositorio y deben descargarse aparte; la model card no especifica su tamaño combinado ni la VRAM total resultante.
- La entrada es de 512×512 en bf16, lo que reduce el coste frente a resoluciones mayores.
- GPU recomendadas: no disponibles en la información proporcionada. El código de ejemplo usa `.cuda()` y `torch.autocast("cuda", dtype=torch.bfloat16)`, por lo que se asume una GPU NVIDIA con soporte bf16 (Ampere o posterior).
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar sin conocer la huella de memoria de los expertos congelados.
- Opciones de despliegue: el proyecto se distribuye como paquete Python con `uv` (`uv run python -m cove.predict`) y scripts `scripts/setup.sh` y `scripts/evaluate.sh`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de visión densa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| COVE (`Donghyun99/COVE`) | Orquestación de SAM + DINOv2 + V-JEPA 2.1 congelados, 5 tareas densas | 144,8 M entrenables (+ expertos congelados) | 512×512 | MIT (pesos y código) | Hugging Face + GitHub + paper AAAI 2027 |
| SAM (Segment Anything) | Segmentación promptable, experto congelado dentro de COVE | No disponible en la información | No disponible | No disponible en la información | Fuente original citada por COVE |
| DINOv2 | Características visuales autosupervisadas, experto congelado dentro de COVE | No disponible en la información | No disponible | No disponible en la información | Fuente original citada por COVE |
| V-JEPA 2.1 | Modelo fundacional predictivo en representación, experto congelado dentro de COVE | No disponible en la información | No disponible | No disponible en la información | Fuente original citada por COVE |

No se dispone de datos de rendimiento comparado entre COVE y estos modelos en la información proporcionada, ya que la model card no publica métricas.

## Limitaciones y advertencias

- El checkpoint publicado no es el que respalda las tablas del artículo: fue reentrenado con el código liberado y la época se eligió por rendimiento multitarea agregado en validación.
- Los expertos congelados (SAM, DINOv2, V-JEPA 2.1) no se incluyen en el repositorio y deben descargarse de sus fuentes originales; sus licencias y términos son independientes de la licencia MIT de COVE.
- El dataset de entrenamiento (PASCAL-Context) está sujeto a sus propios términos de uso, que pueden afectar a la explotación comercial en determinados contextos.
- Solo se publica un checkpoint para PASCAL-Context con cinco tareas y un número cerrado de clases (21 para segmentación semántica, 7 para *human parsing*); no hay checkpoints para otros dominios ni para ampliar el vocabulario de clases.
- La entrada está fijada a 512×512 píxeles RGB normalizados en [0, 1] mediante `val_transform`; usos a otras resoluciones requieren remuestreo.
- Al ser un modelo de visión densa no procesa lenguaje, no admite *prompts* textuales ni tool calling.
- La información disponible no detalla sesgos demográficos ni geográficos del modelo; al entrenarse sobre PASCAL-Context, hereda las limitaciones de cobertura y anotación de ese dataset.
- No hay métricas publicadas en la model card, por lo que la evaluación en producción debe hacerse con los scripts incluidos antes de asumir cualquier calidad.
- Riesgo de alucinación en el sentido habitual de modelos generativos de texto: no aplica; el riesgo aquí es de predicciones densas erróneas en regiones ambiguas o clases poco representadas.
- La VRAM total necesaria (módulos entrenables + tres expertos congelados) no está documentada, lo que dificulta planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/Donghyun99/COVE
- Código: https://github.com/DongHyun99/COVE
- Project page: https://donghyun99.github.io/COVE/
- Paper (PDF): https://github.com/DongHyun99/COVE/blob/main/assets/paper/COVE_AAAI2027.pdf
