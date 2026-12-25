# internalstate/poeti-600k

## Resumen

Poeti (600K) es un modelo de lenguaje diminuto de 600.480 parametros, entrenado desde cero por Internal State y especializado en la generacion de poemas en ingles. Se distribuye como open-weight bajo licencia Apache 2.0 y su peso en FP16 ocupa 1,20 MB (1.201.000 bytes), lo que permite ejecutarlo en cualquier terminal o directamente en un navegador web sin servidor ni API.

El modelo emplea una arquitectura transformer decoder-only de 5 capas con dimension de modelo 96, 4 cabezas de atencion y una ventana de contexto de 256 tokens. Fue entrenado sobre un corpus de 9.051 poemas en ingles (aproximadamente 1,43 MB de texto) mas 774 poemas de validacion, combinando 118 letras de dominio publico con versos modernos destilados de Qwen2.5-32B-Instruct.

Su relevancia radica en ser un ejemplo extremo de eficiencia: un modelo funcional, autonomo y ejecutable localmente en entornos sin GPU ni red, con metricas de originalidad verificadas y un motor de inferencia en C sin dependencias que alcanza unas 1.700 tokens por segundo en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (5 capas, RoPE, RMSNorm, SwiGLU, embeddings atados, sin sesgos) |
| Parametros totales | 600.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | FP32 (safetensors), FP16 (binario compacto), INT8 por fila (solo exportacion de referencia) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32), binario FP16, binario INT8 de referencia |

## Arquitectura y entrenamiento

Poeti es un transformer decoder-only compacto con `d_model=96`, `n_head=4`, `d_ff=220`, `vocab_size=1024` y `max_seq_len=256`. Usa RoPE para la codificacion posicional, RMSNorm, activacion SwiGLU, embeddings atados (tied embeddings) y elimina por completo los terminos de sesgo. El tokenizador es un ByteLevel BPE propio de 1.024 tokens, ponderado por prompts, con tokens especiales `<|bos|>`, `<|eos|>`, `<|pad|>`, `<|reply|>` y `<|user|>`.

El entrenamiento se realizo en una sola pasada con regularizacion (`dropout=0.10`, `weight_decay=0.10`, `label_smoothing=0.01`), enmascaramiento de la perdida solo en las respuestas (reply-only loss masking) y sin SFT apilado. El corpus consta de 9.051 poemas en ingles (1,43 MB) y 774 de validacion: 118 letras de dominio publico (66 en entrenamiento, 52 en validacion) y versos modernos sin rima destilados de Qwen2.5-32B-Instruct sobre temas como la perdida, la memoria familiar, el amor, la naturaleza y respuestas poeticas a preguntas de matematicas, datos o codigo. La decodificacion usa `temperature=0.58`, `min_p=0.12`, `top_k=28` y `rep_pen=1.16`, con entradas truncadas a 48 tokens e incluye un pequeno guardia de sufijo BPE (`co`+`ck`) en los decodificadores JS y CLI para evitar empalmes accidentales de subpalabras.

## Capacidades

- Generacion de poesia en ingles a partir de prompts breves, con estrofas de cuatro lineas y cierres naturales.
- Respuestas poeticas a preguntas sobre identidad, familia o recuerdos.
- Versos ligeramente tematicos sobre matematicas, datos o codigo (no resuelve problemas, los poetiza).
- Control de fin de secuencia fiable: 100,0 % de terminaciones limpias con `<|eos|>` en una suite adversarial de 100 prompts.
- Originalidad verificada: 91,4 %–95,2 % de 5-gramas novedosos y 97,8 %–98,9 % de 6-gramas novedosos; 0 de 60 copias literales de 8-gramas frente al corpus de entrenamiento.
- Inferencia local en CPU con motor en C (mas de 1.600 tokens/s) y en navegador con JS (unos 100 ms por poema, diferencia maxima de logits C frente a JS de aproximadamente 2e-5).
- No dispone de tool calling, modo de razonamiento, vision, audio ni capacidades de agente.

## Casos de uso

