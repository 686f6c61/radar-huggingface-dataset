# erfan86/persian-sentiment-qwen-lora

## Resumen

`erfan86/persian-sentiment-qwen-lora` es un adaptador LoRA de análisis de sentimiento en persa (farsi) entrenado mediante QLoRA sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct`, publicado por Erfan Rabie (usuario `erfan86`). El repositorio no contiene los pesos completos del modelo base, sino únicamente el adaptador PEFT y el tokenizador, que se cargan junto al modelo base descargado por separado.

El adaptador convierte un modelo generativo de propósito general de 0,5 mil millones de parámetros en un clasificador de sentimiento de tres clases (`مثبت` positivo, `منفی` negativo, `خنثی` neutro) mediante un esquema de clasificación generativa: el modelo recibe un texto en persa y genera directamente la etiqueta como texto. Se entrenó sobre el conjunto `hezarai/sentiment-dksf` con 4 bits NF4 y doble cuantización.

Su relevancia es práctica más que de estado del arte: demuestra un flujo completo de ajuste eficiente en parámetros (PEFT/QLoRA) para una tarea de PLN persa con un presupuesto de cómputo mínimo (solo 540.672 parámetros entrenables, un 0,1093 % del total). El rendimiento reportado es modesto (72,01 % de accuracy y 48,34 % de Macro F1 en el split de test del dataset), por lo que debe considerarse una línea base experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-0.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 494.573.440 en el modelo base; adaptador con 540.672 parametros entrenables (0,1093 %) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 256 tokens de longitud maxima de secuencia durante el entrenamiento (contexto nativo del modelo base: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | Entrenamiento con QLoRA 4 bits NF4 y doble cuantizacion, dtype de computo FP16; el adaptador se distribuye en safetensors; carga en FP32 sin CUDA segun el ejemplo de la model card |
| Idiomas soportados | Persa (farsi, `fa`) |
| Licencia | `other` (la model card indica que el modelo base es Apache 2.0 y que no se declara licencia separada para el adaptador hasta revisar los terminos de los recursos upstream) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |

Hiperparametros del adaptador: LoRA rank `r=8`, alpha 16, dropout 0,05, modulos objetivo `q_proj` y `v_proj`, tasa de aprendizaje 2e-4, batch por dispositivo 8, acumulacion de gradiente 2, batch efectivo 16, 3 epocas.

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de 0,5 mil millones de parámetros. La estrategia es QLoRA: el modelo base se congela y se cuantiza en 4 bits NF4 con doble cuantizacion (bitsandbytes), mientras se entrenan únicamente las matrices LoRA insertadas en las proyecciones `q_proj` y `v_proj` de las capas de atencion. El cómputo se realiza en FP16.

El conjunto de datos es `hezarai/sentiment-dksf`, dividido en entrenamiento y validacion con un split estratificado 90/10 y semilla 42; la evaluacion final se hizo sobre el split de test original del dataset (2.315 ejemplos). La tarea se formula como clasificacion generativa: el prompt pide una de tres etiquetas y la respuesta generada se mapea a `مثبت`, `منفی`, `خنثی`, o a `نامشخص` si no se reconoce. La model card no indica que se empleara RLHF, DPO ni ningun metodo de alineacion adicional durante el ajuste del adaptador.

## Capacidades

- Clasificacion de sentimiento en persa en tres clases: positivo (`مثبت`), negativo (`منفی`) y neutro (`خنثی`).
- Clasificacion generativa: la etiqueta se produce como texto generado, no mediante una cabeza de clasificacion.
- Generacion de texto y conversacion heredadas del modelo base `Qwen2.5-0.5B-Instruct` (pipeline `text-generation`, tag `conversational`), aunque el ajuste esta orientado exclusivamente a la tarea de sentimiento.
- Manejo de entrada ambigua: devuelve `نامشخص` cuando la salida generada no se puede mapear a una etiqueta conocida.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Moderacion de comentarios y reseñas en persa: analizar el tono de reseñas de producto o comentarios de usuarios para priorizar revisiones humanas de los textos negativos, aprovechando la precision de 0,81 en la clase negativa.
- Monitorizacion de redes sociales: procesar volumen alto de publicaciones en persa con un modelo de 0,5B cuantizable en 4 bits, adecuado para inferencia en CPU o GPU de gama baja.
- Linea base para investigacion en PLN persa: punto de partida reproducible y de bajo coste para comparar tecnicas de ajuste (rank, modulos objetivo, datos) en clasificacion de sentimiento.
- Demo educativa de PEFT/QLoRA: el repositorio incluye `inference.py` y un ejemplo manual de carga con `PeftModel`, util para ensenar el flujo completo de adaptadores LoRA sobre modelos Hugging Face.
- Analisis de encuestas abiertas en persa: clasificacion rapida de respuestas de NPS o encuestas de satisfaccion, con advertencia sobre el bajo rendimiento en la clase neutra.
- Filtrado previo en pipelines de analisis de opinion: usar el adaptador como primera fase para separar textos negativos de positivos antes de un analisis mas profundo con un modelo mayor.
- Prototipado de clasificacion de texto persa en dominio especifico: reajustar el adaptador sobre datos propios partiendo de este repositorio como plantilla.

## Benchmarks y rendimiento

Evaluacion sobre el split de test de `hezarai/sentiment-dksf` (2.315 ejemplos):

| Metrica | Valor |
|---|---:|
| Accuracy | 72,01 % |
| Macro F1 | 48,34 % |

Resultados por clase:

| Clase | Precision | Recall | F1-score | Soporte |
|---|---:|---:|---:|---:|
| Neutro (`خنثی`) | 0,26 | 0,62 | 0,37 | 176 |
| Positivo (`مثبت`) | 0,94 | 0,63 | 0,76 | 1.032 |
| Negativo (`منفی`) | 0,81 | 0,82 | 0,81 | 1.107 |

No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 494.573.440 parametros. En FP16 ocupa aproximadamente 1 GB de pesos; en 4 bits NF4 con doble cuantizacion, alrededor de 0,3-0,4 GB, mas overhead de activaciones y del kernel de bitsandbytes. El adaptador apenas anade 540.672 parametros.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es mas que suficiente; tambien GPU de datacenter (A100, H100) sin aprovechamiento practico por el tamano del modelo.
- Cabe en GPU consumer: si, con holgura, e incluso puede ejecutarse en CPU en FP32 siguiendo el ejemplo de la model card (`torch.cuda.is_available()` falso usa FP32).
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes` (flujo documentado), `inference.py` incluido en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT se requiere cargar primero el modelo base.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en sentimiento persa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `erfan86/persian-sentiment-qwen-lora` | 0,5B base + adaptador de 540.672 | 256 tokens de entrenamiento (nativo del base: no disponible) | Accuracy 72,01 %, Macro F1 48,34 % (test de `hezarai/sentiment-dksf`) | `other` | Hugging Face, 37 descargas |
| `Qwen/Qwen2.5-0.5B-Instruct` (modelo base) | 494.573.440 | no disponible en la informacion proporcionada | No disponible | Apache 2.0 | Hugging Face |
| Modelos de clasificacion de sentimiento persa especializados (p. ej. codificadores tipo ParsBERT) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otras alternativas en la informacion proporcionada para establecer una comparativa cuantitativa solida; la unica comparacion posible es con el propio modelo base, cuyo rendimiento en la tarea no se ha publicado.

