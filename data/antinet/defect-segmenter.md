# Antinet/defect-segmenter

## Resumen

Antinet/defect-segmenter es un modelo de segmentacion de defectos superficiales en chapa de acero laminada en frio, desarrollado por Antinet. Se construye sobre el detector de superficies metalicas Antinet/metal-surface-detector y anade un cabezal ligero de 166.129 pesos (0,7 MB) que pinta la forma exacta de cada defecto detectado y calcula su area en pixeles. El modelo completo ocupa unos 82 MB y ejecuta inferencia sobre recortes de 400 x 128 pixeles.

El problema que resuelve es la inspeccion automatica de calidad en lineas de produccion de acero: identifica siete tipos de defecto (agujero de punzonado, mancha de aceite, inclusion, picadura, mancha macular, abolladura y marca lineal) y devuelve mascara, caja delimitadora, etiqueta, puntuacion y area. Su relevancia practica esta en el coste computacional: aproximadamente 0,03 segundos por imagen en un Apple M4, frente a los 0,3 segundos que requiere SAM 2.1 small ejecutado sobre las mismas cajas.

Es una primera version con rendimiento limitado: sobre 120 defectos marcados en 100 imagenes de test detecta 98 (alrededor del 82%), con una concordancia media de area de 0,847 medida como IoU. El autor la presenta como herramienta de apoyo a un inspector humano, no como sustituto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR v2 (detector congelado) mas cabezal de segmentacion propio |
| Parametros totales | 20.115.984 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 400 x 128 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un RT-DETR v2 de deteccion de objetos objeto sobre el que se ha congelado el detector base (Antinet/metal-surface-detector) y se ha entrenado un cabezal adicional de segmentacion de 166.129 pesos. El cabezal observa la imagen dentro de cada caja delimitadora propuesta por el detector, junto con las representaciones internas que el detector calcula en esa region, y produce la mascara del defecto. La inferencia requiere el script `defect_segmenter.py` del repositorio: con `transformers` en solitario solo se obtienen las cajas, no las mascaras.

El entrenamiento parte de las 2.936 tiras de entrenamiento del conjunto CR7-DET (Shengquan Jiang y Xiaoyu Wang, CC BY 4.0), que contiene cajas pero no mascaras. Las mascaras se generaron con SAM 2.1 small (Apache 2.0), que dibujo una forma en cada caja marcada; se descartaron las formas que cubrian menos del 3% o mas del 92% de su caja, quedando 3.836 mascaras. El cabezal se entreno durante 40 rondas, unas 7 minutos en un Apple M4. La regla aplicada para abolladuras agrupa una fila de abolladuras en una unica region, incluyendo el acero intermedio, y excluye el acero limpio entre dos filas.

## Capacidades

- Deteccion y segmentacion de siete clases de defecto en chapa de acero: agujero de punzonado, mancha de aceite, inclusion, picadura, mancha macular, abolladura y marca lineal.
- Devolucion por defecto de etiqueta, puntuacion, caja delimitadora, mascara binaria del mismo tamano que la imagen y area en pixeles.
- Conversion del area a milimetros cuadrados aplicando la escala de pixel calibrada en la linea de produccion.
- Procesamiento de imagenes de camara industrial recortadas en tiras de 400 x 128 pixeles.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Inspeccion en linea con apoyo humano: el modelo procesa las imagenes de camara de la linea de laminacion en frio y presenta al inspector las mascaras y areas, reduciendo el tiempo de revision manual. Es adecuado por su baja latencia (0,03 s por imagen en un Apple M4).
- Medicion automatica de area de defectos: al devolver el area en pixeles y conocida la escala fisica, permite calcular milimetros cuadrados de defecto por tira y registrar la evolucion por bobina.
- Clasificacion preliminar de defectos por tipo: las siete etiquetas permiten separar problemas de punzonado, lubricacion (mancha de aceite) o inclusiones, lo que orienta la accion correctiva en la linea.
- Prefiltrado de imagenes para revision: las detecciones con puntuacion baja o las tiras sin defecto pueden descartarse o reordenarse para priorizar la atencion humana.
- Integracion en pipelines de control de calidad: el script `defect_segmenter.py` expone una API Python sencilla que puede invocarse desde un servicio de inspeccion o un sistema de trazabilidad de calidad.
- Informes por bobina: el area acumulada por clase de defecto en una bobina permite generar informes de calidad y comparar entre coladas.
- Prototipado de inspeccion en nuevos productos: sirve como linea base rapida (82 MB de modelo) antes de invertir en anotacion y entrenamiento propio.

## Benchmarks y rendimiento

Evaluacion sobre 100 imagenes de test con 120 defectos marcados, repartidos de forma aproximadamente uniforme entre las siete clases. La concordancia es el area compartida dividida por el area de la union (IoU).

