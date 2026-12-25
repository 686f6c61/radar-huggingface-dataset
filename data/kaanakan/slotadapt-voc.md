# kaanakan/slotadapt-voc

## Resumen

SlotAdapt es un metodo de aprendizaje orientado a objetos (object-centric learning) que adapta modelos de difusion preentrenados para segmentar imagenes sin etiquetas y generar composiciones. Lo desarrollan Adil Kaan Akan y Yucel Yemez y se publico en ICLR 2025. El checkpoint `kaanakan/slotadapt-voc` contiene los pesos entrenados sobre PASCAL VOC 2012: un modulo de slot attention con 7 slots que descompone cada imagen en objetos y adaptadores que conectan esa representacion con Stable Diffusion 2.1 para reconstruir y editar imagenes.

El modelo parte de dos bases preentrenadas: DINOv2-base como extractor de caracteristicas y Stable Diffusion 2.1 como generador. Sobre ellas se entrenan unicamente el decoder de slot attention, los adaptadores y dos grupos de capas de proyeccion de Stable Diffusion. El resultado permite obtener mapas de pertenencia por pixel (32x32 ampliados a 448x448) y manipular slots individuales para eliminar o intercambiar objetos.

Es relevante porque demuestra que se puede reutilizar un modelo de difusion como decoder de una representacion de slots entrenada de forma no supervisada, con rendimiento competitivo frente al articulo original en FG-ARI y mejor en mBO-i y mBO-c. El checkpoint tiene 166,6 millones de parametros entrenados y un repositorio de 0,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Slot attention sobre DINOv2-base con adaptadores hacia Stable Diffusion 2.1 |
| Parametros totales | 166.620.160 (pesos entrenados; DINOv2 y Stable Diffusion se descargan aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de trabajo 256 px, mapas de 32x32 y salida de mascaras 448x448) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | openrail++ |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El pipeline combina tres piezas. DINOv2-base extrae caracteristicas densas de la imagen; un modulo de slot attention con 7 slots las agrupa de forma no supervisada en representaciones de objeto; y Stable Diffusion 2.1, congelado salvo por adaptadores y dos grupos de capas de proyeccion, actua como decoder generativo que reconstruye la imagen a partir de los slots. El archivo publicado contiene solo las partes entrenadas: slot attention, adaptadores y proyecciones; DINOv2 y Stable Diffusion se descargan de sus propios repositorios en las revisiones usadas en entrenamiento.

El entrenamiento es no supervisado respecto a las mascaras (no se usan etiquetas de segmentacion). El checkpoint corresponde a la mejor de tres ejecuciones que solo difieren en la semilla aleatoria. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO (en un modelo de vision generativa estos ultimos no aplican).

## Capacidades

- Segmentacion no supervisada de imagenes en 7 slots con mapas de asignacion por pixel.
- Reconstruccion de imagenes a partir de los slots mediante Stable Diffusion 2.1.
- Edicion composicional: eliminacion de un slot concreto (por ejemplo `slots.remove(2)`).
- Intercambio de objetos entre imagenes mediante manipulacion de slots (mencionado en la model card).
- Integracion con la libreria `diffusers` a traves de `SlotAdaptPipeline`.
- Sin soporte de tool calling, agentes, texto ni capacidades multilingues: es un modelo exclusivamente de vision.
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Segmentacion de objetos sin etiquetas en imagenes de PASCAL VOC: el modelo produce mascaras de pertenencia por pixel en 7 slots, util para generar pseudoetiquetas en pipelines de entrenamiento no supervisado.
- Eliminacion de objetos en edicion de imagenes: se extrae el slot del objeto y se llama a `slots.remove(k)` para obtener la reconstruccion sin ese objeto.
- Intercambio de objetos entre imagenes: al compartir el espacio de slots, se pueden combinar slots de dos imagenes distintas antes de la decodificacion con Stable Diffusion.
- Estudio de representaciones orientadas a objetos: como banco de pruebas para comparar slot attention con y sin decoder generativo sobre vision transformer.
- Generacion composicional controlada: construir imagenes a partir de la combinacion de slots seleccionados de distintas fuentes.
- Investigacion en edicion guiada por representaciones: analizar como los adaptadores proyectan slots en el espacio latente de Stable Diffusion para estudiar controlabilidad.

## Benchmarks y rendimiento

Resultados en PASCAL VOC 2012 val, segun la model card:

| Metrica | Este modelo | Paper |
|---|---|---|
| FG-ARI | 28,04 | 29,6 |
| mBO-i | 52,39 | 51,5 |
| mBO-c | 53,53 | 51,9 |

Los valores corresponden a la mejor de tres ejecuciones con distinta semilla aleatoria. No se publican resultados en otros conjuntos de datos ni comparaciones con modelos alternativos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,7 GB y el modelo requiere ademas DINOv2-base y Stable Diffusion 2.1, por lo que se necesitara VRAM adicional para cargar ambos backbone.
- GPU recomendadas: no especificadas en la informacion disponible; por el tamano (166,6 M de parametros entrenados mas dos backbones), cabe en GPU de consumo con suficiente VRAM para Stable Diffusion 2.1.
- Cabe en consumer GPU: previsiblemente si, aunque la model card no da cifras concretas.
- Opciones de despliegue: `SlotAdaptPipeline` de la libreria `diffusers`, instalada via `pip install git+https://github.com/kaanakan/SlotAdapt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| SlotAdapt VOC (este) | 166,6 M entrenados + DINOv2-base + SD 2.1 | 256 px, mascaras 448x448 | openrail++ | Hugging Face (kaanakan/slotadapt-voc) |
| SlotAdapt COCO | no disponible | no disponible | no disponible | Mencionado en la model card; edita mejor que la version VOC |
| Alternativas de slot attention no supervisado | no disponible | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las mascaras son mapas de 32x32 ampliados, por lo que los contornos son gruesos y poco precisos.
- Un objeto puede quedar repartido en varios slots o compartir slot con su entorno; eliminar un slot puede borrar solo una parte del objeto.
- Las reconstrucciones y ediciones a 256 px son borrosas; la model card recomienda usar el modelo para segmentacion y advierte de que el modelo de COCO edita mucho mejor.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido textual; en reconstruccion generativa pueden aparecer detalles no presentes en la imagen original dado el caracter generativo de Stable Diffusion.
- Licencia openrail++: conviene revisar sus condiciones para uso comercial y redistribucion, especialmente al combinar con DINOv2 y Stable Diffusion 2.1, que tienen sus propias licencias.
- En produccion: el pipeline depende de dos modelos externos (DINOv2-base y Stable Diffusion 2.1) que deben descargarse en revisiones concretas; no se especifican versiones exactas en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/kaanakan/slotadapt-voc
- Paper (arXiv): https://arxiv.org/abs/2501.15878
- Repositorio de codigo: https://github.com/kaanakan/SlotAdapt
- Modelo base DINOv2: https://huggingface.co/facebook/dinov2-base
- Modelo base Stable Diffusion 2.1: https://huggingface.co/sd2-community/stable-diffusion-2-1
