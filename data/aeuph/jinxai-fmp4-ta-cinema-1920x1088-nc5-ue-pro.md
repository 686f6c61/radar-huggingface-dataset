# AEUPH/jinxai-fmp4-ta-cinema-1920x1088-nc5-ue-pro

## Resumen

AEUPH/jinxai-fmp4-ta-cinema-1920x1088-nc5-ue-pro es un adaptador de tipo LoRA (identificado en la model card como "NC5-UE-Pro") entrenado sobre vídeo MP4 a resolución nativa 1920x1088, sin redimensionado ni recorte, a partir de tres vídeos y 729 fotogramas decodificados con la palabra clave `ta_portrait_motion`. Lo publica el usuario AEUPH bajo licencia Apache 2.0 y está orientado a su uso en el ecosistema de generación de vídeo de Tensor.Art, con una versión FP16 del adaptador declarada como compatible con esa plataforma.

El repositorio tiene un tamaño de 0,0 GB y no incluye pesos del modelo base: solo se mencionan dos ficheros safetensors de aproximadamente 16 MB (`adapter.nc5ue_pro.safetensors` y `tensorart_compatible_fp16_lora.safetensors`). La model card reporta una pérdida de validación de 0,000312 sin variación entre el inicio y el final del entrenamiento (`val_cos=1.00000`), dato que conviene interpretar con cautela dado el tamaño mínimo del conjunto de entrenamiento.

Su relevancia es limitada fuera del contexto para el que fue creado: no es un modelo de lenguaje ni un modelo fundacional, sino un adaptador de ajuste fino para un modelo de difusión de vídeo no especificado en la información disponible. No consta pipeline, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo base de generación de vídeo no especificado |
| Parametros totales | No disponible (adaptador de 16,13 MB en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuye una variante FP16 (`tensorart_compatible_fp16_lora.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter.nc5ue_pro.safetensors`, `tensorart_compatible_fp16_lora.safetensors`) |

## Arquitectura y entrenamiento

La información disponible describe un adaptador LoRA entrenado sobre Vultr con una GPU NVIDIA A16, utilizando exclusivamente vídeos MP4 ubicados en la raíz `F:/` que compartían la palabra clave de nombre de fichero `ta_portrait_motion`. El entrenamiento se realizó a resolución nativa exacta de 1920x1088 con "zero resize, zero crop, zero frame cap", sobre 3 vídeos y 729 fotogramas reales decodificados.

La model card reporta una pérdida de validación de 0,000312 al inicio y 0,000312 al final (-0,0 %) con `val_cos=1.00000`. Este resultado, junto con el volumen tan reducido del conjunto de entrenamiento (tres vídeos), sugiere un ajuste muy estrecho a los datos de muestra y no permite inferir capacidad de generalización. No se especifica el modelo base sobre el que se aplica el LoRA, ni la arquitectura del mismo (UNet, DiT u otra), ni detalles del optimizador, tasa de aprendizaje o número de pasos.

## Capacidades

- Generación o modificación de vídeo a resolución nativa 1920x1088 mediante un adaptador LoRA, siempre que se combine con el modelo base correspondiente (no identificado en la información disponible).
- Preservación de resolución sin redimensionado ni recorte ("zero-resize, zero-crop"), lo que evita artefactos de interpolación en el pipeline de datos.
- Compatibilidad declarada con Tensor.Art mediante la variante FP16 del adaptador.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Ajuste de estilo o movimiento en un pipeline de generación de vídeo con Tensor.Art: el adaptador FP16 puede cargarse en la plataforma para reproducir el patrón de movimiento aprendido de `ta_portrait_motion` en nuevas generaciones, siempre que se disponga del modelo base compatible.
- Reproducción de una estética cinematográfica concreta a 1920x1088: al haberse entrenado sin redimensionado ni recorte, el adaptador está pensado para mantener la relación de aspecto y la resolución originales del material de referencia.
- Experimentación en investigación sobre ajuste fino de modelos de vídeo con conjuntos muy pequeños: sirve como ejemplo reproducible de entrenamiento LoRA sobre 729 fotogramas en una GPU A16 de gama media.
- Pruebas de compatibilidad de adaptadores LoRA entre formatos: el repositorio incluye dos variantes (NC5-UE-Pro y FP16 compatible con Tensor.Art) que permiten comparar la fidelidad de carga entre entornos.
- Integración en flujos de trabajo de estudio de vídeo mediante el Space asociado (`jinxai-wan-nc5-ue-pro-video-studio`), que actúa como interfaz de demostración.
- Evaluación de sobreajuste en adaptadores de bajo rango: el caso, con pérdida de validación constante y `val_cos=1.00000`, es útil como ejemplo didáctico de métricas que no reflejan generalización cuando el conjunto de validación es mínimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento: pérdida de validación de 0,000312 (sin cambio) y `val_cos=1.00000`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende íntegramente del modelo base de vídeo sobre el que se aplique el LoRA, que no se especifica.
- GPU recomendadas: no disponible para inferencia. El entrenamiento se realizó en una NVIDIA A16 (Vultr), GPU de gama profesional con 16 GB de VRAM.
- Encaje en GPU de consumo: no se puede determinar sin conocer el modelo base; el adaptador en sí ocupa unos 16 MB.
- Opciones de despliegue: Tensor.Art (variante FP16 declarada compatible) y el Space de Hugging Face `AEUPH/jinxai-wan-nc5-ue-pro-video-studio`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un adaptador de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica el modelo base ni incluye adaptadores comparables de la misma categoría.

## Limitaciones y advertencias

- Conjunto de entrenamiento mínimo (3 vídeos, 729 fotogramas): riesgo alto de sobreajuste y de escasa generalización a nuevas entradas.
- La pérdida de validación constante (0,000312) y `val_cos=1.00000` no son indicadores fiables de calidad; probablemente reflejan una validación sobre datos muy próximos a los de entrenamiento.
- No se especifica el modelo base: sin él, el adaptador no es utilizable de forma autónoma.
- No hay información sobre sesgos, idiomas, ni evaluación cualitativa de los vídeos generados.
- Licencia Apache 2.0: permite uso comercial del adaptador, pero el uso del modelo base puede estar sujeto a su propia licencia, no detallada aquí.
- Repositorio con 0 descargas y 0 likes y tamaño de 0,0 GB: no hay evidencia de validación por parte de la comunidad.
- No se documenta pipeline ni configuración de inferencia recomendada (escala del LoRA, pasos, scheduler).
- Fecha de creación registrada como 2026-12-22, posterior a la fecha habitual de publicación; conviene verificar la procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AEUPH/jinxai-fmp4-ta-cinema-1920x1088-nc5-ue-pro
- Space de demostración: https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