| Defecto | En test | Detectados | Concordancia al detectar | SAM 2.1 small, mismas cajas |
|---|---:|---:|---:|---:|
| Agujero de punzonado | 17 | 17 | 0,951 | 0,972 |
| Mancha de aceite | 17 | 13 | 0,940 | 0,985 |
| Inclusion | 18 | 12 | 0,826 | 0,853 |
| Picadura | 17 | 12 | 0,826 | 0,864 |
| Mancha macular | 17 | 16 | 0,811 | 0,849 |
| Abolladura | 17 | 17 | 0,790 | 0,897 |
| Marca lineal | 17 | 11 | 0,761 | 0,872 |
| **Total** | **120** | **98** | **0,847** | **0,902** |

- Intervalo de confianza al 95% para 0,847: 0,824 a 0,876.
- Si los 22 defectos no detectados cuentan como cero, la media es 0,692 (0,736 con SAM).
- Pintar la caja delimitadora completa daria 0,518, incluso con cajas perfectas.
- En la mitad de los defectos detectados, el area pintada queda dentro del 7% del area verificada.
- La deteccion base (761 imagenes, 991 defectos) se mide en la pagina del detector, que es la referencia mas fiable para evaluar el detector aislado.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa unos 82 MB en pesos (0,1 GB de repositorio); la memoria activa depende del tamano de las tiras de 400 x 128 y del uso de `torch`, no publicada. En la practica, cabe en cualquier GPU consumer.
- GPU recomendadas: no disponible; el autor valida en Apple M4 y permite `device="cuda"` o `device="mps"`.
- Cabe en GPU consumer: si, cualquier GPU con al menos unos cientos de MB libres.
- Opciones de despliegue: `transformers` mas `defect_segmenter.py` (requerido para las mascaras), `torch`, `torchvision`, `pillow`, `safetensors`, `huggingface_hub`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, propios de modelos de lenguaje.
- Latencia estimada: aproximadamente 0,03 s por imagen en Apple M4 incluyendo el detector; SAM 2.1 small sobre las mismas cajas tarda unos 0,3 s por imagen. Throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Concordancia media (IoU) | Licencia | Tamano | Latencia |
|---|---|---|---|---|---|---|
| Antinet/defect-segmenter | 20,1 M | 400 x 128 | 0,847 (0,692 contando fallos) | Apache 2.0 | 82 MB | ~0,03 s/imagen |
| Antinet/metal-surface-detector + SAM 2.1 small | no disponible | variable | 0,902 | Apache 2.0 | ~265 MB | ~0,3 s/imagen |
| SAM 2.1 small aislado | no disponible | variable | no aplica (requiere cajas) | Apache 2.0 | no disponible | similar al anterior |

La eleccion es un compromiso claro: si la precision de la forma importa mas que el tamano y la velocidad, el autor recomienda el detector con SAM 2.1 small; si importa la velocidad y el despliegue ligero, este modelo es aproximadamente diez veces mas rapido con un tercio del tamano.

## Limitaciones y advertencias

- Sesgos de dominio: todas las imagenes proceden de una sola empresa siderurgica; imagenes de una misma bobina pueden aparecer en entrenamiento y en test, por lo que se esperan puntuaciones mas bajas en bobinas nuevas. Es obligatorio validar con imagenes propias.
- Defectos no detectados por el detector no se pintan, y una caja erronea tambien se pinta.
- Las lineas finas suelen pintarse demasiado anchas, a veces incluyendo acero limpio adyacente.
- Las abolladuras son la clase menos consistente: SAM a veces rellena el acero entre dos filas y a veces no, y el modelo aprendio ambas conductas.
- La mascara se corta en el borde de la caja del detector aunque el defecto continue.
- No se midieron falsos positivos sobre acero limpio, porque todas las tiras del test contienen un defecto marcado.
- El conjunto de test favorece a SAM (y probablemente al modelo, entrenado con mascaras de SAM): las formas de referencia fueron dibujadas por SAM 2.1 y revisadas por una persona que corrigio 9 de 120, y algunas formas aceptadas siguen pareciendo demasiado anchas.
- Riesgo de alucinacion en el sentido de que cualquier defecto que el detector marque se segmenta con una forma, aunque la evidencia visual sea debil.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de licencia; el conjunto CR7-DET es CC BY 4.0 y requiere atribucion a sus autores.
- Caveat de produccion: el propio autor indica que el modelo omite cerca de 17 de cada 100 defectos marcados y no puede sustituir a un inspector humano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Antinet/defect-segmenter
- Modelo base: https://huggingface.co/Antinet/metal-surface-detector
- Dataset CR7-DET (Zenodo): https://doi.org/10.5281/zenodo.14264153
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- SAM 2.1 small: https://huggingface.co/facebook/sam2.1-hiera-small
