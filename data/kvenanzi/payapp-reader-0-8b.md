# kvenanzi/payapp-reader-0.8b

## Resumen

payapp-reader-0.8b es un modelo de vision-lenguaje obtenido mediante fine-tuning supervisado de Qwen/Qwen3.5-0.8B (852.985.920 parametros en pesos completos segun los metadatos del Hub). Su tarea es concreta: leer la pagina de resumen de una solicitud de pago de un contratista (application for payment, formato estadounidense) y devolver nueve importes en JSON. Lo publica el usuario kvenanzi como experimento de investigacion, no como producto.

El modelo se entreno con supervision sobre 3.000 paginas generadas sinteticamente del dataset kvenanzi/payapp-generated-pages; no se uso ninguna pagina real en el entrenamiento. En una evaluacion con 77 paginas reales y publicas de 44 contratistas, el modelo base acerto el 97,8% de las cifras (intervalo del 95%: 96,6%-98,9%) frente al 83,1% del Qwen3.5-0.8B sin entrenar (73,5%-91,1%). Segun el autor, buena parte de la mejora proviene del formato de respuesta: puntuando con generosidad el formato del modelo original, este lee alrededor del 93%.

Es relevante porque demuestra que un modelo de 0,8B puede resolver de forma fiable una tarea documental especializada, con extraccion estructurada de nueve campos y una mejora medible sobre el modelo base, manteniendo una huella de 1,7 GB en el repositorio y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el ID de arquitectura en los metadatos del Hub es qwen3_5; el pipeline declarado es image-text-to-text) |
| Parametros totales | 852.985.920 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Dataset de entrenamiento | kvenanzi/payapp-generated-pages (3.000 paginas generadas) |
| Tamano del repositorio | 1,7 GB |
| Modo de razonamiento | debe desactivarse (enable_thinking=False) segun la model card |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un modelo multimodal de 852.985.920 parametros con pipeline image-text-to-text, y se ajusta por fine-tuning supervisado para una unica tarea: extraer nueve importes de la pagina de resumen de una solicitud de pago de contratista. El entrenamiento se realizo exclusivamente sobre 3.000 paginas generadas sinteticamente del dataset kvenanzi/payapp-generated-pages; la model card indica explicitamente que no se empleo ninguna pagina real.

La model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni el uso de RLHF o DPO. Si se menciona que existen ejecuciones de recompensa que parten de este modelo en el repositorio kvenanzi/payapp-reader-0.8b-rewards, lo que sugiere un experimento posterior de optimizacion por recompensa sobre la misma tarea. La inferencia requiere desactivar el modo de razonamiento (enable_thinking=False) y alimentar una imagen de la pagina saneada a 1.400 pixeles en su lado mayor, con un prompt en ingles que fija el esquema JSON de nueve claves.

## Capacidades

- Extraccion estructurada de nueve importes de la pagina de resumen de una solicitud de pago de contratista: original_contract_sum, net_change_orders, contract_sum_to_date, total_completed_and_stored, total_retainage, total_earned_less_retainage, previous_certificates, current_payment_due y balance_to_finish.
- Comprension de imagen y texto (pipeline image-text-to-text) sobre documentos escaneados o renderizados.
- Salida en JSON estricto con las claves indicadas, sin texto adicional, siguiendo las instrucciones del prompt.
- Normalizacion de importes en blanco o con guion a 0.00 y de importes entre parentesis a valores negativos.
- Devuelve las cifras tal y como aparecen impresas, incluso si la aritmetica no cuadra.
- Idioma: ingles (las paginas de solicitud de pago estadounidenses y el prompt de referencia estan en ingles).
- Modo conversacional declarado en los tags del Hub, con la salvedad de que la model card pide desactivar el razonamiento.
- No se describe soporte de tool calling, agentes ni otras modalidades (audio, video).

## Casos de uso

- Revision de cuentas de pago de contratistas: se envia la imagen de la pagina de resumen y se obtienen los nueve importes en JSON para alimentar un flujo de validacion, con revision humana obligatoria y control de sumas cruzadas.
- Digitalizacion de archivos de obra publica estadounidense: procesamiento por lotes de paginas escaneadas de 44 o mas contratistas, convirtiendo el resumen en registros estructurados que se pueden cargar en una base de datos o hoja de calculo.
- Deteccion de inconsistencias aritmeticas: como el modelo devuelve las cifras tal y como estan impresas, un script posterior puede recalar sumas y detectar paginas en las que contract_sum_to_date o current_payment_due no cuadran, para marcar expedientes a mano.
- Prellenado de formularios de gestion de pagos: usar el JSON resultante como borrador de entrada en una herramienta interna de certificacion de pagos, dejando la confirmacion al gestor.
- Prototipos de investigacion sobre extraccion documental: punto de partida para experimentos de recompensa (coincide con el repositorio payapp-reader-0.8b-rewards) o para comparar fine-tuning de 0,8B frente a modelos mas grandes.
- Clasificacion y enrutado documental: comprobar con el prompt fijo si una imagen pertenece al formato esperado antes de enviarla a un proceso de mayor coste, aprovechando el tamano reducido del modelo.
- Uso en entornos con poca memoria: al pesar 1,7 GB el repositorio, es viable desplegarlo en una unica GPU de consumo o incluso en un portatil para lectura de paginas sin datos sensibles fuera del equipo.

