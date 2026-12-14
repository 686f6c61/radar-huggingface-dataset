# einarolafsson/toxoplasma-pv-segmentation-cpsam-r6

## Resumen

Toxoplasma PV v3 (ronda de entrenamiento 6, pesos `cpsam_v2_toxo_r6`) es un modelo de segmentación de imágenes de microscopía de fluorescencia especializado en vacuolas parasitóforas (PV) de *Toxoplasma gondii* en células hospedadoras infectadas. Lo desarrolla el usuario einarolafsson como parte del ecosistema spaCR (model-zoo), y su función es sustituir al modelo base Cellpose-SAM (`cpsam_v2`) en esta tarea concreta, donde el modelo genérico rinde peor.

Técnicamente es un ajuste fino del modelo Cellpose-SAM, un modelo de segmentación de propósito general basado en SAM adaptado al dominio de microscopía celular. No es un modelo de lenguaje ni tiene parámetros de contexto o idiomas: opera sobre imágenes y devuelve máscaras de segmentación. El repositorio ocupa 1,2 GB y la licencia es CC-BY-4.0.

Es relevante para laboratorios que cuantifican infección por *Toxoplasma* de forma automatizada: permite contar y medir vacuolas parasitóforas en capturas de fluorescencia con DsRed o tinción anti-*Toxoplasma* sin anotación manual. Se trata de una versión anterior conservada por reproducibilidad; el modelo por defecto en spaCR es `toxoplasma_pv_v4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cellpose-SAM (SAM adaptado a segmentación de microscopía), ajuste fino |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repo de 1,2 GB; pesos Cellpose-SAM) |

## Arquitectura y entrenamiento

El modelo parte de `cpsam_v2`, el checkpoint Cellpose-SAM publicado en `mouseland/cellpose-sam`, y se ajusta de forma supervisada para la tarea de segmentación de vacuolas parasitóforas. Cellpose-SAM combina el codificador de Segment Anything (SAM) con la cabeza de flujo de Cellpose, lo que permite segmentar objetos celulares con un único modelo y sin necesidad de reentrenar desde cero.

El conjunto de entrenamiento son 556 campos de la ronda 5 (capturas de cribados de PV del laboratorio y recortes de figuras publicadas), divididos en 437 de entrenamiento, 108 de validación y 11 de test ancla. El entrenamiento se realizó el 19 de septiembre de 2026. La model card no detalla número de épocas, aumentación de datos, función de pérdida ni si hubo ajuste de hiperparámetros más allá del ajuste fino estándar; tampoco se documentan innovaciones técnicas adicionales.

## Capacidades

- Segmentación de vacuolas parasitóforas de *Toxoplasma gondii* en imágenes de fluorescencia con parásito marcado por DsRed o tinción anti-*Toxoplasma*.
- Segmentación de instancias (máscaras por objeto), adecuada para conteo y morfometría de PV.
- Integración nativa en spaCR mediante la clave `pathogen_model_name = toxoplasma_pv_v3`, con descarga y verificación de pesos automáticas en el primer uso.
- Compatible con el pipeline de Cellpose-SAM, por lo que hereda las utilidades de preprocesado y postprocesado de esa familia.
- No soporta tool calling, agentes, texto, visión general, audio ni capacidades multilingües: es un modelo puramente de segmentación de imagen de microscopía.

## Casos de uso

- Cuantificación de carga parasitaria: segmentar las PV en placas de infección y contar vacuolas por campo para estimar el índice de infección; el ajuste específico reduce falsos positivos frente a `cpsam_v2`.
- Cribados de compuestos anti-*Toxoplasma*: procesar automáticamente cientos de imágenes por placa y medir área y número de PV por célula para detectar inhibidores.
- Reproducción de experimentos publicados: la versión se conserva explícitamente para que las ejecuciones registradas en spaCR se reproduzcan con los mismos pesos.
- Análisis morfométrico de PV: extraer área, forma y distribución de las vacuolas para estudiar maduración o fusión de la vacuola parasitófora.
- Automatización de pipelines de laboratorio: encadenar la segmentación con las métricas de spaCR para generar informes por experimento sin intervención manual.
- Validación cruzada de modelos: usar esta ronda 6 como referencia frente a `toxoplasma_pv_v4` en conjuntos ancla para evaluar mejoras de versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye capturas (`cards/page1.png`, `cards/page2.png`, `cards/page3.png`) con puntuaciones frente al modelo base, pero los valores numéricos no están disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repo pesa 1,2 GB, lo que da una cota inferior del orden de 1-2 GB de pesos, más memoria de activaciones.
- GPU recomendadas: no disponibles; por herencia de Cellpose-SAM, una GPU consumer moderna (RTX 3060 o superior) debería ser suficiente para inferencia, pero no está confirmado.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repo, aunque no hay confirmación del autor.
- Opciones de despliegue: spaCR (vía `pathogen_model_name`), y por herencia de la familia Cellpose, el entorno Cellpose estándar; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a segmentación de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| toxoplasma-pv-segmentation-cpsam-r6 | Ajuste fino de Cellpose-SAM | 556 campos, ronda 5 | CC-BY-4.0 | Hugging Face, spaCR |
| cpsam_v2 (`mouseland/cellpose-sam`) | Cellpose-SAM genérico | Datos generales de microscopía | no disponible en la información | Hugging Face |
| toxoplasma_pv_v4 | Ajuste fino posterior de Cellpose-SAM | no disponible | no disponible | spaCR (modelo por defecto) |

No se dispone de datos de rendimiento comparativos numéricos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una versión anterior conservada por reproducibilidad; el autor recomienda `toxoplasma_pv_v4` como modelo por defecto, por lo que no debería elegirse para nuevas ejecuciones salvo que se busque reproducir resultados antiguos.
- Entrenado solo con 556 campos de un dominio acotado (cribados del laboratorio y recortes de figuras); puede generalizar mal a otras modalidades de imagen, tinciones o especies de parásito.
- Requiere que el parásito esté marcado con DsRed o anti-*Toxoplasma*; con otros marcadores el rendimiento no está caracterizado.
- Riesgo de falsos positivos o negativos en imágenes con bajo contraste, ruido o solapamiento de vacuolas; no se documentan métricas de error.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de los datos de entrenamiento subyacentes (figuras publicadas) antes de un uso comercial.
- No se documentan sesgos de dominio, calibración ni límites de resolución; tampoco hay garantías de soporte o mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/einarolafsson/toxoplasma-pv-segmentation-cpsam-r6
- Modelo base Cellpose-SAM: https://huggingface.co/mouseland/cellpose-sam/blob/main/cpsam_v2
- Repositorio spaCR: https://github.com/EinarOlafsson/spacr
