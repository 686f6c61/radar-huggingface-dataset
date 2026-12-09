# disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2-Basalt

## Resumen

Qwen3.8-27B-Uncensored-CyberStrike-v2-Basalt es un empaquetado en formato Basalt del checkpoint NVFP4 disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2-NVFP4, un modelo de 27.000 millones de parametros derivado de la familia Qwen3 y afinado para tareas de ciberseguridad y red teaming. Lo desarrolla el usuario disillusioned a partir de orcarouter/Qwen3.8-27B-Uncensored, al que se le aplico un LoRA entrenado por autodestilacion sobre datos de seguridad y uso de herramientas, posteriormente fusionado y cuantizado a 4 bits en formato NVFP4.

El paquete Basalt no modifica los pesos: los codigos y escalas NVFP4 se copian bit a bit del checkpoint original. Su proposito es servir el modelo completo (pesos, tokenizador, plantilla de chat, torre de vision y drafters) en un unico fichero `.basalt` optimizado para inferencia en una sola GPU NVIDIA Blackwell, en concreto la RTX 5090, con decodificacion especulativa mediante la cabeza MTP del modelo y el drafter DFlash 2.

La relevancia actual reside en la combinacion de tres factores: una ventana de contexto efectiva de 262.144 tokens en apenas unos 16 GB de VRAM, velocidades de decodificacion de 440-530 tok/s en codigo y 187-191 tok/s en conversacion, y un servidor compatible con las APIs de OpenAI y Anthropic. Es, por tanto, una opcion orientada a despliegues locales de red teaming y analisis de seguridad con requisitos de hardware de gama de consumo alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura `qwen35` segun el conversor de Basalt), con cabeza MTP y torre de vision |
| Parametros totales | 27.000 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens (configurado en Basalt); 131.072 en la referencia vLLM |
| Tipos de cuantizacion | NVFP4 (4 bits), pesos lineales en NVFP4 con escalas; KV cache en int8 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico con pesos, tokenizador, plantilla de chat, drafters y torre de vision); el origen es NVFP4 con compressed-tensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3 con capacidad de vision (pipeline `image-text-to-text`), function calling y razonamiento en modo thinking. Incluye una cabeza MTP (multi-token prediction) que se reutiliza como drafter para decodificacion especulativa, y en el paquete Basalt se anade como drafter por defecto DFlash 2, procedente de z-lab/Qwen3.8-27B-DFlash2. La cuantizacion a NVFP4 se realizo con llm-compressor y el formato compressed-tensors, y el conversor de Basalt transporta los codigos de peso y las escalas sin recompresion, de modo que los pesos son identicos a los del repositorio NVFP4 de origen.

El afinado CyberStrike v2 se construyo por autodestilacion: cada turno de asistente del conjunto de entrenamiento fue generado por el propio orcarouter/Qwen3.8-27B-Uncensored (fijado en el commit `0f639a9b`) en modo thinking con esfuerzo de razonamiento medio, servido con vLLM 0.34.0. La fuente principal es disillusioned/cyberstrike-sft-128k-enriched, derivada de oyildirim/cyberstrike-sft-120k con datos de CVE mas recientes: 124.574 filas que representan el 94,5% de los tokens. En cada fila, la respuesta del dataset se inserta en el system prompt como referencia y el modelo base genera su propio razonamiento. El objetivo declarado es anadir conocimiento de ciberseguridad sin sustituir la forma de razonar del modelo original. No se detalla en la informacion disponible si hubo fases posteriores de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con esfuerzo de razonamiento configurable (el entrenamiento uso `medium`).
- Generacion y analisis de codigo, incluido codigo orientado a seguridad y explotacion.
- Conocimiento especializado de ciberseguridad: datos de CVE actualizados, analisis de vulnerabilidades y tareas de red teaming.
- Function calling y tool calling, con soporte de llamadas a herramientas en la API de OpenAI servida por Basalt.
- Razonamiento multi-paso y flujos de agente, apoyado por la ventana de 262.144 tokens.
- Capacidades de vision: entrada image-text-to-text mediante la torre de vision incluida en el paquete.
- Multilingue limitado a ingles y chino.
- Decodificacion especulativa integrada mediante la cabeza MTP y el drafter DFlash 2.
- Modelo "abliterated" y sin censura (uncensored), orientado a casos de uso de seguridad ofensiva y defensiva.

## Casos de uso

- Red teaming automatizado: el modelo puede generar y evaluar tecnicas de ataque, payloads de prueba y escenarios de explotacion en entornos controlados, aprovechando su afinado especifico en seguridad y su modo thinking para razonamiento multi-paso.
- Analisis de vulnerabilidades y triaje de CVE: con 262.144 tokens de contexto puede ingerir informes completos, parches y trazas de codigo en una sola peticion y producir un analisis estructurado, gracias a los datos de CVE incorporados en el entrenamiento.
- Asistente de seguridad en pipelines CI/CD: mediante la API compatible con OpenAI y el soporte de tool calling, puede integrarse como paso de revision que consulte repositorios, ejecute herramientas de analisis y devuelva hallazgos en formato estructurado.
- Analisis de documentos tecnicos extensos con vision: la torre de vision permite procesar capturas de paneles, diagramas de red o registros en imagen junto con texto, util en investigacion de incidentes.
- Despliegue local de un asistente de codigo de altas prestaciones: con 440-530 tok/s en decodificacion de codigo en una RTX 5090 cabe esperar una experiencia interactiva fluida en un equipo de sobremesa, sin depender de servicios en la nube.
- Servicio concurrente de baja latencia: el empaquetado soporta 5 peticiones simultaneas a 145-183 tok/s cada una (unos 580 tok/s agregados), adecuado para un pequeno equipo de analistas que compartan una unica GPU.
- Recuperacion sobre corpus largos: la ventana de 262.144 tokens y la retencion verificada de aguja en pajar (4/4 a 64k y 240k) permiten usarlo como motor de preguntas y respuestas sobre bases de codigo o documentacion de seguridad extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos publicados son de rendimiento de inferencia en una RTX 5090 con Basalt v0.7.1 y KV cache int8:

