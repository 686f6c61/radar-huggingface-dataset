# aswincsekar/gemma4-e4b-voice-lora

## Resumen

`aswincsekar/gemma4-e4b-voice-lora` es un adaptador LoRA de conversacion hablada y uso de herramientas (tool use en streaming) entrenado sobre `google/gemma-4-E4B-it`. Lo publica el usuario aswincsekar y alimenta el proyecto `gemma4-duplex-voice`, un runtime de agente de voz full-duplex para Apple Silicon (MLX) y CUDA. El adaptador ensena al modelo base a mantener una cadencia de llamada telefonica natural (una o dos frases habladas, sin markdown ni plantillas enciclopedicas) y a emitir llamadas a herramientas en formato `<TOOL name="..." args='{...}' />`.

El objetivo practico es reducir el coste de prompt en tiempo de ejecucion a unos 420 tokens (un 65 % menos frente a prompt sin adaptar) y habilitar latencias de primer token de 85-110 ms en Apple Silicon, o de 0-1 ms con la tecnica de "speculative listening" que implementa el runtime. El repositorio es pequeno (0,2 GB) y contiene dos formatos del mismo adaptador: MLX LoRA (rank 16, escala 1,1, bf16/fp16, 67 MB) y PEFT LoRA (rank 16, alpha 32, 133 MB).

Es relevante ahora porque demuestra un patron emergente: adaptadores pequenos que no solo ajustan el estilo de respuesta, sino que coordinan con sondas de estado congelado (KV caches"detached frozen KV caches") y tecnicas de decodificacion especulativa para conseguir voz conversacional de baja latencia sobre un modelo de tamano medio. El registro de la model card incluye metricas detalladas de estas capas de runtime (turn-taking semantico, fork de herramientas en paralelo, backchannels, cancelacion mid-flight), aunque no se han publicado benchmarks academicos independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (modelo base `google/gemma-4-E4B-it`), adaptador PEFT/MLX |
| Parametros totales | No disponible (solo del base). Adaptador: rank 16, 67 MB en MLX / 133 MB en PEFT |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no se especifica; depende del base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en bf16/fp16) |
| Idiomas soportados | Ingles (en), hindi (hi), tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX LoRA y PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA (rank 16, dropout 0,05) sobre las proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) del modelo base `google/gemma-4-E4B-it`. El entrenamiento se hizo sobre un dataset curado de dialogos telefonicos multi-turno y de uso de herramientas en ingles, hindi coloquial y tamil coloquial, con mas de 600 turnos y una separacion estricta de entidades respecto al conjunto de evaluacion. La loss de validacion bajo de 1,9504 a 0,0508 en 150 pasos con tamano de batch efectivo 8.

Sobre el adaptador se apoya una capa de runtime sin pesos extra descrita en la model card: sondas sobre KV caches congelados y separados del modelo ("detached frozen KV caches") que implementan speculative listening, verificacion multi-token con `HypothesisPool`, turn-taking semantico (`COMPLETE` vs `WAIT`), probe de ASR verbatim sobre audio, prefetch anticipado de herramientas de solo lectura y un "world model" simbolico por sesion con alias aprendidos por voz. La model card reporta metricas de estas capas: TTFT post-endpoint de 87,8 ms reducido a 0,0 ms con speculative listening (6/6 respuestas identicas bit a bit), speedup de decodificacion de 2,2x a 6,5x (55-610 tok/s efectivos), rollout de KV y Conformer en 0,10-0,31 ms, y 2,33x de tokens aceptados medios (hasta 5,25x en llamadas repetidas a `<TOOL>`).

## Capacidades

