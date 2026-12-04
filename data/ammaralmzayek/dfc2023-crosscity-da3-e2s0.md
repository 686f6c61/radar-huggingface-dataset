# AmmarAlmzayek/dfc2023-crosscity-da3-e2s0

## Resumen

DFC2023-crosscity-da3-e2s0 es un modelo de estimación de altura de edificios a partir de una única imagen RGB de satélite. Predice un nDSM (modelo digital de superficie normalizado, es decir, altura sobre el terreno subyacente en metros por píxel). Lo desarrolla AmmarAlmzayek en el marco de un proyecto de curso (Advanced Computer Vision, American University of Sharjah, otoño de 2026) centrado en medir cómo se degradan los modelos de altura de edificios al trasladarlos a ciudades no vistas durante el entrenamiento.

Se construye sobre Depth Anything 3 Base (`depth-anything/DA3-BASE`), del que conserva el backbone ViT-B y la cabeza de profundidad DualDPT, afinados de extremo a extremo para regresar altura en metros. La cabeza se modifica: se elimina el codificador y decodificador de cámara y se sustituye la activación por una salida lineal multiplicada por 10 m. El modelo cuenta con 101.971.070 parámetros y procesa teselas de 512 px redimensionadas a 518 px.

Este checkpoint concreto es el modelo fuente E2, entrenado solo con seis ciudades de origen (Berlín, Copenhague, Portsmouth, Nueva Delhi, Sídney y São Luís) y evaluado en transferencia directa sobre cinco ciudades objetivo (Nueva York, Barcelona, Río de Janeiro, San Diego y Brasilia). Su relevancia es metodológica: documenta de forma cuantitativa el coste de la transferencia entre ciudades en teledetección, con una licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer ViT-B con cabeza de profundidad DualDPT (Depth Anything 3 Base), sin encoder/decoder de cámara |
| Parámetros totales | 101.971.070 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen 512×512 px redimensionada a 518 px) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB), librería PyTorch |

## Arquitectura y entrenamiento

El modelo parte de Depth Anything 3 Base y reutiliza su backbone ViT-B junto con la cabeza DualDPT, afinados de extremo a extremo para regresión de altura en metros. Se descartan el codificador y decodificador de cámara del modelo original. La activación final de la cabeza se reemplaza por una salida lineal multiplicada por 10 m, ya que tanto ReLU como softplus colapsaban a 0 m en las primeras fases del entrenamiento. Las teselas de 512 px se redimensionan a 518 px para la inferencia y se revierten posteriormente.

El entrenamiento usa la pérdida L1 sobre alturas en metros, optimizador AdamW con weight decay 1e-4, learning rate 5e-5 para la cabeza y 5e-6 para el backbone ViT (0,1 veces la tasa de la cabeza), 200 pasos de warmup seguidos de decaimiento coseno. Se ejecutan 5000 pasos con batch efectivo de 8 y precisión mixta fp16 (autocast con GradScaler). La aumentación consiste en volteos aleatorios y rotaciones de 90 grados. Se publica el último checkpoint (paso 5000) con semilla 0.

Los datos provienen de DFC2023 Track 2 (2023 IEEE GRSS Data Fusion Contest, release público): 955 teselas de entrenamiento más 86 de validación de origen (usadas solo para monitorización, nunca para seleccionar checkpoint). Las entradas son RGB de 512×512 px, con SuperView-1 a 0,5 m (940 teselas) y Gaofen-2 a 0,8 m nativo (15 teselas). Las etiquetas nDSM provienen de estéreo Gaofen-7 y WorldView a unos 2 m de resolución.

## Capacidades

- Regresión densa de altura de edificios (nDSM) en metros por píxel a partir de una sola imagen RGB de satélite.
- Estimación de profundidad monocular adaptada a escenas urbanas aéreas y de satélite.
- Transferencia entre ciudades sin reentrenamiento (evaluación cross-city), objeto central del proyecto.
- Procesamiento de teselas de 512×512 px con sensores de 0,5 m y 0,8 m (SuperView-1 y Gaofen-2).
- No soporta tool calling ni function calling.
- No dispone de modo agente ni razonamiento multi-paso.
- No tiene capacidades multilingües (es un modelo puramente visual).
- No incluye modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Evaluación de transferencia entre ciudades: sirve como modelo fuente E2 para medir la degradación (gamma) al aplicarse a ciudades no vistas, comparando el RMSE en píxeles y en contornos de edificio con un modelo entrenado localmente (E1).
- Baseline en estudios de adaptación de dominio: punto de partida reproducible para probar técnicas de domain adaptation sobre imágenes RGB de 0,5 m en el contexto de altura de edificios.
- Investigación en estimación de profundidad desde satélite: permite estudiar cómo un prior de profundidad preentrenado (Depth Anything 3) se comporta al regresar magnitudes físicas en metros.
- Docencia y proyectos académicos: ejemplo documentado de fine-tuning end-to-end de un modelo de profundidad para una tarea de regresión geoespecial, con receta y semilla publicadas.
- Análisis comparativo de arquitecturas: los resultados del proyecto comparan DA3 con DAV2 y UNet bajo una receta común, útil para estudiar el impacto del backbone frente a la cabeza.
- Reproducción de experimentos: el repositorio del proyecto (`results/e1e2/summary.md`) incluye medias de dos semillas y errores por bandas de altura, lo que facilita replicar y auditar los resultados.
- No debe usarse para decisiones de ingeniería, planificación o seguridad, según indica el autor.

