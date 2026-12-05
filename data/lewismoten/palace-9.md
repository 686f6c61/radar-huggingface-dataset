# lewismoten/palace-9

## Resumen

Palace-9 es un modelo de lenguaje de tipo `Qwen2MoeForCausalLM` entrenado desde cero por Lewis Moten para una tarea muy concreta: completar un unico token a partir de un historial de movimientos de tres en raya 3x3. No es un modelo conversacional ni de proposito general; su contrato de uso exige recibir una secuencia de letras de la `a` a la `i` (una por cada casilla ocupada, en orden cronologico) y devolver la siguiente casilla optima o el caracter `!` si la entrada es invalida. Con 648.528 parametros totales, una sola capa decodificadora y un contexto de 16 tokens, es un artefacto minimo orientado a demostrar un pipeline completo de entrenamiento, cuantizacion y validacion.

Su relevancia no reside en capacidades generales, sino en la trazabilidad del proceso: el autor publica checkpoint fuente, artefactos GGUF en F16, Q6_K y Q4_K_M, sumas de verificacion y evidencia de validacion sobre 978.003 casos por artefacto (294.777 historiales legales y 683.226 invalidos) con cero fallos. Es, en la practica, un banco de pruebas reproducible para tecnicas de cuantizacion y empaquetado en llama.cpp/Ollama aplicadas a un modelo de juguete.

