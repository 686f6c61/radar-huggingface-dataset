# einarolafsson/toxoplasma-pv-segmentation-cpsam

## Resumen

Toxoplasma PV v1 es un modelo de segmentación de imágenes de microscopía especializado en vacuolas parasitóforas (PV) de *Toxoplasma gondii* en células huésped infectadas. Lo desarrolla einarolafsson como parte del ecosistema spaCR, una librería de análisis de imágenes de microscopía, y se distribuye con licencia MIT. No es un modelo de lenguaje: es un modelo de visión entrenado para una tarea concreta de segmentación semántica/instancia sobre imágenes de fluorescencia.

El modelo parte de `cpsam_v2`, el checkpoint Cellpose-SAM de la organización mouseland, y se ha afinado con 229 campos de laboratorio: 104 pocillos gold de la ronda 1 procedentes de NAS y 125 campos nuevos curados de las cepas RH y ME49. La señal del parásito proviene de DsRed o de una tinción anti-Toxoplasma. Se trata de la ronda 2 de entrenamiento (pesos `cpsam_v2_toxo_r2`) y se mantiene como versión anterior para reproducir ejecuciones ya registradas; el modelo PV por defecto en spaCR es `toxoplasma_pv_v4`.

Su relevancia es acotada pero clara: cubre un nicho de biología celular donde los modelos generalistas de segmentación rinden peor, y lo hace con un formato de integración directa en un pipeline (clave `toxoplasma_pv_v1` en spaCR, descarga y verificación de pesos en el primer uso). No hay información sobre parámetros, contexto ni idiomas porque no aplica: es un modelo de imagen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cellpose-SAM (derivado de `cpsam_v2`), segmentación de imágenes |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 1,2 GB; pesos gestionados por spaCR) |

## Arquitectura y entrenamiento

El modelo se construye sobre Cellpose-SAM, el checkpoint `cpsam_v2` publicado por mouseland, que combina el enfoque de segmentación de Cellpose con componentes tipo SAM. El autor no detalla en la model card la arquitectura interna, el número de parámetros ni la resolución de entrada; solo indica el checkpoint de partida y el proceso de afinado.

El entrenamiento se realizó sobre 229 campos de microscopía: 104 pocillos gold de la ronda 1 obtenidos mediante NAS y 125 campos nuevos curados de las cepas RH y ME49. La anotación corresponde a vacuolas parasitóforas en imágenes de fluorescencia con parásito marcado por DsRed o tinción anti-Toxoplasma. La fecha de entrenamiento indicada es el 31 de agosto de 2026. No se especifican número de épocas, aumentos de datos, función de pérdida ni si hubo ajuste fino completo o parcial de capas.

## Capacidades

- Segmentación de vacuolas parasitóforas de *Toxoplasma gondii* en imágenes de fluorescencia de células huésped infectadas.
- Funciona con dos modalidades de marcaje del parásito: DsRed y tinción anti-Toxoplasma.
- Integración nativa con spaCR mediante la clave `pathogen_model_name = toxoplasma_pv_v1`, con descarga y verificación de pesos automáticas.
- Reproducibilidad de ejecuciones: la versión se conserva para que las ejecuciones registradas con la ronda 2 puedan repetirse.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; su ámbito es exclusivamente la segmentación de imagen de microscopía.

## Casos de uso

- Cuantificación de infección en ensayos de alto rendimiento: contar y medir vacuolas parasitóforas por campo permite estimar tasas de infección y tamaño de vacuola en placas de 96 o 384 pocillos, aprovechando que el modelo fue entrenado con pocillos gold de NAS.
- Cribado de compuestos antiparasitarios: al segmentar PVs de forma consistente, se puede comparar el número y área de vacuolas entre condiciones control y tratadas para detectar inhibidores de la replicación del parásito.
- Comparación de cepas: el entrenamiento incluye campos de RH y ME49, dos linajes con comportamientos de infección distintos, lo que permite usar el modelo en estudios comparativos de virulencia o dinámica de vacuola.
- Reproducción de resultados publicados: al fijar la clave `toxoplasma_pv_v1`, un análisis previo puede reejecutarse con los mismos pesos y verificar cifras publicadas.
- Análisis de imágenes con doble marcaje: la robustez frente a DsRed y anti-Toxoplasma permite procesar lotes heterogéneos de un mismo experimento sin reentrenar.
- Automatización de pipelines de microscopía en laboratorio: integrado en spaCR, el modelo se encadena con el resto del flujo de análisis de imágenes (carga, segmentación, medición) sin intervención manual.

## Benchmarks y rendimiento

La model card incluye una imagen (`cards/page1.png`) con puntuaciones frente al modelo stock, pero los valores numéricos no están disponibles en el texto proporcionado. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 1,2 GB, lo que sugiere pesos del orden de cientos de MB a 1 GB, pero no se confirma.
- GPU recomendadas: no disponible. Al derivar de Cellpose-SAM, es plausible que funcione en GPU de consumo, pero el autor no lo especifica.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: spaCR (librería `spacr`), que descarga y verifica los pesos en el primer uso. No se documentan exportaciones a ONNX, TensorRT ni otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento específico | Licencia | Disponibilidad |
|---|---|---|---|---|
| Toxoplasma PV v1 | Cellpose-SAM afinado | 229 campos de *T. gondii* (RH, ME49) | MIT | Hugging Face, vía spaCR |
| `cpsam_v2` (mouseland/cellpose-sam) | Cellpose-SAM stock | Generalista, sin afinado en Toxoplasma | no disponible en la información | Hugging Face |
| toxoplasma_pv_v4 | Cellpose-SAM afinado | Versión posterior, modelo PV por defecto en spaCR | no disponible en la información | Vía spaCR |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Es una versión anterior: el modelo PV por defecto en spaCR es `toxoplasma_pv_v4`; usar v1 solo tiene sentido para reproducir ejecuciones ya registradas.
- Dominio muy restringido: solo segmenta vacuolas parasitóforas de *Toxoplasma gondii* con marcaje DsRed o anti-Toxoplasma; no es un segmentador generalista.
- Entrenado con 229 campos de dos cepas (RH y ME49); el rendimiento en otras cepas, condiciones de cultivo o modalidades de imagen no está documentado.
- No hay información sobre sesgos, tasas de error, sensibilidad al ruido ni comportamiento en imágenes de baja relación señal/ruido.
- Riesgo de fallo silencioso: al ser un modelo de segmentación, los errores se manifiestan como máscaras incompletas o fusionadas, no como texto; conviene validar visualmente una muestra de campos.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda conservar la atribución al autor y al checkpoint de origen.
- No se documentan requisitos de hardware ni latencia, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/einarolafsson/toxoplasma-pv-segmentation-cpsam
- Checkpoint de partida `cpsam_v2`: https://huggingface.co/mouseland/cellpose-sam/blob/main/cpsam_v2
- Repositorio spaCR: https://github.com/EinarOlafsson/spacr
