# divinetribe/mobius-1-flash-MLX-6bit

## Resumen

MOBIUS-1 Flash (MLX 6-bit) es una compilación en formato MLX del modelo vllm-sr/mobius-1-flash, un decision model de arquitectura Loop Transformer con 9.000 millones de parámetros. Lo distribuye el usuario de Hugging Face divinetribe, mientras que los pesos y el diseño originales son del MOBIUS Team. El modelo no genera texto libre: recibe un texto, una imagen, un PDF o un vídeo y devuelve probabilidades para preguntas estructuradas de nueve tipos distintos (Choice, Yes/No o `noul`, Score, Set, Extract, Span, Verify, Relation, Box y Track).

El propósito del modelo es la clasificación zero-shot multimodal con salida probabilística: en lugar de responder con una frase, emite la probabilidad de cada opción, lo que lo hace apto para pipelines de enrutamiento, validación y extracción estructurada. La cuantización a 6 bits en formato MLX affine con grupos de 64 reduce los pesos a 7,9 GiB, manteniendo la red de visión, las normalizaciones, las convoluciones, la readout y las extensiones en su precisión original.

Esta compilación es relevante porque permite ejecutar el modelo en Apple Silicon con un runner nativo en MLX y reproduce la salida del código PyTorch de referencia en FP32 en las 47 preguntas de la batería de validación publicada (texto, imagen, PDF y vídeo), con una desviación media de probabilidad de 0,0039.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (32 capas de pesos; las capas 4-15 forman tres bucles de cuatro que se ejecutan dos veces, con profundidad efectiva de 44 capas; atención completa cada cuarta capa y gated delta attention en el resto) |
| Parametros totales | 9B (según model card; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX affine, grupos de 64) en proyecciones y embedding de la red de texto; visión, normas, convoluciones, readout y extensiones en precisión original |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model-*.safetensors para la red de texto; vision/model.safetensors para el codificador de visión; readout.safetensors) |

## Arquitectura y entrenamiento

La red de texto tiene 32 capas de pesos. Las capas 4 a 15 forman tres bucles de cuatro capas que se ejecutan dos veces, de modo que el modelo opera con una profundidad efectiva de 44 capas. En cada vuelta se aplica la actualización `x = x + 0.5 * (F(x) - x)`, que mezcla la salida de la capa con la entrada. Una de cada cuatro capas usa atención completa bidireccional; el resto emplea gated delta attention, implementado en un kernel de Metal en FP32 dentro de `mobius_flash_mlx/kernels.py`. El estado se lee una sola vez y cada pregunta parte de las keys, values y memorias que deja cada capa y cada vuelta, viendo el estado completo y a sí misma, nunca a otra pregunta. La respuesta se lee en el último token de cada pregunta a través de `readout.safetensors`. Las normas, convoluciones, regla delta, atención entre preguntas y mezcla de bucles se ejecutan en FP32 igual que en el original.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Como innovación destacable, la compilación 6-bit se valida frente al código PyTorch original en FP32 (`modeling_mobius.py`, cargado con `trust_remote_code`): la build MLX 6-bit acierta 47/47 respuestas y 39/39 en Choice/Yes-No/Score, con una desviación media de probabilidad de 0,0039 y máxima de 0,0360, comparable a la desviación del propio PyTorch en BF16 (media 0,0009, máxima 0,0119). En vídeo (clip elk, Track sobre 14 momentos más una Choice y una Yes/No), la 6-bit mantiene 14/14 en visibilidad y 2/2 en el resto de respuestas, con cambios máximos de 0,023 en probabilidad de visibilidad y 0,014 en bordes de caja. Una build de 4 bits mantuvo solo 46/47 (97,9 %, falló hubble/color) y por eso no se publica.

## Capacidades

