# erfan86/persian-sentiment-qwen-lora

## Resumen

`erfan86/persian-sentiment-qwen-lora` es un adaptador LoRA para clasificacion de sentimiento en persa (farsi), desarrollado por Erfan Rabie a partir del modelo base Qwen2.5-0.5B-Instruct. El adaptador se ha entrenado con QLoRA sobre el conjunto de datos hezarai/sentiment-dksf y clasifica textos breves (resenas de producto o frases cortas) en tres etiquetas: positivo (مثبت), negativo (منفی) y neutral (خنثی).

Se trata de un proyecto experimental y de alcance reducido: no es un modelo independiente, sino un adaptador de rango 8 sobre proyecciones `q_proj` y `v_proj` de un modelo de 0,5 mil millones de parametros. El repositorio pesa 0,0 GB y solo contiene los pesos del adaptador, la configuracion LoRA, el tokenizer y un script de inferencia minimo.

Su relevancia es principalmente metodologica: muestra un flujo completo de ajuste fino con QLoRA (cuantizacion 4-bit NF4) y evaluacion detallada por clase sobre un dominio concreto. El rendimiento en la clase neutral es bajo (F1 de 0,37), lo que conviene tener en cuenta antes de considerarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-0.5B-Instruct (transformer decoder-only) |
| Parametros totales | No disponible para el adaptador; modelo base con 0,5B de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el adaptador; longitud maxima de secuencia en entrenamiento: 256 tokens |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (bitsandbytes); inferencia en FP16 o FP32 |
| Idiomas soportados | Persa (fa) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen2.5-0.5B-Instruct |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 y alpha 16, con dropout de 0,05, aplicado unicamente a las matrices `q_proj` y `v_proj` de Qwen2.5-0.5B-Instruct. El entrenamiento se realizo con QLoRA: cuantizacion de 4 bits NF4 con doble cuantizacion del modelo base, computo en FP16 en la GPU de entrenamiento y actualizacion exclusiva de los parametros del adaptador (los pesos base no se ajustaron por completo).

La configuracion de entrenamiento fue: tasa de aprendizaje 2e-4, tamano de batch efectivo de 16 (batch por dispositivo 8 x acumulacion de gradientes 2), 3 epocas y longitud maxima de secuencia de 256 tokens. El conjunto de datos utilizado es hezarai/sentiment-dksf, con textos de resenas en persa y tres etiquetas de sentimiento. No hay informacion sobre tecnicas de RLHF, DPO o datos sinteticos en la informacion proporcionada.

## Capacidades

- Clasificacion de sentimiento en persa en tres categorias: positivo (`مثبت`), negativo (`منفی`) y neutral (`خنثی`).
- Etiqueta de respaldo `نامشخص` cuando la salida generada no se puede mapear de forma fiable a una etiqueta.
- Procesamiento de textos breves en persa, principalmente resenas de producto.
- No dispone de soporte documentado de tool calling, agentes, vision, audio ni modo de razonamiento explicitado.
- El modelo base Qwen2.5-0.5B-Instruct aporta capacidades generativas, pero el adaptador esta especializado en clasificacion de sentimiento.

## Casos de uso

- Analisis de opiniones en comercio electronico: clasificar resenas de productos en persa en positivas, negativas o neutras para construir dashboards de satisfaccion de cliente.
- Moderacion de comentarios: filtrar rapidamente comentarios negativos en foros o plataformas de contenido persa antes de la revision humana.
- Encuestas de satisfaccion: procesar respuestas abiertas breves y agregar el sentimiento por producto o servicio.
- Investigacion academica en PLN persa: disponer de una linea base reproducible para comparar tecnicas de ajuste fino con QLoRA en un dominio concreto.
- Educacion y formacion: servir como ejemplo practico de flujo de trabajo completo con PEFT, bitsandbytes e inferencia cuantizada.
- Prototipado de sistemas de recomendacion: extraer el sentimiento como senal adicional en pipelines de recomendacion sobre resenas persas.
- Monitorizacion de redes sociales: analizar menciones breves sobre una marca, con la precaucion de que dominios distintos al de entrenamiento pueden degradar la fiabilidad.

## Benchmarks y rendimiento

Evaluacion sobre el split de test reservado del conjunto de datos (2.315 ejemplos):

| Metrica | Valor |
|---|---:|
| Accuracy | 72,01% |
| Macro F1 | 48,34% |

Resultados por clase:

| Clase | Precision | Recall | F1 | Soporte |
|---|---:|---:|---:|---:|
| Neutral (خنثی) | 0,26 | 0,62 | 0,37 | 176 |
| Positivo (مثبت) | 0,94 | 0,63 | 0,76 | 1.032 |
| Negativo (منفی) | 0,81 | 0,82 | 0,81 | 1.107 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el modelo base tiene 0,5B de parametros; en FP16 ocupa aproximadamente 1 GB de pesos, en 4-bit NF4 aproximadamente 0,3-0,5 GB, mas la sobrecarga del contexto y del runtime. El codigo del repositorio contempla inferencia en GPU con 4-bit y en CPU con FP32.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM es suficiente; no se requieren A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, incluidas GPUs de gama baja con 4 GB o menos de VRAM en cuantizacion 4-bit.
- Opciones de despliegue: transformers + PEFT + bitsandbytes (flujo documentado por el autor); al ser un adaptador PEFT con arquitectura Qwen2.5-0.5B, el modelo base y el adaptador pueden servirse con vLLM o TGI si se fusiona el adaptador, aunque el autor no documenta estas opciones.
- Latencia y throughput: no disponibles en la informacion proporcionada; dado el tamano del modelo, se esperan latencias muy bajas en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| erfan86/persian-sentiment-qwen-lora | 0,5B (base) + LoRA r=8 | No disponible (entrenado con 256) | Accuracy 72,01%, Macro F1 48,34% en hezarai/sentiment-dksf | other | Hugging Face (adaptador) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | No disponible en la informacion disponible | No disponible para esta tarea | No disponible en la informacion disponible | Hugging Face |
| Alternativas de analisis de sentimiento en persa | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de otros modelos de sentimiento en persa en la informacion proporcionada.

## Limitaciones y advertencias

- La clase neutral es notablemente mas dificil: F1 de 0,37 con precision de 0,26, frente a F1 de 0,76 en positivo y 0,81 en negativo. El desequilibrio de clases del test (176 neutrales frente a 1.032 positivos y 1.107 negativos) condiciona el accuracy global.
- El sarcasmo, el sentimiento mixto, la jerga, las variaciones ortograficas y los textos fuera del dominio de entrenamiento pueden reducir la fiabilidad.
- Los resultados provienen de un unico split de test y no garantizan el rendimiento en otros dominios de texto persa.
- La licencia es "other": deben revisarse los terminos del modelo base (Qwen/Qwen2.5-0.5B-Instruct) y del conjunto de datos (hezarai/sentiment-dksf) antes de redistribuir o usar comercialmente.
- No se debe usar la salida como unica base para decisiones consecuentes sobre personas.
- Al ser un adaptador LoRA, el despliegue requiere cargar el modelo base por separado; no es un paquete autocontenido.
- El proyecto no documenta soporte de tool calling, agentes ni razonamiento extendido; esta orientado exclusivamente a clasificacion de sentimiento.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/erfan86/persian-sentiment-qwen-lora
- Modelo base Qwen/Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Conjunto de datos hezarai/sentiment-dksf: https://huggingface.co/datasets/hezarai/sentiment-dksf
- Autor: Erfan Rabie (via perfil de Hugging Face erfan86)
