# AbhiKesarwani/dd-hinglish-order-complaint-qwen3-1.7b-lora

## Resumen

El modelo `AbhiKesarwani/dd-hinglish-order-complaint-qwen3-1.7b-lora` es un adaptador LoRA publicado sobre el modelo base Qwen3-1.7B de Alibaba, desarrollado por AbhiKesarwani en el contexto de una prueba tecnica (Digital Darwin home assignment, seccion B). Su proposito es muy concreto: recibir un mensaje de reclamacion de pedido escrito en ingles o en hinglish (hindi transcrito en alfabeto latino) y devolver un unico objeto JSON con seis campos estructurados (`intent`, `sentiment`, `order_id`, `product_name`, `city`, `amount_inr`).

Se trata, por tanto, de un adaptador de extraccion de informacion, no de un modelo conversacional generico. El adaptador pesa aproximadamente 70 MB y se distribuye por separado del modelo base, que debe descargarse de forma independiente. La relevancia practica reside en que demuestra como un modelo pequeno de 1.7 mil millones de parametros, con un ajuste fino LoRA de apenas 17,4 millones de parametros entrenables (en torno al 1 % del total), puede pasar de un exact match del 33,33 % a un 91,67 % en una tarea de extraccion estructurada multilingue.

El modelo esta pensado para mensajes cortos de soporte (30-120 palabras) y como componente de un pipeline que valide la salida por codigo o por revision humana. No esta disenado para otros dominios, otros idiomas ni otros alfabetos (por ejemplo, devanagari), ni para hilos largos de conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 1,74 mil millones (modelo base Qwen3-1.7B) |
| Parametros activos | 17.432.576 parametros entrenables en el adaptador (aproximadamente 1,0 % del total) |
| Longitud de contexto | no disponible (longitud maxima de entrenamiento: 768 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se carga en float16 en CUDA y float32 en CPU) |
| Idiomas soportados | Ingles (en) e hinglish (hi en alfabeto latino); no soporta devanagari |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA compatible con PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only. El ajuste fino emplea LoRA con rango r = 16, alpha = 32 y dropout de 0,05, sin sesgo, sobre las proyecciones `q`, `k`, `v`, `o`, `gate`, `up` y `down`. El entrenamiento se realizo en una unica GPU Kaggle T4 con autocast fp16 y GradScaler, optimizador AdamW, learning rate 2e-4 con decaimiento coseno, 5 % de warm-up, batch efectivo de 16 (2 x 8), longitud maxima de 768 tokens y semilla 42. Se ejecutaron 3 epocas (300 pasos de optimizador, aproximadamente 35 minutos) con perdida calculada solo sobre la respuesta (el JSON mas el token de fin).

Los datos de entrenamiento son completamente sinteticos: reclamaciones de pedidos en ingles e hinglish generadas por un LLM a partir de un catalogo fijo de escenarios con etiquetas sembradas, posteriormente validadas, deduplicadas y divididas por familia de escenario. El conjunto consta de 1.600 registros de entrenamiento, 240 de validacion y 240 de test, con un 40 % de hinglish en cada particion (640 / 96 / 96). El desarrollador reviso 121 registros con asistencia de IA (no anotacion independiente) y corrigio 13 etiquetas. El checkpoint publicado corresponde al paso 200, seleccionado por perdida de validacion (0,007208919964531853); la particion de test nunca se uso para entrenamiento ni seleccion.

## Capacidades

- Extraccion de informacion estructurada: genera un objeto JSON con exactamente seis claves en orden fijo (`intent`, `sentiment`, `order_id`, `product_name`, `city`, `amount_inr`).
- Clasificacion de intencion en ocho categorias: `late_delivery`, `missing_item`, `damaged_item`, `wrong_item`, `refund_status`, `payment_issue`, `cancel_order`, `other`.
- Clasificacion de sentimiento en tres clases: `positive`, `neutral`, `negative`.
- Extraccion de entidades: identificador de pedido, nombre de producto, ciudad de entrega y cantidad en rupias (numero JSON, sin simbolo de moneda ni comas).
- Manejo explicito de informacion ausente mediante `null` (nunca cadena vacia ni `"N/A"`).
- Comprension de hinglish (hindi en alfabeto latino) e ingles en el mismo modelo.
- Generacion determinista recomendada (decodificacion greedy) con modo thinking de Qwen3 desactivado y un maximo de 128 tokens nuevos.
- No soporta tool calling ni function calling, ni razonamiento multi-paso, ni vision, ni audio.

## Casos de uso