- Clasificación zero-shot con salida en probabilidad en nueve tipos de pregunta: Choice, Yes/No (`noul`, probabilidad de "sí"), Score, Set, Extract, Span, Verify, Relation, Box y Track.
- Entrada multimodal: texto, imagen, PDF (mediante `pypdfium2`) y vídeo (mediante `opencv-python-headless`).
- Localización espacial: `box` devuelve bordes de caja como fracciones del lado del fotograma; `track` sigue objetos a lo largo de momentos de un vídeo con probabilidad de visibilidad.
- Extracción estructurada: `extract` y `span` recuperan fragmentos del texto de entrada; `relation` y `verify` validan relaciones y afirmaciones.
- Procesamiento de múltiples preguntas sobre el mismo estado sin contaminación cruzada: cada pregunta parte de las keys, values y memorias compartidas y solo se ve a sí misma.
- Soporte de agentes o tool calling: no disponible. La interfaz `decide` devuelve probabilidades por campo, no llamadas a funciones.
- Multilingüismo: no disponible (los idiomas no están declarados en la ficha).

## Casos de uso

- Enrutamiento de tickets de soporte: `model.decide` con un campo Choice entre equipos (por ejemplo `returns` frente a `billing`) y un campo `noul` de enfado, tal como muestra el ejemplo de la model card, asigna cada mensaje al equipo con probabilidad asociada.
- Validación de documentos: sobre una factura en PDF se pueden lanzar preguntas de tipo Score o Extract para comprobar campos y asignar una probabilidad de cumplimiento sin generar texto libre.
- Anotación automática de imágenes: los tipos `box` y `noul` localizan objetos y responden preguntas de presencia (el ejemplo de Hubble detecta el telescopio espacial y si la Tierra es visible).
- Seguimiento de objetos en vídeo: `track` sobre 14 momentos del clip elk devuelve cajas y probabilidad de visibilidad en 14/14, útil para vigilancia o análisis de escenas.
- Moderación y triaje de contenido: preguntas `noul` y `choice` sobre textos o vídeos proporcionan probabilidades calibradas para decidir si un contenido pasa a revisión humana.
- Enriquecimiento de bases de conocimiento: `relation` (relaciones entre跟鞋 entidades), `extract` y `span` sobre PDFs extraen entidades y vínculos sin necesidad de un LLM generativo, con menor riesgo de invención al no producir texto libre.
- Clasificación zero-shot sin etiquetas: para una categoría nueva basta con describir criterios en el campo `criteria` de una pregunta Choice, sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible. La model card sí publica una validación de fidelidad de cuantización frente a la implementación PyTorch de referencia en FP32:

| Build | Mismas respuestas que la referencia | Choice / Yes-No / Score | Desviación media de probabilidad | Desviación máxima de probabilidad |
| --- | ---: | ---: | ---: | ---: |
| MLX FP32 | 47/47 | 39/39 | 0,0001 | 0,0023 |
| MLX BF16 | 47/47 | 39/39 | 0,0012 | 0,0174 |
| MLX 8-bit | 47/47 | 39/39 | 0,0015 | 0,0220 |
| MLX 6-bit | 47/47 | 39/39 | 0,0039 | 0,0360 |
| 4-bit (no publicada) | 46/47 | 38/39 | 0,0180 | 0,2142 |
| PyTorch BF16 (referencia de escala) | 47/47 | 39/39 | 0,0009 | 0,0119 |

Vídeo (clip elk, Track sobre 14 momentos, más Choice y Yes/No):

| Build | Visibilidad correcta | Cambio máximo prob. visible | Cambio máximo borde de caja | Resto de respuestas |
| --- | ---: | ---: | ---: | ---: |
| MLX BF16 | 14/14 | 0,015 | 0,013 | 2/2 |
| MLX 8-bit | 14/14 | 0,015 | 0,016 | 2/2 |
| MLX 6-bit | 14/14 | 0,023 | 0,014 | 2/2 |
| 4-bit (no publicada) | 14/14 | 0,044 | 0,209 | 2/2 |
| PyTorch BF16 | 14/14 | 0,006 | 0,007 | 2/2 |

