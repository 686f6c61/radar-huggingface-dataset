# musharna/orchid-clip-v9cw05

## Resumen

Orchid-clip-v9cw05 es un codificador de imágenes especializado en identificación de especies de orquídeas, desarrollado por el usuario independiente musharna. Se construye mediante un ajuste fino contrastivo del modelo BioCLIP 2.5 (ViT-H/14) de Imageomics, un CLIP entrenado sobre datos biológicos, y produce características de imagen de 1024 dimensiones normalizadas en L2. Su propósito es servir como segundo componente del Space orchid-genus-id, donde sus puntuaciones se promedian con las de orchid-clip-v8 para mejorar la identificación a nivel de especie y género.

El modelo aborda un problema de clasificación visual de grano fino en un dominio con clases muy numerosas y desbalanceadas: 5.124 especies de orquídeas en entrenamiento y hasta 25.284 especies en evaluación. Frente a su modelo base, mejora notablemente la identificación cuando solo se dispone de nombres de especie (sin fotos de referencia), aunque la ventaja se reduce cuando se usan centroides de fotos de referencia.

Con 3,9 GB de pesos en formato open_clip, licencia MIT y soporte únicamente en inglés para las etiquetas de texto, es una herramienta de nicho para botánica computacional, ciencia ciudadana y aplicaciones de identificación de flora. Su relevancia radica en que demuestra que un ajuste fino contrastivo con promediado de pesos (WiSE-FT) puede superar a un modelo biológico generalista en un dominio taxonómico concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-H/14 (CLIP, configuracion integrada de open_clip), torre de imagen evaluada |
| Parametros totales | no disponible (checkpoint de 3,9 GB; arquitectura ViT-H/14) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (solo se publican pesos completos en formato PyTorch) |
| Idiomas soportados | en (etiquetas de texto en inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch binario (`open_clip_pytorch_model.bin`), estado envuelto bajo `state["state_dict"]` |

## Arquitectura y entrenamiento

El modelo es un CLIP con torre de imagen ViT-H/14, la misma arquitectura que BioCLIP 2.5 y que la configuración integrada `ViT-H-14` de open_clip. Se parte de los pesos de `imageomics/bioclip-2.5-vith14` y se realiza un ajuste fino contrastivo sobre un conjunto de 1,12 millones de imágenes de 5.124 especies de orquídeas, con sinónimos de WCVP fusionados y un muestreador de especies con peso inverso a la raíz cuadrada, limitado a 2.000 imágenes por especie.

El entrenamiento se ejecutó en dos fases: 3 épocas sobre 500.000 imágenes muestreadas con learning rate máximo de 1e-5, seguidas de 3 épocas más sobre 800.000 imágenes con learning rate máximo de 5e-6, reanudando desde la primera fase. Los pesos publicados son el promedio parámetro a parámetro del modelo ajustado y el modelo base al 50% (WiSE-FT, Wortsman et al., CVPR 2022); el sufijo "w05" del nombre refleja ese 0,5. No se documenta uso de RLHF ni DPO, propio de un modelo contrastivo de visión.

## Capacidades

- Extracción de características de imagen: genera embeddings de 1024 dimensiones normalizados en L2 para una fotografía de orquídea.
- Clasificación zero-shot de imágenes mediante similitud coseno contra embeddings de texto de nombres de especies (7 plantillas de prompt promediadas).
- Clasificación basada en fotos de referencia: comparación contra centroides por especie calculados a partir de hasta 256 fotos por especie.
- Identificación a nivel de especie y de género, con regla de abstención que nombra una especie solo cuando la mejor coincidencia supera a la segunda por un umbral.
- Dominio especializado en orquídeas (botánica), con entrenamiento sobre datos de iNaturalist, OrchidRoots, Tree of Life/EOL, IOSPE, Kew POWO, Atlas of Living Australia, Flickr, Wikimedia Commons y Smithsonian.
- No se ha evaluado la torre de texto para uso zero-shot; solo se valida la torre de imagen.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de razonamiento.

## Casos de uso

- Identificación de orquídeas en aplicaciones de ciencia ciudadana: el modelo permite sugerir especie y género a partir de una foto subida por un usuario, usando los centroides por especie del Space orchid-genus-id y la regla de abstención para evitar identificaciones erróneas.
- Asistencia a herbarios y colecciones botánicas: digitalización de pliegos o fotografías históricas para preclasificar especímenes por género antes de la revisión taxonómica humana, aprovechando el 0,935 de top-1 a nivel de género.
- Filtrado y curación de datasets biológicos: generación de embeddings de 1024 dimensiones para agrupar imágenes por similitud, detectar duplicados o etiquetas inconsistentes en conjuntos de fotos de orquídeas.
- Sistemas de recomendación o búsqueda visual en catálogos de viveros y colecciones privadas: comparación de una foto contra un índice de centroides para recuperar las especies más probables.
- Investigación en aprendizaje contrastivo de grano fino: el modelo sirve como referencia reproducible de ajuste fino con WiSE-FT sobre BioCLIP 2.5, con partición de test documentada y métricas de abstención.
- Monitorización de biodiversidad en campo: integración en pipelines que procesan fotos de iNaturalist u otras plataformas para estimar la presencia de especies de orquídeas en una región, con la cautela de que la mayoría de los errores confunden especies dentro del mismo género.
- Evaluación comparativa de modelos biológicos: uso como baseline especializado frente a BioCLIP 2 y BioCLIP 2.5 en tareas de identificación taxonómica con y sin fotos de referencia.

## Benchmarks y rendimiento

Resultados del método del Space (similitud coseno contra centroides por especie, hasta 256 fotos por especie, 24.388 especies; test de 8.837 fotos de 3.369 especies retenidas):

| Modelo | Especie top-1 | Género top-1 | Especies nombradas al 90% de precisión |
|---|---|---|---|
| orchid-clip-v8 | 0,715 | 0,918 | 59% |
| orchid-clip-v9cw05 | 0,723 | 0,935 | 62% |
| v8 + v9cw05 promediados | 0,742 | 0,937 | 66% |

Para 243 fotos de especies sin centroide, el top-1 de género es 0,56 (v8), 0,63 (v9cw05) y 0,63 (promediado). El autor advierte que el modelo se eligió entre cuatro candidatos sobre estas mismas fotos, por lo que las cifras son algo optimistas.

Evaluación con fotos posteriores (diciembre de 2026): 1.439 fotos de iNaturalist de 697 especies y 191 géneros, subidas entre el 1 y el 7 de diciembre de 2026, posteriores a los datos de entrenamiento de todos los modelos de la tabla. Top-1 de especie (top-1 de género entre paréntesis):

| Modelo | Solo nombres | Fotos de referencia |
|---|---|---|
| BioCLIP 2 | 0,488 (0,784) | 0,627 (0,871) |
| orchid-clip-v8 | 0,526 (0,704) | 0,673 (0,869) |
| BioCLIP 2.5 | 0,552 (0,833) | 0,718 (0,912) |
| orchid-clip-v9cw05 | 0,716 (0,875) | 0,742 (0,916) |

Frente a su base BioCLIP 2.5, orchid-clip-v9cw05 nombra 16,4 puntos más de especies solo con nombres (intervalo del 95%: +13,8 a +19,0, bootstrap pareado sobre fotos), pero solo 2,4 puntos más con fotos de referencia (+1,0 a +4,0). Con fotos de referencia, la mayor parte de la ventaja del ajuste fino desaparece.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint completo pesa 3,9 GB, por lo que en fp16 requiere del orden de 8 GB de VRAM (estimación a partir del tamaño, no publicada por el autor).
- GPU recomendadas: no disponible; por tamaño, una GPU con al menos 8-16 GB de memoria es razonable para el checkpoint completo.
- Cabe en GPU de consumo: probablemente sí en modelos con 8 GB o más (RTX 3060/4060 Ti, RTX 4070, RTX 4080, RTX 4090), aunque el autor no lo confirma.
- Opciones de despliegue: open_clip_torch con PyTorch; el autor indica que la inferencia en CPU es lenta y que debe cargarse con `pretrained=None` y luego el state dict, ya que un nombre `hf-hub:` carga los pesos de BioCLIP 2.5, no los de este modelo.
- Latencia y throughput: no disponible; el autor solo señala que ViT-H/14 es grande y que la CPU es lenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especie top-1 (solo nombres) | Especie top-1 (fotos ref.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| orchid-clip-v9cw05 | ViT-H/14 (3,9 GB) | no aplica | 0,716 | 0,742 | MIT | Hugging Face |
| orchid-clip-v8 | no disponible | no aplica | 0,526 | 0,673 | no disponible | Hugging Face |
| BioCLIP 2.5 | ViT-H/14 | no aplica | 0,552 | 0,718 | MIT | Hugging Face |
| BioCLIP 2 | no disponible | no aplica | 0,488 | 0,627 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo se ha evaluado la torre de imagen; la torre de texto no se ha probado para uso zero-shot.
- La mayoría de los errores confunden especies dentro del mismo género: conviene interpretar el top-1 como "este género, probablemente esta especie".
- Los híbridos no son un objetivo del modelo; para un híbrido devuelve la especie más cercana.
- ViT-H/14 es grande (checkpoint de 3,9 GB) y la inferencia en CPU es lenta.
- Las cifras de la evaluación principal son algo optimistas porque el modelo se eligió entre cuatro candidatos sobre las mismas fotos de test.
- La licencia MIT cubre solo el código y los pesos; las fotos de entrenamiento no se redistribuyen y cada una conserva la licencia de su propietario. Aproximadamente el 70% son CC BY-NC (incluidas -SA y -ND), el 13% CC BY / CC BY-SA, el 8% todos los derechos reservados, el 8% sin licencia declarada y el 2% CC0 / dominio público; la mayoría tiene licencias no comerciales, lo que hay que tener en cuenta antes de cualquier uso comercial.
- El modelo solo soporta inglés para las etiquetas de texto.
- Riesgo de alucinación en el sentido de asignar una especie a una foto que no corresponde a ninguna del conjunto de referencia, especialmente en híbridos o especies sin centroide.
- Los fotógrafos o propietarios de sitios que quieran excluir sus fotos de futuros entrenamientos pueden abrir un issue en el repositorio de GitHub del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/musharna/orchid-clip-v9cw05
- Modelo base BioCLIP 2.5: https://huggingface.co/imageomics/bioclip-2.5-vith14
- Space orchid-genus-id: https://huggingface.co/spaces/musharna/orchid-genus-id
- Modelo orchid-clip-v8: https://huggingface.co/musharna/orchid-clip-v8
- Repositorio GitHub para solicitudes de exclusión de fotos: https://github.com/musharna/orchid-clip/issues
- Paper WiSE-FT (Wortsman et al., CVPR 2022): no disponible en la información proporcionada
- open_clip: no disponible en la información proporcionada
