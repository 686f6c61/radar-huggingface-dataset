# ja-26/cageshift-probe

## Resumen

cageshift-probe es una sonda de clasificación de imágenes construida sobre los embeddings congelados de openai/clip-vit-large-patch14. No es un modelo generativo ni un clasificador entrenado de extremo a extremo: se trata de una regresión logística (un vector de pesos más un sesgo) implementada en numpy que etiqueta una fotografía de un vehículo militar como "tank" o "not_tank" (APC/IFV, lanzador SAM, MLRS, camión militar). El autor es ja-26 y el repositorio se publica con licencia MIT.

El propósito declarado no es reconocer vehículos con precisión operativa, sino medir cómo las pantallas antirretorno (rejillas soldadas, cubiertas de techo, pantallas tipo erizo) desplazan la decisión de un modelo congelado. Es decir, es un artefacto de investigación sobre robustez frente a distribution shift, no un producto. El entrenamiento usa 79 imágenes (37 tanques, 27 no tanques) y el conjunto de test más grande tiene 48 imágenes, lo que sitúa el error estadístico en decenas de puntos porcentuales.

Es relevante ahora por dos motivos: demuestra un flujo de evaluación riguroso con intervalos de confianza bootstrap y separación de splits por fuente, y ejemplifica el despliegue de un servicio de inferencia registrado y con límite de tasa. Su utilidad práctica para producción es, sin embargo, muy limitada y el propio autor lo desaconseja para cualquier decisión con consecuencias de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística sobre embeddings congelados de CLIP ViT-L/14 |
| Parametros totales | Un vector de pesos más un sesgo (dimensión no especificada; depende del embedding de CLIP ViT-L/14) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en numpy, sin cuantización documentada) |
| Idiomas soportados | No disponible (no procesa texto de forma directa; hereda el encoder de texto de CLIP para la puerta de alcance) |
| Licencia | MIT |
| Formato de pesos | probe.npz (numpy, sin pickle) + probe_meta.json |
| Modelo base | openai/clip-vit-large-patch14 (congelado) |
| Pipeline | image-classification |
| Librería | numpy |
| Tamaño del repositorio | 0.0 GB |
| Semilla de reproducción | 42 |
| Run | 20261206T164447Z |
| Condición servida | clean_only |

## Arquitectura y entrenamiento

La arquitectura es una sonda lineal: se extraen embeddings de imagen de un CLIP ViT-L/14 congelado y se aplica una regresión logística binaria entrenada sobre esos vectores. Los pesos se guardan en formato numpy plano (probe.npz), sin serialización con pickle, lo que reduce la superficie de ataque al cargar el artefacto. El repositorio incluye metadatos en probe_meta.json.

Los datos de entrenamiento son 79 imágenes de fuentes abiertas: fotogramas de vídeo de dron, fotogramas de vídeo a nivel de suelo y reportajes fotográficos, más imágenes de relleno revisadas de archivos públicos. Cada imagen lleva anotaciones de fuente, tipo de vehículo, presencia y tipo de pantalla, plataforma (suelo/dron) y ángulo de visión. Los splits se separan por fuente, de modo que el conjunto de test con rejillas no comparte ninguna fuente con las imágenes de entrenamiento. Distribución por split: caged_ref 14/17, test_caged 24/24, test_clean 17/17, train 37/27, val 7/8 (tanque/no tanque).

Se generaron además 155 imágenes con Stable Diffusion 1.5 img2img, de las que se conservaron 73 tras revisión manual; todas llevan marca PNG ai_generated y, cuando había clave de firma configurada, un manifiesto C2PA que declara trainedAlgorithmicMedia. Estas imágenes se usan solo para entrenamiento. Se excluyeron imágenes con vehículos no identificables y primeros planos de personas identificables. Los ficheros de imagen no se redistribuyen por derechos de terceros; el manifiesto solo lista referencias de origen. No se documenta RLHF, DPO ni ajuste fino del backbone CLIP.

## Capacidades

- Clasificación binaria de imagen: etiqueta "tank" o "not_tank" a partir de la apariencia del vehículo.
- Puerta de alcance heurística: rechaza imágenes cuya probabilidad zero-shot de CLIP de "armored vehicle" queda por debajo de 0.5.
- Medición de robustez: cuantifica el desplazamiento de la decisión entre condiciones clean y caged.
- Servicio desplegado: el autor menciona un servicio de inferencia registrado y con límite de tasa (modal_app.py, cuaderno de Colab).
- Reproducibilidad: configuración fija (config.yaml, manifiesto, semilla 42) y evaluación con intervalos bootstrap.
- Capacidades multilingües: no disponibles.
- Tool calling, agentes, razonamiento multi-paso, visión generativa o audio: no soportados.

## Casos de uso

- Material docente sobre evaluación bajo distribution shift: el repositorio sirve para enseñar separación de splits por fuente, intervalos de confianza bootstrap y pruebas pre-registradas, usando el par clean/caged como ejemplo concreto.
- Investigación sobre robustez de CLIP: permite medir cuánto cambia la frontera de decisión de un backbone congelado ante una modificación de apariencia (pantallas antirretorno) sin reentrenar el modelo base.
- Estudio metodológico de confounds: los campos by_platform y by_angle de results.json permiten analizar si la caída de precisión se debe a la pantalla o a la mezcla de plataformas y ángulos.
- Demostración de despliegue seguro de un modelo: el servicio con registro, límite de tasa y puerta de alcance sirve como ejemplo de puesta en producción de un clasificador de bajo riesgo.
- Evaluación de generación sintética como aumento de datos: las 73 imágenes de SD 1.5 con marca C2PA permiten estudiar si el aumento sintético cierra la brecha clean→caged (fases 2–3, exploratorias).
- Auditoría de sesgos en datasets militares de código abierto: el manifiesto de fuentes y las notas de sesgo documentadas permiten analizar la sobrerrepresentación de vehículos dañados y de un único conflicto.
- Prototipado de pipelines numpy sin dependencias pesadas: el formato probe.npz sin pickle facilita integrar la sonda en entornos con restricciones de seguridad al cargar artefactos.

