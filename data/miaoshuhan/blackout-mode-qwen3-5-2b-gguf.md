# miaoshuhan/blackout-mode-qwen3.5-2b-gguf

## Resumen

Blackout Mode es un ajuste fino de Qwen3.5-2B publicado por el usuario miaoshuhan, presentado como un agente de emergencia offline para telefono sin conexion a internet. Se desarrollo en el hackathon Big Berlin Hack 2026, dentro de la pista "Going Offline" de distil labs. El modelo no genera texto libre: recibe un mensaje en ingles o aleman y responde exclusivamente con llamadas a herramientas (SOS al 112, envio de mensajes, llamadas, compartir ubicacion, estrobo SOS de linterna, ahorro de bateria, temporizadores de check-in y tarjetas de guia oficial offline).

Tecnicamente es un transformer de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) afinado mediante LoRA de rango 64 durante 3 epochs sobre la plataforma de distil labs. El modelo profesor y juez del pipeline fue GLM-5.3 (`zai.glm-5.3-low-thinking`). Se distribuye unicamente en formato GGUF Q4_K_M de 1,27 GB, pensado para ejecutarse con llama.cpp en CPU sin GPU.

Su relevancia es acotada y muy especifica: demuestra que un modelo de menos de 2B parametros, cuantizado a 4 bits, puede sostener una tarea de tool calling restringida con un rendimiento cercano al de su profesor (0,904 frente a 0,891 en 182 mensajes de validacion) consumiendo 2,06 GB de RAM pico y generando 20 tokens/s en CPU. Es un prototipo de hackathon, no un producto sanitario ni un sustituto de llamar al 112.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B), ajuste fino con LoRA de rango 64 |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens recomendados en el comando de ejemplo; evaluado a 2k en la prueba en CPU |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado, 1,27 GB) |
| Idiomas soportados | en, de |
| Licencia | other, nombre `qwen3.5-base-license` (enlace a Qwen) |
| Formato de pesos | GGUF para llama.cpp |
| Tamano del repo | 1,3 GB |
| Herramientas | 7 esquemas de tool calling obligatorios en cada peticion |
| Descargas | 434 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer decoder-only, y se ajusta con LoRA de rango 64 durante 3 epochs en la plataforma de distil labs. El dataset de entrenamiento consta de 20 semillas escritas a mano mas 993 filas generadas por el modelo profesor GLM-5.3, revisadas por un validador. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del corpus ni si hubo etapas de RLHF o DPO; el ajuste descrito es supervisionado sobre pares mensaje-llamada a herramienta.

La innovacion principal no es arquitectonica sino de diseno de tarea: el modelo esta restringido a emitir unicamente tool calls, sin texto libre ni aleman generado por el propio modelo. El prompt de sistema entrenado y los 7 esquemas de herramientas deben enviarse en cada peticion; sin ellos el modelo no reconoce la tarea. El juez de evaluacion fue el mismo GLM-5.3, con un salto medido de 0,383 (sin entrenar) a 0,904 (ajustado) sobre 182 mensajes reservados.

## Capacidades

- Emision exclusiva de llamadas a herramientas: SOS al 112, envio de mensajes, llamadas, compartir ubicacion, estrobo SOS de linterna, ahorro de bateria, temporizadores de check-in y tarjetas de guia oficial offline.
- Comprension de mensajes de entrada en ingles y aleman.
- Tool calling estructurado con 7 esquemas fijos que deben acompanar cada peticion.
- Funcionamiento completamente offline en llama.cpp, sin dependencia de red.
- Ejecucion en CPU sin GPU, con 2,06 GB de RAM pico y 20 tokens/s a contexto de 2k.
- No genera texto de consejo ni redacta aleman: toda la salida es accion estructurada.
- No se documentan capacidades de vision, audio, codigo general, matematicas ni razonamiento multi-paso abierto.

## Casos de uso

