# fengye404/FlashCUA-Qwen3.5-2B-MLX-4bit

## Resumen

FlashCUA-Qwen3.5-2B-MLX-4bit es un modelo de vision-lenguaje compacto orientado a la operacion de interfaces graficas (computer-use / GUI agent), derivado de Qwen/Qwen3.5-2B mediante post-entrenamiento sobre el dataset FlashCUA-GUI-RIL-Dataset. Lo publica el usuario fengye404 en Hugging Face con licencia Apache-2.0, en formato MLX 4-bit selectivo para Apple Silicon, y con pipeline image-text-to-text.

El modelo resuelve un problema muy concreto: convertir una captura de pantalla de 1280x736 y una instruccion en lenguaje natural en una unica accion atomica de bajo nivel mediante el Reduced Instruction Language (RIL) de FlashCUA (click!, double!, right!, move!, drag!, scroll!, type!, key!, comandos compuestos, noop!, done!, fail!), con coordenadas normalizadas en el rango 0..999. Su diseno sin cadena de razonamiento (zero-CoT) busca latencias de milisegundos en ejecucion local, lo que resulta relevante para agentes de escritorio en macOS, Windows, Linux y navegador.

Con unos 2,45 GB de memoria activa y aproximadamente 218 ms por paso medidos en un Apple M5 Max, se posiciona como la variante intermedia de una matriz de tres tamanos (0,8B, 2B y 4B) publicada tambien en BF16 universal y en GGUF para plataformas no Apple y despliegue en llama.cpp/Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de tipo vision-lenguaje (base Qwen/Qwen3.5-2B), con vision_tower y embed_tokens preservados en BF16 |
| Parametros totales | 2B (según el nombre del modelo y la matriz 0,8B/2B/4B); recuento exacto no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit selectivo (vision_tower y embed_tokens en BF16); el proyecto ofrece tambien Q4_K_M, Q5_K_M, Q8_0 y F16 + mmproj en GGUF |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 4-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un vision-lenguaje de 2B parametros, y se especializa mediante post-entrenamiento en dos fases declaradas: Stage 1 SFT y Stage 2 Online DR-GRPO (reinforcement learning con recompensas verificables). El dataset de entrenamiento es fengye404/FlashCUA-GUI-RIL-Dataset, compuesto por 16.879 transiciones SFT de 1280x736 auditadas visualmente más 8.706 prompts de RL online verificables, repartidos sobre 29.417 capturas de pantalla que cubren acciones RIL de forma transversal en macOS, Windows, Linux y UI web. El reparto declara 100% de coordenadas unificadas en 0..999 y cero solapamiento con el conjunto de evaluacion.

La innovacion tecnica principal es la salida en Reduced Instruction Language zero-CoT: el modelo no emite razonamiento intermedio y responde con un unico comando RIL en coordenadas normalizadas, lo que reduce la longitud de generacion (max_tokens=20 con temperatura 0,0 en el ejemplo de la model card) y permite un bucle cerrado rapido. La cuantizacion MLX 4-bit es selectiva: mantiene el vision_tower y la capa embed_tokens en BF16 para no degradar la precision visual y de tokens de accion, mientras comprime el resto de pesos del LLM.

## Capacidades

- Grounding visual de elementos de UI a partir de capturas puras de 1280x736, con precision declarada de 1,7 px de error mediano en 24 objetivos.
- Generacion de acciones RIL atomicas: click!, double!, right!, move!, drag!, scroll!, type!, key!, comandos compuestos type!\"...\">key!return, noop!, done! y fail!.
- Coordenadas normalizadas unificadas 0..999 (X izquierda-derecha, Y arriba-abajo).
- Operacion en bucle cerrado multi-paso: lanzamiento en frio de aplicaciones, desplazamiento, arrastre, atajos de teclado y correccion visual de errores (visual self-correction en la tarea 12306.cn).
- Ejecucion local de baja latencia en Apple Silicon mediante el daemon flashcua (memoria unificada persistente, sin arranque en frio por accion).
- Integracion como skill de agente de programacion y uso como sub-agente cerrado con limite de turnos (--max-turns).
- Capacidad multilingue limitada a chino e ingles.
- No se documenta soporte de tool calling generico, razonamiento explicito ni modalidades de audio o video.

## Casos de uso

