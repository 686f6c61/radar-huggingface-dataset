# dronefreak/OpenSTL-human_mim_cos_ep50

## Resumen

OpenSTL MIM · Human3.6M (4 → 4 frames) es un checkpoint de predicción espacio-temporal de vídeo, no un modelo de lenguaje. Se trata de una reproducción no oficial del peso `human_mim_cos_ep50.pth` publicado en el release `human-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y presentado en el track Datasets and Benchmarks de NeurIPS 2023. El modelo implementa el método MIM (Memory In Memory), una arquitectura recurrente diseñada para forecasting de vídeo a partir de fotogramas observados.

El checkpoint toma 4 fotogramas de entrada de 3 canales y 256×256 píxeles y predice los 4 fotogramas siguientes de la misma resolución. Con 47,61 millones de parámetros y 1051 GFLOPs por inferencia, está pensado como referencia reproducible para comparar métodos de predicción espacio-temporal en el benchmark Human3.6M, no como modelo generativo de propósito general.

Su relevancia es acotada: sirve a investigadores que necesitan reproducir cifras del benchmark OpenSTL o partir de un baseline entrenado para tareas de forecasting de movimiento humano. La model card advierte explícitamente de que los datos de entrenamiento (Human3.6M) tienen su propia licencia académica que puede restringir usos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MIM (Memory In Memory), reimplementación en OpenSTL de un método recurrente para forecasting espacio-temporal |
| Parametros totales | 47.611.904 (47,61 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana fija de 4 fotogramas de entrada) |
| Tipos de cuantizacion | no disponible (checkpoint de investigación en precisión nativa; sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (modelo de vídeo, no lingüístico) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento con licencia propia |
| Formato de pesos | safetensors y PyTorch `.pth` |
| Entrada / salida | 4 × 3 × 256 × 256 → 4 × 3 × 256 × 256 |
| FLOPs por inferencia | 1051,0 |
| FPS medidos | 17 |
| Epocas de entrenamiento | 50, con schedule coseno |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

MIM es una arquitectura recurrente con módulos de memoria que modelan la evolución temporal de representaciones espaciales. La implementación incluida en OpenSTL sigue la formulación del método original y se entrena de forma supervisada sobre secuencias de vídeo: dado un bloque de 4 fotogramas, el modelo aprende a predecir los 4 siguientes minimizando el error de reconstrucción. El checkpoint se entrenó durante 50 épocas con un schedule de learning rate coseno sobre el dataset Human3.6M (Ionescu et al., TPAMI 2014), un corpus de captura de movimiento humano con vídeo multi-vista.

No se documenta en la información disponible el número exacto de tokens o clips vistos durante el entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o ajuste fino adicional (no procede en este tipo de modelo). El checkpoint es una copia bit a bit del `.pth` original: el mirror añade `model.safetensors` con el prefijo `module.` de DDP eliminado, un `config.json` con los hiperparámetros registrados en el log, un script de carga (`openstl_hub.py`) y el GIF de comparación cualitativa. La verificación realizada por el autor del mirror confirma round-trip bit-exacto, carga estricta y forward en CPU con OpenSTL v0.3.0.

## Capacidades

- Predicción de vídeo a corto plazo: genera 4 fotogramas futuros a partir de 4 observados, a resolución 256×256 y 3 canales RGB.
- Forecasting espacio-temporal de movimiento humano: entrenado específicamente sobre secuencias de Human3.6M.
- Reproducción de benchmark: permite recalcular las métricas publicadas (MSE, MAE, SSIM, PSNR, LPIPS) sobre el split de Human3.6M.
- Integración como baseline en pipelines de investigación de OpenSTL.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del vídeo.

## Casos de uso

- Reproducción de resultados del benchmark OpenSTL: cargar el checkpoint con `openstl_hub.py` y ejecutar `_predict` sobre el split de Human3.6M para verificar las cifras publicadas (MSE 112,1; SSIM 0,9829; PSNR 33,97).
- Baseline en comparativas de métodos de forecasting: usar MIM como referencia frente a variantes convolucionales, transformers o híbridas en experimentos de predicción espacio-temporal.
- Estudio de dinámica del movimiento humano: analizar cómo el modelo propaga posturas y articulaciones en secuencias cortas para investigar límites de los modelos recurrentes.
- Prototipado de sistemas de anticipación de pose: en entornos de investigación (rehabilitación, animación, análisis deportivo) donde se necesite predecir 4 fotogramas futuros de una secuencia capturada.
- Docencia y formación: ejemplo didáctico de pipeline completo de entrenamiento, evaluación y despliegue de un modelo de vídeo con OpenSTL.
- Verificación de infraestructura: al ser un modelo pequeño (47,6 M de parámetros, 0,4 GB), sirve para validar entornos de inferencia, scripts de carga y comparaciones numéricas antes de escalar a modelos mayores.
- Análisis de compresión de movimiento: estudiar la calidad de predicción a distintas tasas de compresión o resoluciones reduciendo los fotogramas de entrada.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos por el autor del mirror):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epoch | 47,6 M | 1051,0 | 17 | 112,1 | 1467,1 | 0,9829 | 33,97 | 0,03338 |

No se han publicado en la información disponible resultados comparativos con otros métodos del benchmark (PredRNN, SimVP, PhyDNet, etc.) ni desgloses por acción o por sujeto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un batch de 1 (47,6 M de parámetros más activaciones de 4 × 3 × 256 × 256); con batch mayor, el consumo crece de forma aproximadamente lineal.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente. Para entrenamiento o evaluación a gran escala, A100 o H100 aceleran el barrido de splits.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1650 en adelante) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con el script `openstl_hub.py` proporcionado; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo). Requiere `timm<=0.6.11` y OpenSTL v0.3.0.
- Latencia y throughput: 17 FPS medidos según la documentación de OpenSTL; la latencia por predicción de 4 fotogramas es del orden de decenas de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL MIM (este) | 47,6 M | 4 → 4 fotogramas, 256×256 | MSE 112,1; SSIM 0,9829 | Apache-2.0 (pesos) | Hugging Face (mirror no oficial) |
| Otros métodos OpenSTL (SimVP, PredRNN, PhyDNet) | no disponible en la información proporcionada | 4 → 4 fotogramas, 256×256 | no disponible | Apache-2.0 | Repo OpenSTL y mirrors |
| MIM original (paper de referencia) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos suficientes en la información proporcionada para establecer una comparativa numérica fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de investigación, no de producción: no es un modelo de lenguaje ni un generador de vídeo general; su uso está restringido a forecasting de 4 fotogramas sobre secuencias similares a Human3.6M.
- Licencia de los datos: Human3.6M se distribuye bajo licencia académica tras registro y sus términos pueden restringir usos comerciales de los modelos entrenados con él, aunque los pesos sean Apache-2.0.
- Mirror no oficial: no está afiliado ni respaldado por los autores de OpenSTL; el autor del mirror puede retirarlo a petición.
- Métricas no re-evaluadas: las cifras de la tabla provienen de la documentación de OpenSTL y no han sido re-medidas por el autor del mirror.
- Sesgos: al entrenarse solo con Human3.6M, el modelo puede no generalizar a otros dominios visuales, condiciones de iluminación, cámaras o tipos de movimiento distintos de los representados en el dataset.
- Riesgo de degradación: la predicción a 4 fotogramas puede acumular error en escenarios de movimiento rápido o no visto; no hay evaluación documentada fuera del benchmark.
- Sin soporte multilingüe ni de texto: no aplica para tareas de NLP.
- Sin cuantizaciones publicadas: no hay variantes GGUF, ONNX ni INT8 verificadas; el despliegue requiere PyTorch y las dependencias exactas de OpenSTL v0.3.0.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_mim_cos_ep50
- Repo del benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `human-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
