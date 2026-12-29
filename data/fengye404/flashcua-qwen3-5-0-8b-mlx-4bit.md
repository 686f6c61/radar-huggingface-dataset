# fengye404/FlashCUA-Qwen3.5-0.8B-MLX-4bit

## Resumen

FlashCUA-Qwen3.5-0.8B-MLX-4bit es un modelo vision-language compacto de tipo computer-use / GUI agent, publicado por el usuario fengye404 y derivado mediante post-entrenamiento de `Qwen/Qwen3.5-0.8B`. Su proposito es operar interfaces graficas por vision pura: recibe una captura de pantalla y devuelve una unica accion en el Reduced Instruction Language (RIL) de FlashCUA (`click!`, `drag!`, `type!`, `key!`, entre otras) con coordenadas normalizadas en el rango 0..999, sin cadena de razonamiento intermedia. Esto lo orienta a ejecucion local de acciones GUI con latencia de milisegundos.

El modelo se distribuye en formato MLX 4-bit selectivo para Apple Silicon, con el vision tower y los embeddings preservados en BF16. Se ha entrenado sobre el dataset `fengye404/FlashCUA-GUI-RIL-Dataset`, que comprende 16.879 transiciones SFT auditadas visualmente a 1280x736 y 8.706 prompts de RL online verificable sobre 29.417 capturas, cubriendo macOS, Windows, Linux e interfaces web.

