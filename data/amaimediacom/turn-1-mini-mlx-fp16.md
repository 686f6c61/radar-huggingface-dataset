# AMAImediacom/turn-1-mini-MLX-fp16

## Resumen

turn-1-mini (v2) es un modelo de deteccion de fin de turno (end-of-turn) e interrupcion (barge-in) para audio en streaming, desarrollado por Kollaikal Rupesh en p99lab y publicado bajo el paraguas de la plataforma NOESIS / AMAImedia de Ilia Bolotnikov. Con solo 5,4 millones de parametros, decide en tiempo real si un hablante ha terminado de hablar o si alguien esta tomando la palabra, sin necesidad de transcripcion y ejecutandose en CPU. Resuelve un problema critico en agentes de voz: saber cuando responder sin cortar al usuario a mitad de frase.

La version 2 mantiene el tamano y el coste de la v1 y anade deteccion de fin de turno en escenarios multi-participante (hasta cinco canales), una salida especifica de interrupcion (INT) que distingue una toma de turno real de un backchannel ("ya", "mm-hm") o una risa, y salidas de actividad de voz (VAD) y reclamacion de turno por canal. La ficha corresponde al paquete MLX en fp16 (`AMAImediacom/turn-1-mini-MLX-fp16`), una conversion del modelo original a formato MLX para Apple Silicon.

Es relevante ahora porque los agentes de voz en produccion necesitan latencias de decision de cientos de milisegundos y falsos cortes muy bajos; turn-1-mini v2 reporta 92,2 % de recall y 3,8 % de falsos positivos en MultiPartyTurnBench con una latencia mediana de 210 ms, compitiendo con modelos mucho mayores como VAP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo neuronal de audio en streaming; detalles de capas no publicados) |
| Parametros totales | 5,4 M (5,4 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio en streaming, valor no publicado) |
| Tipos de cuantizacion | fp16 (este repo, formato MLX); el repo original incluye safetensors fp16, copia 8-bit y grafos ONNX |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (este repo); safetensors y ONNX en el repo original `p99lab/turn-1-mini` |

Nota: el tamano del repo en Hugging Face figura como 0.0 GB, aunque la model card cita 21 MB para `turn-1-mini-v2.safetensors` en el repo original.

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de capas, atencion, convoluciones o mecanismo de streaming), por lo que ese dato queda como no disponible. Lo que si se especifica es su interfaz de inferencia: consume audio en streaming por canal, sin transcripcion, y produce por cada canal varias salidas: probabilidad de fin de turno (EOT), probabilidad de interrupcion (INT), actividad de voz (VAD) y reclamacion de turno. Opcionalmente acepta una entrada REST con los demas canales de la llamada (o la reproduccion del propio agente), lo que permite pasar de un funcionamiento mono-canal a uno multi-participante (2-5 hablantes). Sin entrada REST, el comportamiento mono-canal es identico a la v1 "por construccion".

No se publican datos sobre volumen de entrenamiento, composicion del dataset, ni si se uso RLHF o DPO. La model card menciona que los umbrales de operacion se seleccionaron sobre el split de desarrollo de los benchmarks (con un presupuesto de falsos positivos del 5,5 % en MultiPartyTurnBench, mas estricto que el 10 % estandar), y que la figura de ejemplo usa el corpus AMI Meeting Corpus (IS1001c), fuera del conjunto de entrenamiento. Los tags incluyen referencias a eot-bench, TurnBench y MultiPartyTurnBench como marcos de evaluacion.

## Capacidades

