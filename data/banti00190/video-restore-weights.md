# Banti00190/video-restore-weights

## Resumen

`Banti00190/video-restore-weights` es un repositorio de pesos preempaquetados para restauración y reescalado de vídeo, publicado por el usuario Banti00190 en Hugging Face. No se trata de un modelo entrenado desde cero por el autor, sino de una colección de componentes que combinan pesos de restauración de vídeo basados en LTX-2.x (Lightricks), un decodificador VAE de LTX, un detector de objetos RF-DETR en formato ONNX y dos modelos de superresolución de la comunidad OpenModelDB (SPAN 2x y RealPLKSR 4x). El paquete está pensado para pipelines de restauración de vídeo con upscaling opcional hasta 1080p.

El repositorio ocupa 28,4 GB e incluye dos variantes de los pesos principales de restauración de vídeo en INT8: una destilada a 8 pasos y otra sin destilar a 15 pasos, ambas de 12,45 GiB. La licencia declarada es la LTX-2 Community License de Lightricks, con componentes adicionales sujetos a sus respectivas licencias upstream, lo que condiciona el uso comercial.

La relevancia del paquete es práctica: agrupa en un único repositorio los pesos necesarios para montar un pipeline de restauración de vídeo con superresolución, incluyendo checksums SHA-256 por fichero para verificación de integridad. No se dispone de información sobre arquitectura detallada, datos de entrenamiento ni benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pesos de restauración de vídeo basados en LTX-2.x, VAE LTX, detector RF-DETR, superresolución SPAN y RealPLKSR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 en los pesos de restauración de vídeo (`ltx-restore-alpha1-*`); resto en safetensors de precisión no especificada y ONNX |
| Idiomas soportados | no disponible |
| Licencia | LTX-2 Community License (Lightricks); componentes adicionales con licencias upstream propias |
| Formato de pesos | safetensors (`span-nomosuni-2x`, `realplksr-nomoswebphoto-4x`, `vae-decoder-full`, `vae`, `ltx-restore-alpha1-distill8-int8`, `ltx-restore-alpha1-int8`) y ONNX (`rfdetr-v6`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni el proceso de entrenamiento en la model card. Los pesos de restauración de vídeo se etiquetan como derivados de LTX-2.x, con dos variantes: una destilada a 8 pasos (`ltx-restore-alpha1-distill8-int8`) y otra sin destilar a 15 pasos (`ltx-restore-alpha1-int8`), ambas cuantizadas a INT8. Se incluyen además los pesos del VAE de LTX (`vae.safetensors`, 1,37 GiB) y su decodificador completo (`vae-decoder-full.safetensors`, 36,9 MiB).

El paquete incorpora un detector de objetos RF-DETR v6 en ONNX (125,7 MiB) y dos modelos de superresolución de OpenModelDB: `2xNomosUni_span_multijpg` (SPAN, 1,6 MiB) para upscaling rápido 2x y `4xNomosWebPhoto_RealPLKSR` (28,2 MiB) para upscaling de detalle 4x. No se documentan número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Restauración de vídeo: pesos principales orientados a la restauración de vídeo, con variante destilada de 8 pasos (más rápida) y variante de 15 pasos (sin destilar).
- Superresolución opcional hasta 1080p (1K): upscaling 2x rápido mediante SPAN y upscaling 4x de detalle mediante RealPLKSR.
- Detección de objetos: el modelo RF-DETR v6 en ONNX permite detección en el pipeline, presumiblemente para guiar o condicionar la restauración.
- Decodificación VAE: se incluyen los pesos del VAE de LTX y su decodificador completo.
- Verificación de integridad: checksums SHA-256 publicados para cada fichero.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Restauración de archivo audiovisual: aplicar los pesos `ltx-restore-alpha1-int8` o `ltx-restore-alpha1-distill8-int8` sobre metraje antiguo o degradado para recuperar detalle y reducir artefactos de compresión.
- Upscaling de vídeo a 1080p: combinar la restauración con `span-nomosuni-2x` para un 2x rápido o con `realplksr-nomoswebphoto-4x` para un 4x con mayor énfasis en detalle, según el equilibrio velocidad/calidad requerido.
- Preprocesado para pipelines de visión por computador: usar `rfdetr-v6.onnx` para detección de objetos sobre fotogramas restaurados, por ejemplo en analítica de vídeo o seguimiento.
- Restauración de vídeo en producción con requisitos de latencia: la variante destilada de 8 pasos reduce el número de pasos de inferencia frente a la de 15, adecuada para procesamiento por lotes o cuasi tiempo real.
- Integración en flujos de postproducción: el VAE y su decodificador permiten reconstruir fotogramas dentro de pipelines basados en modelos latentes de vídeo.
- Distribución verificable de pesos: los checksums SHA-256 por fichero facilitan la validación de integridad en despliegues automatizados y entornos con requisitos de cadena de suministro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los pesos principales de restauración ocupan 12,45 GiB cada uno en INT8, por lo que se requiere al menos esa cantidad de memoria solo para cargarlos, más el VAE (1,37 GiB) y el decodificador.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no confirmada; el tamaño de los pesos INT8 (12,45 GiB) sugiere que no caben en GPUs de consumo con 8-12 GB de VRAM, y requerirían al menos 16-24 GB.
- Opciones de despliegue: no disponible; el repositorio incluye un componente ONNX (`rfdetr-v6.onnx`) y pesos safetensors, pero no se documentan runtimes concretos (vLLM, llama.cpp, Ollama, TGI u otros).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de restauración de vídeo ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia restrictiva: la LTX-2 Community License de Lightricks condiciona el uso comercial; es necesario revisar sus términos antes de desplegar en producción.
- Licencias heterogéneas: los componentes upstream (RF-DETR, pesos de OpenModelDB) tienen licencias propias que deben cumplirse por separado.
- Ausencia de documentación técnica: no se detallan arquitectura, entrenamiento, idiomas ni benchmarks, lo que dificulta evaluar la calidad esperada.
- Sesgos y alucinación: no documentados; al ser un modelo de restauración de vídeo, el riesgo relevante es la introducción de artefactos o detalles inventados durante el upscaling, no la alucinación textual.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- Autor único sin historial verificable en la información disponible.
- Fecha de creación futura (2026-12-08) en los metadatos, lo que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Banti00190/video-restore-weights
- OpenModelDB (pesos de superresolución de referencia): no se proporciona URL directa en la información disponible
- RF-DETR: no se proporciona URL directa en la información disponible
- LTX-2 Community License (Lightricks): no se proporciona URL directa en la información disponible
