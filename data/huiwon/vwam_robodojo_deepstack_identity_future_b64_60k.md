# huiwon/vwam_robodojo_deepstack_identity_future_b64_60k

## Resumen

vwam_robodojo_deepstack_identity_future_b64_60k es un world-action model (modelo de mundo con salida de acciones) orientado a robótica, publicado por el usuario huiwon en Hugging Face. Se trata de un checkpoint final de entrenamiento, no de un modelo conversacional: combina un backbone de difusión de vídeo con un ActionDiT que genera acciones a partir de latentes futuros. Forma parte de la receta de publicación RLDX-2-VWAM de noviembre de 2026, aplicada sobre el conjunto de datos RoboDojo.

La innovación principal es la integración DeepStack: el backbone de vídeo, hasta la capa 21, actúa como codificador, y la salida de esa capa se inyecta como filas de contexto dentro del ActionDiT. Las salidas de las capas 6, 11 y 16 se suman a esas filas tras los bloques 0, 1 y 2 del ActionDiT. Las filas de contexto corresponden únicamente a los dos latentes ruidosos del horizonte de acción (160 tokens), sin fila para el latente de condicionamiento limpio.

El repositorio ocupa 95,2 GB e incluye solo el checkpoint final (iteración 60.000) en formato torch DistributedCheckpoint con dos rangos, junto con el planificador y el estado del entrenador. No se incluye el estado del optimizador. La licencia es "other", sin especificar términos, y no se declaran idiomas soportados. El modelo está pensado para evaluación e investigación en robótica, no para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Video-diffusion backbone (encoder hasta capa 21) + DeepStack ActionDiT de 30 bloques |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 160 tokens de latentes ruidosos del horizonte de acción (filas de contexto del ActionDiT); contexto del backbone de vídeo no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (términos no especificados) |
| Formato de pesos | torch DistributedCheckpoint (2 rangos); incluye model/ (net + net_ema), scheduler/ y trainer/ |

## Arquitectura y entrenamiento

El modelo sigue la receta RLDX-2-VWAM 2026-11 sobre RoboDojo, con configuración `vwam/configs/deepstack_robodojo.yaml`, `VWAM_DEEPSTACK_MERGER=identity` y `VWAM_DEEPSTACK_CONTEXT=future` (rama `huiwon/20261120`). El backbone de vídeo, hasta la capa 21, funciona como codificador al estilo DeepStack de Qwen3-VL: la salida de la corriente generativa de la capa 21 se convierte en filas de contexto dentro del ActionDiT (filas limpias en t = 0 sobre los position ids del backbone). Las salidas de las capas 6, 11 y 16 se añaden a esas filas después de los bloques 0, 1 y 2. Las filas recorren los mismos 30 bloques y solo se atienden entre sí; el bloque j del ActionDiT lee las claves y valores que ese bloque genera a partir de ellas, junto con las K/V de texto de la capa j del backbone. Los niveles están desconectados (detached), de modo que la pérdida de acción no retropropaga al backbone.

Las filas de contexto son los dos latentes ruidosos del horizonte de acción (160 tokens); el latente de condicionamiento limpio no tiene fila (`deepstack_skip_latents: 1`). El merger es identidad: los niveles pasan tal cual por una capa lineal sin sesgo compartida entre niveles (4,2 M de parámetros). No hay autodestilación FRED. El entrenamiento se realizó en 2 GPU H200 con batch global de 64 (32 clips por rango, sin acumulación de gradientes) durante 60.000 iteraciones; el resto de valores siguen la receta de publicación. La evaluación debe hacerse con el código de esta rama, servido como la receta de publicación (`C3_VIDEO_THEN_ACTION=2:10`).

## Capacidades