## Limitaciones y advertencias

- Desbalance de clases: la clase neutra tiene solo 176 ejemplos en test frente a 1.032 positivos y 1.107 negativos, y su F1 es 0,37 con precision 0,26; el modelo tiende a etiquetar como neutro textos que no lo son.
- El accuracy del 72 % enmascara el rendimiento desigual por clase; debe atenderse al Macro F1 (48,34 %) como metrica principal.
- Riesgo de alucinacion y de etiqueta invalida: al ser clasificacion generativa, la salida puede no mapearse a ninguna etiqueta conocida (se devuelve `نامشخص`), lo que anade una cuarta categoria no prevista en la tarea original.
- Generalizacion limitada: los resultados son especificos del split de `hezarai/sentiment-dksf`; la model card advierte de que puede fallar en otros dominios, estilos de escritura, sarcasmo, sentimiento mixto, textos cortos ambiguos, variacion ortografica y entradas fuera de dominio.
- Licencia: el adaptador esta etiquetado como `other` y la model card no declara una licencia separada; antes de uso comercial o redistribucion hay que revisar los terminos de `Qwen/Qwen2.5-0.5B-Instruct` (Apache 2.0) y del dataset `hezarai/sentiment-dksf`.
- Requiere el modelo base: el repositorio solo contiene el adaptador y el tokenizador; no es un modelo autocontenido.
- Contexto de entrenamiento de 256 tokens: textos mas largos requeriran verificar el comportamiento del modelo base sin ajuste.
- El autor recomienda explicitamente no usar las predicciones como unica base para decisiones consecuentes.
- Repositorio reciente y de bajo uso (37 descargas, 0 likes, creado el 26 de diciembre de 2026): sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erfan86/persian-sentiment-qwen-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/hezarai/sentiment-dksf
- Repositorio del adaptador (archivo de inferencia `inference.py` referenciado en la model card): https://huggingface.co/erfan86/persian-sentiment-qwen-lora/tree/main
- Papers, blogs y demos adicionales: no disponible en la informacion proporcionada.