- Demo educativa de modelos de lenguaje: por su tamano de 1,20 MB en FP16 y su motor en C sin dependencias, permite explicar de principio a fin el ciclo de entrenamiento e inferencia de un LM en un aula o taller.
- Aplicacion web offline de poesia: el binario FP16 se carga en el navegador y genera poemas en unos 100 ms sin servidor, util para demos en entornos sin conectividad.
- Integracion en terminal o CLI: el binario FP16 y `poeti_infer.c` permiten incorporar generacion de versos en scripts y herramientas de linea de comandos con un consumo de CPU minimo.
- Generacion de dedicatorias y textos breves personalizados: con prompts de hasta 48 tokens, produce estrofas tematicas sobre recuerdos, familia o perdida, adecuadas para tarjetas o mensajes.
- Experimentacion con tokenizadores BPE pequenos: su tokenizador de 1.024 tokens y su corpus controlado sirven para estudiar el comportamiento de vocabularios reducidos.
- Estudio de originalidad y memorizacion en modelos pequenos: las metricas de 5-gramas, 6-gramas y 8-gramas novedosos permiten reproducir analisis de memorizacion con un coste computacional minimo.
- Base para proyectos de investigacion sobre destilacion de datos: el corpus se genero destilando versos de Qwen2.5-32B-Instruct, lo que lo convierte en un caso practico de destilacion de estilo con modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente metricas internas de evaluacion:

| Metrica | Resultado |
|---|---|
| Originalidad (5-gramas novedosos, sin prompt) | 91,4 %–95,2 % |
| Originalidad (6-gramas novedosos, sin prompt) | 97,8 %–98,9 % |
| Copias literales de 8-gramas (0 de 60) | 0 % |
| Terminaciones limpias con `<|eos|>` | 100,0 % (100 de 100) |
| Velocidad en CPU (motor C) | ~1.700 tokens/s |
| Latencia en navegador (JS) | ~100 ms por poema |
| Diferencia maxima de logits C frente a JS | ~2e-5 |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; los pesos en FP16 ocupan 1,20 MB (1.201.000 bytes), en FP32 2,41 MB y en INT8 626 KB.
- GPU recomendadas: innecesaria; el modelo cabe en cualquier CPU moderna y en microcontroladores o entornos embebidos con suficiente memoria.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque no aporta ventaja frente a la ejecucion en CPU.
- Opciones de despliegue: motor en C propio (`poeti_infer.c`, sin dependencias), ejecucion en navegador con JavaScript, carga en PyTorch con `safetensors`, y scripts de entrenamiento e inferencia incluidos en el repositorio.
- Latencia y throughput: aproximadamente 1.600–1.700 tokens/s en CPU con el motor en C y unos 100 ms por poema en JavaScript en navegador.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de tamano equivalente (unos 600.000 parametros) especializados en poesia en la informacion proporcionada. Como referencia de categoria, el propio autor menciona como inspiracion el modelo de poesia de 600.000 parametros de EIM1, pero no se aportan datos comparativos de rendimiento, contexto ni licencia.

| Modelo | Parametros | Contexto | Licencia | Especialidad | Disponibilidad |
|---|---|---|---|---|---|
| Poeti (600K) | 600.480 | 256 tokens | Apache 2.0 | Poesia en ingles | Hugging Face y demo en Spaces |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo esta entrenado en ingles; no produce texto fiable en castellano ni en otros idiomas.
- La ventana de contexto es de 256 tokens y las entradas se truncan a 48 tokens, por lo que no mantiene conversaciones largas ni recuerda prompts extensos.
- No tiene capacidades de razonamiento, matemáticas, codigo ni recuperacion de datos: los temas de matematicas o codigo se tratan solo de forma poetica.
- Es un modelo de autoria generada por destilacion de Qwen2.5-32B-Instruct en una parte del corpus, por lo que puede heredar sesgos estilisticos del modelo docente.
- El corpus en bruto (`.jsonl`) no se publica; solo se liberan los pesos y los poemas de muestra, lo que limita la reproducibilidad completa del entrenamiento.
- El binario INT8 (`poeti_q8.bin`) es solo de exportacion y no lo cargan los motores `poeti_infer.c` ni `poeti.js`.
- No es un modelo para produccion en tareas generales: su proposito es generar versos breves y servir como proyecto didactico.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no ofrece garantias de calidad ni de ausencia de coincidencias literales en todas las generaciones, pese a las metricas de originalidad reportadas.
- El autor declara explicitamente que el modelo no es sensible y no esta afiliado a OpenAI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internalstate/poeti-600k
- Demo en Spaces: https://huggingface.co/spaces/internalstate/poeti
- Codigo fuente: https://github.com/internal-state/poeti
- Corpus relacionado citado en la model card (Qwen2.5-32B-Instruct): no disponible como enlace directo en la informacion proporcionada
