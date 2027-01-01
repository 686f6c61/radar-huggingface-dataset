# MYJOKERML/DuplexTTS-model

## Resumen

DuplexTTS-model es un conjunto de superposiciones de parametros (overlays) sobre el modelo PersonaPlex 7B de NVIDIA, publicado por MYJOKERML como parte del marco DuplexTTS para sintesis de voz conversacional en duplex completo. A diferencia de un TTS clasico de un solo hablante, un unico PersonaPlex 7B genera simultaneamente los turnos de los hablantes A y B con estados causales separados y una mezcla acustica Mimi compartida a 12,5 Hz, definida como `0.5 * (x_A + x_B)`. El resultado es un modelo audio-to-audio que produce dialogos hablados nativos en lugar de concatenar turnos sintetizados por separado.

El repositorio no contiene pesos base de NVIDIA ni un cargador autonomo de `AutoModel`: publica unicamente dos overlays en `bfloat16` (`policy_overlay.pt` de 12,74 GiB y `acoustic_overlay.pt` de 2,60 GiB, 15,34 GiB en total) que deben cargarse junto a `nvidia/personaplex-7b-v1`, obtenido por separado bajo la licencia de NVIDIA. La relevancia inmediata es que estos overlays se emplearon para sintetizar 60.000 dialogos en ingles (1.000,0 horas generadas, 58.985 dialogos y 983,1 horas retenidas tras el filtrado) del dataset `MYJOKERML/DuplexTTS`, y que su evaluacion en 20 escenarios de desarrollo muestra mejoras en coherencia, respuesta y timing respecto al modelo base.

El modelo es de investigacion y uso no comercial, con idioma soportado exclusivamente en ingles. Su tamano efectivo en inferencia requiere cargar PersonaPlex 7B en `bfloat16` (unos 15,3 GiB de pesos, mas Mimi y la cache KV dual), lo que situa el requisito minimo en una GPU CUDA de 24 GB o mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de PersonaPlex 7B (pila transformer con modulo acustico `depformer` y codec Mimi a 12,5 Hz); overlay sobre pesos base de NVIDIA |
| Parametros totales | 7B en el modelo base; el repo publica overlays (195 tensores en `policy_overlay.pt`, 264 en `acoustic_overlay.pt`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los dialogos de entrenamiento en Stage 1 son de 60 segundos) |
| Tipos de cuantizacion | no disponible; el release se distribuye en `bfloat16` |
| Idiomas soportados | ingles (`en`) |
| Licencia | `duplextts-model-research-only` (uso no comercial, solo investigacion academica), sujeta a la NVIDIA Open Model License del modelo base |
| Formato de pesos | `.pt` (PyTorch, `bfloat16`); el base `nvidia/personaplex-7b-v1` se distribuye en `safetensors` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de PersonaPlex 7B: una pila transformer con un modulo acustico (`depformer`) que opera sobre tokens del codec Mimi a 12,5 Hz y una representacion temporal/textual separada. Sobre esa base, DuplexTTS aplica dos superposiciones de parametros en dos etapas. La Stage 1 (`policy_overlay.pt`) cubre el backbone temporal y textual (`transformer`, `out_norm`, `text_emb`, `text_linear`, 195 tensores) y se entrena con 64 actualizaciones de GRPO recortado sobre tokens de texto, con dialogos de 60 segundos, recompensas de dialogo de seis dimensiones y regularizacion KL frente a referencia y ancla. La Stage 2 (`acoustic_overlay.pt`) cubre la profundidad acustica (`depformer`, `depformer_in`, `depformer_emb`, `depformer_text_emb`, `linears`, 264 tensores) y se entrena con 768 actualizaciones de destilacion de conocimiento (`knowledge distillation`) hacia la posterior intacta de PersonaPlex, con el backbone de Stage 1 congelado; la KL de desarrollo baja de 0,0678 a 0,0390.