Su relevancia actual reside en que permite automatizar tareas de escritorio y navegador de forma completamente local en hardware Apple, con un peso en memoria activa inferior a 1 GB y alrededor de 111 ms por paso, lo que habilita bucles cerrados de agente sin dependencia de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language sobre Qwen3.5 (transformer multimodal; detalles internos no disponibles) |
| Parametros totales | 0.8B (segun denominacion del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit selectivo (vision_tower y embed_tokens en BF16) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B`, un transformer multimodal de 0.8B de parametros, y se somete a un post-entrenamiento en dos etapas segun la model card: una primera fase de SFT sobre 16.879 transiciones GUI auditadas visualmente a resolucion 1280x736, y una segunda fase de RL online (DR-GRPO) con 8.706 prompts verificables. El conjunto total abarca 29.417 capturas de pantalla repartidas entre macOS, Windows, Linux y UI web, con coordenadas 100% unificadas al rango 0..999 y sin solapamiento con el conjunto de evaluacion.

La innovacion principal es la salida en Reduced Instruction Language: el modelo emite una unica instruccion atomica sin razonamiento previo, lo que reduce el numero de tokens generados y, por tanto, la latencia por accion. La cuantizacion MLX 4-bit se aplica de forma selectiva, manteniendo en BF16 el vision tower y la capa de embeddings para preservar la precision en la localizacion visual. No se detallan en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento ni el uso de tecnicas como RLHF o DPO mas alla del RL mencionado. La arquitectura concreta del transformer (atencion, capas, etc.) no se especifica.

## Capacidades

- Generacion de acciones GUI por vision pura: clic, doble clic, clic derecho, movimiento, arrastre, scroll, escritura y pulsaciones de tecla, con coordenadas normalizadas 0..999.
- Acciones compuestas, por ejemplo escritura seguida de pulsacion de retorno.
- Operacion multi-paso en bucle cerrado sobre formularios, escritorio y web.
- Relleno de formularios y navegacion con deteccion de botones y campos.
- Autocorreccion visual en el tier superior (4B) durante tareas largas.
- Salida en formato RIL estructurado, sin cadena de razonamiento, optimizada para ejecucion de baja latencia.
- Capacidades multilingues limitadas a chino e ingles (zh, en).
- Pipeline de imagen-texto a texto (`image-text-to-text`) con soporte conversacional.

## Casos de uso

- Automatizacion de escritorio en macOS: un agente local ejecuta acciones sobre capturas 1280x736 mediante el daemon `flashcua serve`, con ~111 ms por paso y sin salida a la nube, adecuado para tareas repetitivas de sistema.
- Relleno de formularios web multi-paso: el modelo encadena clics, escritura y scroll con `flashcua run --max-turns`, idoneo para flujos de compra, reserva o admision con varias pantallas.
- Asistente de accesibilidad: dada una captura, el modelo localiza botones por descripcion en lenguaje natural (chino o ingles) y devuelve la coordenada exacta para emitir la accion, util para usuarios con movilidad reducida.
- Pruebas de interfaz automatizadas: un pipeline de CI puede lanzar el modelo sobre capturas de la aplicacion para verificar que los elementos interactivos son localizables y clicables.
- Agente RPA embebido en aplicaciones de escritorio: integrando el modelo mediante `mlx-vlm` en una app nativa, se pueden automatizar operaciones de menu, configuracion y ajustes del sistema sin drivers de automatizacion fragiles.
- Prototipado de agentes GUI sobre portatiles Apple: con menos de 1 GB de memoria activa y arranque en frio minimo gracias al daemon caliente, es adecuado para I+D de agentes de escritorio en un MacBook/Mac Studio.
- Tareas de extraccion indirecta: el modelo actua como capa de accion dentro de un agente que decide que hacer; su salida RIL estructurada facilita el parseo y la trazabilidad de cada paso.

## Benchmarks y rendimiento

Resultados medidos segun la model card en vision pura 1280x736, 4-bit, Apple M5 Max:

| Metrica | Valor |
|---|---|
| Grounding de boton UI (24 objetivos) | 24/24 (100.0%), error mediano 2.3 px |
| Flujos de formulario multi-paso (8 episodios) | 2/8 (60.8% de progreso por hito) |
| Benchmark desktop & web multi-escenario (24 tareas) | 14/24 (58.3%) |
| Aim con 10 objetivos (reflejo continuo) | 1.78 s (10/10) |
| Live 12306.cn 12 pasos zero-shot | 0/7 hitos |
| Memoria activa | 0.99 GB |
| Latencia por paso (mediana) | 111 ms |

Comparacion en la misma matriz de evaluacion (1280x736, 4-bit, M5 Max):

| Modelo | Memoria activa | Paso mediana | Grounding (24) | Formularios (8) | Desktop (24) | Aim 10 | Live 12306 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (sin post-train) | 34.71 GB | 690 ms | — | — | — | 5.43 s (10/10) | 7/7 (13.0 s) |
| Qwen3.5-4B (sin post-train) | 3.03 GB | 388 ms | 14/24 (58.3%) | 6/8 | 9/24 (37.5%) | 4.17 s (10/10) | 0/7 |
| FlashCUA-0.8B (este) | 0.99 GB | 111 ms | 24/24 (100.0%) | 2/8 | 14/24 (58.3%) | 1.78 s (10/10) | 0/7 |
| FlashCUA-2B | 2.45 GB | 218 ms | 24/24 (100.0%) | 2/8 | 20/24 (83.3%) | 2.34 s (10/10) | 2/7 |
| FlashCUA-4B | 3.03 GB | 322 ms | 24/24 (100.0%) | 8/8 (100.0%) | 21/24 (87.5%) | 3.49 s (10/10) | 5/7 |

## Requisitos de hardware

- VRAM/RAM unificada: aproximadamente 1.0 GB de memoria activa en 4-bit MLX en Apple M5 Max; el repo ocupa 2.1 GB en disco.
- GPU recomendadas: Apple Silicon con soporte Metal/MLX; los resultados publicados se midieron en Apple M5 Max. No hay datos para NVIDIA ni otros aceleradores porque el formato es MLX.
- No cabe en GPU consumer NVIDIA en este formato concreto; para esas plataformas el autor publica variants GGUF (`Q4_K_M`, `Q5_K_M`, `Q8_0`, `F16` + `mmproj`) en `fengye404/FlashCUA-Qwen3.5-0.8B-GGUF`.
- Despliegue: MLX (`mlx-vlm` Python API) o el daemon `flashcua serve` del repo `fengye404/flashcua-mlx`; vLLM, llama.cpp Ollama y TGI no estan soportados para este formato MLX.
- Latencia estimada: mediana de 111 ms por paso en M5 Max con 0.99 GB activos; throughput no disponible.
- Recomendacion practica: mantener el modelo caliente en memoria unificada con `flashcua serve` para evitar arranque en frio por accion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding UI (24) | Desktop multi-escenario (24) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FlashCUA-Qwen3.5-0.8B (este, MLX 4-bit) | 0.8B | no disponible | 24/24 (100.0%) | 14/24 (58.3%) | apache-2.0 | HF MLX 4-bit, GGUF y BF16 del mismo autor |
| FlashCUA-Qwen3.5-2B | ~2B | no disponible | 24/24 (100.0%) | 20/24 (83.3%) | apache-2.0 | HF MLX, GGUF, BF16 |
| FlashCUA-Qwen3.5-4B | ~4B | no disponible | 24/24 (100.0%) | 21/24 (87.5%) | apache-2.0 | HF MLX, GGUF, BF16 |
| Qwen3.5-4B sin post-entrenar | 4B | no disponible | 14/24 (58.3%) | 9/24 (37.5%) | no disponible | HF base |
| Qwen4-35B-A3B sin post-entrenar | 35B (no disponible activos) | no disponible | — | — | no disponible | HF base |

La 0.8B destaca por su memoria activa (0.99 GB) y latencia (111 ms), pero el tier 2B/4B del mismo post-entrenamiento supera su cobertura en tareas multi-paso y escenarios completos.

## Limitaciones y advertencias

- Tamano reducido: 0.8B limita la cobertura en tareas largas; el propio benchmark muestra 2/8 en flujos de formulario y 0/7 hitos en la query zero-shot de 12306.cn.
- Salida unica sin razonamiento: el modelo emite una sola accion RIL, por lo que no sirve como planificador de alto nivel; necesita un orquestador externo.
- Solo zh y en: no se ha entrenado para otros idiomas; peticiones en castellano pueden degradar la precision de grounding.
- Sensible a la resolucion: entrenado a 1280x736 con coordenadas 0..999; otras resoluciones requieren reescalado y pueden reducir la precision.
- Riesgo de alucinacion visual: puede confundir botones parecidos; se recomienda validacion posterior y bucles cerrados con comprobacion de estado.
- Licencia Apache 2.0: uso comercial permitido con atribucion; el dataset asociado debe revisarse por separado.
- Formato MLX: no es portable a CUDA sin emplear las variantes GGUF del autor.
- Sesgos: no hay analisis de sesgos publicado; la distribucion de capturas (macOS, Windows, Linux, web) condiciona la cobertura real de apps y UI no vistas en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/fengye404/FlashCUA-GUI-RIL-Dataset
- Variante BF16 0.8B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B
- Variante GGUF 0.8B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-GGUF
- Variante MLX 2B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-MLX-4bit
- Variante MLX 4B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-MLX-4bit
- Repositorio `flashcua-mlx`: https://github.com/fengye404/flashcua-mlx