La licencia Apache-2.0 y la disponibilidad de pesos en safetensors y GGUF facilitan su inspeccion, aunque su utilidad practica fuera del ambito del tres en raya es nula. El modelo se publico en septiembre de 2026 y se actualizo en noviembre del mismo ano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2MoeForCausalLM (Mixture-of-Experts, transformer decoder) |
| Parametros totales | 648.528 |
| Parametros activos | no disponible (top-2 de 9 expertos enrutados + 1 experto compartido, sin desglose publicado) |
| Longitud de contexto | 16 tokens |
| Tipos de cuantizacion | F16, Q6_K, Q4_K_M (no se publica Q8_0 por incompatibilidad de block-size con tensores de ancho 36 y 18) |
| Idiomas soportados | en (vocabulario byte-level GPT-2 de 261 tokens) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint fuente) y GGUF (F16, Q6_K, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder con una unica capa, hidden size de 36 y atencion con 9 cabezas de consulta de 4 dimensiones frente a 3 cabezas KV de 4 dimensiones (GQA). La capa incorpora un bloque MoE con 9 expertos enrutados y enrutamiento top-2, mas un experto compartido. El vocabulario es un tokenizador byte-level compatible con GPT-2 reducido a 261 tokens, suficiente para las letras `a`-`i`, el caracter `!` y los tokens especiales. El contexto maximo es de 16 tokens, coherente con el maximo de 9 movimientos de una partida de tres en raya mas margen.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La validacion publicada es de tipo runtime exhaustivo sobre el espacio de historiales: 294.777 historiales legales y 683.226 invalidos, 978.003 casos en total, ejecutados contra cada artefacto F16, Q6_K y Q4_K_M con cero fallos. El checkpoint fuente se distribuye con config, tokenizer y pesos en safetensors compatibles con Hugging Face. El autor declara asistencia de GPT-5.6-terra Med en el desarrollo de codigo y documentacion.

## Capacidades

- Completado de estado de un solo token: dada una historia de movimientos valida, devuelve la casilla optima no ocupada.
- Deteccion de entradas fuera de protocolo: historiales malformados, con casillas repetidas o posteriores a un estado terminal devuelven `!`.
- Razonamiento de politica de juego limitado al tres en raya 3x3; no generaliza a otros juegos ni dominios.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso en el sentido habitual; la tarea es de un unico paso.
- Sin capacidades multilingues: el vocabulario y el entrenamiento estan restringidos a la gramatica del juego.
- Sin modo thinking, vision ni audio.
- Sin protocolo de chat multi-turno: el template de despliegue es literal `<bos>{{ .Prompt }}`.

## Casos de uso

- Validacion de pipelines de cuantizacion: sirve como caso de prueba reproducible para verificar que F16, Q6_K y Q4_K_M producen resultados identicos sobre un espacio de entradas acotado y exhaustivamente enumerable.
- Pruebas de integracion con llama.cpp y Ollama: el modelo permite comprobar el flujo `ollama create` con un Modelfile que fija `num_ctx 16`, `num_predict 1` y `temperature 0`, validando el comportamiento de plantillas raw-completion.
- Docencia y demostracion de MoE a escala minima: con 9 expertos enrutados y top-2 en una sola capa, es util para explicar enrutamiento, expertos compartidos y el efecto de la cuantizacion en tensores estrechos.
- Referencia para pruebas de regresion de tokenizadores: el vocabulario byte-level de 261 tokens permite verificar el manejo de tokens especiales y de secuencias cortas en herramientas de inferencia.
- Inspeccion de pesos en navegador: el autor publica un inspector que decodifica el artefacto localmente y visualiza el forward path del modelo causal, util como ejemplo de carga de safetensors/GGUF en JavaScript.
- Benchmark de contraste para modelos generales: el autor lo emplea en la suite Section C3 junto a Bonsai-2 y Ornith-1.5-35B-A3B, incluyendo una prueba inversa en la que modelos generales reciben el formato de historial de Palace-9.

## Benchmarks y rendimiento

La model card referencia una suite de benchmarks (Section C3, fecha 2026-11-14) con pruebas de razonamiento, formato, recall y edicion de codigo, ademas de una prueba inversa y un barrido de temperatura de muestreo. Sin embargo, no se proporcionan en la informacion disponible las cifras numericas de esos resultados, por lo que no se pueden reproducir aqui.

| Benchmark | Resultado |
|---|---|
| Section C3 (razonamiento, formato, recall, code-edit) | cifras no disponibles en la informacion proporcionada |
| Validacion runtime F16 | 978.003 casos, 0 fallos |
| Validacion runtime Q6_K | 978.003 casos, 0 fallos |
| Validacion runtime Q4_K_M | 978.003 casos, 0 fallos |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en F16 (648.528 parametros), y aun menor en Q4_K_M; cabe holgadamente en cualquier GPU, incluida una iGPU.
- GPU recomendadas: ninguna en particular; el modelo funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobredimensionada para esta carga.
- Cabe en GPU consumer: si, en todas; tambien en CPU y en entornos embebidos.
- Opciones de despliegue: llama.cpp, Ollama (con el Modelfile proporcionado), transformers con safetensors, y el inspector en navegador publicado por el autor.
- Latencia y throughput: no disponibles de forma numerica; con contexto de 16 tokens y una sola capa, la latencia esperada es de milisegundos en CPU y menor en GPU.
- Nota de cuantizacion: el artefacto Q4_K_M es de almacenamiento mixto; los tensores estrechos que no admiten el layout de bloque permanecen en F16/F32 o Q6_K.

## Comparativa con modelos similares

No hay modelos comparables directos en la informacion disponible: Palace-9 es un modelo de juguete especifico de tres en raya. La model card menciona Bonsai-2 y Ornith-1.5-35B-A3B como participantes en la misma suite de benchmarks, pero no aporta sus especificaciones ni resultados numericos, por lo que no se puede construir una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Palace-9 | 648.528 | 16 tokens | Tres en raya 3x3 (un token) | Apache-2.0 | HF + GGUF + demo |
| Bonsai-2 | no disponible | no disponible | General (referenciado en benchmarks) | no disponible | no disponible |
| Ornith-1.5-35B-A3B | no disponible (nombre sugiere ~35B con ~3B activos) | no disponible | General (referenciado en benchmarks) | no disponible | no disponible |

## Limitaciones y advertencias

- Ambito extremadamente restringido: solo resuelve la tarea de historial de movimientos de tres en raya; cualquier uso fuera de ese contrato devuelve `!` o resultados sin sentido.
- Sin protocolo de chat: no admite conversaciones multi-turno; el template es raw-completion con `<bos>` literal.
- Contexto de 16 tokens: insuficiente para cualquier tarea de lenguaje natural.
- Vocabulario de 261 tokens: no puede representar texto general en ingles ni en ningun otro idioma.
- Riesgo de alucinacion acotado al espacio del juego: fuera de la gramatica de movimientos, el comportamiento esta definido como devolucion de `!`, pero no hay garantia formal publicada sobre entradas adversariales no cubiertas por los 978.003 casos.
- Sin datos publicados sobre sesgos; al no entrenarse con corpus linguistico, los sesgos sociales tipicos no aplican, pero tampoco hay evaluacion al respecto.
- Licencia Apache-2.0 permite uso comercial, pero el valor comercial del modelo es practicamente nulo dado su alcance.
- La nomenclatura "PALACE" y los elementos visuales (mapa, DEFCON, cifrado) son capas de presentacion ficticias; no implican capacidades operativas.
- El artefacto Q4_K_M es de almacenamiento mixto, lo que puede complicar auditorias de tamano y de rendimiento si se asume cuantizacion homogenea.
- No se publica Q8_0 por incompatibilidad de block-size con tensores de ancho 36 y 18; quien necesite esa cuantizacion debera reempaquetar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lewismoten/palace-9
- Demostracion en navegador: https://lewismoten.github.io/palace-9/
- Repositorio fuente: https://github.com/lewismoten/palace-9
- Benchmarks Section C3: https://github.com/lewismoten/palace-9/tree/main/benchmarks/2026-11-14-section-c3
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Herramienta Hermes (mencionada en agradecimientos): https://hermes-agent.nousresearch.com/