- Generacion de texto conversacional con cadencia de llamada telefonica: frases cortas, sin markdown, sin plantillas.
- Emision de llamadas a herramientas en streaming con formato `<TOOL name="..." args='{...}' />` y argumentos normalizados en ingles.
- Razonamiento multi-turno y multi-paso para agentes de voz.
- Turn-taking semantico guiado por modelo (`COMPLETE` vs `WAIT`) para gestionar pausas a mitad de frase.
- Deteccion de solapamiento semantico (colision, "Mm", "Wait") con 16/16 aciertos en la evaluacion del autor.
- Cancelacion y redireccion de herramientas a mitad de vuelo (`ADDITIVE`, `REPLACE_TOOL`, `CANCEL_TOOL`, `HARD_INTERRUPT`).
- Llamadas paralelas a multiples entidades ("Primer ministro de Reino Unido y Canada") con dispatche simultaneo.
- Backchannels activos pre-sintetizados ("Mm-hmm", "Right", "Got it") en pausas de 3,2 s o mas.
- Prefetch anticipado de herramientas de solo lectura a mitad de frase, sin efectos secundarios.
- "World model" simbolico por sesion (`session_id`) con alias aprendidos por voz (por ejemplo, "home" -> Chennai) y arrastre deictico entre turnos.
- Multilingue: ingles, hindi coloquial y tamil coloquial; fidelidad de idioma en turnos mixtos.
- Runtime full-duplex con `gemma4-duplex-voice` (CLI y Web UI en `http://localhost:8080`).
- No se documentan capacidades de vision ni de audio generativo (audio handled por el runtime, no por el registro LoRA).

## Casos de uso

- Atencion al cliente telefonica automatizada: el adaptador emite respuestas habladas breves y sin markdown, lo que encaja en bucle de voz sin post-procesado, y las sondas de turn-taking evitan interrupciones a mitad de frase del usuario.
- Reserva y consulta de billetes o informacion local por voz: la cancelacion mid-flight (`CANCEL_TOOL`, `REPLACE_TOOL`) permite que el usuario corrija ("oh wait, I meant Kochi instead") sin reiniciar el flujo.
- Agentes de voz con tool calling en entornos con latencia estricta: los TTFT de 85-110 ms en Apple Silicon y 0-1 ms con speculative listening permiten conversacion natural por telefono con menos de 200 ms de round-trip percibido.
- Asistentes bilingues hindi/tamil para mercados indios: la fidelidad de idioma asegura que turnos en hindi o tamil no se "escapan" al ingles, y las referencias a ciudades o lideres indios dentro de un turno en ingles se mantienen en ingles hablado.
- Multi-tenant en servicio al cliente en la nube: el "world model" por sesion con `session_id` mantiene alias enseñados por voz (por ejemplo, "home" -> Chennai) sin fuga entre usuarios, con ejecucion determinista en menos de 1 ms y desplegable en Cloud Run con L4.
- Sistemas de dictado o toma de notas con confirmacion oral: el probe de ASR verbatim (sonda ASR de pesos cero) muestra las palabras exactas que oyo el modelo junto con nivel RMS y confianza de fin de turno, util para auditar transcripciones.
- Aplicaciones de asistencia en movil o sobremesa en Apple Silicon: el runtime MLX y el adaptador de 67 MB se pueden cargar en portatiles con memoria unificada, habilitando agentes de voz offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares para el adaptador). La model card si reporta metricas internas del runtime:

| Metrica de runtime (reportada por el autor) | Resultado |
|---|---|
| TTFT autoregresivo en Apple Silicon (prompt reducido a ~420 tokens) | 85-110 ms |
| TTFT post-endpoint con `v14` speculative listening | 87,8 ms -> 0,0 ms (6/6 respuestas identicas) |
| Speedup de decodificacion con speculative listening | 2,2x-6,5x (55-610 tok/s efectivos) |
| Rollback de KV + Conformer | 0,10-0,31 ms |
| Tokens aceptados medios (`HypothesisPool`) | 2,33x benchmark; hasta 5,25x en `<TOOL>` repetidas |
| Turn-taking semantico (`WAIT`) en pausas internas | `p_complete=0,119`; 0,00 % Takeover Rate |
| Precisión de steering de herramientas mid-flight | 5/5 en vivo, 10/10 offline |
| Solapamiento semantico (colision / "Mm" / "Wait") | 16/16 (100 %) |
| TTFT post-endpoint (WS streaming prefill `v14.5`) | 46,9 ms |
| Loss de validacion (LoRA) | 1,9504 -> 0,0508 en 150 pasos |