- Asistente de emergencia en telefono sin cobertura: el modelo lee un mensaje del usuario y emite la llamada al 112 como tool call, adecuado porque opera sin red y con un consumo de RAM inferior a 2,1 GB.
- Envio de SMS o mensajes a contactos de confianza: traduce la peticion del usuario en una llamada de mensajeria con el destinatario y el contenido, sin generar texto libre que pudiera contener errores.
- Comparticion de ubicacion en una situacion de riesgo: emite la herramienta de localizacion con los parametros necesarios, aprovechando que el modelo solo produce acciones y no consejos.
- Activacion del estrobo SOS de linterna: convierte una peticion de senalizacion visual en la tool call correspondiente, util en entornos sin luz o para ser localizado.
- Gestion de bateria en escenarios prolongados: activa el modo de ahorro mediante tool call cuando el usuario lo solicita, porque el modelo esta entrenado para mapear intenciones cortas a acciones concretas.
- Temporizadores de check-in: programa recordatorios periodicos para confirmar el estado del usuario, una tarea repetitiva que el modelo resuelve con una unica llamada estructurada.
- Consulta de tarjetas de guia oficial offline: devuelve la tarjeta de guia correspondiente como accion, sin redactar el contenido por si mismo, lo que reduce el riesgo de informacion incorrecta en emergencias.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuacion con juez LLM, 182 mensajes reservados (sin entrenar) | 0,383 |
| Puntuacion con juez LLM, 182 mensajes reservados (ajustado) | 0,904 |
| Puntuacion del modelo profesor GLM-5.3 (referencia) | 0,891 |
| RAM pico en CPU (llama.cpp, contexto 2k) | 2,06 GB |
| Throughput en CPU | 20 tokens/s |
| Tiempo de respuesta completa a un SOS | 4,7 s |

Los datos de la model card indican que las puntuaciones sobre 182 filas conllevan un ruido de aproximadamente ±0,02. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la configuracion documentada, que es solo CPU; con Q4_K_M el peso del modelo es de 1,27 GB.
- RAM: 2,06 GB pico en la prueba en CPU con contexto de 2k.
- GPU recomendadas: no se documentan; el modelo esta disenado para CPU sin GPU.
- Cabe en cualquier consumer GPU con 2 GB o mas de VRAM si se desea acelerar, aunque no es el escenario previsto.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--jinja -c 8192 --port 8080 --reasoning off`; la app de demostracion del repositorio (`python app/server.py`) gestiona el prompt de sistema y los esquemas de herramientas.
- Latencia y throughput: 20 tokens/s y 4,7 s para una respuesta SOS completa en CPU con contexto de 2k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Blackout Mode (Qwen3.5-2B fine-tuned) | 1,88 B | 8192 recomendado | Tool calling de emergencia offline, en/de | other (qwen3.5-base-license) | GGUF en Hugging Face |
| Qwen3.5-2B base | 1,88 B | no disponible | Modelo generalista | qwen3.5-base-license | Hugging Face |
| GLM-5.3 (profesor y juez) | no disponible | no disponible | Modelo generalista de gran tamano | no disponible | no disponible |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada; la unica comparacion documentada es la puntuacion de juez LLM (0,904 frente a 0,891 del profesor) sobre el conjunto de 182 mensajes.

## Limitaciones y advertencias

- Es un prototipo de hackathon, no un producto medico ni de servicios de emergencia, y no sustituye a llamar al 112.
- Entrenado y evaluado sobre mensajes generados; el rendimiento en lenguaje real de usuarios en crisis no esta validado.
- Las puntuaciones sobre 182 filas tienen un ruido de aproximadamente ±0,02.
- Requiere obligatoriamente el prompt de sistema entrenado y los 7 esquemas de herramientas en cada peticion; sin ellos no funciona.
- Solo soporta ingles y aleman; no hay soporte documentado de otros idiomas, incluido el castellano.
- No genera texto libre ni consejos; cualquier necesidad fuera del conjunto de 7 herramientas queda sin cubrir.
- Licencia `other` con nombre `qwen3.5-base-license`: deben revisarse las condiciones del enlace a Qwen antes de cualquier uso comercial.
- Riesgo de alucinacion en la seleccion de herramienta o en sus parametros no cuantificado fuera del conjunto de validacion.
- Solo se publica una cuantizacion (Q4_K_M); no hay versiones en otros formatos ni pesos completos.
- Sin datos publicados sobre sesgos, robustez ante entradas adversarias o comportamiento fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/miaoshuhan/blackout-mode-qwen3.5-2b-gguf
- Codigo, app, prompt de sistema y herramientas: https://github.com/nymiaoshuhan/blackout-mode
- Model card completa (datos, entrenamiento, evaluacion, iteraciones, limites): `MODEL.md` en el repositorio anterior
- Esquemas de herramientas: `blackout-mode/job_description.json` en el repositorio
- Licencia base Qwen: https://huggingface.co/Qwen