- RPA de escritorio en macOS: el modelo actua como operador local que recibe la pantalla y emite un unico click! o key! por paso; con 218 ms de mediana por accion encaja en flujos donde un RPA clasico por selectores es fragil.
- Pruebas de regresion end-to-end de interfaces: como agente de bucle cerrado con --max-turns, recorre formularios y flujos de varias ventanas y detecta visualmente si el estado esperado se alcanzo (done!/fail!).
- Asistente de automatizacion en el navegador: ejecucion de tareas sobre UI web (busquedas, rellenado de formularios, filtros) a partir de instrucciones en lenguaje natural en zh o en.
- Sub-agente para agentes de programacion: el daemon flashcua expone click y run para que un agente de codigo lance aplicaciones, ajuste configuracion del sistema o verifique ventanas visibles sin salir del flujo.
- Automatizacion de operaciones multi-SO en entornos mixtos: con la variante GGUF del proyecto se puede desplegar el mismo comportamiento en Windows y Linux, reutilizando el entrenamiento transversal a macOS, Windows, Linux y web.
- Control de paneles y aplicaciones internas de baja exposicion: al ejecutarse 100% en local con ~2,45 GB de memoria activa, evita enviar capturas de pantalla de datos sensibles a APIs externas.
- Correccion visual de errores en flujos largos: la capacidad de self-correction permite reintentar tras un clic mal dirigido en lugar de abortar la tarea.

## Benchmarks y rendimiento

Evaluacion declarada por el autor en vision pura 1280x736 y 4-bit sobre Apple M5 Max. Todos los modelos comparados son de la misma familia FlashCUA-Qwen3.5 publicada por fengye404, salvo Qwen4-35B-A3B y Qwen3.5-4B, incluidos como referencia sin post-entrenar.

| Modelo | Memoria activa | Mediana por paso | UI grounding (24) | Workflows de formulario (8) | Escritorio full-action (24) | 10 objetivos Aim | 12306.cn zero-shot |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (sin post-entrenar) | 34,71 GB | 690 ms | no disponible | no disponible | no disponible | 5,43 s (10/10) | 7/7 (13,0 s) |
| Qwen3.5-4B (sin post-entrenar) | 3,03 GB | 388 ms | 14/24 (58,3%) | 6/8 | 9/24 (37,5%) | 4,17 s (10/10) | 0/7 |
| FlashCUA-0.8B | 0,99 GB | 111 ms | 24/24 (100,0%) | 2/8 | 14/24 (58,3%) | 1,78 s (10/10) | 0/7 |
| FlashCUA-2B (este modelo) | 2,45 GB | 218 ms | 24/24 (100,0%) | 2/8 | 20/24 (83,3%) | 2,34 s (10/10) | 2/7 |
| FlashCUA-4B | 3,03 GB | 322 ms | 24/24 (100,0%) | 8/8 (100,0%) | 21/24 (87,5%) | 3,49 s (10/10) | 5/7 |

Metas concretas reportadas para el modelo 2B: 24/24 (100,0%) en UI grounding con 1,7 px de error mediano, 2/8 (50,0%) de progreso en hitos en workflows de formulario, 20/24 (83,3%) en tareas de escritorio y web retenidas, 2,34 s para 10 clics continuos de Aim y 2/7 hitos en la consulta zero-shot de 12 pasos sobre kyfw.12306.cn. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks generales de lenguaje en la informacion disponible.

## Requisitos de hardware

