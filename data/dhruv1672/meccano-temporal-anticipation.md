# dhruv1672/meccano-temporal-anticipation

## Resumen

MECCANO next-action anticipation heads es un conjunto de 120 cabezas de clasificación entrenadas sobre características congeladas de ResNet-50 (ImageNet) para predecir la siguiente acción en el dataset egocéntrico de ensamblaje industrial MECCANO. Lo desarrolla dhruv1672 en el marco de un proyecto de grupo de la asignatura DATA 255 (San José State University, otoño de 2026). El objetivo del trabajo no es desplegar un modelo de propósito general, sino responder empíricamente a una pregunta acotada: cuánta historia de vídeo ayuda a anticipar la acción siguiente.

Cada cabeza recibe características de 2048 dimensiones extraídas de fotogramas a 4 fps y predice cuál de las 61 acciones empieza τ segundos después del último fotograma observado. Se comparan tres variantes: una cabeza de un solo fotograma (sin historia), una LSTM sobre ventanas ordenadas de 0,5, 1, 2 y 4 segundos, y una LSTM sobre las mismas ventanas con los fotogramas barajados (control para medir si el orden temporal aporta información).

La relevancia es metodológica y reproducible: los 120 checkpoints se regeneraron mediante reentrenamiento determinista y solo se publican si sus probabilidades de validación (y de test en las ejecuciones principales) coinciden bit a bit con las predicciones registradas. Es un artefacto de investigación pequeño (1,4 GB), no un modelo listo para producción, y su licencia es de uso exclusivamente investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 congelado (extractor de características) + cabeza MLP o LSTM + clasificador lineal |
| Parametros totales | No disponible (el repo no reporta el recuento; la cabeza es pequeña: proyección 2048→512, LSTM de 512 y clasificador 512→61) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 2, 4, 8 y 16 fotogramas a 4 fps (0,5, 1, 2 y 4 s de historia) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo de visión; no procesa texto) |
| Licencia | research-use-meccano-derived (uso investigador; derivado de MECCANO, cuyos términos aplican) |
| Formato de pesos | safetensors (checkpoints), JSON (registros de ejecución), NPZ (probabilidades) |

## Arquitectura y entrenamiento

El pipeline es de dos etapas. Primero se extraen características con un torchvision `resnet50` `IMAGENET1K_V2` sin la capa `fc`, sobre fotogramas completos de 1920×1080 redimensionados a 400×224 sin recorte y con normalización ImageNet. Después, una cabeza ligera consume esas características de 2048 dimensiones: una proyección lineal 2048→512 con ReLU y dropout, seguida de una LSTM de 512 unidades (variante temporal) o directamente del último fotograma (variante single-frame), y un clasificador con dropout y capa lineal a 61 clases. Las características se estandarizan con media y desviación típica de 2048 dimensiones ajustadas sobre los vídeos de entrenamiento.

El entrenamiento usa AdamW con weight decay 0,01, label smoothing 0,1, batch de 128 y 30 épocas con una época de warm-up y decaimiento coseno, conservando la mejor época según el Top-5 recall por clase en validación. El single-frame usa lr 3e-4 y dropout 0,3; la LSTM usa lr 1e-3 y dropout 0,5. Se entrenó en una GPU Apple M5 (MPS) y los ajustes de hiperparámetros en CPU. El diseño experimental es el núcleo del trabajo: 12 ejecuciones single-frame, 48 LSTM ordenadas y 48 LSTM barajadas (4 horizontes × 4 ventanas × 3 semillas), más 12 ejecuciones de tuning solo en validación. La innovación destacable no es arquitectónica sino de verificación: reentrenamiento determinista y comprobación bit a bit de las probabilidades publicadas frente a las registradas.

## Capacidades

- Clasificación de próxima acción sobre vídeo egocéntrico: predice una de 61 clases de acción del dataset MECCANO.
- Anticipación temporal con horizonte configurable: τ de 0,25, 0,5, 1 y 2 segundos.
- Modelado de historia de vídeo corta: ventanas de 0,5 a 4 segundos a 4 fps.
- Control experimental de orden temporal: variantes ordenadas y barajadas para aislar el efecto de la secuencia.
- Salida de probabilidades por clase (float16 en los NPZ publicados), útil para análisis de calibración y ranking Top-5.
- No soporta tool calling, function calling, agentes, generación de texto, matemáticas ni capacidades multilingües.
- No incluye modo de razonamiento, visión general, audio ni procesamiento de lenguaje.

## Casos de uso

