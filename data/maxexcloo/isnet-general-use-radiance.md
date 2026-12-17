# maxexcloo/isnet-general-use-radiance

## Resumen

`maxexcloo/isnet-general-use-radiance` es una conversión del modelo IS-Net de segmentación de imágenes (`isnet-general-use.pth`) del repositorio DIS de xuebinqin, empaquetado en el formato de contenedor `.rad` que utiliza Radiance, un motor de inferencia de imágenes. El propósito del modelo es la generación de máscaras de sujeto (eliminación de fondo) mediante la tarea `/v1/images/mask` de Radiance. La conversión no altera los pesos originales: solo cambia el formato de almacenamiento.

El repositorio tiene un tamaño de 0,1 GB y contiene un único fichero `isnet-general-use.rad` de 90.628.096 bytes. La relevancia de este artefacto es limitada: no es un modelo nuevo, sino un contenedor de conveniencia para usuarios de Radiance. Además, según la propia model card, el contenedor requiere soporte de máscaras de sujeto en Radiance que todavía no está fusionado (PR #1332 en Codeberg), por lo que la versión estándar de Radiance no puede cargarlo actualmente.

No se dispone de información sobre arquitectura interna, número de parámetros, longitud de contexto ni datos de entrenamiento más allá de lo indicado en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentación de imágenes IS-Net; detalles no especificados en la información disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible (el fichero de conversión se genera con `u2net-bf16.recipe`, lo que sugiere bf16, pero no se confirma explícitamente) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | apache-2.0 |
| Formato de pesos | `.rad` (contenedor Radiance); pesos originales en `.pth` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. La model card indica únicamente que se trata de `isnet-general-use.pth` del repositorio `xuebinqin/DIS`, convertido a `.rad` mediante `rad-convert` con la receta `u2net-bf16.recipe` asociada al cambio StillDeadcode/radiance#1332. Dos conversiones produjeron ficheros idénticos byte a byte, lo que indica determinismo en el proceso de conversión.

No se proporcionan datos sobre el conjunto de entrenamiento, número de tokens o imágenes, técnicas de ajuste (RLHF, DPO u otras) ni innovaciones técnicas. El uso declarado es la generación de máscaras de sujeto para eliminación de fondo.

## Capacidades

- Segmentación de imágenes y generación de máscaras de sujeto (background removal) mediante el endpoint `/v1/images/mask` de Radiance.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión descriptiva, tool calling, agentes ni multilingüismo.
- No se documentan capacidades especiales adicionales (modo thinking, audio, etc.).

## Casos de uso

- Eliminación de fondo en imágenes de producto: el modelo genera una máscara de sujeto que permite recortar el objeto principal para catálogos de comercio electrónico. Es adecuado porque IS-Net está orientado a la segmentación de sujeto genérica.
- Procesamiento por lotes en pipelines de Radiance: integración del contenedor `.rad` en un flujo que llame a `/v1/images/mask` para generar máscaras de forma automatizada, siempre que se aplique el PR #1332 o una versión de Radiance que incluya el soporte.
- Edición fotográfica asistida: creación de máscaras para composición de capas en herramientas de retoque, usando la máscara como canal alfa.
- Preparación de datasets de visión: generación de máscaras de sujeto para etiquetado automático de imágenes en tareas de segmentación.
- Prototipado de aplicaciones de recorte: pruebas de concepto con Radiance para evaluar la calidad de la máscara antes de adoptar un modelo de segmentación más específico.
- Automatización de miniaturas: recorte de sujetos para generar avatares o miniaturas con fondo transparente en flujos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El fichero de pesos ocupa aproximadamente 90,6 MB, lo que sugiere requisitos moderados, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Radiance (con soporte de máscaras de sujeto, pendiente de fusión en el PR #1332). No se documentan otras opciones de despliegue.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo original IS-Net (`isnet-general-use.pth`) del repositorio `xuebinqin/DIS` es la referencia directa, pero no se incluyen datos comparativos de rendimiento.

## Limitaciones y advertencias

- El contenedor no es cargable por la versión estándar de Radiance: requiere el soporte de máscaras de sujeto del PR StillDeadcode/radiance#1332, que no está fusionado.
- No se documentan sesgos conocidos ni riesgos de alucinación (es un modelo de segmentación, no generativo de texto).
- No se documentan limitaciones de contexto ni de idioma (no aplica a texto).
- Licencia apache-2.0: permite uso comercial, pero la conversión no otorga derechos adicionales sobre los pesos originales de xuebinqin/DIS.
- Al ser una conversión de formato sin cambios en los pesos, la calidad de la máscara depende del modelo original IS-Net, no del contenedor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/maxexcloo/isnet-general-use-radiance
- Repositorio original DIS: https://github.com/xuebinqin/DIS
- Radiance: https://codeberg.org/StillDeadcode/radiance
- PR de soporte de máscaras de sujeto: https://codeberg.org/StillDeadcode/radiance/pulls/1332
