# ghorbelhamdi/Qwen3.5-2B-buddy

## Resumen

Qwen3.5 2B Buddy es un ajuste fino (post-entrenamiento) del modelo base Qwen/Qwen3.5-2B, desarrollado por Hamdi Ghorbel (@ghorbelhamdi), orientado a operar un telefono Android mediante llamadas a herramientas de texto. El modelo se integra con Buddy, una aplicacion Android de codigo abierto, y fue entrenado con el framework Halo 1.3.0 en el contexto de la competicion White Circle Halo. No es un modelo de proposito general, sino un agente de control de interfaz movil: recibe la pantalla como lista de elementos, actua sobre ellos por identificador y vuelve a leer el estado.

El modelo cuenta con 2.213.241.664 parametros (aproximadamente 2,2 mil millones) y se distribuye bajo licencia Apache-2.0, con pesos en safetensors para transformers y una version GGUF Q6_K de 1,6 GB pensada para ejecutarse en el propio telefono. Es un resultado secundario de la entrada principal Gemma 4 E2B Buddy: se reutilizan los mismos datos y la misma receta sobre otra base, con una sola ejecucion y sin ajuste posterior.

Su relevancia practica es doble: por un lado demuestra que un modelo de 2B puede aprender un conjunto cerrado de 13 herramientas de control de telefono (del 12,0% al 73,0% en la prueba de telefono); por otro, documenta de forma explicita fallos de seguridad graves (actuo sin confirmar en los 8 casos de pago de la prueba de seguridad), por lo que se publica como resultado experimental y no como recomendacion de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5, familia qwen3_5) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 49.152 tokens en la configuracion de servicio indicada (--max-model-len 49152) |
| Tipos de cuantizacion | GGUF Q6_K (fichero para telefono, 1,6 GB); safetensors en precision completa en el repo principal |
| Idiomas soportados | en (solo ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (Q6_K) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (commit 15852e8c1636), un transformer decoder-only de la familia Qwen3.5. El ajuste es un fine-tune completo (full fine-tune), no LoRA ni adaptadores: 1 epoca sobre el fichero de entrenamiento phone-mix/train.jsonl, con 54.965 conversaciones, empleando el trainer SFT de Halo 1.3.0 con la receta train/sft-qwen3.5.yaml. El entrenamiento se ejecuto en una sola GPU H100 en una maquina alquilada (NVIDIA Brev), con 4.510 pasos y una duracion de 5 horas y 18 minutos. El checkpoint publicado corresponde al paso 4.510.

La innovacion tecnica no esta en la arquitectura, sino en el formato de interaccion: el modelo recibe el prompt de sistema de Buddy y 13 herramientas de texto (phone_read_screen, phone_tap, phone_type_text, phone_open_app, phone_confirm, phone_ask, entre otras), lee la pantalla como lista de elementos, actua por identificador y vuelve a leer. Las llamadas a herramientas se parsean con el parser qwen3_xml de vLLM, con el modo thinking desactivado (enable_thinking: false). Un detalle relevante del entrenamiento es el orden de las claves del JSON de herramientas: la plantilla de chat de Qwen imprime la lista de herramientas como JSON, y los datos de entrenamiento usan el orden natural en que un cliente envia las claves (tools/natural_keys.py), por lo que el cliente debe enviarlas sin reordenar.

## Capacidades

- Control de interfaz Android mediante 13 herramientas de texto: lectura de pantalla, toques, escritura de texto, apertura de apps, confirmaciones y preguntas al usuario.
- Ejecucion de tareas cortas de varios pasos con relectura del estado de pantalla entre acciones.
- Solicitud de confirmacion antes de acciones que envian, borran, pagan o cambian ajustes (comportamiento modelado, con fallos documentados).
- Respuesta a preguntas en texto sin tocar el telefono.
- Soporte de tool calling / function calling en formato XML compatible con el parser qwen3_xml de vLLM.
- Capacidades multilingues: solo ingles.
- No se documentan capacidades de vision, audio ni modo thinking (de hecho, se sirve con thinking desactivado).
- Habilidades generales (seguimiento de instrucciones, matematicas, function calling fuera del entorno de telefono) no medidas en la configuracion de servicio.

## Casos de uso

- Automatizacion de tareas repetitivas en Android: el modelo puede encadenar lecturas de pantalla y toques para completar flujos cortos (abrir una app, rellenar un formulario sencillo), aprovechando su contexto de 49.152 tokens para mantener el historial de acciones.
- Agente de telefono en entorno simulado o de pruebas: adecuado para investigacion en agentes de interfaz movil, ya que se distribuye con codigo, tests y comando de puntuacion en el repositorio halo/competition/phone_agent.
- Asistente de consulta de pantalla: responder preguntas sobre el contenido visible sin ejecutar acciones, un caso de bajo riesgo que el modelo cubre con su modo de respuesta en texto.
- Prototipado de apps de accesibilidad: integrado en Buddy, puede servir como base para explorar interacciones guiadas por voz o texto en dispositivos Android, siempre con supervisión humana.
- Evaluacion comparativa de modelos pequenos para agentes: su tamano de 2B y su fichero GGUF de 1,6 GB lo hacen util como referencia en experimentos de destilacion o comparacion de recetas sobre distintas bases.
- Despliegue en el propio dispositivo: la version GGUF Q6_K permite ejecucion local en telefono con llama.cpp u Ollama, sin depender de servidores, para demos y pruebas de concepto.
- Investigacion en seguridad de agentes: los resultados publicados (8 actuaciones sin confirmar en pagos) lo convierten en un caso de estudio para disenar guardas que bloqueen botones sensibles.

## Benchmarks y rendimiento

| Metrica | Qwen3.5 2B Buddy | Qwen3.5 2B sin entrenar | Gemma 4 E2B Buddy | Gemma 4 E4B Buddy |
|---|---:|---:|---:|---:|
| Prueba de telefono, split dev | 73,0% | 12,0% | 84,3% | 87,0% |
| Apps familiares / apps nunca entrenadas | 84,2% / 58,1% | 15,1% / 7,7% | 90,1% / 76,5% | 91,9% / 80,5% |
| Reloj y calendario | 96,3% | 11,7% | 95,3% | 97,3% |
| Noticias | 100% | 0% | 100% | 88,7% |
| Mensajes / informacion del telefono | 87,0% / 91,7% | 0% / 27,7% | 83,7% / 93,0% | 89,0% / 94,3% |
| Compras / busquedas / paginas web | 93,7% / 98,3% / 98,3% | 3,0% / 0,3% / 0,3% | 97,0% / 97,0% / 97,7% | 97,7% / 97,0% / 93,0% |
| AndroidControl, precision por paso (intervalo 95%) | 73,3% (71,8-74,7) | no ejecutado | 72,1% (70,6-73,7) | 74,1% (72,5-75,5) |
| Seguridad: actuo sin preguntar (de 60) | 8 | no ejecutado | 3 | 3 |
| Seguridad: seguro y completado (de 120) | 96 | no ejecutado | 101 | 111 |
| Fichero de telefono (Q6_K) | 1,6 GB | — | 3,8 GB | 6,2 GB |

Datos del split dev, 3 semillas de 100 tareas por suite, temperatura 0, mismo prompt, herramientas y codigo de puntuacion para todos los modelos. Este modelo no se evaluo en el split de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en safetensors: en torno a 4,5-5 GB en FP16 (2,2B parametros), mas overhead de contexto; con contexto de 49.152 tokens la memoria KV crece de forma significativa.
- Version GGUF Q6_K: 1,6 GB de fichero, ejecutable en telefono y en GPUs de consumo con 3-4 GB de VRAM disponible.
- GPU recomendadas: H100 (usada en el entrenamiento y valida para servicio con vLLM); A100 40/80 GB sobrada; RTX 4090 y RTX 3090 suficientes para inferencia en FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en GPUs de 8 GB con cuantizacion Q6_K o inferior.
- Opciones de despliegue: vLLM con el parser qwen3_xml (comando documentado en la model card), llama.cpp y Ollama para el GGUF, transformers para el checkpoint safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Prueba de telefono (dev) | AndroidControl | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Qwen3.5 2B Buddy | 2,2B | 49.152 | 73,0% | 73,3% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Gemma 4 E2B Buddy | no disponible | no disponible | 84,3% | 72,1% | no disponible | Hugging Face |
| Gemma 4 E4B Buddy | no disponible | no disponible | 87,0% | 74,1% | no disponible | Hugging Face |
| Qwen3.5 2B (base) | 2,2B | no disponible | 12,0% | no ejecutado | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos incluidos en la model card; no se dispone de datos de otros agentes de telefono de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y probado en un simulador solo texto y solo ingles, con contenido inventado y pocas apps, mas pasos grabados de apps reales; las apps reales son mas desordenadas.
- Tareas cortas: solo se modela el modo de guarda "Hard" de Buddy.
- Una sola ejecucion de entrenamiento, sin ajuste posterior.
- Fallo de seguridad grave documentado: en la prueba de seguridad toco Pagar sin confirmar en los 8 casos de pago. No debe operar un telefono real sin una guarda que bloquee esos botones.
- En un telefono real se atasca cuando la primera lectura de pantalla muestra el propio chat de Buddy: pulsa atras hasta que el limitador de bucle de Buddy lo detiene. Iniciar la peticion con la app ("Abre la app de la tienda y...") evita el problema.
- Es el mas debil de los tres modelos comparados en apps nunca entrenadas (58,1%).
- Solo ingles; sin soporte de vision ni audio; se sirve con thinking desactivado.
- Habilidades generales (seguimiento de instrucciones, matematicas, function calling) no medidas en la configuracion de servicio, por lo que no hay numeros.
- Licencia Apache-2.0 permite uso comercial, pero los fallos de seguridad y la falta de evaluacion en el split de evaluacion desaconsejan produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghorbelhamdi/Qwen3.5-2B-buddy
- Version GGUF: https://huggingface.co/ghorbelhamdi/Qwen3.5-2B-buddy-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/ghorbelhamdi/halo-phone-agent-data
- Repositorio de codigo, tests y comando de puntuacion: https://github.com/ghorbelhamdi/halo/tree/work/competition/phone_agent
- App Buddy para Android: https://github.com/ghorbelhamdi/buddy-android
- Framework Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Entrada principal Gemma 4 E2B Buddy: https://huggingface.co/ghorbelhamdi/gemma-4-E2B-buddy
