# abhijay/LAR-IQA

## Resumen

LAR-IQA (Lightweight, Accurate, and Robust No-Reference Image Quality Assessment) es un modelo de evaluacion de la calidad de imagen sin referencia (no-reference IQA) presentado en el ECCV 2024 AIM Workshop. Lo desarrollan Nasim Jamshidi Avanaki, Abhijay Ghildyal, Nabajeet Barman y Saman Zadtootaghaj, y la ficha corresponde a la reproduccion de los pesos oficiales publicada por el usuario abhijay en Hugging Face.

El modelo resuelve el problema de estimar la calidad perceptual de una imagen sin disponer de una version de referencia de alta calidad, un escenario habitual en pipelines de compresion, transmision y control de calidad automatico. Su propuesta se centra en un diseno ligero y robusto, con dos variantes de cabeza de prediccion: una basada en una red KAN (*Kolmogorov-Arnold Network*) y otra basada en un perceptron multicapa (MLP).

La relevancia actual de esta publicacion es su integracion directa con la libreria `pyiqa` de IQA-PyTorch mediante las metricas `lar_iqa` y `lar_iqa-mlp`. El repositorio ocupa 0,2 GB y los ficheros son identicos byte a byte a los checkpoints oficiales del articulo, lo que facilita la reproducibilidad de los resultados publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo de evaluacion de calidad perceptual sin referencia; dos variantes de cabeza: KAN y MLP) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada por imagen) |
| Tipos de cuantizacion | No disponible (pesos en precision de entrenamiento `.pth`) |
| Idiomas soportados | No aplica (entrada de imagen; sin componente textual) |
| Licencia | `other` / `see-model-card`; el codigo es MIT, los pesos quedan fuera del MIT |
| Formato de pesos | `.pth` (PyTorch) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura concreta: no se indica el backbone visual, el numero de parametros ni la composicion exacta del dataset de entrenamiento. Lo unico documentado es que existen dos variantes con cabezas de prediccion distintas, KAN y MLP, cuyos checkpoints oficiales son `AIM_Training_2branche_KAN-Head.pt` y `AIM_Training_2branche_MLP-Head.pt`, respectivamente. El nombre de los ficheros sugiere una estructura de dos ramas (*two-branch*).

Los pesos publicados son identicos byte a byte a los checkpoints oficiales; el sufijo del nombre de fichero (`70c243d7`, `68116e2d`) corresponde al inicio del hash SHA-256. No hay informacion disponible sobre el numero de tokens equivalentes, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Evaluacion de calidad de imagen sin referencia (*no-reference*): estima una puntuacion de calidad perceptual a partir de una unica imagen.
- Dos variantes de prediccion seleccionables via `pyiqa`: `lar_iqa` (cabeza KAN) y `lar_iqa-mlp` (cabeza MLP); en ambas una puntuacion mayor indica mejor calidad.
- Integracion nativa con la libreria `pyiqa` de IQA-PyTorch: `pyiqa.create_metric('lar_iqa')`.
- Uso en modo inferencia sobre ficheros de imagen individuales.
- No hay capacidades de generacion de texto, razonamiento, codigo, math, tool calling, agentes, vision generativa, audio ni modo de razonamiento (*thinking*), ya que es un modelo regresivo de vision para prediccion de un escalar.
- Capacidades multilingues: no aplica.

## Casos de uso

- Control de calidad automatico en pipelines de compresion de video: el modelo puntua fotogramas decodificados y detecta degradaciones por artefactos de compresion, sin necesidad de disponer del original.
- Validacion de calidad en plataformas de subida de contenido (UGC): filtrar o priorizar imagenes borrosas o con artefactos antes de su publicacion o moderacion.
- Monitorizacion de pipelines de transmision en tiempo real: evaluar periodicamente la calidad percibida en el receptor (por ejemplo, en servicios de videollamada o streaming) sin la referencia.
- Metrica de evaluacion en investigacion sobre restauracion, superresolucion o denoising: comparar salidas de distintos metodos proponiendo un unico numero por imagen, con dos variantes de cabeza para contrastar sensibilidad.
- Seleccion de umbral de calidad en sistemas de fotografia computacional: descartar capturas con ruido o desenfoque mediante un umbral sobre la puntuacion.
- Benchmark interno de modelos de compresion o generacion de imagen: usar LAR-IQA como metrica objetiva adicional en pruebas de regresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo es ligero segun su nombre y el repositorio ocupa 0,2 GB, pero no se detalla el backbone ni la memoria necesaria.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no confirmado en la informacion facilitada.
- Opciones de despliegue: inferencia mediante Python y la libreria `pyiqa` de IQA-PyTorch (`pyiqa.create_metric('lar_iqa')`); no hay soporte documentado para llama.cpp, Ollama, vLLM ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no incluye tablas comparativas con otros modelos de IQA sin referencia ni datos cuantitativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica en sentido textual; el riesgo es una puntuacion de calidad sesgada o sesgada por el dominio del dataset de entrenamiento, cuyos detalles no se detallan aqui.
- Limitaciones de contexto o idioma: no aplica texto; al ser un modelo de vision, la calidad estimada depende de la distribucion de imagenes vista en entrenamiento.
- Restricciones de licencia: el codigo de LAR-IQA es MIT, pero los pesos preentrenados quedan fuera del alcance del MIT. La licencia de los pesos depende en parte de los terminos de los datasets de entrenamiento y los autores no conceden permiso general para uso comercial. Antes de uso comercial es necesario revisar los terminos de los datasets y obtener los permisos correspondientes.
- Caveats para produccion: verificar el checkpoint y la version de `pyiqa`; los ficheros son idénticos a los checkpoints oficiales, cuyo sufijo es el inicio del hash SHA-256. No hay garantia de soporte activo ni datos de robustez fuera de los experimentos publicados en el articulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhijay/LAR-IQA
- Articulo (arXiv): https://arxiv.org/abs/2408.17057
- Codigo oficial: https://github.com/nasimjamshidi/LAR-IQA
- Licencia del proyecto: https://github.com/nasimjamshidi/LAR-IQA#license
- IQA-PyTorch (pyiqa): https://github.com/chaofengc/IQA-PyTorch