- Deteccion de fin de turno (end-of-turn) en audio en streaming, mono-canal y multi-participante (2-5 hablantes).
- Deteccion de interrupciones (barge-in): salida INT que estima la probabilidad de que un hablante este reclamando el turno, diferenciandola de backchannels ("yeah", "mm-hm") y risas.
- Deteccion de actividad de voz (VAD) por canal.
- Salida de reclamacion de turno (floor claim) por canal, compartida entre canales como entrada REST.
- Funcionamiento en tiempo real sobre CPU con PyTorch (y presumiblemente con MLX en Apple Silicon, por el formato del repo).
- Entrada REST opcional con los canales de otros hablantes o la reproduccion del agente para decidir fin de turno solo cuando el hablante propio ha parado y otro ha empezado a tomar la palabra.
- Sin dependencia de transcripcion: opera directamente sobre audio.
- Capacidades multilingues: no, solo ingles.
- No se reportan capacidades de generacion de texto, codigo, vision ni tool calling (no aplican a este tipo de modelo).

## Casos de uso

- Agentes de voz en atencion al cliente: el modelo decide cuando el cliente ha terminado de hablar para que el agente responda; con 210 ms de latencia mediana en multi-participante y 3,8 % de falsos positivos, evita cortes prematuros en conversaciones de varios turnos.
- Sistemas de barge-in en asistentes: la salida INT permite interrumpir la reproduccion del agente solo cuando el usuario reclama el turno de forma real, no ante backchannels o risas, reduciendo interrupciones espurias.
- Reuniones multi-participante y diarizacion en tiempo real: con un canal por hablante y la entrada REST, el modelo identifica turnos sobre la marcha en llamadas de 2 a 5 personas.
- Plataformas de doblaje automatico (contexto NOESIS): sincronizar el inicio y fin de intervenciones de cada voz en el pipeline de doblaje multilingue.
- Voice bots telefonicos en CPU: al ser un modelo de 5,4 M de parametros, se puede desplegar en servidores sin GPU y a bajo coste, con inferencia en tiempo real.
- Deteccion de endpointing en pipelines de ASR: integrar la senal EOT como disparador de cierre de segmento para transcribir frases completas y no fragmentadas.
- Analisis de calidad de llamadas: medir interrupciones y solapamientos por hablante con las salidas INT y VAD para metricas operativas.

## Benchmarks y rendimiento

Datos publicados en la model card (v1 frente a v2; los umbrales se eligieron en el split de desarrollo del benchmark):

| Benchmark | Medida | v1 (1.2.3) | v2 |
|---|---|---:|---:|
| MultiPartyTurnBench test (2-5 hablantes) | EOT | 86,9 % recall, 25,3 % FPR, p50 1087 ms | 92,2 % recall, 3,8 % FPR, p50 210 ms |
| MultiPartyTurnBench test (2-5 hablantes) | INT | 31,3 % recall, 9,5 % FPR, p50 777 ms | 28,5 % recall, 5,5 % FPR, p50 1021 ms (mismo umbral anterior: 40,9 %, 9,0 %, 810 ms) |
| TurnBench dev (2 hablantes) | EOT | 54,6 % recall, 9,9 % FPR, p50 811 ms | 82,1 % recall, 10,0 % FPR, p50 525 ms con REST (mono-canal: 54,6 %, 9,9 %, 811 ms) |
| TurnBench dev (2 hablantes) | INT | 96,0 % recall, 4,2 % FPR, p50 688 ms | 96,8 % recall, 5,4 % FPR, p50 850 ms con REST (mono-canal: 96,0 %, 3,6 %, 1083 ms) |
| eot-bench ingles (mono-canal) | falsos cortes @ 300 / 600 ms | 22,6 % / 9,6 % | 22,6 % / 9,6 % (sin cambios por construccion) |
| eot-bench ingles (mono-canal) | latencia @ 5 % / 10 % cortes | 849 / 581 ms | 849 / 581 ms (sin cambios por construccion) |

Notas adicionales: en MultiPartyTurnBench EOT (192 conversaciones de test, bootstrap agrupado por conversacion, B = 10.000) el recall de v2 es 92,2 % [91,6 %, 92,8 %], falsas alarmas 3,8 % [1,2 %, 6,7 %] y latencia mediana 210 ms [200, 221]. La model card compara con el paper de VAP (92,6 % recall, 7,5 % falsos positivos, 143 ms): v2 iguala el recall (intervalos solapados), tiene menos falsos positivos y VAP decide unos 70 ms antes. Las filas INT de v1 corresponden a una cabeza de TurnBench no publicada.

