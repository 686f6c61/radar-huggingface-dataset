# ADadras/anivision-binary

## Resumen

AniVision Binary Classifier es un adaptador de clasificación de vídeo desarrollado por ADadras en el marco del proyecto de investigación AniVision de la Universidad de Ciencias Aplicadas de Alta Austria (USTP). El modelo asigna una etiqueta binaria, Animation o Live-Action, a un intervalo de vídeo, resolviendo la tarea de distinguir animación de imagen real en material audiovisual de archivo.

El sistema no es un modelo completo, sino un tensor bundle de AniVision que se carga sobre el modelo base facebook/dinov3-vith16plus-pretrain-lvd1689m (DINOv3 ViT-H/16+ preentrenado en LVD-1689M). El repositorio contiene los pesos LoRA de query y value, un pooling de atención temporal y la cabeza de clasificación; los pesos del modelo base no se distribuyen aquí y deben obtenerse por separado del repositorio de Meta.

Es relevante porque aborda una tarea concreta de análisis cinematográfico y de archivo con un enfoque de adaptación eficiente (LoRA) sobre un backbone de visión de última generación, con métricas publicadas sobre un corpus de películas efímeras y un protocolo de inferencia reproducible mediante el script `infer.py`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (query y value) + pooling de atención temporal + cabeza de clasificación sobre DINOv3 ViT-H/16+ |
| Parámetros totales | no disponible (solo se distribuyen los pesos del adaptador, no los del base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana temporal de 32 fotogramas por clip en modo completo |
| Tipos de cuantización | no disponible; inferencia en BF16 en GPU CUDA y FP32 en CPU |
| Idiomas soportados | no disponible (tarea de clasificación visual, no lingüística) |
| Licencia | dinov3-license (license: other) |
| Formato de pesos | safetensors (tensor bundle de AniVision); el modelo base se carga desde `dinov3_vith16plus_pretrain_lvd1689m.pth` |

## Arquitectura y entrenamiento

El modelo parte de DINOv3 ViT-H/16+ preentrenado en el dataset LVD-1689M, un backbone de visión transformer de tipo ViT-H/16+. Sobre él se aplica un adaptador AniVision que incluye pesos LoRA en las proyecciones de query y value de la atención, un mecanismo de pooling de atención temporal para agregar información a lo largo de la secuencia de fotogramas y una cabeza de clasificación binaria con salidas Animation y Live-Action.

La inferencia se realiza en modo completo evaluando clips consecutivos de 32 fotogramas y añadiendo un clip final alineado al final si es necesario; la etiqueta del intervalo se decide por voto mayoritario, con desempate por probabilidad media de ventana y, si persiste, por orden de clase. También existe un modo central que clasifica únicamente el clip central. Los detalles del entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; el modelo se desarrolló para el proyecto AniVision y se evaluó sobre películas retenidas del corpus de investigación de cine efímero.

## Capacidades

- Clasificación binaria de vídeo en dos clases: Animation y Live-Action.
- Procesamiento de intervalos de vídeo con ventanas de 32 fotogramas y agregación temporal por voto mayoritario.
- Modo de evaluación completo (múltiples clips consecutivos) y modo central (un único clip).
- Inferencia en GPU CUDA con BF16 y en CPU con FP32.
- Soporte de entrada de vídeo con tasa de fotogramas constante y intervalo mínimo de seis fotogramas.
- Relleno de entradas cortas repitiendo el último fotograma.
- No dispone de generación de texto, tool calling, capacidades de agente, multilingüismo ni modos de razonamiento.

## Casos de uso

- Catalogación de archivos fílmicos: clasificar automáticamente intervalos de películas de archivo como animación o imagen real para enriquecer metadatos de una filmoteca o archivo histórico, aprovechando la ventana de 32 fotogramas y el voto mayoritario por intervalo.
- Investigación en historia del cine: cuantificar la proporción de animación frente a imagen real en corpus de cine efímero, como en el propio proyecto AniVision, con métricas reproducibles mediante `infer.py`.
- Segmentación preliminar de material para restauración: identificar qué tramos de una película requieren tratamiento específico de animación o de imagen real antes de procesos de restauración o digitalización.
- Filtrado de contenido en plataformas: etiquetar automáticamente clips subidos por usuarios como animación o imagen real para alimentar sistemas de recomendación o de moderación.
- Análisis de programación televisiva: procesar emisiones grabadas y obtener la proporción de animación por franja horaria o por programa, usando el modo completo sobre vídeos largos.
- Control de calidad en pipelines de postproducción: verificar que un montaje mantiene la coherencia de técnica (animación o imagen real) en los intervalos esperados, detectando inserciones no previstas.
- Docencia e investigación académica: disponer de un clasificador binario reproducible con pesos LoRA ligeros y script de inferencia incluido para experimentos sobre corpus propios de películas.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint de este repositorio (semilla 1, no media de cinco semillas):

| Protocolo de test | Intervalos | Macro F1 | Accuracy |
|---|---:|---:|---:|
| Intervalo completo | 2000 | 0.9068 | 0.9070 |
| Clip central | 2000 | 0.8963 | 0.8965 |

La métrica principal es Macro F1, que otorga el mismo peso a cada clase. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- GPU CUDA con soporte de BF16 para reproducir la precisión evaluada; en CPU se ejecuta en FP32 con mayor lentitud.
- No se especifica VRAM estimada en la información proporcionada; el modelo base ViT-H/16+ es un transformer de visión de gran tamaño, por lo que se recomienda una GPU con memoria suficiente para cargar el backbone completo más el adaptador.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del backbone ViT-H/16+ se espera que requiera GPU de gama alta (A100, H100 o similar), aunque no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia local mediante el script `infer.py` incluido en el repositorio, con Python 3.11 y las dependencias de `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. El modelo es un adaptador específico de clasificación binaria de animación frente a imagen real sobre DINOv3, y no se han documentado alternativas equivalentes en la información suministrada.

## Limitaciones y advertencias

- El modelo solo distingue Animation de Live-Action; no fue entrenado para identificar composiciones híbridas como tercera clase ni para localizar transiciones dentro de un vídeo.
- La evaluación se realizó sobre películas retenidas del corpus de investigación AniVision de cine efímero; el rendimiento en otras colecciones no está establecido.
- Los vídeos y anotaciones del archivo no se incluyen en el repositorio.
- Los pesos del modelo base DINOv3 no se distribuyen aquí; deben solicitarse al repositorio de Meta y cargarse desde el archivo `dinov3_vith16plus_pretrain_lvd1689m.pth`, que no es el mismo formato que la exportación de Transformers en Hugging Face.
- La licencia es dinov3-license (license: other), con términos aplicables del acuerdo de licencia de DINOv3; es necesario revisar las restricciones de uso comercial antes de desplegarlo en producción.
- Requiere fuentes de vídeo con tasa de fotogramas constante y un intervalo mínimo de seis fotogramas.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe, al ser una tarea de clasificación visual.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo recién publicado y sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/ADadras/anivision-binary
- Repositorio DINOv3 de Meta: https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/91ffb6803c74aeb6927209b82560142743763dd7/LICENSE.md
- Proyecto AniVision (USTP): https://research.ustp.at/en/projects/anivision
- Modelo base en Hugging Face: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
