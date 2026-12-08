# fastforks/sam2-1-hiera-small-fp16

## Resumen

`fastforks/sam2-1-hiera-small-fp16` es una conversion a float16 del checkpoint oficial SAM 2.1 Hiera Small de Meta (Segment Anything Model 2), publicada por el proyecto fastforks. No es un modelo nuevo ni ha sido reentrenado: se trata del mismo conjunto de pesos de segmentacion promptable, redistribuido en formato safetensors y con la mayoria de sus tensores almacenados en precision de 16 bits para reducir el espacio en disco y el uso de memoria en inferencia. El modelo original pesa 184,4 MB en float32; esta version ocupa 134,9 MB.

SAM 2.1 es la version revisada del modelo de segmentacion de video e imagen de Meta AI, presentada en 2024. Su arquitectura combina un codificador de imagen Hiera (transformer jerarquico) con un codificador de memoria y un decodificador de mascaras ligero, lo que permite segmentar objetos en imagenes y propagar esas mascaras a lo largo de secuencias de video mediante prompts (puntos, cajas o mascaras). La variante Small es el escalon mas bajo de la familia, pensada para entornos con recursos limitados.

La relevancia de esta ficha radica en que el artefacto es una cuantizacion selectiva: 63 de los 519 tensores flotantes se mantienen en float32 porque float16 alteraria sus valores (estadisticas de normalizacion, embeddings, tensores 0-d/1-d y modulos criticos del neck, el patch embed, el memory encoder y los codificadores de prompt y mascara). El autor verifica que, cargado en CUDA, el resultado es byte-identico al que produciria el original casteado a float16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con codificador de imagen Hiera (transformer jerarquico), memory encoder y mask decoder promptable |
| Parametros totales | no disponible (peso del checkpoint: 134,9 MB en float16; 184,4 MB el original float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | float16 selectivo (63 de 519 tensores flotantes en float16; el resto en float32) |
| Idiomas soportados | no disponible (tarea de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (plano, float16/float32 mixto) |

## Arquitectura y entrenamiento

El modelo subyacente es SAM 2.1 Hiera Small de Meta. La arquitectura consta de un image encoder basado en Hiera, un transformer jerarquico con atencion por ventanas y bloques de distinta resolucion que extrae caracteristicas multiescala; un memory encoder que condensa las caracteristicas de frames anteriores para mantener la identidad de los objetos a lo largo del video; y un mask decoder ligero que, a partir de prompts (puntos, cajas, mascaras), produce las mascaras de segmentacion y las puntuaciones de confianza. La variante Small es la de menor capacidad de la familia y esta disenada para inferencia en tiempo real en hardware modesto.

Esta publicacion concreta no incluye entrenamiento ni ajuste fino: es una conversion determinista del checkpoint oficial `sam2.1_hiera_small.pt`. El proceso lee el pickle original con `torch.load(weights_only=True)`, lo aplana a safetensors en float32 y aplica una conversion a float16 con una lista explicita de prefijos que se conservan en float32 para no degradar la precision. El autor valida el resultado contra la salida de referencia (test golden) en una RTX 5060 Ti con torch 2.14.1+cu130, comprobando que los tensores cargados son byte-identicos a los del original casteado a float16.

## Capacidades

- Segmentacion promptable de imagenes: genera mascaras a partir de puntos positivos o negativos, cajas delimitadoras o mascaras de entrada.
- Segmentacion y propagacion en video: mantiene la identidad de los objetos entre frames usando el memory encoder.
- Segmentacion de multiples objetos simultaneamente dentro de una misma imagen o secuencia.
- Prediccion de puntuaciones de confianza (IoU) por mascara.
- Segmentacion zero-shot sin ajuste fino especifico por dominio.
- Capacidad de refinar mascaras mediante prompts iterativos.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision multimodal descriptiva, tool calling ni capacidades multilingues: es exclusivamente un modelo de segmentacion.

## Casos de uso

- Edicion de imagen asistida por prompt: el modelo permite seleccionar objetos con un clic o una caja y devolver una mascara precisa para recortes, sustitucion de fondos o retoque, aprovechando su capacidad zero-shot sin entrenamiento por dominio.
- Rotoscopia y postproduccion de video: la propagacion de mascaras a traves de frames con el memory encoder reduce el trabajo manual de aislar sujetos en secuencias, un caso tipico en efectos visuales.
- Anonimizacion de personas en videos de vigilancia o datasets: segmentar caras y cuerpos frame a frame permite aplicar desenfoque selectivo antes de publicar material audiovisual.
- Analisis medico o biologico asistido: segmentacion de celulas, organos o regiones de interes en imagenes, con la ventaja de que el modelo Small cabe en GPU de consumo y puede ejecutarse en estaciones de trabajo locales.
- Vision por computador en robotica: segmentar objetos sobre los que actuar a partir de prompts de caja o punto, integrable en pipelines de percepcion de baja latencia gracias al tamano reducido del modelo.
- Etiquetado semiautomatico de datasets: generar mascaras preliminares que un humano revisa, acelerando la creacion de ground truth para entrenar modelos de segmentacion supervisados.
- Agricultura de precision o inspeccion industrial: aislar plantas, defectos o componentes en imagenes capturadas por drones o camaras fijas, con despliegue en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una tabla de verificacion numerica frente a la salida de referencia del original:

| Modo | Este archivo: error medio / maximo | Original: error medio / maximo | Resultado |
|---|---|---|---|
| portable | pred_masks: 0,004703 / 0,01499 (limite 0,017 / 0,051); box_iou_scores: 0,002759 / 0,002759 (limite 0,0083 / 0,0083); box_pred_masks: 0,001119 / 0,003154 (limite 0,0039 / 0,013); iou_scores: 0,007948 / 0,02273 (limite 0,038 / 0,083); samurai_box_object_score_logits: 0,003017 / 0,006842 (limite 0,0047 / 0,011); samurai_box_pred_masks: 0,01731 / 0,1 | no disponible en el extracto | pasa el test golden |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 134,9 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos 1-2 GB de VRAM libre, dependiendo de la resolucion de imagen y del numero de objetos.
- GPU recomendadas: cualquier GPU CUDA moderna; el autor verifico la conversion en una NVIDIA GeForce RTX 5060 Ti. Para video de alta resolucion o muchos objetos conviene una GPU con 8 GB o mas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con soporte CUDA.
- Opciones de despliegue: el modelo se distribuye para el runner de fastforks; al ser un checkpoint safetensors con los nombres de claves originales, puede cargarse en implementaciones compatibles con SAM 2.1 (por ejemplo, el codigo oficial de Meta o wrappers de la comunidad) siempre que se respete el esquema de pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/sam2-1-hiera-small-fp16 | no disponible (134,9 MB fp16) | no aplica | Segmentacion promptable imagen/video | Apache-2.0 | Hugging Face |
| SAM 2.1 Hiera Small original (Meta) | no disponible (184,4 MB fp32) | no aplica | Segmentacion promptable imagen/video | Apache-2.0 | Checkpoint oficial de Meta |
| SAM 2.1 Hiera Base / Large (Meta) | no disponible | no aplica | Segmentacion promptable imagen/video | Apache-2.0 | Checkpoint oficial de Meta |
| SAM original (Meta) | no disponible | no aplica | Segmentacion promptable de imagen | Apache-2.0 | Checkpoint oficial de Meta |

La diferencia principal frente al SAM 2.1 Hiera Small oficial es el formato (safetensors frente a pickle de torch) y la precision mixta float16/float32, que reduce el tamano del archivo un 26,8 % sin cambiar los pesos cargados en inferencia. Frente a las variantes Base y Large, esta version prioriza velocidad y huella de memoria sobre precision de segmentacion; no se dispone de cifras comparativas de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; cualquier uso en esos ambitos es inadecuado.
- Al ser una cuantizacion, existe un riesgo residual de divergencia numerica frente al original float32, aunque el autor verifica igualdad byte a byte de los tensores cargados en CUDA y el test golden pasa.
- La carga fuera de CUDA o con runners distintos al de fastforks no esta verificada; el esquema de pesos asume el reparto float16/float32 documentado.
- El modelo puede fallar en objetos muy pequenos, con oclusiones severas, movimientos rapidos de camara o dominios muy alejados de los datos de entrenamiento de SAM 2.1.
- Las puntuaciones de confianza (IoU) no son calibradas de forma perfecta y no deben usarse como unica senal en produccion.
- Licencia Apache-2.0: permite uso comercial, pero el autor de la conversion no esta afiliado a Meta y no ofrece garantias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validacion independiente por parte de la comunidad.
- No se dispone de informacion sobre sesgos especificos ni sobre el dataset de entrenamiento original en la documentacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/sam2-1-hiera-small-fp16
- Checkpoint original SAM 2.1 Hiera Small: https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_small.pt
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversion (commit referenciado): https://github.com/kleinicke/fastforks (commit `3749d1977`, archivo `tools/convert_fp16.py`)