- Clasificacion automatica de tickets de soporte: el modelo lee un mensaje de reclamacion en ingles o hinglish y devuelve el `intent` y el `sentiment`, lo que permite enrutar el ticket al equipo adecuado (logistica, pagos, devoluciones) sin intervencion manual.
- Extraccion de entidades para CRM: a partir del texto libre del cliente se obtienen `order_id`, `product_name`, `city` y `amount_inr` listos para volcar en un sistema de gestion, reduciendo la captura manual en mercados del sur de Asia donde el hinglish es comun.
- Preprocesamiento en pipelines de analitica: la salida JSON estricta se valida por codigo y alimenta dashboards de incidencias por tipo de problema, producto o ciudad, aprovechando la alta tasa de exact match (91,67 %) en el conjunto de test.
- Moderacion y triaje de bandeja de entrada: como primer filtro barato (modelo de 1.7 B) que etiqueta y estructura cada mensaje antes de pasarlo a un modelo mayor o a un agente humano, gracias a su bajo coste de inferencia.
- Generacion de datos etiquetados: el adaptador puede usarse para anotar automaticamente grandes volumenes de mensajes de soporte con un esquema fijo, siempre que se revise una muestra por el riesgo de error en nombres de producto no vistos.
- Demostracion de ajuste fino eficiente: sirve como referencia tecnica para equipos que quieran reproducir un flujo LoRA de extraccion estructurada con un presupuesto de una sola GPU T4 y menos de una hora de entrenamiento.

## Benchmarks y rendimiento

Evaluacion sobre la particion de test congelada (240 registros), mismo prompt, decodificacion greedy y mismo codigo de metricas para ambos modelos; el modelo base es Qwen3-1.7B sin adaptador.

| Metrica | Base | Fine-tuned |
|---|---:|---:|
| JSON valido | 100,00 % | 100,00 % |
| Validez de esquema | 99,58 % | 100,00 % |
| Micro-F1 de campos | 82,09 % | 97,99 % |
| Exact match | 33,33 % | 91,67 % |
| Macro-F1 de intencion | 85,24 % | 97,06 % |
| Macro-F1 de sentimiento | 52,41 % | 97,00 % |

Exact match por idioma:

| Idioma (n) | Base | Fine-tuned |
|---|---:|---:|
| Ingles (144) | 36,81 % | 93,75 % |
| Hinglish (96) | 28,12 % | 88,54 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,7 B en float16 ocupa en torno a 3,5 GB de pesos; sumando el adaptador (unos 70 MB) y el cache KV para 768-1024 tokens, se puede operar con aproximadamente 4-5 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el propio autor entreno en una Kaggle T4 (16 GB). Funciona tambien en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: carga directa con `transformers` + `peft` (float16 en CUDA, float32 en CPU), CLI `predict.py` del repositorio del proyecto; al ser un adaptador PEFT, es compatible con frameworks que soporten LoRA (vLLM, TGI) fusionando previamente el adaptador con el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-1.7B + LoRA) | 1,74 B (17,4 M entrenables) | no disponible (entrenado a 768) | Extraccion JSON en ingles/hinglish | Apache 2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3-1.7B (base) | 1,74 B | no disponible | LLM generico | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA de extraccion | no disponible | no disponible | Extraccion de informacion | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de extraccion de informacion en la informacion proporcionada.

## Limitaciones y advertencias

- 20 de los 240 registros de test no son exactamente correctos; los errores por campo se distribuyen en intencion (7), sentimiento (7), `product_name` (6), ciudad (1), cantidad (1) y `order_id` (0).
- Los 6 errores de `product_name` se producen en nombres nunca vistos como etiqueta de entrenamiento (por ejemplo, `mixer grinder jar` devuelto como `mixer grinder`, con perdida del numero de modelo).
- Frontera difusa en sentimiento: los mensajes factuales sin palabras emocionales se etiquetan de forma inconsistente incluso entre anotadores; varias de las etiquetas doradas restantes son casos limite.
- Confusiones recurrentes de intencion entre `missing_item`, `wrong_item` y `damaged_item`, y entre `other` y `late_delivery` en comentarios dirigidos a un agente.
- Solo soporta ingles y hinglish en alfabeto latino; no maneja devanagari ni otros idiomas o dominios.
- Disenado para mensajes cortos de 30-120 palabras; no es adecuado para hilos largos ni conversaciones multi-turno.
- Todos los datos de entrenamiento son sinteticos y solo 121 registros fueron revisados con asistencia de IA, no con anotacion independiente; puede haber sesgos derivados del catalogo de escenarios generado por LLM.
- No debe usarse para decisiones automatizadas sin revision: el propio autor lo plantea como componente validado por codigo o por una persona.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen3-1.7B, cuya licencia tambien debe respetarse.
- El adaptador debe cargarse con la revision fijada del modelo base (`70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`) y con el prompt `extract-v1` del proyecto para reproducir los resultados; otro prompt o decodificacion puede degradar la calidad.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/AbhiKesarwani/dd-hinglish-order-complaint-qwen3-1.7b-lora
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del proyecto (codigo, prompt `extract-v1`, CLI `predict.py`): https://github.com/AbhiKesarwani/Digital-Darwin-Home-Assignment
