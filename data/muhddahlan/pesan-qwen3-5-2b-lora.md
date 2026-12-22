# muhddahlan/Pesan-Qwen3.5-2B-LoRA

## Resumen

Pesan-Qwen3.5-2B-LoRA es un adaptador LoRA publicado por muhddahlan que se monta sobre el modelo base Qwen/Qwen3.5-2B y convierte mensajes de pedido en indonesio, ingles o mezcla de ambos en un objeto JSON estructurado. El adaptador esta orientado a extraccion de informacion (information extraction) para el dominio de pedidos, con etiquetas LoRA de rango 16 y licencia Apache 2.0.

El autor reporta 84 aciertos sobre 100 en su test mas dificil, frente a 27 del modelo base, medido sobre mensajes redactados por el propio autor. El entrenamiento se hizo con Unsloth en una unica RTX 3080 de 10 GB durante 20 minutos, sobre 5.000 mensajes generados. La relevancia practica esta en que demuestra como un adaptador pequeno y barato puede convertir un modelo generalista de 2B en un extractor de JSON fiable para un dominio acotado.

Es importante senalar que el adaptador requiere cargar el modelo base con `AutoModelForImageTextToText`; con `AutoModelForCausalLM` los pesos del adaptador no coinciden y el modelo no produce el comportamiento esperado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (adaptador LoRA de rango 16; el modelo base es de 2B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, dtype bfloat16 en el ejemplo de uso) |
| Idiomas soportados | Indonesio (id), ingles (en) y mensajes mixtos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 sobre el modelo base Qwen/Qwen3.5-2B, cargado mediante la libreria PEFT. El autor no detalla la arquitectura interna del modelo base en la informacion disponible; unicamente indica que debe instanciarse con `AutoModelForImageTextToText` y que el adaptador se aplica con `PeftModel.from_pretrained`.

El entrenamiento se realizo con Unsloth sobre una unica RTX 3080 de 10 GB en 20 minutos, usando 5.000 mensajes generados como conjunto de datos. La receta completa esta publicada en el repositorio open-model-lab (experimento E002). No se detalla en la informacion disponible si hubo RLHF, DPO u otra fase de alineamiento posterior, ni la composicion exacta del dataset mas alla de estar orientado a mensajes de pedido en indonesio, ingles o mezcla.

## Capacidades

- Extraccion de informacion estructurada: convierte un mensaje de pedido en JSON.
- Soporte de mensajes en indonesio, ingles y mezcla de ambos idiomas.
- Generacion de texto conversacional mediante la plantilla de chat del modelo base.
- El ejemplo de uso desactiva el modo de razonamiento con `enable_thinking=False` en `apply_chat_template`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni matematicas en la informacion disponible.

## Casos de uso

- Extraccion de pedidos desde chat de ventas: el adaptador toma un mensaje como "kak mau 2 kaos hitam 85rb sama 1 topi ya, kirim ke bdg, cod" y devuelve un JSON con productos, cantidades, precio, destino y metodo de pago, listo para insertar en un sistema de gestion de pedidos.
- Automatizacion de comercio electronico en Indonesia: integrado en un bot de atencion al cliente que recibe mensajes en indonesio coloquial y los normaliza a un esquema JSON comun para el backend.
- Normalizacion de mensajes mixtos indonesio-ingles: util en mercados donde los clientes alternan ambos idiomas dentro del mismo mensaje, escenario que el adaptador cubre de forma explicita.
- Enriquecimiento de bandejas de entrada: procesar en lote mensajes historicos de WhatsApp o redes sociales para poblar una base de datos de pedidos estructurados.
- Prototipado rapido en hardware consumer: al entrenarse en una RTX 3080 de 10 GB en 20 minutos, el flujo completo (adaptar, evaluar, desplegar) es reproducible en equipos modestos.
- Filtrado y clasificacion previa: usar el JSON extraido para enrutar pedidos a distintos flujos (por ejemplo, COD frente a pago anticipado, o envio local frente a envio nacional).
- Base para fine-tuning adicional: al ser un adaptador LoRA Apache 2.0 sobre un modelo base abierto, sirve como punto de partida para otros dominios de extraccion de informacion.

## Benchmarks y rendimiento

| Evaluacion | Pesan-Qwen3.5-2B-LoRA | Qwen/Qwen3.5-2B (base) |
|---|---|---|
| Test propio del autor (100 mensajes) | 84/100 | 27/100 |

Los datos provienen de un test redactado por el propio autor del modelo; no se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 2B parametros y el ejemplo de uso emplea `dtype="bfloat16"` con `device_map="cuda"`.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una RTX 3080 de 10 GB, por lo que la inferencia cabe holgadamente en GPU consumer de gama media.
- Cabe en GPU consumer: si, segun el hardware de entrenamiento reportado (RTX 3080 de 10 GB).
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `AutoModelForImageTextToText` y `peft.PeftModel`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el test del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pesan-Qwen3.5-2B-LoRA | Adaptador LoRA rango 16 sobre base 2B | No disponible | 84/100 | Apache 2.0 | Hugging Face (10 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 27/100 | No disponible en la informacion | Hugging Face |
| Pesan-Qwen3.5-2B | No disponible | No disponible | No disponible | Apache 2.0 (segun la model card enlazada) | Hugging Face |

No se dispone de datos de otros modelos comparables de extraccion de informacion en indonesio en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento de 84/100 se ha medido sobre un test redactado por el propio autor; no hay evaluacion independiente.
- Requiere cargar el modelo base con `AutoModelForImageTextToText`; con `AutoModelForCausalLM` el adaptador no funciona.
- El adaptador esta especializado en mensajes de pedido; fuera de ese dominio su comportamiento no esta documentado.
- Solo cubre indonesio e ingles; no se documenta soporte para otros idiomas.
- Riesgo de alucinacion en la extraccion de campos no presentes en el mensaje: no se documenta en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- El autor remite a la model card de Pesan-Qwen3.5-2B para conocer que hace mal el modelo; esa informacion no esta incluida en la ficha.
- El repositorio tiene un tamano de 0,1 GB y 10 descargas, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/muhddahlan/Pesan-Qwen3.5-2B-LoRA
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo fusionado Pesan-Qwen3.5-2B: https://huggingface.co/muhddahlan/Pesan-Qwen3.5-2B
- Receta de entrenamiento (open-model-lab, E002): https://github.com/admud/open-model-lab/tree/main/experiments/e002
