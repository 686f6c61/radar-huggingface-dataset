# buaadwxl/Panova

## Resumen

Panova es un conjunto de adaptadores LoRA para generación de imágenes panorámicas mediante texto (text-to-image) sobre el modelo base FLUX.2 Klein 9B de Black Forest Labs. Lo publica el usuario buaadwxl en Hugging Face y se distribuye como un repositorio de 1,5 GB con pesos de adaptador, no como un modelo completo. Su propósito es habilitar la inferencia panorámica con FLUX.2 Klein, una tarea que el modelo base no cubre de forma nativa.

El repositorio incluye tres variantes de adaptador: `panova/` para generación texto-a-imagen en 50 pasos (y como base para la versión rápida), `panova_8step_opd/` para destilación OPD en 8 pasos (requiere `panova/`) e `in_out_painting/` para tareas de inpainting y outpainting. La relevancia actual radica en que permite reutilizar un modelo base de 9B parámetros con adaptadores ligeros en lugar de entrenar un modelo panorámico desde cero.

La información pública disponible es muy limitada: no hay datos de entrenamiento, benchmarks, idiomas soportados ni documentación técnica detallada en la model card, que remite al repositorio de código de Panova para instalación e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre FLUX.2 Klein 9B (modelo base de difusión text-to-image) |
| Parametros totales | No disponible (adaptadores LoRA; modelo base de 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | No disponible (repositorio de 1,5 GB con adaptadores) |

## Arquitectura y entrenamiento

Panova no es un modelo independiente, sino un conjunto de adaptadores LoRA acoplados al modelo base `black-forest-labs/FLUX.2-klein-base-9B`, un modelo de difusión text-to-image de 9.000 millones de parámetros. Los adaptadores modifican el comportamiento del modelo base para producir imágenes panorámicas y para tareas de inpainting y outpainting.

No se dispone de información sobre el dataset de entrenamiento, el número de pasos de entrenamiento, la composición de los datos ni si se emplearon técnicas de destilación más allá de la mención a "OPD" en el adaptador de 8 pasos. La model card no documenta hiperparámetros, resolución de entrenamiento ni metodología de evaluación.

## Capacidades

- Generación de imágenes panorámicas a partir de texto mediante el adaptador `panova/` en 50 pasos.
- Generación acelerada en 8 pasos mediante el adaptador destilado `panova_8step_opd/`, que requiere cargar también `panova/`.
- Inpainting y outpainting mediante el adaptador `in_out_painting/`.
- Extensión de imágenes existentes (outpainting) para ampliar el campo de visión.
- Relleno de regiones enmascaradas (inpainting) dentro de una imagen.
- No se documentan capacidades de tool calling, agentes, razonamiento multimodal ni procesamiento de audio.

## Casos de uso

- Generación de fondos panorámicos para webs y aplicaciones: el adaptador `panova/` permite producir imágenes de gran formato a partir de una descripción textual, útiles como cabeceras o fondos de sección.
- Creación de entornos 360 grados para experiencias inmersivas: el modo panorámico es adecuado para generar escenarios que luego se proyectan en visores de realidad virtual o recorridos interactivos.
- Ampliación de fotografías (outpainting): el adaptador `in_out_painting/` permite extender los bordes de una imagen existente para adaptarla a relaciones de aspecto más anchas sin recortar el contenido original.
- Relleno de zonas eliminadas (inpainting): útil para eliminar objetos no deseados o reconstruir áreas dañadas en imágenes de archivo antes de su publicación.
- Prototipado rápido de conceptos visuales: la variante de 8 pasos reduce el coste de inferencia, adecuada para iterar sobre ideas de composición panorámica antes de una generación final de mayor calidad.
- Producción de material para impresión de gran formato: la generación panorámica permite obtener lienzos amplios que se ajustan a formatos de cartelería o murales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia, el modelo base FLUX.2 Klein 9B requiere GPUs de gama alta; los adaptadores LoRA añaden una sobrecarga mínima sobre el modelo base.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo base (9B), se espera que requiera GPUs con al menos 24 GB de VRAM en precisión reducida, como RTX 4090, A100 o H100.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: no documentadas. La model card remite al repositorio de código de Panova para instrucciones de instalación e inferencia.
- Latencia y throughput: no disponibles. La variante de 8 pasos está diseñada para reducir el número de pasos de muestreo respecto a la de 50 pasos, lo que implica menor latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Panova (adaptadores LoRA) | No disponible (base 9B) | No disponible | No disponible | other | Hugging Face |
| FLUX.2 Klein 9B (modelo base) | 9B | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Alternativas panorámicas text-to-image | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos panorámicos alternativos. La única comparación directa posible es con el modelo base FLUX.2 Klein 9B, del que Panova hereda la arquitectura y al que añade capacidades panorámicas mediante adaptadores.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, datos de entrenamiento ni evaluación de calidad, por lo que no es posible valorar sesgos de género, étnicos o culturales en las imágenes generadas.
- Riesgo de alucinación visual: como todo modelo de difusión text-to-image, puede generar detalles inexistentes o incoherentes con el prompt; no hay evaluación publicada que lo cuantifique.
- Limitaciones de idioma: no se especifican idiomas soportados para los prompts; la documentación está en inglés.
- Licencia "other": las condiciones exactas no están detalladas en la información disponible; es imprescindible revisar los términos del repositorio y del modelo base antes de cualquier uso comercial.
- Dependencia del modelo base: los adaptadores requieren FLUX.2 Klein 9B, por lo que las restricciones de licencia y los requisitos de hardware del modelo base se aplican también a Panova.
- El adaptador `panova_8step_opd/` requiere cargar previamente `panova/`; no es un adaptador autónomo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación independiente.
- No se documentan requisitos de hardware ni instrucciones de despliegue en la model card; la información depende del repositorio de código externo.

## Enlaces

- Hugging Face: https://huggingface.co/buaadwxl/Panova
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9B
- Repositorio de código de Panova: no disponible en la información proporcionada
