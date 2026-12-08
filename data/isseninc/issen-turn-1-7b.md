# isseninc/issen-turn-1.7b

## Resumen

ISSEN-Turn-1.7B es un modelo especializado en la deteccion de fin de turno (end-of-turn, EOT) en conversaciones de voz, desarrollado por isseninc. No es un modelo de lenguaje generativo ni un sistema de reconocimiento de voz al uso: recibe audio del usuario junto con contexto conversacional (la ultima intervencion del asistente y la duracion del silencio final detectado por VAD) y devuelve una probabilidad de que el usuario haya terminado su turno. Resuelve un problema concreto de los asistentes de voz en tiempo real: decidir cuando el sistema debe tomar la palabra sin cortar al usuario ni introducir esperas artificiales.

Tecnicamente se construye sobre Qwen/Qwen3-ASR-1.7B, un modelo de reconocimiento de voz de 1.700 millones de parametros, mediante un adaptador LoRA y una cabeza de audio especifica (`audio_head_tuned.pt`) que se fusionan en tiempo de carga. El resultado ocupa 4,14 GB en BF16. Esta disenado para despliegues de telefonia y voice AI de baja latencia: en una NVIDIA A10G con `compile_layers=True` reporta 30,0 ms p50 sobre 2 s de audio y 31,0 ms p50 (31,3 ms p95) sobre 5 s, con 45,9 QPS a batch size 4.