- Memoria activa de ~2,45 GB en 4-bit MLX, segun la benchmark table del autor; el daemon flashcua declara mantener 1-3 GB de RAM en memoria unificada.
- El tamano del repositorio es de 4,9 GB (incluye pesos y artefactos auxiliares como imagenes y posibles ficheros adicionales); el recuento de parametros del Hub esta sin verificar.
- Requiere Apple Silicon: los pesos son MLX 4-bit y no hay version CUDA equivalente en este repositorio.
- GPU/hardware de referencia: Apple M5 Max para las cifras de 218 ms por paso. No se proporcionan estimaciones para A100, H100, RTX 4090 u otras GPUs.
- Opciones de despliegue: daemon flashcua (pip install "flashcua[macos]") con flashcua serve, y la libreria mlx-vlm mediante load/generate en Python.
- Para plataformas no Apple, el proyecto publica fengye404/FlashCUA-Qwen3.5-2B-GGUF en Q4_K_M, Q5_K_M, Q8_0 y F16 con mmproj, pensado para llama.cpp/Ollama; no se indican cifras de rendimiento para esas rutas.
- Throughput estimado: ~4,6 pasos por segundo en el M5 Max a partir de 218 ms de mediana en bucle secuencial; no se reporta throughput paralelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Rendimiento clave (capturas 1280x736) | Licencia |
|---|---|---|---|---|---|
| FlashCUA-Qwen3.5-2B-MLX-4bit | 2B | no disponible | MLX 4-bit, Apple Silicon | UI grounding 24/24; escritorio 20/24; 218 ms/paso | apache-2.0 |
| FlashCUA-Qwen3.5-0.8B-MLX-4bit | 0,8B | no disponible | MLX 4-bit | UI grounding 24/24; escritorio 14/24; 111 ms/paso | apache-2.0 |
| FlashCUA-Qwen3.5-4B-MLX-4bit | 4B | no disponible | MLX 4-bit y GGUF | UI grounding 24/24; formularios 8/8; escritorio 21/24; 322 ms/paso | apache-2.0 |
| Qwen/Qwen3.5-2B (base, sin post-entrenar) | 2B | no disponible | safetensors / GGUF (familia Qwen) | Sin metricas comparables de grounding en la informacion disponible | apache-2.0 (segun este repo) |
| Qwen3.5-4B (sin post-entrenar, en la tabla del autor) | 4B | no disponible | no especificado | UI grounding 14/24; escritorio 9/24; 0/7 en 12306 | no disponible |

Comparado con el 0.8B, el 2B gana 6 puntos en escritorio full-action (20/24 frente a 14/24) y pasa de 0/7 a 2/7 en la tarea live zero-shot, a cambio de duplicar la memoria y casi duplicar el tiempo por paso. El 4B sigue siendo el unico de la matriz que resuelve los 8/8 workflows de formulario y alcanza 5/7 con autocorreccion visual, con un coste de solo ~0,58 GB adicionales de memoria y ~100 ms mas por paso.

## Limitaciones y advertencias

- Formato exclusivo Apple Silicon: el repo es MLX 4-bit; para otras plataformas hay que usar la variante GGUF del mismo proyecto, no este checkpoint.
- Idiomas limitados a chino e ingles; no se garantiza comportamiento en castellano u otras lenguas.
- Longitud de contexto no documentada: no hay garantias para pantallas de resolucion distinta de 1280x736 ni para historiales largos; el set de entrenamiento esta 100% en 1280x736.
- Salida restringida a un comando RIL por paso y sin cadena de razonamiento; el modelo no es util como asistente conversacional general ni para generacion de codigo o matematicas.
- Rendimiento debil en tareas largas zero-shot: 2/7 hitos en la consulta de 12 pasos sobre kyfw.12306.cn y 2/8 en workflows de formulario, muy por debajo del 4B.
- Riesgo de acciones erroneas en UI: al emitir clicks directamente sobre elementos visuales, un error de grounding puede ejecutar acciones irreversibles; se recomienda sandboxing y confirmacion para acciones destructivas.
- Sesgos: el dataset se centra en macOS, Windows, Linux y UI web con instrucciones en zh/en; aplicaciones o idiomas poco representados pueden degradar la precision.
- Reproducibilidad: 73 descargas y 0 likes en el momento de la consulta, con una cifra de parametros sin verificar en el Hub; la evaluacion procede unicamente del autor y no hay replicacion independiente.
- Licencia apache-2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen/Qwen3.5-2B; conviene revisar la licencia del base antes de produccion.
- Parte de las cifras publicadas (como la memoria activa de 0,99/2,45/3,03 GB) son coherentes con cuantizacion 4-bit a partir del tamano nominal de parametros, pero el propio autor advierte de que el recuento de parametros del Hub esta sin verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/fengye404/FlashCUA-GUI-RIL-Dataset
- Variante 0.8B BF16: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B
- Variante 0.8B MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-MLX-4bit
- Variante 0.8B GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-GGUF
- Variante 2B BF16: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B
- Variante 2B GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-GGUF
- Variante 4B BF16: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B
- Variante 4B MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-MLX-4bit
- Variante 4B GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-GGUF
- Repositorio del daemon MLX: https://github.com/fengye404/flashcua-mlx
- Recursos del repositorio: ./multimodel-size-ladder.png y ./multimodel-training-curves.png