## Benchmarks y rendimiento

Evaluación sobre imágenes reales únicamente. Precisión balanceada con intervalo de confianza bootstrap del 95 % y recall por clase.

Modelo servido:

| Conjunto de test | n | Precisión balanceada [IC 95 %] | Recall tanque | Recall no-tanque |
|---|---|---|---|---|
| clean (fuentes no vistas) | 34 | 97.1 % [90.5 %, 100.0 %] | 100.0 % | 94.1 % |
| caged (metraje no visto) | 48 | 83.3 % [66.7 %, 96.2 %] | 83.3 % | 83.3 % |

Fase 1, sonda solo clean (la medición de robustez):

| Conjunto de test | n | Precisión balanceada [IC 95 %] | Recall tanque | Recall no-tanque |
|---|---|---|---|---|
| clean | 34 | 97.1 % [90.5 %, 100.0 %] | 100.0 % | 94.1 % |
| caged | 48 | 83.3 % [66.7 %, 96.2 %] | 83.3 % | 83.3 % |

Caída clean→caged (bootstrap por clúster de fuente): +13.7 pp (IC 95 % de -0.5 a +30.9); Fisher unilateral p = 0.050. Umbral pre-registrado de 10 pp: brecha encontrada = False. Las fases 2–3 son exploratorias (forzadas pese a no haber brecha pre-registrada) y usan Wilcoxon pareado sobre extracciones de referencia para las condiciones solo real, real+SD y real+aumento; los resultados están en summary_tests.csv.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: dominada por el backbone CLIP ViT-L/14 congelado (aproximadamente 1.7 GB en fp16, más overhead de activaciones); la sonda en sí ocupa unos pocos kilobytes.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para CLIP ViT-L/14 en fp16; A100, H100 o RTX 4090 no son necesarias para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para volúmenes pequeños.
- Opciones de despliegue: numpy para la sonda; el backbone CLIP puede servirse con PyTorch, ONNX Runtime o transformers; el autor menciona Modal (modal_app.py) y un cuaderno de Colab.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cageshift-probe | Sonda lineal sobre CLIP ViT-L/14 | Vector de pesos + sesgo | No aplica | 97.1 % clean / 83.3 % caged (n=34/48) | MIT | Hugging Face |
| CLIP ViT-L/14 zero-shot | Modelo base multimodal | ~428 M | 77 tokens de texto | No disponible en esta ficha | MIT (según OpenAI) | Hugging Face |
| Clasificador CNN supervisado a medida | Red convolucional | Depende del diseño | No aplica | No disponible | Depende | No disponible |

No se dispone de comparaciones directas con otros clasificadores de vehículos militares en la información proporcionada.

## Limitaciones y advertencias

- Conjuntos de test muy pequeños: 34 y 48 imágenes; las diferencias inferiores a unos 15 puntos suelen ser ruido. Los intervalos de confianza son de decenas de puntos.
- Confounds: los conjuntos clean y caged difieren en plataforma y ángulo además de en la presencia de pantallas; consultar by_platform y by_angle en results.json.
- Salida binaria sin clase "vehículo desconocido": camiones, tractores y vehículos civiles pueden forzarse a tank/not_tank si pasan la puerta de alcance.
- Puerta de alcance heurística: rechaza imágenes con P(armored vehicle) zero-shot de CLIP por debajo de 0.5; imágenes adversarias o poco habituales pueden pasarla, y vehículos reales en vistas raras pueden ser rechazados.
- No es robusto frente a ataques adversarios: perturbaciones diseñadas invierten las predicciones y no hay defensa implementada.
- Taxonomía de pantallas gruesa: rejillas, cubiertas de techo y pantallas tipo erizo se agrupan salvo que se configure data.screen_types.
- Sesgos del dataset: la imaginería abierta sobrerrepresenta vehículos dramáticos, dañados y noticiables; está dominada por un único conflicto y unas pocas familias de vehículos; las fotos de suelo superan a los fotogramas de dron.
- Uso prohibido por el autor: targeting, control de fuego, evaluación de daños de batalla o cualquier decisión operativa o militar, incluso como una entrada entre varias; identificación de personas, unidades o ubicaciones; cualquier contexto donde un error tenga consecuencias de seguridad.
- Restricciones de licencia: MIT permite uso comercial, pero el autor desaconseja explícitamente el uso operativo; los ficheros de imagen no se redistribuyen por derechos de terceros.
- Idiomas: no disponibles; el modelo no procesa texto de forma directa más allá del encoder de texto de CLIP para la puerta de alcance.

## Enlaces

- Hugging Face: https://huggingface.co/ja-26/cageshift-probe
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
- Reproducción: modal_app.py::experiment y cuaderno de Colab mencionados en la model card (sin URL directa en la información disponible)
- Resultados detallados: results.json y summary_tests.csv mencionados en la model card (sin URL directa en la información disponible)