## Benchmarks y rendimiento

Resultados de transferencia directa sobre la mitad de test de cada ciudad objetivo (buffer de 256 m respecto a la mitad de entrenamiento local). Predicciones recortadas a 0 m, sin test-time augmentation. E2 es este modelo (nunca vio la ciudad objetivo); E1 es la misma arquitectura y receta entrenada con la mitad local de la ciudad objetivo (semilla 0). gamma = E2 RMSE / E1 RMSE en píxeles. Bias > 30 m es la media de (predicción − altura real) sobre píxeles con altura real superior a 30 m.

| Ciudad objetivo | E2 RMSE px (m) | E2 RMSE bldg (m) | E1 RMSE px (m) | gamma | Bias > 30 m (m) |
|---|---|---|---|---|---|
| NewYork | 22,42 | 34,63 | 14,87 | 1,51 | −46,5 |
| Barcelona | 9,22 | 10,72 | 8,56 | 1,08 | −13,2 |
| Rio | 9,15 | 14,26 | 9,51 | 0,96 | −28,7 |
| SanDiego | 2,26 | 3,53 | 2,14 | 1,06 | n/a |
| Brasilia | 2,64 | 4,39 | 1,72 | 1,53 | n/a |

El gamma de Río es inferior a 1 porque sus dos mitades difieren y su conjunto de entrenamiento local es pequeño (36 teselas). Las mitades de test de San Diego y Brasilia no contienen píxeles por encima de 30 m. El autor indica además que el modelo es peor que DAV2 en todas las ciudades y ajustes, en torno al nivel de UNet, pese al backbone más reciente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 101,97 M de parámetros y fp16, el peso ocupa aproximadamente 0,2 GB, por lo que la inferencia en fp16 requiere un margen de VRAM bajo (del orden de 1-2 GB incluyendo activaciones para teselas de 518 px).
- GPU recomendadas: el autor ejecuta la inferencia en CUDA con autocast fp16; no especifica modelos concretos. Por tamaño, cabe en cualquier GPU consumer moderna (RTX 3060 en adelante) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: requiere el código del proyecto (`https://github.com/AmmarAlmzayek/cross-city-height-estimation`) y su entorno conda `height-da3` (paquete `depth-anything-3` instalado con `--no-deps`, más einops, omegaconf y addict). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFC2023-crosscity-da3-e2s0 (este) | 101,97 M | Imagen 512×512 px (→518 px) | E2 RMSE px entre 2,26 y 22,42 m según ciudad | Apache 2.0 | Hugging Face |
| Depth Anything 3 Base (DA3-BASE) | no disponible | Imagen | Modelo base de profundidad; el autor indica que este fine-tuning es peor que DAV2 | Apache 2.0 | Hugging Face |
| Depth Anything V2 (DAV2) | no disponible | Imagen | Mejor que este modelo en todas las ciudades y ajustes según el autor | no disponible | Hugging Face |
| UNet (baseline del proyecto) | no disponible | Imagen 512×512 px | Nivel comparable a este modelo según el autor | no disponible | no disponible |

El autor señala que la comparación con DAV2 no es limpia porque el cambio de salida (lineal ×10 m frente a ReLU de DAV2) difiere entre ambos.

## Limitaciones y advertencias

- Peor que DAV2 en todas las ciudades y ajustes, en torno al nivel de UNet, pese al backbone más reciente.
- Casi colapso en Nueva York: predicción media de aproximadamente 0,5 m.
- El bajo gamma en Barcelona se debe en parte a un modelo in-domain débil, no a una transferencia fuerte.
- Las salidas crudas pueden ser negativas; deben recortarse a 0 m, como se hizo al puntuar.
- Subestima los edificios altos, y más aún tras la transferencia (véase la columna de bias).
- Receta compartida sin ajuste por modelo: una sola receta para los cuatro modelos, sin early stopping, último checkpoint y una sola semilla. Los números son una comparación justa bajo su protocolo, no el mejor resultado de cada arquitectura.
- Entrenado con 955 teselas de seis ciudades y dos sensores; no probado con otros sensores, resoluciones o regiones.
- No usar para decisiones de ingeniería, planificación o seguridad.
- Uso previsto exclusivamente de investigación: evaluación cross-city y baseline para estudios de transferencia o adaptación de dominio.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones espacialmente erróneas en escenas fuera de distribución.
- La licencia Apache 2.0 cubre los pesos; los datos DFC2023 no se redistribuyen y quedan bajo sus propios términos (IEEE DataPort, doi:10.21227/mrnt-8w27).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmmarAlmzayek/dfc2023-crosscity-da3-e2s0
- Repositorio del proyecto: https://github.com/AmmarAlmzayek/cross-city-height-estimation
- Modelo base: https://huggingface.co/depth-anything/DA3-BASE
- Dataset DFC2023 (IEEE DataPort): doi:10.21227/mrnt-8w27
- Paper referenciado en los tags: arxiv:2511.10647 (https://arxiv.org/abs/2511.10647)
