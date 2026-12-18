# DreamStarPaint/AetherImage-V1

## Resumen

AetherImage-V1 es un experimento de investigacion en generacion condicional de imagenes desarrollado por DreamStarPaint. A diferencia de los enfoques dominantes basados en transformers o modelos de difusion, emplea una arquitectura fisica denominada Physical Matrix Neural Network (PMNN), en la que la imagen se codifica como un campo de osciladores de valores complejos que evoluciona mediante un nucleo fisico recurrente y se decodifica de vuelta a pixeles.

El modelo genera imagenes de 128x128 a partir de condiciones multimodales (texto, imagen o video) codificadas con EmbeddingGemma-2 en un espacio conjunto de 768 dimensiones. Con aproximadamente 23 millones de parametros en su configuracion de producto, esta disenado para ejecutarse en GPU de 4 GB, lo que lo situa en una categoria de investigacion de bajo coste computacional.

Su relevancia actual es limitada y de caracter exploratorio: el propio autor lo publica como una etapa temprana para recibir retroalimentacion sobre metodologia de evaluacion, estabilidad y teoria, no como un modelo listo para produccion. Los resultados publicados muestran que la generalizacion a condiciones no vistas es practicamente aleatoria (L3 de aproximadamente 0,6 %), por lo que debe considerarse una prueba de concepto de una ruta no-transformer para el modelado generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Physical Matrix Neural Network (PMNN): campo de osciladores complejos con 12 bloques DriftField, KuramotoSync, StandingWaveFFN y proceso OU |
| Parametros totales | ~23M (build de producto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch .pt) |
| Idiomas soportados | no disponible |
| Licencia | MIT (uso de investigacion y educativo) |
| Formato de pesos | PyTorch checkpoint (.pt): image_ckpt.pt (100 MB) e image_ckpt_best.pt (40 MB) |

## Arquitectura y entrenamiento

La arquitectura sustituye la atencion y la difusion por un nucleo fisico. Cada imagen se representa como un campo de osciladores complejos `z = a·e^{iθ}` por celda espacio-frecuencial, con una base de frecuencia rfft de 25 coeficientes por celda sobre una rejilla de 32x32 con parches de 4x4 (imagen de 128x128). El nucleo fisico aplica 12 bloques recurrentes que combinan DriftField, sincronizacion de Kuramoto (acoplamiento de fase que organiza la estructura espacial), StandingWaveFFN y un proceso de Ornstein-Uhlenbeck. La condicion multimodal se obtiene con EmbeddingGemma-2 (embedding conjunto de 768 dimensiones para texto, imagen y video; la ruta de audio esta inactiva) y se proyecta mediante CondInitPC (rango 128) a los estados iniciales de los osciladores. Una regularizacion termodinamica basada en energia libre evita el colapso del campo.

El entrenamiento utiliza perdidas en el dominio espectral (spectral_loss.py). No se dispone de datos sobre el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO. El propio autor reconoce que el modelo puede memorizar los materiales de entrenamiento (alta reconstruccion en el conjunto de train) pero no generaliza a condiciones no vistas. El repositorio incluye scripts de entrenamiento, inferencia, evaluacion de generalizacion y una metrica L3 de recuperacion por pool.

## Capacidades

- Generacion condicional de imagenes de 128x128 a partir de embeddings multimodales de texto, imagen o video.
- Codificacion y decodificacion de imagenes como campo de osciladores complejos (codec imagen <-> campo).
- Sensibilidad a la condicion a nivel de campo: el autor reporta un 100 % de sensibilidad en la via de condicionamiento.
- Generacion de estructura no trivial mediante el nucleo fisico.
- Inferencia en GPU de 4 GB.
- No dispone de tool calling, function calling, soporte de agentes, modo de razonamiento ni capacidades multilingues documentadas.
- La ruta de audio del codificador multimodal esta inactiva.

## Casos de uso

- Investigacion en arquitecturas generativas no-transformer: el modelo sirve como banco de pruebas para estudiar si un nucleo fisico con sincronizacion de Kuramoto puede aprender a mapear condiciones a imagenes, comparando curvas de escalado (23M / 59M / 109M / 200M) frente a baselines de difusion y VAE.
- Estudio de metodologia de evaluacion: la metrica L3 de recuperacion por pool y el oraculo lineal (techo de 4,89 %) permiten analizar si una condicion contiene informacion suficiente y donde esta el cuello de botella del modelo.
- Experimentos de regularizacion termodinamica: el termino de energia libre y la estabilidad de hiperparametros como `γ_shape` son objetos de estudio para entender el colapso de campos de osciladores.
- Prototipado academico de bajo coste: al ejecutarse en una GPU de 4 GB y con checkpoints de 40-100 MB, es adecuado para laboratorios con recursos limitados que quieran reproducir o extender el codigo.
- Analisis de sensibilidad a la condicion: la via CondInitPC (rango 128) y la sensibilidad del 100 % a nivel de campo permiten estudiar como se propaga la informacion de la condicion a traves de bloques fisicos.
- Educacion y formacion: el repositorio estructurado (codec, embedder, model, physics, train) y la licencia MIT lo hacen util como material didactico sobre modelado generativo alternativo.

## Benchmarks y rendimiento

| Metrica | Valor | Nota |
|---|---|---|
| Reconstruccion (conjunto de train) | alta | el modelo puede memorizar los materiales de entrenamiento |
| L3 en held-out (correspondencia semantica) | ~0,6 % | cercano a aleatorio; la generalizacion es la brecha principal |
| Techo del oraculo lineal (mismas condiciones) | 4,89 % | las condiciones contienen informacion suficiente; el cuello de botella esta en el modelo |
| Umbral de aceptacion futuro | L3 >= 4,9 %, PSNR >= 13,4 dB | actualmente por debajo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: funciona en GPU de 4 GB o superior (dato del autor).
- GPU recomendadas: cualquier NVIDIA con 4 GB o mas; no se especifican modelos concretos.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM.
- Opciones de despliegue: inferencia via script propio (`scripts/infer.py`) con PyTorch 2.5+ y CUDA 12.1; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Entorno: Python 3.12, PyTorch 2.5+, transformers, scipy, Pillow.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de difusion o VAE en la informacion disponible; el autor las incluye como trabajo futuro en su hoja de ruta (benchmarks industriales frente a baselines de difusion y VAE).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AetherImage-V1 | ~23M | no disponible | L3 held-out ~0,6 % | MIT | Hugging Face |
| Baselines de difusion / VAE | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No generaliza: el L3 en materiales held-out es cercano a aleatorio (~0,6 %); la salida se parece a un "promedio" de los materiales de entrenamiento en lugar de a la condicion solicitada.
- Sesgos conocidos: no documentados, pero el modelo puede memorizar el conjunto de entrenamiento, lo que implica riesgo de reproduccion de contenidos de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero la generacion no refleja la condicion solicitada.
- Fondo no resuelto: las regiones transparentes no se llevan a cero (background zeroing pendiente).
- Estabilidad en ejecuciones largas: hiperparametros como `γ_shape` deben recalibrarse segun la longitud del entrenamiento.
- Codigo de investigacion: rutas hard-coded y constantes experimentales; el repositorio prioriza la exploracion sobre el pulido.
- Restricciones de licencia: MIT, uso de investigacion y educativo; el autor indica explicitamente que no es para produccion.
- Estado del proyecto: etapa temprana, compartido para recibir feedback; no esperar calidad de generacion de nivel produccion.

## Enlaces

- Hugging Face: https://huggingface.co/DreamStarPaint/AetherImage-V1
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