| Metrica | Basalt v0.7.1 (DFlash 2) | vLLM 0.34.0 (NVFP4, MTP 1) |
|---|---|---|
| Contexto que cabe | 262.144 | 131.072 |
| Decodificacion, codigo | 440-530 tok/s | 101-109 tok/s (93-94% de borradores aceptados) |
| Decodificacion, chat / prosa | 187-191 tok/s | 94-102 tok/s |
| Decodificacion, razonamiento de seguridad (thinking on) | no disponible | 101-104 tok/s |
| Prefill, prompt de ~8k | 15,0k tok/s (9k) | 12,6-13,1k tok/s |
| Prefill, prompts largos | 10,8k (74k), 7,6k (148k), 5,0k (245k) tok/s | 8,6-8,8k (33k), 6,0k (65k), 4,0k (120k) tok/s |
| Decodificacion con 120k-148k en contexto | 120 tok/s (148k) | 94 tok/s (120k) |
| Peticiones concurrentes | 5 a la vez: 145-183 tok/s cada una, ~580 total | 2 a la vez: 98-101 tok/s cada una, ~190 total |
| Recuperacion de aguja | 4/4 a 64k y 240k | 4/4 a 120k |
| VRAM | ~16 GB | no disponible |

El autor advierte que los conjuntos de prompts difieren entre ambas mediciones (el de vLLM cubre razonamiento de seguridad, codigo y prosa), por lo que la comparacion debe interpretarse como orden de magnitud.

## Requisitos de hardware

- VRAM estimada: unos 16 GB con Basalt v0.7.1 y KV cache int8, segun el autor.
- GPU soportadas por Basalt: NVIDIA Blackwell sm_120, es decir, RTX 5090 y equivalentes. El motor no esta pensado para generaciones anteriores.
- Cabe en GPU de consumo: si, en RTX 5090 dentro de Basalt; para el checkpoint NVFP4 original con vLLM se requiere tambien soporte de FP4, disponible en Blackwell.
- Despliegue: Basalt v0.7.1 (MIT) mediante Docker o Podman, con el modelo servido por la API de OpenAI (`/v1/chat/completions`, tool calls, separacion de razonamiento) y la API de Anthropic Messages en el puerto 8080. El repositorio NVFP4 de origen esta preparado para vLLM 0.34.0.
- Latencia y throughput estimados: decodificacion de 440-530 tok/s en codigo, 187-191 tok/s en chat, 120 tok/s con 148k tokens en contexto, y prefill de 15,0k tok/s con prompts de 9k; con cinco peticiones concurrentes, unos 580 tok/s agregados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-CyberStrike-v2-Basalt (este) | ~27B denso | 262.144 (Basalt) | 440-530 tok/s en codigo en RTX 5090 | Apache-2.0 | Hugging Face, requiere Basalt |
| disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2-NVFP4 | ~27B denso | 131.072 (vLLM) | 101-109 tok/s en codigo en RTX 5090 | Apache-2.0 | Hugging Face, vLLM 0.34.0 |
| orcarouter/Qwen3.8-27B-Uncensored (modelo base) | ~27B denso | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento cognitivo con alternativas de la misma categoria; la comparacion anterior se limita a formato, contexto y velocidad de servicio.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": se ha eliminado parte de la alineacion de seguridad, por lo que puede producir contenido ofensivo, peligroso o ilegal. Su uso debe restringirse a entornos controlados y con supervision.
- Riesgo de alucinacion en dominios tecnicos: aunque incorpora datos de CVE, no hay benchmarks publicados que verifiquen la precision factual en analisis de vulnerabilidades.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como idioma soportado.
- Contexto efectivo dependiente del motor: 262.144 tokens solo con Basalt; con vLLM el maximo probado es 131.072.
- Dependencia de hardware: Basalt requiere NVIDIA Blackwell (sm_120); no funciona en generaciones anteriores sin otro motor.
- Herramienta joven: Basalt v0.7.1 es un motor de inferencia reciente y de un solo autor; la madurez y el soporte a largo plazo son limitados.
- Licencia Apache-2.0 permite uso comercial, pero el caracter sin censura traslada al desplegador la responsabilidad legal sobre el contenido generado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2-Basalt
- Checkpoint NVFP4 de origen: https://huggingface.co/disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2-NVFP4
- Fusion BF16 previa a la cuantizacion: https://huggingface.co/disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2
- Modelo base sin censura: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Drafter DFlash 2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Dataset de autodestilacion: https://huggingface.co/datasets/disillusioned/cyberstrike-sft-128k-enriched
- Dataset original: https://huggingface.co/datasets/oyildirim/cyberstrike-sft-120k
- Motor Basalt: https://github.com/jesdga95/basalt