Los checkpoints brutos de entrenamiento sumaban 30,7 GiB con estados de optimizador, estados RNG y parametros en FP32; la release elimina esos estados y guarda ambos overlays en `bfloat16` (15,34 GiB totales), que es el dtype de inferencia. `acoustic_overlay.pt` incluye un campo `policy_sha256` que lo vincula al `policy_overlay.pt` publicado, y `personaplex_backend.py` lo verifica al cargar. El flujo de inferencia exige el codebase de DuplexTTS, el runtime fijado de PersonaPlex, los bancos de voces y la configuracion `backend.example.json` con las rutas y checksums SHA-256 esperados.

## Capacidades

- Sintesis de voz conversacional en duplex completo: genera los turnos de dos hablantes (A y B) en paralelo dentro de un unico modelo, con estados causales independientes.
- Generacion nativa de dialogo hablado (Route 1) sin turnos grabados por separado ni concatenacion posterior.
- Mezcla acustica Mimi compartida a 12,5 Hz (`0.5 * (x_A + x_B)`), que produce una unica pista de audio con ambos interlocutores.
- Control de coherencia, capacidad de respuesta y timing conversacional mediante la recompensa de seis dimensiones de Stage 1.
- Ajuste fino de la profundidad acustica por destilacion hacia la posterior original, orientado a conservar la calidad acustica tras el GRPO.
- Capacidades de agente, tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles en esta release.
- Modos especiales (thinking mode, vision, audio de entrada distinto del conversacional): no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de datos para entrenamiento de modelos conversacionales de voz: el modelo produce dialogos EN completos en los que ambos hablantes emergen de un mismo checkpoint, lo que permite escalar corpus de voz sin grabar dos pistas independientes y sin problemas de desalineacion de turnos; de hecho se uso para sintetizar 60.000 dialogos y 1.000 horas.
- Investigacion en sintesis de voz full-duplex: permite reproducir y comparar variantes de entrenamiento (GRPO sobre backbone frente a GRPO mas destilacion acustica) bajo el mismo runtime y las mismas voces, y medir coherencia, respuesta y timing en escenarios compartidos.
- Evaluacion de metricas de dialogo y calidad acustica: los 20 escenarios de desarrollo y las dimensiones SCOREQ, Scene, Role, Coherence, Progress, Response y Timing se emplean como protocolo de referencia para comparar modelos de sintesis conversacional.
- Aumento de datos para ASR y sistemas de turnos: al retener 58.985 dialogos y 983,1 horas tras el filtrado, el modelo permite construir corpus con solapamientos y cambios de turno realistas que no aparecen en TTS de un solo hablante.
- Prototipado de agentes conversacionales simulados: el modelo puede generar trazas de dialogo hablado con roles y escenas, utiles para probar en fase temprana detectores de fin de turno y politicas de interrupcion.
- Estudio de destilacion acustica y regularizacion KL: los dos overlays publicados permiten analizar por separado el efecto del GRPO textual sobre la coherencia y el coste que impone en la calidad acustica, y como la destilacion de Stage 2 recupera parte de ella.

## Benchmarks y rendimiento

Evaluacion del autor en 20 escenarios de desarrollo compartidos (Paper, Table 1). Las dimensiones de dialogo usan escalas de 1 a 5; SCOREQ promedia medianas por pista (valores mas bajos son mejores).

| Modelo | SCOREQ | Scene | Role | Coherence | Progress | Response | Timing |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Original (`nvidia/personaplex-7b-v1`) | 3,831 | 3,40 | 2,45 | 3,20 | 3,05 | 3,35 | 2,40 |
| + Stage 1 backbone GRPO (`policy_overlay.pt`) | 3,571 | 3,30 | 2,40 | 3,90 | 3,00 | 4,10 | 3,60 |
| + Stage 2 acoustic KD (`policy` + `acoustic`) | 3,765 | 3,05 | 2,20 | 3,45 | 3,00 | 3,70 | 3,10 |

Segun la model card, Stage 1 mejora Coherence, Response y Timing y reduce SCOREQ de 3,831 a 3,571; Stage 2 recupera SCOREQ hasta 3,765 y mantiene las tres ganancias de dialogo sobre el modelo original. La adherencia a escena y rol no mejora. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de texto en la informacion disponible, dado que el modelo es audio-to-audio.

## Requisitos de hardware