## Benchmarks y rendimiento

Evaluacion sobre 77 paginas reales y publicas de 44 contratistas, ninguna vista en entrenamiento. Metricas: porcentaje de cifras leidas exactamente.

| Modelo | Cifras leidas exactamente | Intervalo del 95% |
|---|---|---|
| Qwen3.5-0.8B antes del entrenamiento | 83,1% | 73,5% - 91,1% |
| payapp-reader-0.8b | 97,8% | 96,6% - 98,9% |

El autor aclara que gran parte de la mejora se debe al formato de respuesta y que, puntuando con generosidad el formato del modelo original, este lee aproximadamente el 93%. No se publican otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se indica cuantizacion publicada; con 852.985.920 parametros, en fp16 el modelo requiere aproximadamente 1,7 GB de pesos mas la cache y el codificador de vision, en torno a 2-3 GB segun el runtime. En cuantizacion de 8 bits o 4 bits (no proporcionada por el autor) cabria por debajo de 1,5 GB.
- GPUs recomendadas: no disponibles en la model card; por tamano, cualquier GPU consumer moderna (RTX 3060 12 GB o superior, RTX 4070, RTX 4090) es mas que suficiente, y tambien las de datacenter (A100, H100) si se integra en un servicio existente.
- Cabe en GPU de consumo: si, por tamano de pesos, aunque la model card no publica requisitos concretos.
- Opciones de despliegue: libreria transformers (declarada); los tags del Hub incluyen endpoints_compatible. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, y puesto que la tarea es multimodal, llama.cpp y Ollama requeririan soporte de vision para qwen3_5, no disponible en la informacion consultada.
- Latencia y throughput: no disponibles. Nota operativa: la pagina se reduce a 1.400 pixeles en el lado mayor antes de la inferencia, lo que acota el coste de preprocesado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| payapp-reader-0.8b | 852.985.920 | no disponible | 97,8% de cifras exactas en 77 paginas reales | apache-2.0 | Hugging Face (35 descargas, 0 likes) |
| Qwen/Qwen3.5-0.8B (base sin entrenar) | 852.985.920 | no disponible | 83,1% de cifras exactas en la misma prueba | no indicada en la info disponible | Hugging Face |
| kvenanzi/payapp-reader-0.8b-rewards | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de lectura de documentos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables para la misma tarea de lectura de solicitudes de pago en formato estadounidense.

## Limitaciones y advertencias

- Paginas con cifras tachadas quedaron fuera de la prueba; en montones reales de documentos la dificultad es mayor que la reportada.
- Solo lee los nueve importes del resumen, no la tabla de partidas (line items).
- Las paginas se reducen a 1.400 pixeles en el lado mayor; documentos con tipografia pequena o escaneos de baja calidad pueden degradar la lectura.
- Entrenado solo con 3.000 paginas generadas; el autor indica que las paginas del dataset se regeneraron con el mismo codigo despues del entrenamiento, por lo que algunas pueden verse distintas de las que vio el modelo.
- Es un modelo de investigacion de un experimento pequeno, no un producto: el autor advierte explicitamente de que una persona debe comprobar lo que lee.
- Riesgo de alucinacion en cifras: el prompt pide copiar los importes tal como aparecen, pero no se documenta una evaluacion de errores en campos concretos ni de paginas fuera de dominio.
- Limitacion de idioma: soporte declarado solo para ingles.
- Requiere desactivar el modo de razonamiento (enable_thinking=False) y usar el prompt exacto para obtener el JSON esperado; no se documenta comportamiento con otros prompts.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de validacion con paginas reales en entrenamiento y el aviso del autor desaconsejan usarlo en produccion sin revision humana.
- Datos de despliegue, cuantizacion y contexto no publicados, lo que dificulta planificar integraciones.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/kvenanzi/payapp-reader-0.8b
- Dataset de paginas generadas: https://huggingface.co/datasets/kvenanzi/payapp-generated-pages
- Repositorio de ejecuciones de recompensa: https://huggingface.co/kvenanzi/payapp-reader-0.8b-rewards
- Articulo del autor: https://withinnoise.dev/blog/posts/payapp-arithmetic-reward/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
