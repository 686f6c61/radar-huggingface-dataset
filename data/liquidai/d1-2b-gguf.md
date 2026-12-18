# LiquidAI/d1-2B-GGUF

## Resumen

d1-2B-GGUF es la versión cuantizada en formato GGUF del modelo d1-2B de LiquidAI, un modelo de decisión multimodal (texto, imagen y vídeo) construido sobre LFM3-VL-2B. A diferencia de los modelos generativos habituales, d1-2B no genera tokens: devuelve respuestas calibradas en un único forward pass, lo que lo convierte en una arquitectura orientada a tareas de clasificación, extracción y puntuación ("system-one", en contraposición al razonamiento "system-two").

El modelo está pensado para ejecución en el borde (edge) y en local, con soporte para CPUs y GPUs a través de llama.cpp (a partir de la build b13377). Su relevancia actual radica en que ofrece una alternativa de muy baja latencia y coste computacional frente a pipelines de LLM generativo para tareas estructuradas de decisión, con soporte de 16 idiomas y una ventana de preguntas evaluada en un único batch.

La ficha se centra en la variante GGUF; los detalles completos de arquitectura y uso están en la model card del modelo base LiquidAI/d1-2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en LFM3-VL-2B (modelo de decisión multimodal, "system-one"); detalles finos no disponibles en la informacion proporcionada |
| Parametros totales | 2B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible como cifra oficial; el servidor llama.cpp lee cada pregunta en un batch, por lo que `-b` y `-ub` deben cubrir el estado y los medios (ejemplo de la model card: `-b 8192 -ub 8192`) |
| Tipos de cuantizacion | GGUF; la model card menciona Q8_0, Q4_K_M y Q4_0 (recomienda Q8_0 o superior para estimaciones `number` y cajas) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (repo de 23,8 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

d1-2B se construye sobre LFM3-VL-2B, un modelo multimodal de visión y lenguaje de la familia LFM3 de LiquidAI. La innovación principal es su naturaleza de "decision model": en lugar de decodificar texto token a token, evalúa preguntas estructuradas sobre un estado (texto o JSON), imágenes o vídeo y devuelve respuestas calibradas en un solo forward pass. Esto reduce drásticamente la latencia frente a un LLM generativo y permite integrar el modelo en bucles de decisión de sistemas en producción.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; la model card remite a la del modelo base LiquidAI/d1-2B para la arquitectura y los detalles de uso. La versión GGUF es una conversión de pesos para inferencia local en llama.cpp, no un reentrenamiento.

## Capacidades

- Evaluación de preguntas estructuradas sobre un estado de texto o JSON, imágenes o vídeo.
- Tipos de pregunta soportados en llama.cpp: `noul` (sí/no), `choice` (opción única o múltiple con `"multiple": true`), `score` (puntuación), `number` (estimación sobre un `range`), `box` y `boxes` (detección de cajas sobre una imagen).
- Respuestas calibradas en un único forward pass, sin generación de tokens.
- Procesamiento multimodal: texto, imagen y vídeo (el vídeo requiere `ffmpeg` en el `PATH`).
- Clasificación y extracción de información estructurada (la extracción de `text`, `date` y `number` sin `range` aún no está soportada en llama.cpp).
- Multilingüe: 16 idiomas, incluyendo español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Parámetros de control del servidor: `score_readout`, `abstain_below` y `set_size` en el endpoint `/v1/systemone`.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Enrutado de tickets de soporte: clasificar un mensaje de cliente en equipos (facturación, técnico, fraude) con preguntas `choice` y criterios definidos, aprovechando la evaluación en un solo pass para latencias de milisegundos en un servidor llama.cpp.
- Moderación de contenido: aplicar preguntas `noul` y `score` sobre texto e imágenes para decidir si un contenido requiere revisión humana, con umbral de abstención (`abstain_below`) para derivar casos dudosos.
- Extracción de campos estructurados: evaluar preguntas `number` con `range` sobre documentos o formularios para obtener estimaciones calibradas (importes, cantidades) sin generar texto libre.
- Detección de objetos y regiones en imágenes: usar preguntas `box` y `boxes` (con exactamente una imagen por pregunta) para localizar elementos en capturas o fotos en pipelines de visión en el borde.
- Análisis de vídeo en local: procesar clips con `ffmpeg` para responder preguntas de clasificación o puntuación sobre escenas, útil en vigilancia o control de calidad industrial sin enviar datos a la nube.
- Sistemas de decisión en dispositivos con recursos limitados: al ser un modelo de 2B en GGUF, puede ejecutarse en CPU o GPU consumer para tareas de filtrado previo antes de invocar un LLM mayor, reduciendo coste y latencia.
- Evaluación de calidad de respuestas: usar preguntas `score` para puntuar salidas de otros modelos en pipelines de evaluación automática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial. Como referencia orientativa, un modelo de 2B en Q8_0 ocupa del orden de 2-3 GB de pesos; en Q4_K_M, aproximadamente 1,5 GB (estimación basada en el tamaño, no en datos del autor).
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecución en el borde, por lo que cabe en GPUs consumer (por ejemplo, RTX 3060/4060 o superiores) y en CPU.
- Ejecución en CPU: soportada vía llama.cpp, que es el caso de uso principal de esta variante GGUF.
- Opciones de despliegue: llama.cpp (build b13377 o superior) con `llama-server` y el endpoint `/v1/systemone`; ejemplo de la model card: `llama-server -hf LiquidAI/d1-2B-GGUF:Q8_0 -b 8192 -ub 8192`.
- Latencia y throughput: no disponibles; al evaluar cada pregunta en un único forward pass, la latencia esperada es baja, pero no se publican cifras.
- Nota de precisión: Q4_K_M y Q4_0 desvían las estimaciones `number` y las cajas respecto a la precisión completa; se recomienda Q8_0 o superior para esas tareas.

## Comparativa con modelos similares

No disponible: no se han proporcionado datos de modelos comparables en la información recibida.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones multi-turno; solo responde preguntas estructuradas.
- La extracción de `text`, `date` y `number` sin `range` no está soportada todavía en llama.cpp.
- Las preguntas `box` y `boxes` requieren exactamente una imagen.
- El vídeo requiere `ffmpeg` disponible en el `PATH`.
- Las cuantizaciones Q4_K_M y Q4_0 degradan la precisión de estimaciones `number` y cajas; usar Q8_0 o superior para esas tareas.
- Cada pregunta se lee en un único batch: `-b` y `-ub` deben dimensionarse para el estado y los medios; una imagen consume como máximo la mitad de `-ub` (8192 permite el presupuesto completo de 4096 tokens por imagen).
- Licencia lfm1.0: es necesario revisar sus términos antes de uso comercial, ya que la etiqueta de Hugging Face es "other".
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al tratarse de un modelo de decisión calibrado, conviene usar `abstain_below` para derivar casos de baja confianza.
- El recuento de parámetros de 2B no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LiquidAI/d1-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- LFM3-VL-2B: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Blog de LiquidAI sobre d1: https://www.liquid.ai/blog/open-d1
- Documentación de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Consola/API: https://console.liquid.ai/dashboard
- Playground: https://playground.liquid.ai/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b13377: https://github.com/ggml-org/llama.cpp/releases/tag/b13377
- Documentación del servidor llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
