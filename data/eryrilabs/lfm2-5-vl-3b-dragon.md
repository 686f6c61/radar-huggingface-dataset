# EryriLabs/LFM2.5-VL-3B-DragOn

## Resumen

LFM2.5-VL-3B-DragOn es un ajuste fino del modelo vision-lenguaje LiquidAI/LFM2.5-VL-3B (3.000 millones de parametros) especializado en una unica tarea: el grounding de acciones de arrastrar y soltar (drag-and-drop) sobre capturas de pantalla de interfaces graficas. El modelo recibe una imagen de UI y una instruccion en lenguaje natural, y devuelve las coordenadas normalizadas (0-1000) del punto de inicio y del punto final del arrastre en formato JSON.

Lo desarrolla EryriLabs (Dwain Barnes) como proyecto personal de investigacion abierta, entrenando un adaptador LoRA sobre el modelo base con aproximadamente el 24 % del dataset DragOn de Hcompany (unos 78.000 screenshots y 940.000 tareas de arrastre). El resultado reportado en el split publico de evaluacion de DragOn es un 70,8 % de strict acc@5, frente al 0,7 % del modelo base en zero-shot.

Su relevancia radica en que cubre un hueco poco atendido en los agentes GUI: la mayoria de los modelos de grounding se centran en clics puntuales, mientras que las acciones de arrastre (sliders, seleccion de rangos en hojas de calculo, redimensionado de elementos) requieren predecir dos puntos coordinados. El modelo se distribuye con licencia lfm1.0 y cuenta con cuantizaciones GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (lfm2_vl), modelo base LiquidAI/LFM2.5-VL-3B |
| Parametros totales | 3B (segun nombre del modelo base; no disponible el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4 hasta F16 (repositorio separado -GGUF), bf16 en safetensors |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors (transformers), GGUF, adaptador LoRA en carpeta `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de LFM2.5-VL-3B, un modelo vision-lenguaje de 3.000 millones de parametros de LiquidAI. El ajuste se realizo mediante LoRA con rango 32 y alpha 64 aplicado a todas las capas lineales, incluyendo el codificador de vision, en precision bf16. Se hizo una sola pasada sobre aproximadamente 78.000 capturas de pantalla y 940.000 tareas de arrastre (24 % del dataset DragOn completo, que contiene 3,5 millones de tareas), con empaquetado para que cada imagen se codifique una sola vez y todas sus tareas compartan los tokens de imagen.

El entrenamiento duro 8,5 horas en una unica H100, con learning rate 1e-4, scheduler coseno y batch efectivo de 16. El prompt de entrenamiento coincide exactamente con el de evaluacion, y las respuestas son centros de bounding box en coordenadas 0-1000. El autor indica que la perdida seguia descendiendo al detener el entrenamiento por agotamiento del credito de computo, por lo que hay margen de mejora con mas datos.

## Capacidades

- Grounding de acciones drag-and-drop sobre capturas de pantalla: devuelve punto de inicio y punto final en coordenadas normalizadas 0-1000.
- Interpretacion de instrucciones en lenguaje natural referidas a elementos de UI ("drag the slider to 70", "select cells B3 through F3").
- Salida estructurada en JSON con campos `start` y `end`.
- Soporte de dominios especificos: sliders (96,0 % acc@5), resaltado de texto (70,2 %), seleccion de celdas de hoja de calculo (62,4 %) y redimensionado de elementos de diapositiva (54,8 %).
- Integracion con el pipeline `image-text-to-text` de transformers mediante `AutoModelForImageTextToText` y `AutoProcessor`.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general ni conversacion abierta; el autor advierte explicitamente que es un componente de grounding, no un asistente.

## Casos de uso

- Automatizacion de sliders en paneles de control: el modelo recibe la captura del panel y una instruccion como "drag the volume slider to the maximum" y devuelve las coordenadas de inicio y fin, que un agente GUI traduce en eventos de raton. Su 96,0 % en el dominio slider lo hace especialmente fiable aqui.
- Seleccion de rangos en hojas de calculo: para tareas como "select cells B3 through F3", el modelo predice el inicio y el fin del arrastre sobre la cuadricula, habilitando macros de automatizacion de hojas de calculo con un 62,4 % de acc@5.
- Redimensionado de elementos en editores de presentaciones: el modelo identifica los tiradores de un objeto y devuelve el arrastre necesario para cambiar su tamano, con un 54,8 % en este dominio (el mas debil, por lo que conviene combinarlo con verificacion posterior).
- Resaltado de texto en editores y visores de documentos: dada una instruccion de seleccion de un fragmento, el modelo devuelve los puntos de inicio y fin del arrastre sobre el texto, con un 70,2 % de acierto.
- Componente de grounding en agentes de computer-use: se integra como modulo especializado dentro de un pipeline mayor donde otro modelo decide la accion y este resuelve las coordenadas concretas del arrastre, aprovechando su bajo coste (3B) y su disponibilidad en GGUF.
- Ejecucion local en entornos con recursos limitados: gracias a las cuantizaciones GGUF Q4-F16 con proyector de vision, puede desplegarse con llama.cpp en equipos sin GPU de datacenter para prototipos de automatizacion de escritorio.
- Evaluacion y reproduccion de investigacion en GUI agents: el adaptador LoRA se publica por separado, lo que permite reproducir el ajuste sobre el modelo base o experimentar con el sobre otros datasets de grounding.

## Benchmarks y rendimiento

Evaluacion publica de DragOn, 998 tareas, strict acc@5 (punto de inicio dentro de la caja de inicio Y punto final dentro de la caja final, tolerancia del 5 %):

| Modelo | acc@5 | acc@10 | acc@15 |
|---|---|---|---|
| LFM2.5-VL-3B-DragOn (este modelo) | 70,8 % | 78,5 % | 82,1 % |
| LFM2.5-VL-3B (base, zero-shot) | 0,7 % | 0,9 % | 1,5 % |
| Qwen3.8-27B (zero-shot) | 17,4 % | no disponible | no disponible |
| Claude Opus 4.7 (zero-shot) | 27,7 % | no disponible | no disponible |
| Fine-tune de 27B del paper DragOn | 35,3 % | no disponible | no disponible |

Desglose por dominio (acc@5): slider 96,0 %, resaltado de texto 70,2 %, seleccion de celdas de hoja de calculo 62,4 %, redimensionado de elementos de diapositiva 54,8 %.

Advertencia del autor: sus cifras son sobre el split publico de evaluacion, mientras que el 35,3 % del paper corresponde (segun su interpretacion) a un conjunto de test privado potencialmente mas dificil, por lo que la comparacion es indicativa y no controlada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 6,5 GB en safetensors (bf16), lo que orienta a un consumo en torno a 6-8 GB en bf16 con overhead de activaciones, y bastante menos en GGUF Q4.
- GPU recomendadas: el entrenamiento se realizo en una H100; para inferencia no se especifican GPU concretas.
- Compatibilidad con GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4-6 GB usando GGUF Q4, aunque el autor no publica mediciones.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`, `AutoProcessor`), llama.cpp mediante el repositorio EryriLabs/LFM2.5-VL-3B-DragOn-GGUF (Q4 a F16 con proyector de vision). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | acc@5 (DragOn public eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-3B-DragOn | 3B | no disponible | 70,8 % | lfm1.0 | HF (safetensors + GGUF + LoRA) |
| LFM2.5-VL-3B (base) | 3B | no disponible | 0,7 % (zero-shot) | lfm1.0 | HF |
| Qwen3.8-27B | 27B | no disponible | 17,4 % (zero-shot) | no disponible | no disponible |
| Claude Opus 4.7 | no disponible | no disponible | 27,7 % (zero-shot) | propietaria | API |
| Fine-tune 27B del paper DragOn | 27B | no disponible | 35,3 % (test privado, segun el autor) | no disponible | no disponible |

La comparativa sugiere que un modelo especializado de 3B con ajuste LoRA supera en el split publico a modelos generalistas mucho mayores en zero-shot, a costa de perder capacidades generales de conversacion y VQA.

## Limitaciones y advertencias

- Es un especialista: el autor no ha medido el impacto del entrenamiento de arrastre sobre chat general o VQA, y recomienda tratarlo como componente de grounding, no como asistente.
- El dominio de redimensionado y rotacion de elementos es el mas debil (54,8 % acc@5), por lo que conviene verificar sus salidas en esas tareas.
- Hereda las limitaciones del modelo base LiquidAI/LFM2.5-VL-3B.
- Las cifras de benchmark proceden del split publico de DragOn; la comparacion con el 35,3 % del paper no es controlada y podria estar sesgada por la diferencia entre splits.
- El modelo es sensible al formato del prompt: el autor advierte que los modelos de grounding son exigentes con el formato y recomienda usar exactamente el prompt de entrenamiento.
- Riesgo de alucinacion de coordenadas en interfaces no vistas o fuera de distribucion: no hay datos publicados sobre robustez fuera del dataset DragOn.
- Licencia lfm1.0: es una licencia "other" con posibles restricciones de uso comercial; debe revisarse el texto enlazado antes de desplegar en produccion.
- Publicacion independiente de caracter aficionado, distribuida "AS IS" sin garantias de ningun tipo, segun el descargo del autor.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EryriLabs/LFM2.5-VL-3B-DragOn
- Cuantizaciones GGUF: https://huggingface.co/EryriLabs/LFM2.5-VL-3B-DragOn-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Licencia: https://huggingface.co/LiquidAI/LFM2.5-VL-3B/blob/main/LICENSE
- Dataset DragOn: https://huggingface.co/datasets/Hcompany/DragOn
- Perfil del autor: https://huggingface.co/EryriLabs