- Investigación en anticipación de acciones: reproducir el experimento de comparación entre single-frame y LSTM con los 120 checkpoints y el manifiesto de verificación, sin necesidad de reentrenar.
- Línea base para nuevos métodos: usar las cabezas publicadas como referencia cuantitativa (Top-5 recall por clase) al evaluar arquitecturas temporales más complejas sobre las mismas características de ResNet-50.
- Estudio del efecto de la ventana temporal: analizar `expA_window_pairs.csv` y `expB_order.csv` para determinar cuánta historia aporta señal en cada horizonte τ.
- Análisis de orden frente a contenido: comparar las 48 ejecuciones ordenadas con las 48 barajadas para cuantificar cuánto de la ganancia proviene de la secuencia y no de la mera agregación de fotogramas.
- Docencia y reproducibilidad: el paquete incluye `experiments.yaml`, `hparams.json`, curvas y predicciones, lo que lo hace adecuado como ejemplo de publicación reproducible en cursos de visión por computador.
- Prototipado de asistentes de ensamblaje en laboratorio: integrar la cabeza LSTM sobre un stream de fotogramas a 4 fps para anticipar el siguiente paso en una tarea de montaje, siempre dentro de un entorno de investigación y con validación adicional en el dominio objetivo.
- Auditoría de resultados publicados: usar `verification_manifest.json` para comprobar la correspondencia entre pesos y métricas reportadas antes de reutilizar cualquier checkpoint.

## Benchmarks y rendimiento

Resultados en test, Top-5 recall por clase (media de 3 semillas), según la model card:

| τ | Single frame | LSTM 0,5 s | LSTM 1 s | LSTM 2 s | LSTM 4 s |
|---|---|---|---|---|---|
| 0,25 s | 18,74 % | 18,80 % | 20,79 % | 20,20 % | 21,68 % |
| 0,5 s | 16,53 % | 17,19 % | 18,77 % | 17,47 % | 18,78 % |
| 1 s | 17,06 % | 16,35 % | 17,11 % | 17,05 % | 18,10 % |
| 2 s | 14,82 % | 15,38 % | 15,93 % | 16,40 % | 15,91 % |

La historia ordenada supera al single-frame en todos los horizontes, con la mayor diferencia en τ = 0,25 s. La entrada ordenada supera a la barajada en 13 de 16 condiciones. El single-frame tiene mayor accuracy a nivel de muestra porque es más fuerte en las acciones más frecuentes. El conjunto de test son siete vídeos y tres semillas, por lo que las diferencias deben tratarse como descriptivas y no como significativas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja para las cabezas (del orden de decenas de MB); el coste real está en el extractor ResNet-50, que requiere aproximadamente 100 MB de pesos y unos pocos GB de VRAM para lotes pequeños a 400×224.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el pipeline completo; los autores entrenaron en una GPU Apple M5 (MPS) y ejecutaron los ajustes en CPU.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para inferencia de la cabeza si las características ya están precalculadas.
- Opciones de despliegue: PyTorch con safetensors y huggingface_hub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto temporal | Métrica reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meccano-temporal-anticipation (este) | ResNet-50 congelado + MLP/LSTM | 0,5-4 s (2-16 fotogramas a 4 fps) | Top-5 recall por clase 14,82-21,68 % | Uso investigador | Hugging Face, 120 checkpoints |
| Línea base single-frame del mismo trabajo | ResNet-50 congelado + MLP | 1 fotograma | Top-5 recall por clase 14,82-18,74 % | Uso investigador | Incluida en el repo |
| LSTM con entrada barajada del mismo trabajo | ResNet-50 congelado + LSTM | 0,5-4 s, sin orden | Inferior a la ordenada en 13 de 16 condiciones | Uso investigador | Incluida en el repo |
| Otros métodos de anticipación sobre MECCANO | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento absoluto bajo: el mejor Top-5 recall por clase es del 21,68 %, insuficiente para uso operativo real.
- Evaluación muy reducida: siete vídeos de test y tres semillas; las comparaciones entre variantes son descriptivas y no permiten afirmar significación estadística.
- Dependencia del extractor: al usar características congeladas de ResNet-50 entrenado en ImageNet, el techo de rendimiento está acotado por la calidad de esas características en el dominio industrial egocéntrico.
- Dominio estrecho: solo 61 acciones del dataset MECCANO, en entorno de ensamblaje; no generaliza a otras tareas sin reentrenamiento.
- Licencia restrictiva: uso exclusivamente investigador; el dataset MECCANO no declara licencia explícita y sus términos aplican, con petición de citar el paper de Ragusa et al. (2023).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí hay riesgo de predicciones erróneas con alta confianza en acciones poco representadas.
- Sesgos: el single-frame favorece las acciones más frecuentes, lo que infla la accuracy a nivel de muestra frente al Top-5 por clase.
- Sin soporte de texto, tool calling ni agentes: no es un modelo de lenguaje y no debe presentarse como tal.
- Reproducibilidad dependiente del entorno: los pesos se validaron bit a bit contra predicciones registradas, pero cambios en la versión de torchvision o en el preprocesado pueden alterar los resultados.
- Fecha de creación inusual (2026-11-30): conviene verificar la vigencia y el estado del repositorio antes de depender de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dhruv1672/meccano-temporal-anticipation
- Dataset de características: https://huggingface.co/datasets/dhruv1672/meccano-resnet50-features
- Paper de MECCANO (Ragusa, Furnari, Farinella, 2023): https://doi.org/10.1016/j.cviu.2023.103764
- Repositorio torchvision (ResNet-50 IMAGENET1K_V2): https://github.com/pytorch/vision
- Documentación de safetensors: https://github.com/huggingface/safetensors