- Generación de acciones robóticas condicionadas por latentes futuros de vídeo, mediante difusión sobre el ActionDiT.
- Modelado de mundo: predicción de latentes de vídeo futuros a través del backbone de difusión.
- Razonamiento multi-paso implícito en el horizonte de acción (160 tokens de latentes ruidosos).
- Integración de contexto textual mediante las K/V de texto del backbone en cada bloque del ActionDiT.
- Inyección multi-nivel de características del backbone (capas 6, 11, 16 y 21) en el ActionDiT.
- No dispone de tool calling, function calling ni capacidades de agente conversacional.
- Capacidades multilingües: no disponible.
- No se documentan modos especiales (thinking, visión, audio) más allá del pipeline de vídeo-acción.

## Casos de uso

- Investigación en world-action models: servir el checkpoint con el código de la rama `huiwon/20261120` para reproducir la receta RLDX-2-VWAM 2026-11 sobre RoboDojo y comparar variantes de DeepStack.
- Evaluación de políticas robóticas: usar el modelo como política de acción condicionada por latentes futuros en entornos de manipulación de RoboDojo, con el modo de servicio `C3_VIDEO_THEN_ACTION=2:10`.
- Estudio de inyección multi-nivel: analizar el efecto de las capas 6, 11, 16 y 21 del backbone en el rendimiento del ActionDiT, aprovechando que los niveles están detached y el merger es identidad.
- Reentrenamiento o ajuste fino: reanudar desde `checkpoints/iter_000060000/` apuntando el output root del lanzador al árbol `checkpoints/`, con la configuración resuelta en `config.yaml`.
- Ablación de contexto: comparar la variante `VWAM_DEEPSTACK_CONTEXT=future` con otras configuraciones de contexto para medir el impacto de usar solo los latentes ruidosos del horizonte.
- Reproducción de infraestructura: replicar el entrenamiento en 2 H200 con batch global 64 y 60.000 iteraciones para validar la receta de publicación en otros conjuntos de datos robóticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 95,2 GB e incluye pesos net y net_ema, por lo que la inferencia completa requiere al menos hardware de clase H200 o superior.
- GPU recomendadas: H200 (usadas en entrenamiento, 2 unidades); no se documentan otras.
- Cabe en GPU de consumo: no disponible; el tamaño del checkpoint (95,2 GB) hace improbable su ajuste en GPU consumer sin cuantización, y no se documentan métodos de cuantización.
- Opciones de despliegue: servicio mediante el código de la rama `huiwon/20261120` con el modo `C3_VIDEO_THEN_ACTION=2:10`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vwam_robodojo_deepstack_identity_future_b64_60k | no disponible | 160 tokens de latentes de acción | World-action model robótico | other | Hugging Face (checkpoint final) |
| Alternativas de world-action models | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo se publica el checkpoint final (iteración 60.000); no se incluye el estado del optimizador, lo que limita la reanudación exacta del entrenamiento.
- El modelo está entrenado exclusivamente sobre RoboDojo; no se documenta su generalización a otros dominios robóticos.
- La licencia es "other" sin términos especificados: es necesario contactar con el autor antes de cualquier uso comercial.
- No se declaran idiomas soportados ni sesgos conocidos; al ser un modelo de acción robótica, los riesgos de sesgo se trasladan al dominio físico de los entornos de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido conversacional, pero las predicciones de latentes futuros pueden divergir de la realidad física fuera de la distribución de RoboDojo.
- La evaluación requiere el código de la rama específica (`huiwon/20261120`) y el modo de servicio `C3_VIDEO_THEN_ACTION=2:10`; otras configuraciones pueden producir resultados no comparables.
- El repositorio de 95,2 GB y la necesidad de 2 rangos para el formato DistributedCheckpoint complican el despliegue en entornos con recursos limitados.
- No se documentan métodos de cuantización ni soporte para frameworks de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_deepstack_identity_future_b64_60k
- Configuración de entrenamiento: `vwam/configs/deepstack_robodojo.yaml` (referenciada en la model card, no enlazada)
- Rama de código: `huiwon/20261120` (referenciada en la model card, no enlazada)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
