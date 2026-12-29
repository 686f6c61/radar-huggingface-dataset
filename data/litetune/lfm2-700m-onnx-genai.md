# litetune/lfm2-700m-onnx-genai

## Resumen
Repositorio que publica cinco conversiones a ONNX Runtime GenAI del modelo base LiquidAI/LFM2-700M, un checkpoint post-entrenado de la familia LFM2 de Liquid AI disenada para despliegue en el borde (edge AI) y en dispositivo. Lo gestiona litetune (usuario litetune en Hugging Face) y no es un modelo entrenado desde cero: se trata de una conversion y cuantizacion del checkpoint original, que conserva su licencia lfm1.0.

El modelo resuelve el problema de ejecutar generacion de texto de 700 millones de parametros en CPU y GPU de consumo sin un stack de Python pesado, mediante carpetas ONNX listas para ONNX Runtime GenAI 0.20.0 y, en el caso GPU, para el execution provider WebGPU 0.6.0. La ventana de contexto declarada es de 32.768 tokens, lo que resulta inusual para un modelo de este tamano orientado a dispositivo.

Es relevante ahora porque el repositorio publica, ademas de los artefactos, una verificacion cuantitativa de que la conversion no degrada la calidad: se comparo cada carpeta con el original en 1.000 frases del dataset `dair-ai/emotion` y ninguna diferencia resulto estadisticamente clara. El tamano del repo es de 4,5 GB (suma de las cinco carpetas) y las cuantizaciones disponibles oscilan entre 503 MB y 1,51 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2, familia hibrida de Liquid AI para edge AI (no detallada en la model card) |
| Parametros totales | 700 millones (segun el identificador del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | int4, int8, fp16 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | ONNX para ONNX Runtime GenAI 0.20.0 (`model.onnx`, `model.onnx.data`) |

Detalle de las cinco carpetas publicadas:

| Carpeta | Ejecucion | Tamano |
|---|---|---|
| `cpu-int4/` | CPU | 566 MB (565.575.280 bytes) |
| `cpu-int8/` | CPU | 986 MB (986.496.797 bytes) |
| `webgpu-fp16/` | GPU via WebGPU | 1,51 GB (1.506.227.770 bytes) |
| `webgpu-int4/` | GPU via WebGPU | 503 MB (502.584.405 bytes) |
| `webgpu-int8/` | GPU via WebGPU | 917 MB (917.214.482 bytes) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo, solo indica que LFM2-700M es un checkpoint post-entrenado de la familia LFM2 de Liquid AI, presentada como modelos hibridos para edge AI y despliegue en dispositivo, con entrada de texto y 32.768 tokens de contexto. No se detalla el numero de capas, la composicion entre atencion y capas recurrentes, ni la dimension del estado oculto.

Respecto a los datos de entrenamiento, no disponible: no se indica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF, DPO u otro alineamiento. La contribucion tecnica de este repositorio no es el entrenamiento sino el pipeline de conversion y verificacion: conversiones y cuantizaciones generadas por litetune 0.13.1 con `litetune convert onnx` a partir de `LiquidAI/LFM2-700M` en la revision `86f49fc9`, y medidas con `litetune verify` sobre ONNX Runtime GenAI 0.20.0. Antes de medir, la verificacion comprueba que cada fichero responde (sin respuestas vacias, repetidas ni de tokens especiales) y que el runtime y el modelo original generan los mismos tokens de prompt.

## Capacidades
- Generacion de texto en un unico turno y en conversacion, con plantilla de chat aplicada por el tokenizador (`apply_chat_template`).
- Contexto largo de hasta 32.768 tokens, muy por encima de lo habitual en modelos de 700 M.
- Respuestas en streaming token a token mediante `og.Generator` y `tokenizer.create_stream()`.
- Ejecucion en CPU y en GPU a traves de WebGPU, con carpetas separadas para cada backend.
- Integracion con ONNX Runtime GenAI 0.20.0 (Python) y con el paquete Flutter `flutter_edge_ai_onnx` para las carpetas `cpu-*`.
- Despliegue en aplicaciones Android, iOS, web y Flutter segun la documentacion de litetune.
- Capacidades multilingues: no disponible.
- Tool calling, modo de razonamiento explicito, vision o audio: no disponibles o no documentados en la informacion proporcionada.

## Casos de uso
- Clasificacion de texto en el borde: el propio autor valida las carpetas con una tarea de clasificacion de emociones en seis clases sobre `dair-ai/emotion`, por lo que el modelo es directamente util para etiquetado de sentimiento o emocion en local sin enviar datos a la nube.
- Asistente integrado en aplicaciones Flutter: la integracion documentada con `flutter_edge_ai_onnx` permite cargar `cpu-int4/` o `cpu-int8/` en una app movil o de escritorio y ofrecer respuestas generadas en el dispositivo.
- Generacion de texto en navegador: las carpetas `webgpu-int4/` (503 MB) y `webgpu-int8/` (917 MB) estan pensadas para ejecutarse sobre GPU mediante WebGPU, lo que habilita asistentes o resumenes dentro de una pagina web sin backend.
- Procesamiento de documentos largos en local: la ventana de 32.768 tokens permite resumir, extraer campos o responder preguntas sobre articulos, informes o contratos en un unico paso de contexto, siempre que la tarea no exija razonamiento complejo.
- Clasificacion y enrutado previo en pipelines: con 503-566 MB, el modelo cabe en memoria de cualquier portatil y puede usarse como primera etapa para etiquetar, filtrar o enrutar entradas antes de enviarlas a un modelo mayor.
- Prototipado rapido de aplicaciones de texto: instalando solo `onnxruntime-genai==0.20.0` y `huggingface_hub` se puede ejecutar el modelo con unas 20 lineas de Python, lo que acorta el ciclo de prueba de prompts y plantillas de chat.
- Despliegue embebido con requisitos de latencia y privacidad: para casos en los que no se puede salir del dispositivo (datos sanitarios, textos internos), las variantes int8/int4 ofrecen un compromiso de aproximadamente 0,5-1 GB de disco sin dependencias de GPU dedicada.
- Generacion de codigo, matematicas o razonamiento multi-paso: no hay evidencia documentada de estas capacidades en esta conversion; no se recomienda su uso principal para ellas.

## Benchmarks y rendimiento
La unica evaluacion publicada es un control de fidelidad de la conversion, no un benchmark de capacidades generales. Se midio la exactitud en clasificacion de emociones (seis clases: sadness, joy, love, anger, fear, surprise) sobre 1.000 frases de `dair-ai/emotion`, contando acierto solo si la respuesta es exactamente la palabra esperada:

| Modelo | Exactitud | Cambio frente al original |
|---|---|---|
| Original (`LiquidAI/LFM2-700M`, Transformers, float32) | 42,6 % | — |
| `cpu-int4/` | 43,5 % | +0,9 puntos |
| `cpu-int8/` | 42,8 % | +0,2 puntos |
| `webgpu-fp16/` | 43,0 % | +0,4 puntos |
| `webgpu-int4/` | 43,5 % | +0,9 puntos |
| `webgpu-int8/` | 42,7 % | +0,1 puntos |

Intervalos de confianza del 95 % para «original − fichero» (metodo de McNemar sobre respuestas emparejadas; una diferencia es clara si el intervalo excluye el cero):

| Carpeta | Receta | Intervalo original − fichero | Diferencia clara |
|---|---|---|---|
| `cpu-int4/` | int4 | -0,0090 ±0,0134 | no |
| `cpu-int8/` | int8 | -0,0020 ±0,0048 | no |
| `webgpu-fp16/` | fp16 | -0,0040 ±0,0073 | no |
| `webgpu-int4/` | int4 | -0,0090 ±0,0137 | no |
| `webgpu-int8/` | int8 | -0,0010 ±0,0065 | no |

No se han publicado resultados de benchmarks como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- Inferencia en CPU: `cpu-int4/` ocupa 566 MB y `cpu-int8/` 986 MB en disco; la memoria necesaria en ejecucion es del mismo orden, por lo que caben en portatiles y sobremesas sin GPU dedicada.
- Inferencia en GPU via WebGPU: `webgpu-int4/` (503 MB), `webgpu-int8/` (917 MB) y `webgpu-fp16/` (1,51 GB). Cabe en cualquier GPU integrada o de consumo con soporte de WebGPU, incluidas GPUs de portatil.
- Hardware de referencia probado por el autor: Apple M5 Pro (tanto en CPU como en la GPU del mismo equipo) con ONNX Runtime GenAI 0.20.0 y `onnxruntime-ep-webgpu` 0.6.0. No se publican pruebas en A100, H100, RTX 4090 ni otras GPUs NVIDIA.
- Opciones de despliegue: ONNX Runtime GenAI 0.20.0 en Python; `onnxruntime-ep-webgpu==0.6.0` para las carpetas `webgpu-*`; paquete Flutter `flutter_edge_ai_onnx` para las carpetas `cpu-*`; aplicaciones nativas Android, iOS y web segun la documentacion de litetune.
- Especificaciones de contexto: la longitud maxima se fija con `params.set_search_options(max_length=...)` y cuenta el prompt y la respuesta de forma conjunta (por ejemplo, 1.024 en el ejemplo de la model card, aunque el modelo soporta hasta 32.768 tokens).
- Latencia y throughput: no disponible; la model card no publica medidas de velocidad.

## Comparativa con modelos similares
No se dispone de datos de comparacion publicados en la informacion proporcionada para otros modelos del mismo rango (por ejemplo, otros modelos de 0,5-1 B en ONNX o en formato GGUF). La unica comparacion documentada es con el propio original en precision float32, recogida en la tabla de benchmarks; para el resto de alternativas, no disponible.

| Aspecto | litetune/lfm2-700m-onnx-genai | LiquidAI/LFM2-700M original |
|---|---|---|
| Parametros | 700 M | 700 M |
| Contexto | 32.768 tokens | 32.768 tokens |
| Formatos | ONNX (int4, int8, fp16) para ONNX Runtime GenAI | Pesos originales de Transformers (no detallado) |
| Tamano en disco | 503 MB - 1,51 GB segun carpeta | no disponible |
| Licencia | lfm1.0 | lfm1.0 |
| Calidad en prueba de emociones | 42,7 % - 43,5 % | 42,6 % (float32) |

## Limitaciones y advertencias
- No hay evaluacion de capacidades generales (razonamiento, codigo, matematicas, multilingue); la unica medida publicada es una tarea de clasificacion de emociones con exactitud entorno al 43 %, lo que refleja el tamano del modelo.
- Riesgo de alucinacion propio de un modelo de 700 M: no se documenta ninguna mitigacion especifica ni datos de entrenamiento que permitan acotarlo.
- Idiomas soportados no disponibles: pese a que el dataset de validacion es en ingles y las plantillas no se detallan, no hay confirmacion de cobertura multilingue.
- Licencia lfm1.0 (marcada como `other`): es necesario revisar los terminos del fichero `LICENSE` antes de cualquier uso comercial; no se detallan restricciones en la informacion disponible.
- Artefactos vinculados a una version concreta del runtime (ONNX Runtime GenAI 0.20.0) y del execution provider WebGPU (0.6.0); versiones distintas pueden no ser compatibles.
- Las carpetas GPU requieren registrar previamente el proveedor de ejecucion (`register_execution_provider_library`) antes de cargar el modelo; solo se probo en la GPU de un Apple M5 Pro, no en GPUs NVIDIA, AMD ni en entornos moviles reales.
- El limite `max_length` incluye prompt y respuesta, por lo que respuestas largas consumen parte de la ventana de 32.768 tokens.
- La verificacion de calidad se hizo sobre una unica tarea y un unico dataset (`dair-ai/emotion`, 1.000 frases); no cubre otros dominios ni prompt engineering distinto.
- El repositorio completo pesa 4,5 GB: hay que descargar selectivamente con `--include` la carpeta correspondiente al hardware objetivo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/litetune/lfm2-700m-onnx-genai
- Modelo base: https://huggingface.co/LiquidAI/LFM2-700M
- Ficha del modelo en litetune: https://litetune.dev/models/lfm2-700m
- Mediciones de litetune: https://litetune.dev/measurements#more-liquidai-checkpoints-lfm25-230m-lfm2-700m-and-lfm25-26b
- Repositorio de litetune en GitHub: https://github.com/DenisovAV/litetune
- Documentacion de verificacion: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Uso de los ficheros en aplicaciones: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Paquete Flutter: https://pub.dev/packages/flutter_edge_ai_onnx
- Dataset de validacion: `dair-ai/emotion` (referenciado en la model card)