- VRAM estimada para inferencia: PersonaPlex 7B en `bfloat16` ocupa unos 15,3 GiB de pesos, mas Mimi y la cache KV de doble hablante; la model card indica una GPU CUDA de 24 GB o mas.
- GPU recomendadas: cualquier GPU CUDA con 24 GB o mas (RTX 4090, RTX A6000, L40S, A100, H100). Con 24 GB solo cabe en `bfloat16` estricto; no se documentan otras precisiones.
- Cabe en consumer GPU: si, en GPU de 24 GB como la RTX 4090, siempre que el runtime y Mimi quepan en el margen restante de esos 24 GB.
- Opciones de despliegue: el codebase de DuplexTTS con el backend de PersonaPlex y el runtime fijado (`build_orders.py` -> `preflight_orders.py` -> `run_orders.py` con `backend.example.json`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y el repositorio no incluye cargador `AutoModel`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Rendimiento de dialogo |
| --- | --- | --- | --- | --- | --- |
| DuplexTTS-model (overlay sobre PersonaPlex 7B) | 7B base | no disponible | Full-duplex, dos hablantes en un solo modelo, Mimi 12,5 Hz | duplextts-model-research-only (no comercial) | SCOREQ 3,765; Coherence 3,45; Response 3,70; Timing 3,10 |
| `nvidia/personaplex-7b-v1` (base) | 7B | no disponible | Full-duplex de NVIDIA | NVIDIA Open Model License | SCOREQ 3,831; Coherence 3,20; Response 3,35; Timing 2,40 |
| Otros modelos TTS de un solo hablante | no disponible | no disponible | Turnos sintetizados por separado y concatenados | no disponible | no comparable en las dimensiones empleadas |

No se dispone de comparativas frente a otros frameworks full-duplex en la informacion proporcionada; la unica comparacion publicada es frente al propio modelo base de NVIDIA.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. La model card no documenta analisis de sesgos y la generacion esta restringida a espacios de voces del banco de voces proporcionado.
- Riesgo de alucinacion y deriva conversacional: el propio autor reconoce que la adherencia a escena y rol no mejora (Scene 3,05 y Role 2,20 en Stage 2, por debajo del base), de modo que el contenido de los turnos puede desviarse del escenario pedido.
- Contexto e idioma: solo ingles; los dialogos de Stage 1 se entrenan a 60 segundos, y no se especifica longitud de contexto maxima para inferencia.
- Licencia: `duplextts-model-research-only`, solo para investigacion academica no comercial, y sujeta a la NVIDIA Open Model License del base. Cualquier uso comercial exige revisar ambos terminos.
- Dependencia de la base: el repositorio no es ejecutable por si mismo; requiere descargar `nvidia/personaplex-7b-v1` (repositorio con acceso controlado y aceptacion de licencia de NVIDIA) en la revision `fdaf4090a61cb315c138a1faee287ffd6c716309`, mas el codebase de DuplexTTS (el repositorio de codigo figura como "to be published") y el runtime fijado de PersonaPlex.
- Integridad de los archivos: `acoustic_overlay.pt` esta ligado al `policy_overlay.pt` publicado mediante `policy_sha256`; sustituir o regenerar uno de los dos rompe la carga.
- Uso indebido: el autor declara explicitamente que el audio generado es voz sintetica para investigacion y entrenamiento, no para suplantacion de voz ni uso engañoso. No hay exito documentado de descargas (0 descargas, 1 like) ni test externo independiente a la fecha de la ficha.
- Estado de publicacion: el modelo se publico el 29 de diciembre de 2026 y el paper se menciona como referencia en OpenReview con autores "TBD", por lo que la disponibilidad de codigo y evaluacion independiente puede cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MYJOKERML/DuplexTTS-model
- Modelo base: https://huggingface.co/nvidia/personaplex-7b-v1
- Dataset: https://huggingface.co/datasets/MYJOKERML/DuplexTTS
- Paper (OpenReview): https://openreview.net/forum?id=I2GBplEVHX
- Demo de audio: https://duplextts.github.io
- Codigo (pendiente de publicacion): https://github.com/MM-Speech/DuplexTTS
