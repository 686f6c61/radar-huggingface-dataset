# fitzypopper/Anon-4B-Instruct

## Resumen

Anon-4B-Instruct es un adaptador LoRA publicado por el usuario fitzypopper sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.020 millones de parametros. El adaptador no es un modelo completo: se distribuye como pesos PEFT que deben cargarse sobre el modelo base en BF16, y su proposito es reorientar el estilo de respuesta hacia el formato de hilo del tablon /pol/ de 4chan, manteniendo la plantilla de chat ChatML del modelo original.

El modelo resuelve un problema muy acotado: generar respuestas cortas con el registro, la jerga y la estructura (greentext, citas, respuestas encadenadas) de un foro anonimo. No se plantea como un asistente general, sino como un experimento de investigacion sobre ajuste fino supervisado (SFT) con LoRA sobre datos de foro sin filtrar. El autor advierte explicitamente de que las salidas son con frecuencia ofensivas, sesgadas e inseguras, y que el uso previsto es investigacion o entretenimiento, nunca produccion.

La relevancia actual es limitada y de nicho: sirve como caso de estudio de como un SFT ligero (1.500 pasos, 16 ejemplos por paso, secuencia de 512 tokens) puede degradar la alineacion de seguridad de un modelo instruct bien ajustado. La licencia del adaptador es Apache-2.0, heredada del modelo base Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507); adaptador LoRA sobre proyecciones de atencion y MLP |
| Parametros totales | 4.020 millones (modelo base); el adaptador LoRA es una fraccion de estos (r=16, alpha=32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento uso secuencias de 512 tokens |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite las cuantizaciones habituales de Qwen3 (no detalladas en la informacion) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere el modelo base en BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.020 millones de parametros en BF16. La configuracion LoRA es r=16, alpha=32 y dropout=0.05, inyectada en las proyecciones de atencion y MLP. El entrenamiento se realizo en bf16 durante 1.500 pasos, con 16 ejemplos por paso, perdida calculada solo sobre el turno del asistente, mensajes en formato ChatML y longitud de secuencia de 512. El hardware empleado fue una unica AMD Radeon RX 7600 XT de 16 GB mediante ROCm.

Los datos provienen de dos fuentes: el archivo ylelauta/pol-4chan-augmented (134,5 millones de posts de /pol/ entre junio de 2016 y noviembre de 2019, con anotaciones de toxicidad de Perspective API, licencia CC-BY-4.0), del que se procesaron 40 de 270 fragmentos parquet, y una recoleccion en vivo mediante la API JSON de solo lectura de 4chan (a.4cdn.org/pol) a 1 peticion por segundo, sin imagenes. El preprocesado convirtio HTML y enlaces de cita a greentext, deduplico, limito longitudes y filtro por las puntuaciones de toxicidad, dando un corpus final de 11,4 millones de pares, del que se preparo una muestra de 250.000 pares para el entrenamiento. El filtro es conservador pero no elimina por completo el discurso de odio.

## Capacidades

- Generacion de texto conversacional en formato ChatML, con respuestas cortas de estilo foro.
- Imitacion de estructura de hilo: greentext, citas y respuestas encadenadas.
- Ajuste de tono y jerga propios de /pol/ (registro coloquial, ironia, referencias de foro).
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507, aunque potencialmente degradadas por el SFT: razonamiento basico, codigo y matematicas no estan garantizados tras el ajuste.
- Soporte de tool calling y function calling: no documentado para el adaptador; depende del modelo base y no se verifica en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado ni validado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: ninguna documentada (sin vision, audio ni modo de razonamiento explicito).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el adaptador permite estudiar como un SFT con datos de foro sin filtrar degrada los rechazos y el seguimiento de instrucciones de un modelo instruct, comparando salidas antes y despues del ajuste.
- Generacion de dialogos sinteticos para deteccion de toxicidad: usar las salidas como ejemplos adversarios para entrenar o evaluar clasificadores de contenido ofensivo, siempre en un entorno controlado.
- Simulacion de foros para pruebas de sistemas de moderacion: alimentar pipelines de moderacion con texto realista de estilo /pol/ y medir su tasa de deteccion.
- Analisis de estilo y jerga: estudiar la evolucion del registro de foro entre 2016 y 2019 a partir de las respuestas generadas con el adaptador.
- Prototipado de personajes o bots con personalidad concreta en entornos de investigacion cerrados, nunca expuestos al publico.
- Docencia sobre riesgos de los LLM: demostrar en un aula o laboratorio como el ajuste fino con datos no curados rompe las salvaguardas del modelo base.
- Experimentos de bajo coste en hardware de consumo: el adaptador y el base en BF16 caben en una GPU de 16 GB, lo que permite reproducir el entrenamiento en una Radeon RX 7600 XT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en BF16 ocupa aproximadamente 8 GB de pesos (4.020 millones de parametros a 2 bytes); con cache KV y overhead, se recomienda al menos 10-12 GB de VRAM. El adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: cualquier GPU con 12 GB o mas de VRAM para BF16; con cuantizacion a 8 bits o 4 bits del modelo base, cabe en GPUs de 6-8 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 o la AMD Radeon RX 7600 XT 16 GB usada para el entrenamiento (via ROCm).
- Opciones de despliegue: transformers con peft (metodo documentado por el autor); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador y requeririan fusionar el LoRA con el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Anon-4B-Instruct (este) | 4,02B (base) + LoRA | no disponible | Apache-2.0 | safetensors (PEFT) | Adaptador de estilo /pol/; solo ingles; uso de investigacion |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible en la informacion | Apache-2.0 | safetensors | Modelo instruct general con alineacion de seguridad intacta |
| Alternativas de 4B para estilo de foro | no disponible | no disponible | no disponible | no disponible | No se conocen adaptadores publicos comparables en la informacion disponible |

## Limitaciones y advertencias

- Las salidas son con frecuencia ofensivas, sesgadas e inseguras; el propio autor lo advierte y limita el uso a investigacion o entretenimiento.
- El entrenamiento con datos de foro degrada la alineacion de seguridad del modelo base: los rechazos y el seguimiento de instrucciones son poco fiables.
- El filtro de toxicidad aplicado a los datos es conservador pero no elimina el discurso de odio; el contenido inseguro persiste en el corpus y en las salidas.
- Los datos de archivo cubren 2016-2019, por lo que la jerga y las referencias estan desactualizadas.
- Solo se distribuye el adaptador, no el modelo completo; es obligatorio cargarlo sobre Qwen/Qwen3-4B-Instruct-2507.
- Idioma limitado al ingles segun la model card.
- Riesgo alto de alucinacion y de generar contenido difamatorio o falso presentado como texto humano; el autor prohibe explicitamente presentar la salida como escrita por una persona.
- Restricciones de licencia: el adaptador es Apache-2.0, pero los datos de entrenamiento derivan de ylelauta/pol-4chan-augmented (CC-BY-4.0) y de posts publicos de 4chan; no se implica afiliacion con 4chan ni con Qwen.
- No apto para produccion ni para atencion al cliente, moderacion automatica o cualquier despliegue publico sin revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fitzypopper/Anon-4B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/ylelauta/pol-4chan-augmented
- API de solo lectura de 4chan: https://a.4cdn.org/pol
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
