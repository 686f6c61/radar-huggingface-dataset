# davolu/modcluster-content-chat

## Resumen

ModCluster content/chat es un modelo de lenguaje especializado de 191 millones de parámetros, desarrollado por David Oluyale (ModCluster), obtenido mediante ajuste fino del modelo base RWKV-7 g1a 0.1B de FLA Hub. Su propósito es cubrir dos tareas concretas: conversación multiturno y llamada a herramientas (tool calling) con salida en JSON, empaquetado como un único archivo GGUF de 119,57 MB en cuantización Q4_0 con entrenamiento consciente de cuantización.

La relevancia del modelo reside en su eficiencia: al emplear la arquitectura RWKV-7 (un modelo recurrente lineal, no transformer) y una cuantización agresiva, puede ejecutarse en CPU de un portátil corriente con un consumo de memoria residente de aproximadamente 242 MB y velocidades de decodificación de 277 a 352 tokens por segundo en un equipo de 8 núcleos. Esto lo posiciona como una opción viable para entornos con recursos muy limitados donde no es posible desplegar un asistente de mayor tamaño.

El modelo se distribuye bajo licencia Apache-2.0, con el tokenizador `rwkv_vocab_v20230424.txt` y un formato de prompt específico documentado en `chat_format.py`. No obstante, su tamaño impone limitaciones claras en fiabilidad factual y coherencia en respuestas largas, por lo que debe entenderse como un especialista ligero y no como un sustituto de asistentes de mayor escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RWKV-7 (modelo recurrente lineal, no transformer) |
| Parámetros totales | 191.133.696 (aproximadamente 191M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_0 (GGUF, cuantización consciente de cuantización) |
| Idiomas soportados | No disponible (los datos de entrenamiento son en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `content-chat_rwkv7_q4_0.gguf`, 119.573.728 bytes) |

## Arquitectura y entrenamiento

El modelo se basa en RWKV-7, una arquitectura recurrente lineal que sustituye la atención cuadrática de los transformers por un mecanismo de estado recurrente, lo que permite inferencia con memoria constante respecto a la longitud de la secuencia. El modelo base es `fla-hub/rwkv7-0.1B-g1a` (Apache-2.0), sobre el que se aplicó un ajuste fino supervisado durante 3 épocas, calculando la pérdida únicamente sobre los turnos del asistente. El último 30% de los pasos de entrenamiento empleó entrenamiento consciente de cuantización para optimizar el rendimiento del archivo Q4_0 final.

Los datos de entrenamiento proceden íntegramente de fuentes abiertas: glaive-function-calling-v2 (Apache-2.0, 28.000 conversaciones, 24.000 con herramientas y 4.000 sin ellas), OpenAssistant OASST2 en inglés (Apache-2.0, aproximadamente 10.000 conversaciones multiturno), Databricks Dolly 15k (CC-BY-SA-3.0, 9.000 conversaciones), 6.000 conversaciones generales con herramientas ofrecidas pero no necesarias y 2.500 conversaciones sintéticas multiturno de recuerdo de hechos. No se publican los scripts de entrenamiento ni se menciona el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en estilo breve y directo, con soporte de conversaciones multiturno.
- Llamada a herramientas (tool calling) y function calling mediante salida en JSON delimitada por etiquetas `tool_call`, con esquemas definidos en el turno de sistema.
- Integración de resultados de herramientas: tras recibir un turno `Tool: {...}`, el modelo responde en lenguaje natural.
- Capacidad de no invocar herramientas cuando no son necesarias (medida en un 98,3% en esquemas vistos y 76,8% en esquemas no vistos).
- Recuerdo de hechos proporcionados por el usuario a lo largo de la conversación (81% global en el conjunto de evaluación).
- No dispone de capacidades de visión, audio, razonamiento matemático avanzado ni modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional en dispositivos de recursos limitados: el modelo cabe en aproximadamente 242 MB de memoria residente y se ejecuta en CPU a más de 277 tokens/s, lo que permite desplegar un chatbot local en portátiles, Raspberry Pi o entornos sin GPU.
- Enrutamiento de peticiones a herramientas en pipelines ligeros: con un 93,8% de JSON válido y elección correcta de herramienta en esquemas vistos, puede actuar como primer nivel de clasificación y extracción de argumentos antes de invocar servicios externos.
- Prototipado rápido de agentes con function calling: su formato de prompt documentado (`chat_format.py`) y su soporte de esquemas JSON permiten iterar sobre diseños de herramientas sin coste de infraestructura.
- Evaluación de técnicas de cuantización y arquitecturas recurrentes: al ser un modelo pequeño con entrenamiento consciente de cuantización, sirve como banco de pruebas para medir el impacto de Q4_0 en tareas de tool calling.
- Educación y demos de IA open source: su tamaño reducido y licencia Apache-2.0 facilitan su uso en talleres y materiales didácticos sobre modelos recurrentes y cuantización.
- Filtrado y respuestas plantilla en sistemas de atención al cliente de bajo coste: para consultas simples donde no se requiere conocimiento factual, el modelo puede generar respuestas breves y decidir si necesita consultar una herramienta.
- Generación de contenido conversacional en aplicaciones offline: al no requerir GPU ni conexión, es adecuado para aplicaciones de escritorio o embebidas con requisitos de privacidad.

## Benchmarks y rendimiento

Los resultados publicados proceden de conjuntos de prueba pequeños (60 conversaciones por conjunto de herramientas), por lo que deben interpretarse como indicativos. La evaluación se realizó con decodificación greedy sobre el archivo Q4_0 en CPU.

| Métrica | Modelo base (mismo formato) | Este modelo |
|---|---|---|
| Llamada a herramienta: JSON válido, esquemas vistos (n=32) | 0,0% | 93,8% |
| Llamada a herramienta: herramienta correcta, esquemas vistos (n=32) | 0,0% | 93,8% |
| Llamada a herramienta: argumentos exactos, esquemas vistos (n=32) | 0,0% | 87,5% |
| No invoca herramienta cuando no es necesaria (n=58) | 96,6% | 98,3% |
| Respuesta en lenguaje natural tras resultado de herramienta (n=32) | 65,6% | 100% |
| Llamada a herramienta: JSON válido, esquemas no vistos (n=44) | 0,0% | 90,9% |
| Herramienta correcta, esquemas no vistos (n=44) | 0,0% | 90,9% |
| Argumentos exactos, esquemas no vistos (n=44) | 0,0% | 70,5% |
| No invoca herramienta cuando no es necesaria, esquemas no vistos (n=56) | 51,8% | 76,8% |
| Respuesta en lenguaje natural tras resultado, esquemas no vistos (n=44) | 27,3% | 100% |
| Chat general con herramientas ofrecidas pero no necesarias: sin llamada (n=150) | No medido | 100% |
| Recuerdo multiturno, global (n=100) | 23% | 81% |
| Recuerdo multiturno, tipos de hecho vistos en entrenamiento (n=50) | 24% | 100% |
| Recuerdo multiturno, tipos de hecho no vistos (n=50) | 22% | 62% |
| Tasa de 4-gramas repetidos, prompts estilo OASST2 | 28,9% (30 prompts) | 11,4% (60 prompts) |
| Tasa de 4-gramas repetidos, prompts estilo Dolly | 23,6% (30 prompts) | 9,9% (60 prompts) |

Rendimiento en CPU (llama.cpp, 2 hilos, greedy): velocidad de decodificación de 277 a 352 tokens/s (media aproximada de 304) en un equipo de 8 núcleos, medida con 4 ejecuciones de 128 tokens. Tamaño del archivo: 119,57 MB; memoria residente aproximada: 242 MB.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU consume aproximadamente 242 MB de memoria residente.
- GPU recomendadas: no aplica; el modelo está orientado a ejecución en CPU.
- Cabe en cualquier GPU consumer, aunque no es necesario; también cabe en dispositivos con menos de 512 MB de RAM disponible.
- Opciones de despliegue: llama.cpp (biblioteca declarada), con compatibilidad de endpoints; el formato GGUF permite su uso en herramientas basadas en llama.cpp como Ollama o servidores compatibles con la API de llama.cpp.
- Latencia y throughput estimados: 277 a 352 tokens/s en decodificación greedy con 2 hilos en un equipo de 8 núcleos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davolu/modcluster-content-chat | 191M | No disponible | Chat y tool calling en RWKV-7, GGUF Q4_0 | Apache-2.0 | Hugging Face |
| fla-hub/rwkv7-0.1B-g1a (base) | 191M | No disponible | Modelo base RWKV-7 sin ajuste conversacional | Apache-2.0 | Hugging Face |
| Otros modelos de 191M de la familia ModCluster Content | 191M | No disponible | Especialistas de contenido (velocidad similar, 305-346 tokens/s) | No disponible | No disponible |

No se dispone de datos comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de 191M de parámetros: comete errores factuales y puede repetirse en respuestas largas; no debe usarse como fuente de verdad.
- El tool calling se entrenó principalmente con esquemas de función simples y únicos; los valores de los argumentos pueden ser incorrectos (por ejemplo, mayúsculas en valores de enumeración) y ante esquemas no vistos a veces invoca una herramienta cuando sería mejor pedir aclaración.
- Es obligatorio validar el JSON y los argumentos antes de ejecutar cualquier herramienta.
- La calidad conversacional es breve y plana; no sustituye a un asistente de mayor tamaño.
- Los datos de entrenamiento son en inglés; el soporte multilingüe no está documentado ni evaluado.
- La longitud de contexto no está especificada en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero deben conservarse los archivos `LICENSE` y `NOTICE` al redistribuir.
- Los resultados de evaluación proceden de conjuntos pequeños (60 conversaciones por conjunto), por lo que son indicativos y no precisos.
- No se publican los scripts de entrenamiento, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davolu/modcluster-content-chat
- Modelo base: https://huggingface.co/fla-hub/rwkv7-0.1B-g1a
- Sitio del autor: https://modcluster.com
