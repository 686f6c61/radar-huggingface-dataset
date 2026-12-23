# berkimren/hela-cells-inverted-microscope-yolo26s-seg-640-v1

## Resumen

Hela-cells-inverted-microscope-yolo26s-seg-640-v1 es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren, entrenado especificamente para segmentar celulas HeLa en imagenes de microscopia invertida. Resuelve un problema concreto de vision por computador en el ambito de la biologia celular: la deteccion y delineado automatico de celulas individuales en cultivos de laboratorio, una tarea que habitualmente requiere anotacion manual costosa.

El modelo parte de pesos preentrenados en COCO y se ajusta fino durante hasta 100 epocas a 640 px sobre un conjunto de 104 imagenes de 1344x1024 px con 1.757 poligonos anotados a mano. Es relevante porque ofrece una linea base reproducible y ligera (variante "s" de YOLO26-SEG) para pipelines de analisis de imagen microscopica, con metricas publicadas tanto de caja como de mascara.

Se distribuye como pesos Ultralytics (`best.pt`) bajo licencia AGPL-3.0, lo que condiciona su uso comercial. El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y el modelo fue creado y actualizado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (detector-segmentador de instancias, variante small) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrenamiento 640 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | Ultralytics `.pt` (PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una red de segmentacion de instancias de una sola etapa que predice simultaneamente cajas delimitadoras y mascaras por instancia. Se inicializa desde pesos preentrenados en COCO y se ajusta fino a una resolucion de 640 px durante un maximo de 100 epocas en una unica GPU. La variante "s" (small) prioriza un coste computacional reducido frente a variantes mayores.

Los datos de entrenamiento provienen del dataset berkimren/hela-cells-inverted-microscope-yoloseg (CC BY 4.0, DOI 10.5281/zenodo.17719468), compuesto por 104 imagenes originales de 1344x1024 px con 1.757 poligonos anotados a mano. Se mantiene la particion original de 72 imagenes de entrenamiento y 32 de validacion. Un detalle relevante es que las imagenes de validacion proceden de otra fecha y son mucho mas dispersas (alrededor de 4 celulas por imagen frente a unas 22 en entrenamiento), lo que introduce un desplazamiento de dominio que conviene tener en cuenta al interpretar las metricas. Los poligonos en formato COCO se convirtieron a formato YOLO. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Segmentacion de instancias de celulas HeLa en imagenes de microscopia invertida, con una unica clase (`hela_cell`).
- Prediccion conjunta de cajas delimitadoras y mascaras de instancia.
- Inferencia a resolucion configurable (entrenado a 640 px).
- Integracion directa con la libreria Ultralytics (`YOLO.predict`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades multilingues.
- No soporta tool calling, function calling ni comportamiento de agente.
- No dispone de modo de razonamiento ni capacidades de audio o vision generalista mas alla de la segmentacion de imagenes.

## Casos de uso

- Conteo automatizado de celulas en cultivos: el modelo segmenta cada celula HeLa como instancia independiente, permitiendo contar celulas por campo de vision y estimar densidad de cultivo sin anotacion manual.
- Analisis morfologico de celulas: a partir de las mascaras de instancia se pueden calcular area, perimetro, circularidad y otros descriptores morfologicos para estudios de crecimiento o respuesta a tratamientos.
- Monitorizacion de experimentos en tiempo real: al ser un modelo ligero de la variante "s", puede ejecutarse en equipos modestos junto a la camara del microscopio para seguir la evolucion de un cultivo.
- Control de calidad en laboratorio: deteccion de campos con densidad anomalas o de imagenes fuera de distribucion comparando el numero de instancias detectadas con rangos esperados.
- Preetiquetado para anotacion humana: las mascaras generadas pueden servir como punto de partida para revisar y corregir anotaciones, reduciendo el tiempo de etiquetado en nuevos lotes de imagenes.
- Linea base para ajuste fino en otros tipos celulares: al partir de pesos COCO y de un pipeline Ultralytics estandar, el modelo puede reentrenarse con nuevos datasets de microscopia manteniendo la misma receta.
- Integracion en pipelines de analisis de imagen: exportable a traves de Ultralytics para su uso en scripts de procesamiento por lotes que alimenten bases de datos experimentales.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (no verificados):

| Metrica | Caja (box) | Mascara (mask) |
|---|---|---|
| mAP@50 | 81,8 % (0,81817) | 84,2 % |
| mAP@50-95 | 50,6 % (0,50552) | 58,2 % |
| Precision | 85,2 % | 81,8 % |
| Recall | 70,4 % | 77,0 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| hela_cell | 82,1 % | 85,2 % | 70,5 % |

El model-index solo registra las metricas de caja (mAP@50 = 0,81817 y mAP@50-95 = 0,50552); las metricas de mascara y por clase proceden de la tabla de validacion de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tratarse de una variante "s" de YOLO26-SEG a 640 px, el consumo es bajo y cabe en GPUs consumer, aunque no se publican cifras concretas.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se realizo en 1 GPU sin especificar modelo.
- Cabe en GPU consumer: si, por el tamano reducido de la variante "s", aunque no se detalla el modelo minimo.
- Opciones de despliegue: libreria Ultralytics (Python), con exportacion a formatos soportados por Ultralytics (no se detallan en la informacion disponible). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio autor indica que se trata de una linea base YOLO26S-SEG; no se han publicado comparaciones con otras variantes de YOLO ni con otros segmentadores de celulas en la informacion disponible.

| Modelo | Parametros | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hela-cells-inverted-microscope-yolo26s-seg-640-v1 | no disponible | 640 px | mAP@50 caja 81,8 %; mascara 84,2 % | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con imagenes de una unica fuente (microscopia invertida, celulas HeLa) y una sola clase; su rendimiento fuera de ese dominio no esta garantizado.
- Desplazamiento de dominio en validacion: las imagenes de validacion son de otra fecha y mucho mas dispersas (unas 4 celulas por imagen frente a unas 22 en entrenamiento), por lo que las metricas pueden no reflejar el comportamiento en imagenes densas.
- Riesgo de alucinacion: como todo detector, puede producir falsos positivos o mascaras imprecisas en imagenes con ruido, artefactos o condiciones de iluminacion distintas.
- Limitaciones de contexto o idioma: no aplica; es un modelo de vision sin capacidades linguisticas.
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a sus autores (Krisciunas, Kraujalis y Kersys, 2025).
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, las metricas no estan verificadas y el modelo se presenta como linea base, no como solucion lista para produccion.
- El tamano del repositorio figura como 0.0 GB en la informacion disponible, lo que puede deberse a un calculo no actualizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/hela-cells-inverted-microscope-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/hela-cells-inverted-microscope-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.17719468
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/ters-mikroskopta-hela-hucresi-bolutleme-yolo26s-seg
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