## Requisitos de hardware

- El adaptador pesa 67 MB (MLX) o 133 MB (PEFT); el coste real de VRAM lo determina el modelo base `google/gemma-4-E4B-it`, cuyos parametros no se detallan en la informacion disponible.
- Runtime MLX orientado a Apple Silicon (memoria unificada): apto para portatiles Mac con chip M-series; la model card no aporta cifras de RAM minima.
- Runtime CUDA: la model card menciona despliegue en `Cloud Run L4`, lo que indica que cabe en una GPU L4 (24 GB) con las cuantizaciones adecuadas del base (no detalladas).
- No se documenta compatibilidad con GPU consumer NVIDIA (RTX 4090, etc.) ni con llama.cpp, Ollama, vLLM o TGI; el runtime propio es `gemma4-duplex-voice` (MLX y PEFT/transformers).
- Llama a `mlx-vlm` / `mlx-lm` (Apple Silicon) y `transformers` + `peft` (CUDA) como librerias de carga.
- Latencia y throughput estimados segun la model card: 85-110 ms de TTFT autoregresivo, 46,9 ms en streaming WS, y 55-610 tok/s efectivos con speculative listening.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aswincsekar/gemma4-e4b-voice-lora` | LoRA sobre Gemma 4 E4B | No disponible | Adaptador de voz full-duplex + tool calling | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `google/gemma-4-E4B-it` | E4B (no desglosado) | No disponible | Modelo base instruct | No disponible en la informacion | Hugging Face (oficial) |
| Otros adaptadores LoRA de voz sobre Gemma 4 | No disponible | No disponible | No disponible | No disponible | No disponibles en la informacion |

No se dispone de comparativas con modelos alternativos de la misma categoria (voice agent con tool calling full-duplex) en la informacion proporcionada. Los unicos datos objetivos disponibles son las metricas del propio runtime frente a su version sin adaptar (prompt 420 tokens, -65 % de longitud, y reduccion de TTFT de 87,8 ms a 0,0 ms con speculative listening).

## Limitaciones y advertencias

- Solo se ha evaluado en ingles, hindi y tamil; otros idiomas no estan documentados.
- El adaptador esta entrenado para estilo telefonico muy especifico (1-2 frases, sin markdown); puede degradar tareas que requieran respuestas largas o estructuradas.
- El repositorio no tiene descargas ni likes al cierre de esta ficha y no hay evaluacion independiente; todas las metricas son autoinformadas por el autor.
- No se documenta la longitud de contexto del modelo base ni el impacto del adaptador en tareas fuera del dominio conversacional.
- La licencia del adaptador es Apache 2.0, pero el uso comercial queda sujeto tambien a la licencia del modelo base `google/gemma-4-E4B-it`, que no se detalla en la informacion disponible.
- El runtime `gemma4-duplex-voice` asume Apple Silicon para el modo MLX; el soporte CUDA se limita a PEFT + transformers y no se cuantifica en rendimiento fuera de L4.
- Las sondas de "world model" simbolico y de ASR verbatim dependen de KV caches congelados; cualquier cambio de version del base o de la arquitectura del runtime puede romper la compatibilidad.
- Riesgo de alucinacion: como cualquier modelo de lenguaje de este tamano, puede inventar entidades o argumentos de herramientas; la model card recomienda usar solo herramientas de lectura en prefetch y valida argumentos en llamadas con efectos secundarios.
- No hay garantias de que las metricas de "0 ms TTFT" se mantengan en entornos distintos al banco de pruebas del autor (Apple Silicon MLX y Cloud Run L4).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aswincsekar/gemma4-e4b-voice-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Proyecto runtime `gemma4-duplex-voice`: https://github.com/aswincsekar/gemma4-duplex-voice
- Articulo/paper: no disponible
- Demos: no disponibles (la model card indica un Web UI local en `http://localhost:8080` tras ejecutar `voice-agent serve --port 8080`)
