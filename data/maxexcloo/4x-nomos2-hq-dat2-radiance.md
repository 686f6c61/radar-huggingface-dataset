# maxexcloo/4x-nomos2-hq-dat2-radiance

## Resumen

4x-nomos2-hq-dat2-radiance es una conversión de formato del modelo de superresolución de imagen Phips/4xNomos2_hq_dat2, publicado por el usuario maxexcloo. No se trata de un modelo nuevo ni de un reentrenamiento: los pesos son idénticos a los del modelo original y el único cambio es el empaquetado en un contenedor `.rad` propio de Radiance, una herramienta de inferencia de imágenes. El repositorio tiene un tamaño de 0,0 GB y el fichero de pesos declarado ocupa 27.648.000 bytes.

El modelo base es un upscaler de factor 4x basado en la arquitectura DAT2 (Deep Aggregation Transformer de segunda generación), orientado a tareas de image-super-resolution. La conversión se realizó con la herramienta `rad-convert` de Radiance 2.7.0 y la receta `data/recipes/*-bf16.recipe`, lo que indica que los pesos se almacenan en BF16. El autor indica que dos conversiones consecutivas produjeron ficheros byte-idénticos, lo que aporta una garantía de reproducibilidad del proceso.

La relevancia de esta ficha es limitada y muy específica: sirve a quienes despliegan Radiance y quieren usar el upscaler 4xNomos2 sin pasar por el proceso de conversión. Para cualquier otro stack (PyTorch, ONNX, ComfyUI, A1111) lo razonable es usar el repositorio original de Phips. No hay información publicada sobre benchmarks, datos de entrenamiento ni idiomas, y el modelo no procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DAT2 (Deep Aggregation Transformer, generacion 2) para superresolucion de imagen; pesos en BF16 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | BF16 (unico formato publicado en este repo); no se documentan otras cuantizaciones |
| Idiomas soportados | no aplica (no procesa lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | contenedor `.rad` (Radiance); fichero `dat-4x-nomos2-hq.rad` de 27.648.000 bytes, SHA-256 `99237ae526e5bb3b4b8fc96e7ccedb9766d642c5923e3bed9e4725f2904a717e` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Phips/4xNomos2_hq_dat2, un upscaler de factor 4x basado en DAT2. Esta familia de modelos sustituye la atención densa de los transformers de imagen por mecanismos de agregación y ventanas de atención locales, lo que reduce el coste computacional en resolución alta manteniendo la calidad de reconstrucción. El modelo está pensado para restaurar detalle en imágenes de baja resolución y ampliarlas por cuatro en cada eje.

No se dispone de información sobre el dataset de entrenamiento, el número de imágenes, las funciones de pérdida ni si hubo etapas de ajuste fino perceptual o adversarial. La model card de este repositorio no documenta nada de ello y solo describe la conversión de formato. El autor confirma que los pesos no se han modificado respecto al original, únicamente el contenedor, y que la conversión se ejecutó dos veces con resultado byte-idéntico usando `rad-convert` de Radiance 2.7.0 con la receta BF16.

## Capacidades

- Superresolución de imagen con factor de escala 4x.
- Restauración de detalle en imágenes comprimidas o de baja resolución.
- Procesamiento por imagen completa, sin componentes de texto ni de lenguaje.
- Integración con el endpoint `/v1/images/edits` de Radiance, según indica la model card.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta agentes ni flujos multi-turno.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión de alto nivel, audio ni vídeo.

## Casos de uso

- Restauración de fotografías antiguas o escaneadas: el modelo amplía la imagen por cuatro en cada eje, lo que permite recuperar detalle en documentos y fotos digitalizadas antes de imprimirlas o archivarlas.
- Mejora de miniaturas y assets web: útil para reescalar imágenes pequeñas a resoluciones de retina sin volver a generarlas, siempre que el contenido original tenga suficiente información.
- Preparación de imágenes para impresión: al multiplicar la resolución por cuatro, una imagen de 512x512 pasa a 2048x2048, suficiente para formatos pequeños de impresión.
- Limpieza de capturas y material de archivo digital: reduce el aspecto borroso de imágenes comprimidas con JPEG agresivo antes de incluirlas en informes o presentaciones.
- Pipeline de preprocesado en visión por computador: como paso previo a modelos de detección o segmentación que se benefician de mayor resolución de entrada.
- Despliegue dentro de Radiance: para equipos que ya usan esta herramienta de inferencia y quieren invocar el upscaler a través de su API de edición de imágenes sin convertir pesos por su cuenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El fichero de pesos ocupa unos 27,6 MB, por lo que el modelo es muy ligero en almacenamiento; el consumo en VRAM depende del tamaño de la imagen de entrada y de la implementación.
- GPU recomendadas: no disponible. Por el tamaño del fichero, cualquier GPU con soporte BF16 debería poder cargarlo; no se documentan requisitos mínimos.
- Compatibilidad con GPU de consumo: previsiblemente sí en la mayoría de tarjetas modernas, pero no hay confirmación del autor.
- Opciones de despliegue: Radiance 2.7.0 o superior mediante el contenedor `.rad`; para otros stacks hay que usar el repositorio original Phips/4xNomos2_hq_dat2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Factor | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| maxexcloo/4x-nomos2-hq-dat2-radiance | 4x | `.rad` (BF16) | CC BY 4.0 | Hugging Face, conversión de un tercero |
| Phips/4xNomos2_hq_dat2 | 4x | pesos originales del autor base | no verificada en esta ficha | Hugging Face, repositorio original |
| Otros upscalers 4x de la familia DAT2 | 4x | variable | variable | no disponible |

La comparación relevante es con el repositorio original de Phips: misma arquitectura y mismos pesos, distinto contenedor. Cualquier otra alternativa (Real-ESRGAN, SwinIR, HAT) queda fuera de la información disponible y no se compara aquí con datos.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: no aporta mejoras de calidad respecto a Phips/4xNomos2_hq_dat2.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día; no hay evidencia de uso en producción.
- No se documentan sesgos, pero al ser un upscaler puede amplificar artefactos, halos y ruido presentes en la imagen de entrada, así como inventar texturas plausibles en zonas con poca información.
- Riesgo de alucinación visual: en caras, texto y patrones finos el modelo puede generar detalle que no estaba en el original.
- Solo se publica BF16 en contenedor `.rad`; no hay GGUF, ONNX ni safetensors en este repositorio.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero el autor de la conversión no concede derechos adicionales sobre los pesos originales; conviene revisar la licencia del repositorio base.
- No hay información sobre idiomas porque el modelo no procesa texto; cualquier expectativa en ese sentido es un error de categoría.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maxexcloo/4x-nomos2-hq-dat2-radiance
- Modelo base: https://huggingface.co/Phips/4xNomos2_hq_dat2
- Herramienta Radiance: https://codeberg.org/StillDeadcode/radiance
