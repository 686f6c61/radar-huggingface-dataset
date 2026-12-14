# giocorte/totem-kiosk-extractor-sft-v2

## Resumen

`giocorte/totem-kiosk-extractor-sft-v2` es un adaptador LoRA sobre el modelo base Qwen3-4B-Instruct-2507, entrenado mediante fine-tuning supervisado (SFT) para una tarea muy acotada: gestionar conversaciones y extraer el estado de un kiosco de venta de billetes. El autor, giocorte, publica dos adaptadores complementarios en el mismo repositorio: `kiosk_v2`, que actúa como conversador y ejecuta la CLI del kiosco, y `extractor_v2`, que extrae el estado estructurado de cada mensaje del cliente.

El modelo no es un modelo generalista, sino una pieza especializada de un sistema mayor. Resuelve el problema de convertir lenguaje natural, a menudo con rasgos de habla y errores de reconocimiento automático de voz, en un estado estructurado fiable (destino, origen, zona, tarifa, horarios, número de personas) y en acciones concretas sobre la interfaz del kiosco. Es relevante como ejemplo de adaptación de un modelo pequeño (4B parámetros) a un dominio vertical mediante LoRA, con un conjunto de evaluación realista de 50 pruebas end-to-end.

El repositorio incluye el dataset de entrenamiento, los resultados de las evaluaciones automáticas, los registros de entrenamiento y los scripts, lo que lo convierte en un caso documentado de ingeniería de datos más que en un modelo listo para uso general. La model card está redactada en italiano y describe con detalle la corrección del dataset y los resultados de la segunda iteración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r 32, alpha 64, todas las proyecciones lineales) sobre Qwen3-4B-Instruct-2507, transformer decoder-only |
| Parametros totales | 4B en el modelo base; los adaptadores LoRA anaden un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | italiano, ingles, aleman, frances (segun los tags de la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo se compone de dos adaptadores LoRA independientes, ambos con rango 32 y alpha 64 aplicados sobre todas las proyecciones lineales del modelo base Qwen3-4B-Instruct-2507. El adaptador `kiosk_v2` actúa como conversador y ejecuta la CLI del kiosco; el adaptador `extractor_v2` realiza una llamada por cada mensaje del cliente para extraer el estado estructurado. Ambos se entrenaron conjuntamente sobre 499 diálogos del dataset `data/sft_500_v2`, con 460 ejemplos de entrenamiento y 39 de validación para el kiosco, y 3146 ejemplos de entrenamiento y 290 de validación para el extractor.

El entrenamiento es SFT puro, sin indicios de RLHF ni DPO en la información disponible. La corrección del dataset fue un trabajo central: se cambiaron 1103 valores de estado en 197 diálogos sin llamadas a API, rejugando los diálogos con las salidas de herramientas registradas. Los cambios se concentraron en los campos de destino (428), origen (208), zona (182), llegada del coche (137), recogida (99) y tarifa (49). La regla de visibilidad aplicada establece que un nombre solo entra en el estado cuando aparece en pantalla o el kiosco lo ha dicho por completo. La model card menciona además rasgos de habla introducidos en el generador de datos (horas habladas, referencias relativas, autocorrecciones, palabras distorsionadas por STT) que se incorporarán en una futura iteración de aproximadamente 7000 diálogos.

## Capacidades

- Generación de texto conversacional en el dominio restringido de un kiosco de billetes, con gestión de diálogos multiturno.
- Extracción de estado estructurado a partir de cada mensaje del cliente: destino, origen, zona, tarifa, horarios, número de personas y edades.
- Ejecución de llamadas a herramientas mediante la CLI del kiosco (búsqueda de rutas, selección de opciones, aplicación de valores por defecto).
- Aplicación explícita de valores por defecto con aviso al usuario ("He puesto X: si querías otra cosa, dímelo").
- Interpretación de referencias relativas ("el tercero", "el segundo", "el que va después de las 8:12") y abreviaturas de nombres ("Termini" por "Roma Termini").
- Resolución de referencias deícticas como "desde aquí" al lugar físico del kiosco.
- Interpretación de "por teléfono" como SMS en lugar de correo electrónico.
- Capacidades multilingües limitadas a italiano, inglés, alemán y francés según los tags de la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Atención al cliente en tótems de autoservicio: el adaptador `kiosk_v2` gestiona conversaciones multiturno para la compra de billetes, aplicando valores por defecto con aviso explícito y ejecutando la CLI del kiosco en cada turno.
- Extracción de entidades en pipelines de voz a texto: el adaptador `extractor_v2` convierte cada transcripción del cliente en un estado estructurado, adecuado para integrarse tras un sistema STT en un kiosco físico.
- Reserva de billetes de autobús o tren con selección de ruta: el modelo busca trayectos, presenta listas de opciones en pantalla y selecciona la opción indicada por el cliente o el primer resultado como valor por defecto.
- Gestión de tarifas y zonas tarifarias: el extractor registra la tarifa solicitada y la zona, con reglas de visibilidad que evitan inventar nombres no mostrados en pantalla.
- Selección de servicios de transporte complementarios: el modelo distingue entre recogida y llegada de coche, y registra los horarios correspondientes en el estado.
- Pruebas de regresión de sistemas conversacionales: el repositorio incluye `bench_real50`, con 50 pruebas realistas end-to-end, útil como banco de evaluación para comparar iteraciones del adaptador.
- Despliegue de subagentes especializados en un sistema mayor: al ser adaptadores LoRA sobre un modelo de 4B, pueden servirse simultáneamente con vLLM (`--max-loras 2`) junto al modelo base, reduciendo el coste de infraestructura frente a modelos mayores.

## Benchmarks y rendimiento

Los resultados publicados en la model card son métricas internas del sistema, no benchmarks estándar. Se comparan la iteración anterior (kiosk_500 + extractor_500) con la actual (v2):

| Metrica | v2 | Iteracion anterior |
|---|---|---|
| Nombres exactos de herramientas en el estado | 86% | 72% |
| "Por teléfono" interpretado como SMS | 14/15 | 6/8 |
| Coincidencia del extractor con la referencia por turno | 59% | 57% |
| Errores reales en familias conocidas | ~29/360 mensajes | ~32/380 mensajes |
| Compras realizadas por el kiosco (de 28 clientes) | 23 | 21 |
| Compras perdidas por culpa del kiosco | 8 | 12 |
| Compras juzgadas incorrectas | 5 | 1 |
| Compras correctas según el juez | 18 | 20 |
| Aviso explícito del valor por defecto | 19 veces | 0 veces |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-4B-Instruct-2507 requiere aproximadamente 8-9 GB en FP16 para los pesos, más la caché KV para el contexto configurado de 32768 tokens. Los adaptadores LoRA añaden una sobrecarga pequeña.
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM y contexto largo; RTX 4090 (24 GB) puede alojar el modelo en FP16 con contexto moderado.
- GPU de consumo: cabe en tarjetas con 12 GB o más en cuantización de 8 bits o inferior; en 4 bits podría caber en 8 GB, aunque no se documentan cuantizaciones probadas.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --max-loras 2` y los módulos `kiosk_v2` y `extractor_v2`; también es posible usar PEFT directamente sobre transformers. No se documentan opciones con llama.cpp u Ollama para estos adaptadores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| totem-kiosk-extractor-sft-v2 (este) | 4B base + LoRA | 32768 | Adaptador LoRA especializado | no disponible | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Modelo instructivo generalista | no disponible | Hugging Face |
| Adaptadores kiosk_500 + extractor_500 (iteracion anterior) | 4B base + LoRA | no disponible | Adaptador LoRA especializado | no disponible | No publicado como repo independiente en la información disponible |

No se dispone de datos de benchmarks comparables con otros adaptadores de dominio similar en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en el dominio de un kiosco de billetes; su rendimiento fuera de ese contexto no está evaluado y probablemente sea deficiente.
- El extractor coincide con la referencia en solo el 59% de los turnos, lo que implica una tasa de error elevada para uso en producción sin supervisión humana.
- Errores documentados persistentes: horas habladas y expresiones como "half ten" (interpretado como 09:50) o "las cinco y media" a las 14 (interpretado como 05:30); preguntas tomadas como selecciones; número de personas y edades; referencias relativas como "el que va después de las 8:12" o "el segundo".
- El aviso del valor por defecto se emite también cuando la búsqueda devuelve un único resultado (9 de 19 veces), lo que puede resultar redundante.
- La comparación tolerante de nombres en el banco de pruebas oculta diferencias como "ordinario" frente a "diario".
- La licencia no está declarada, lo que impide confirmar si se permite uso comercial.
- Los idiomas soportados se limitan a italiano, inglés, alemán y francés según los tags; no hay evaluación de calidad por idioma.
- No se documentan sesgos conocidos ni evaluaciones de alucinación fuera del dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/giocorte/totem-kiosk-extractor-sft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