## Requisitos de hardware

- VRAM estimada: 5,4 M de parametros; en fp16 ocupa del orden de decenas de MB (la model card cita 21 MB para el safetensors v2). Inferencia en CPU, sin GPU necesaria.
- GPU recomendadas: cualquiera; el modelo esta pensado para CPU. Este repo concreto es MLX fp16, orientado a Apple Silicon (M1/M2/M3/M4).
- Cabe en cualquier GPU de consumo por amplio margen (RTX 3060 6 GB, RTX 4090, etc.), aunque no es necesario.
- Opciones de despliegue: PyTorch en CPU mediante el paquete `p99turn` (instalacion con `[torch]`); grafos ONNX streaming en el repo original (`Turn1MiniOnnx`); formato MLX en este repo para Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de decision reportada de 210 ms mediana en MultiPartyTurnBench EOT (v2) y 581-849 ms en eot-bench mono-canal segun umbral; throughput no disponible, pero describe ejecucion en tiempo real en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turn-1-mini v2 (p99lab) | 5,4 M | no disponible | MPTB EOT: 92,2 % recall, 3,8 % FPR, p50 210 ms | Apache-2.0 | Hugging Face (repo original + este repo MLX) |
| turn-1-mini v1 (p99lab) | 5,4 M | no disponible | MPTB EOT: 86,9 % recall, 25,3 % FPR, p50 1087 ms | Apache-2.0 | Hugging Face (mismo repo) |
| VAP (citado en el paper) | no disponible | no disponible | 92,6 % recall, 7,5 % falsos positivos, 143 ms | no disponible | no disponible |

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas sin reentrenamiento o validacion adicional.
- Sin transcripcion: el modelo no genera texto; depende de senales acusticas y su rendimiento puede degradarse en audio muy ruidoso o canales con codec agresivo (no se documenta).
- Multi-canal limitado a 2-5 hablantes en los benchmarks; comportamiento fuera de ese rango no esta validado.
- Los umbrales de operacion se eligieron con un presupuesto estricto de falsos positivos (5,5 % en dev conforme a la model card); en produccion habra que reajustarlos segun el coste relativo de cortar vs. esperar, y las cifras pueden variar.
- La salida INT de v2 en MultiPartyTurnBench muestra un recall ligeramente inferior a v1 en el umbral por defecto (28,5 % frente a 31,3 %), aunque con menos falsos positivos; conviene revisar el umbral segun el caso de uso.
- En mono-canal, el rendimiento EOT e INT es identico a v1 por construccion; las mejoras llegan con la entrada REST multi-canal.
- La model card original esta alojada en `p99lab/turn-1-mini`, mientras que este repo es una copia MLX fp16 de `AMAImediacom`; conviene verificar que la version de pesos corresponda a v2 antes de integrarla.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y aviso de licencia; no hay restricciones adicionales documentadas.
- No se publican datos de sesgos, composicion del dataset ni evaluacion fuera de los benchmarks citados; cualquier uso en produccion deberia validarse en el dominio objetivo.

## Enlaces

- Hugging Face (este repo MLX fp16): https://huggingface.co/AMAImediacom/turn-1-mini-MLX-fp16
- Repo original v2: https://huggingface.co/p99lab/turn-1-mini
- Model card v1 (revision citada): https://huggingface.co/p99lab/turn-1-mini/blob/e3c8bc794a00ebe58c3649ca236078fef4d7b9aa/README.md
- Rueda de instalacion citada: https://huggingface.co/p99lab/turn-1-mini/resolve/main/dist/p99turn-2.0.0-py3-none-any.whl
- Web oficial AMAImedia: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn del fundador: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Enlaces de donaciones de la model card: https://boosty.to/amaimediacom, https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6, https://www.donationalerts.com/r/djbionicl
- No se han encontrado en la informacion proporcionada enlaces a papers, repositorios de codigo ni demos adicionales.