Su relevancia actual radica en que el endpointing basado en silencio fijo es fragil en produccion, y los enfoques basados en ASR completo anaden latencia. Este modelo aborda la tarea como clasificacion binaria probabilistica sobre audio crudo y contexto, con entrenamiento robusto al ruido y soporte para 14 idiomas bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-ASR-1.7B con adaptador LoRA y cabeza de audio (`audio_head_tuned.pt`) fusionados en carga |
| Parametros totales | 1.700 millones (aproximado, heredado del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 15 segundos de audio del usuario (recorte automatico por la derecha si el buffer es mayor); contexto textual del turno previo del asistente |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | en, es, fr, de, pt, it, ar, ja, ko, zh, hi, nl, tr, id (multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, mas `audio_head_tuned.pt` (checkpoint PyTorch) y adaptador LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-1.7B, un sistema de reconocimiento de voz multilingue, y lo adapta a una tarea de clasificacion: en lugar de transcribir, produce una probabilidad de fin de turno. La adaptacion combina un adaptador LoRA entrenado sobre el modelo base y una cabeza de audio afinada, ambos fusionados en el momento de la carga para dar lugar a un unico modelo de 4,14 GB en BF16. La inferencia acepta audio mono a 16 kHz en float32, el texto del ultimo turno del asistente mediante `assistant_prompt` (opcional, admite tambien inferencia sin contexto con cadena vacia) y la duracion del silencio final en segundos (`silence_s`).

El entrenamiento se realizo sobre datasets propios y abiertos aptos para uso comercial, con una aumentacion acustica de seis condiciones: entorno silencioso, telefonia a 8 kHz, ruido ligero, ruido fuerte, salas reverberantes y perdida de paquetes WebRTC. No se detalla en la informacion disponible el volumen de datos, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal no es arquitectonica sino de planteamiento: incorporar el contexto del turno previo del asistente y el silencio observado como senales de entrada, lo que permite desambiguar pausas internas de fin real de turno.

## Capacidades

- Deteccion probabilistica de fin de turno en audio conversacional, devolviendo una probabilidad entre 0 y 1.
- Uso de contexto conversacional: acepta la ultima intervencion del asistente para condicionar la prediccion.
- Integracion de la duracion del silencio final medida por VAD como senal adicional.
- Procesamiento de hasta 15 segundos de audio por invocacion, con recorte automatico del excedente.
- Robustez acustica entrenada para telefonia de 8 kHz, ruido, reverberacion y perdida de paquetes.
- Cobertura multilingue en 14 idiomas.
- Inferencia de baja latencia con compilacion de capas (`compile_layers=True`).
- No es un modelo generativo: no produce texto, no transcribe, no razona ni soporta tool calling.

## Casos de uso

- Endpointing en asistentes de voz en tiempo real: sustituir el umbral fijo de silencio por una probabilidad calibrada, reduciendo tanto los cortes prematuros como las esperas largas. La latencia de 30-31 ms p50 en A10G lo hace viable en bucles de conversacion.
- Agentes telefonicos y IVR: en entornos de telefonia a 8 kHz con perdida de paquetes, el entrenamiento con aumentacion acustica especifica permite mantener decisiones de turno estables donde los umbrales de silencio fallan.
- Sistemas de atencion al cliente automatizada: el contexto del turno previo del asistente permite distinguir respuestas cortas legitimas (por ejemplo, un numero de cuenta) de pausas dubitativas.
- Barge-in y gestion de interrupciones: ajustando el umbral entre 0,40 y 0,65 se puede priorizar baja latencia o menor tasa de interrupciones segun el producto.
- Transcripcion por streaming con segmentacion: usar la senal de EOT para delimitar turnos antes de enviar audio a un ASR completo, ahorrando computo.
- Evaluacion y monitorizacion de pipelines de voz: registrar la probabilidad de EOT como metrica para detectar deriva en la calidad del endpointing en produccion.
- Despliegue multilingue: un unico modelo cubre 14 idiomas, simplificando la operacion frente a soluciones por locale.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de latencia y throughput, no de calidad de clasificacion:

| Metrica | Valor |
|---|---|
| Latencia p50, audio de 2 s (A10G, `compile_layers=True`) | 30,0 ms |
| Latencia p50, audio de 5 s (A10G, `compile_layers=True`) | 31,0 ms |
| Latencia p95, audio de 5 s (A10G, `compile_layers=True`) | 31,3 ms |
| Throughput a batch size 4 | 45,9 QPS |
| Huella de VRAM (BF16 fusionado) | 4,14 GB |

No se han publicado resultados de benchmarks de calidad (precision, recall, AUC, tasa de falsos cortes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4,14 GB para los pesos fusionados en BF16; con overhead de runtime y batch, prever al menos 8 GB para despliegue comodo.
- GPU recomendadas: NVIDIA A10G (referencia medida por el autor), A100 y H100 para mayor throughput; RTX 4090 valida por capacidad de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 8 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante). No se documenta soporte de cuantizacion para reducir mas la huella.
- Opciones de despliegue: el paquete propio `issen_turn` con `IssenTurnPredictor` sobre CUDA; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo estandar.
- Latencia y throughput: 30-31 ms p50 y 45,9 QPS a batch size 4 en A10G con compilacion de capas; los valores sin compilar no se detallan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| ISSEN-Turn-1.7B | ~1,7 B | 15 s | Clasificacion EOT | Apache-2.0 | Multilingue, robusto a ruido, latencia ~30 ms |
| Qwen3-ASR-1.7B (base) | ~1,7 B | No disponible | Reconocimiento de voz | No disponible | Modelo base; no realiza deteccion de turno |
| Heuristicas de silencio (VAD) | No aplica | No aplica | Endpointing por umbral | No aplica | Sin coste de GPU, pero fragiles ante pausas y ruido |

No se dispone en la informacion proporcionada de otros modelos especializados en deteccion de fin de turno con los que establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No se han publicado metricas de calidad de clasificacion (precision, recall, AUC) ni curvas de calibracion; el umbral recomendado de 0,50 debe validarse con datos propios.
- El modelo solo procesa los ultimos 15 segundos de audio; conversaciones con turnos mas largos pierden informacion previa.
- La inferencia sin contexto (`assistant_prompt=""`) es posible pero presumiblemente menos precisa; no se cuantifica la diferencia.
- No es un modelo generativo ni un ASR: no debe usarse para transcribir ni para generar respuestas.
- Riesgo de sesgo no documentado: la model card no detalla la composicion demografica ni linguistica de los datos de entrenamiento, por lo que no puede evaluarse la equidad entre acentos o variedades dialectales.
- La licencia Apache-2.0 permite uso comercial, pero el autor afirma entrenar con datos "commercial-safe" sin enumerarlos; conviene verificar la procedencia si el cumplimiento es critico.
- El rendimiento medido corresponde a una A10G con compilacion de capas; en otras GPU o sin compilar la latencia puede diferir.
- El modelo depende de senales externas (VAD para `silence_s` y el texto del turno previo); errores en esos componentes degradan la prediccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isseninc/issen-turn-1.7b
- Modelo base Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