## Requisitos de hardware

- VRAM/unified memory: pesos en disco de 7,9 GiB. Pico de memoria de 9,9 GB en el conjunto de prueba (la fotografía y el PDF son las entradas más pesadas).
- GPU recomendadas: Apple Silicon. La model card reporta mediciones en un Apple M5 Max con 128 GB de memoria unificada.
- Caben en consumer GPU: no disponible. La build es MLX, orientada a Apple Silicon; no se ha publicado resultado para GPU NVIDIA.
- Opciones de despliegue: el runner `mobius_flash_mlx` (instalación con `pip install mlx numpy pillow tokenizers huggingface_hub`, descarga con `hf download` y ejecución con `python -m mobius_flash_mlx . request.json`). Variantes publicadas: MLX BF16, MLX 8-bit y MLX 6-bit (esta). No se documentan vLLM, llama.cpp ni Ollama para esta build.
- Latencia y throughput: primer ejemplo de la model card (2 preguntas, 173 tokens), en caliente: 122 ms. Fotografía con 7 preguntas incluyendo Box (primera ejecución): 2,0 s. Son ejecuciones individuales, sin promediar.

## Comparativa con modelos similares

| Aspecto | MOBIUS-1 Flash MLX 6-bit | MOBIUS-1 Flash MLX 8-bit | MOBIUS-1 Flash MLX BF16 | MOBIUS-1 Flash 4-bit (no publicada) |
| --- | --- | --- | --- | --- |
| Tamaño en disco | 7,9 GiB | no disponible | no disponible | no disponible |
| Acierto vs. referencia (47 preguntas) | 47/47 | 47/47 | 47/47 | 46/47 |
| Desviación media de prob. | 0,0039 | 0,0015 | 0,0012 | 0,0180 |
| Desviación máxima de prob. | 0,0360 | 0,0220 | 0,0174 | 0,2142 |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Disponibilidad | Publicada | Publicada | Publicada | No publicada |

Comparativa con otros modelos de clasificación zero-shot multimodal (CLIP, SigLIP o similares): no disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 6 bits eleva la desviación máxima de probabilidad hasta 0,0360 frente a FP32, un factor de ~15 sobre la desviación del PyTorch BF16 (0,0119). Aceptable para decisiones, pero conviene umbrales calibrados si se usan probabilidades en producción.
- Los idiomas soportados no están declarados: se desconoce su comportamiento fuera del inglés empleado en los ejemplos de la model card.
- Longitud de contexto no documentada: no hay cifra publicada del máximo de tokens por estado o pregunta.
- La model card advierte que el 4-bit no alcanza la barra de calidad del proyecto (97,9 % de respuestas iguales); si se necesita cuantizar más agresivamente, debe reevaluarse.
- El modelo no es generativo: no sirve para producción de texto libre, resúmenes ni conversación; su interfaz `decide` devuelve probabilidades para preguntas estructuradas.
- Requiere Apple Silicon y la librería `mlx`; no hay soporte documentado para GPUs NVIDIA ni para vLLM o llama.cpp.
- Las cifras de rendimiento de la model card son ejecuciones individuales ("single runs, not averaged") en un M5 Max de 128 GB, no promedios.
- El recuento de parámetros (9B) aparece en la model card sin verificar y no debe usarse para inferir tamaño de pesos o memoria.
- Los datos de descargas y estrellas de la model card mezclan métricas del autor con esta build, que registra 0 descargas.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/mobius-1-flash-MLX-6bit
- Modelo base: https://huggingface.co/vllm-sr/mobius-1-flash
- Build BF16: https://huggingface.co/divinetribe/mobius-1-flash-MLX-bf16
- Build 8-bit: https://huggingface.co/divinetribe/mobius-1-flash-MLX-8bit
- Perfil del autor: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
