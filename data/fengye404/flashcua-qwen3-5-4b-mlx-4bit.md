# fengye404/FlashCUA-Qwen3.5-4B-MLX-4bit

## Resumen

FlashCUA-Qwen3.5-4B-MLX-4bit es un modelo vision-language de 4.000 millones de parámetros derivado de Qwen/Qwen3.5-4B y publicado por el autor fengye404, especializado en operación de interfaces gráficas de usuario (GUI agent / computer use). El modelo recibe capturas de pantalla en resolución 1280×736 y emite instrucciones de acción en un lenguaje reducido sin cadena de pensamiento interno (Reduced Instruction Language, RIL) con primitivas como `click!`, `type!`, `scroll!`, `drag!`, `key!`, `done!` o `fail!`, usando un sistema unificado de coordenadas 0..999. Su objetivo es ejecutar acciones locales de escritorio y web con latencia de milisegundos en hardware Apple Silicon sin depender de APIs en la nube.

El ajuste se realizó sobre el dataset fengye404/FlashCUA-GUI-RIL-Dataset, que combina 16.879 transiciones SFT auditadas visualmente y 8.706 prompts de refuerzo online verificable, repartidos entre macOS, Windows, Linux y interfaces web. La versión publicada es una cuantización 4-bit selectiva en formato MLX para Apple Silicon: se mantienen en BF16 el vision tower y la capa de embeddings, y se añade un adaptador LoRA BF16 de 124 MB que se carga automáticamente. El tamaño del repositorio es de 6,2 GB.

Es relevante ahora porque demuestra que un modelo de 4B cuantizado a 4 bits puede alcanzar el 100% de acierto en grounding de botones de UI (24/24) y 8/8 en flujos de formulario cerrados en bucle, con memoria activa de unos 3,03 GB y medianas de 322-442 ms por paso en Apple M5 Max, compitiendo con ventaja clara frente al modelo base sin post-entrenamiento (14/24 en grounding).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer derivado de Qwen3.5-4B (detalles completos de la arquitectura del base no disponibles) |
| Parametros totales | 4B (confirmado por nombre y base_model; el autor no publica desglose) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit selectivo (vision_tower y embed_tokens en BF16) + adaptador LoRA BF16 adjunto (adapters.safetensors, 124 MB) |
| Idiomas soportados | zh (chino), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx); variante sectorial GGUF (Q4_K_M / Q5_K_M / Q8_0 / F16 + mmproj) publicada como fengye404/FlashCUA-Qwen3.5-4B-GGUF |

## Arquitectura y entrenamiento

El modelo es un VLM multimodal basado en Qwen/Qwen3.5-4B, cuantizado a 4 bits en MLX salvo el vision tower y los embeddings, que permanecen en BF16 para evitar la perdida de precision en la cuantizacion del encoder visual. Se añade un adaptador LoRA BF16 de 124 MB que se carga automáticamente con la libreria `flashcua` o `mlx_vlm.load(..., adapter_path=...)`. La salida del modelo es un lenguaje reducido de instrucciones (RIL) con coordenadas 0..999 y sin cadena de pensamiento por defecto, con un mecanismo adaptativo de etiquetas think (`--think auto`): los pasos reflexivos emiten `</think>«action»` inmediato (390-442 ms/paso sin tokens extra), mientras que los casos ambiguos (pestañas sucias, modales de login, calculo de fechas relativas, tablas mixtas) generan una frase breve en etiquetas think seguidas de una accion, con Fast O(1) KV Tail Commit para no acumular KV persistente.

El post-entrenamiento se realizo sobre fengye404/FlashCUA-GUI-RIL-Dataset (16.879 transiciones SFT de 1280×736 auditadas visualmente y 8.706 prompts de RL online verificable sobre 29.417 capturas), mas trayectorias cerradas de las versiones v5/v6 con CoT mixto y 630 turnos contrastivos auditados con 100% de coordenadas unificadas y sin solapamiento con el holdout. Se introduce la primitiva de frontera humano-en-el-bucle `«human!"reason"»` para pausar con codigo de salida 2 (`status="need_human"`) en muros de login obligatorio, CAPTCHA, 2FA por SMS o pagos con QR, y un anclaje temporal `Current Date: YYYY-MM-DD (Weekday)` para no sobrescribir fechas vigentes ni alucinar fechas relativas. No se especifica el uso de RLHF o DPO como tecnicas explicitas mas alla de la RL online verificable.

## Capacidades

- Generacion de acciones de interfaz en lenguaje RIL con primitivas `click!`, `double!`, `right!`, `move!`, `drag!`, `scroll!`, `type!`, `key!`, `noop!`, `done!`, `fail!` y compuestas como `type!"...">key!return`.
- Grounding visual de elementos UI en coordenadas unificadas 0..999 a partir de capturas 1280×736.
- Vision de texto e imagen (pipeline image-text-to-text) en modo pura vision.
- Agentes multi-paso con bucle cerrado y autocorreccion visual (por ejemplo en `kyfw.12306.cn` hace 5/7 con autocorreccion visual, frente a 0/7 del modelo base).
- Frontera human-in-the-loop: detecta login obligatorio, CAPTCHA deslizante o de rejilla, Turnstile, 2FA y pantallas de pago QR y pausa con `human!`; tambien distingue popups opcionales de login/promo y los cierra.
- Razonamiento adaptativo con etiquetas think activables (`--think auto` por defecto).
- Anclaje temporal con `Current Date:` para fechas absolutas y relativas (`明天` / tomorrow).
- Capacidades multilingues limitadas a zh y en; la interfaz puede contener texto en otros idiomas pero no hay garantia de calidad.
- No se documenta tool calling ni function calling clasico, aunque las primitivas RIL emulan una capa de acciones ejecutables por un runtime externo.
- No se documenta soporte nativo de audio.

## Casos de uso

- Automatizacion de escritorio local en Mac Apple Silicon: el modelo consume capturas 1280×736 y emite acciones RIL con latencia mediana de 322-442 ms por paso, adecuado para agentes que operan el escritorio sin salir a la nube y con ~3,03 GB de memoria activa.
- Navegacion web en tareas de compra o consulta sin API: con el reset de pestaña sucia (`key!cmd,t`) y el cierre de popups opcionales, el modelo puede ejecutar flujos publicos de solo lectura (por ejemplo consulta de horarios en `kyfw.12306.cn`) y detenerse con `human!` en pantallas de login o pago QR.
- Relleno automatizado de formularios multi-paso: en las pruebas con bucle cerrado obtiene 8/8 episodios completos con 7/8 de progreso en v6.4, util para introduccion masiva de datos en ERP, CRM o paneles internos.
- Asistente de atencion al cliente en escritorio remoto: detecta modales obligatorios y solicita intervencion humana (`exit code 2`, `status="need_human"`) en vez de adivinar credenciales, lo que reduce riesgos en soporte tecnico.
- Mantenimiento de fechas en formularios con logica temporal: gracias a `Current Date:` y al calculo de fechas relativas, el modelo puede programar citas o reservas sin arrastrar fechas obsoletas del periodo de entrenamiento.
- Automatizacion de QA de interfaz en CI: el modelo actua como operador sintetico que pulsa botones y valida estados finales, con acierto 24/24 en grounding de botones y 21/24 en acciones completas, adecuado para regresiones visuales reproducibles en equipos Mac.
- Agentes de acceso restringido con control humano: al distinguir entre muro de login obligatorio y popup opcional (`9/9` en el conjunto Route B), sirve para pilotar paneles medicos, financieros o administrativos bajo supervision.

## Benchmarks y rendimiento

Resultados publicados por el autor (1280×736, vision pura, 4-bit, Apple M5 Max):

| Modelo | Memoria activa | Mediana paso | UI grounding (24) | Flujos de formulario (8) | Acciones completas escritorio (24) | Aim 10 objetivos | 12306.cn zero-shot |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (sin post-entrenar) | 34,71 GB | 690 ms | — | — | — | 5,43 s (10/10) | 7/7 (13,0 s) |
| Qwen3.5-4B (sin post-entrenar) | 3,03 GB | 388 ms | 14/24 (58,3%) | 6/8 | 9/24 (37,5%) | 4,17 s (10/10) | 0/7 |
| FlashCUA-0.8B | 0,99 GB | 111 ms | 24/24 (100,0%) | 2/8 | 14/24 (58,3%) | 1,78 s (10/10) | 0/7 |
| FlashCUA-2B | 2,45 GB | 218 ms | 24/24 (100,0%) | 2/8 | 20/24 (83,3%) | 2,34 s (10/10) | 2/7 |
| FlashCUA-4B (este modelo) | 3,03 GB | 322 ms | 24/24 (100,0%) | 8/8 (100,0%) | 21/24 (87,5%) | 3,49 s (10/10) | 5/7 (autocorreccion visual) |

Otros resultados publicados:

- Suite extendida de 39 tareas entre sistemas operativos (escritorio, navegador sucio, frontera humana, temporal y web en vivo): 37/39 (94,9%), con 9/9 en tareas Route B (`t31..t39`) y 8/8 en regresiones de casos limite con bucle cerrado.
- Grounding de boton de UI en un paso (24 objetivos): 24/24 (100,0% en formato nativo, 95,8% en RIL, error mediano de 3,0 px).
- Clic reflexivo continuo en Aim con 10 objetivos: 3,49 s (10/10).
- Consulta en vivo a `kyfw.12306.cn` (Hangzhou a Pekin) zero-shot: 9 turnos y 14,37 s (~443 ms por paso de mediana).

Estos datos son mediciones del autor sin replicacion independiente en la informacion disponible.

## Requisitos de hardware

- Memoria activa medida para esta cuantizacion 4-bit MLX: ~3,03 GB en Apple M5 Max (con adaptador LoRA BF16 de 124 MB); el modelo declara picos de ~3,23 GB.
- GPU: especificamente Apple Silicon (MLX). No se proporcionan requisitos para NVIDIA CUDA en la informacion disponible; la variante GGUF de fengye404/FlashCUA-Qwen3.5-4B-GGUF cubre usos multiplataforma fuera de Apple Silicon.
- Cabe en equipos consumer Apple Silicon (M-series con al menos 8 GB de memoria unificada; los 3,03 GB activos dejan margen sobrado en MacBook Air/Pro basicos).
- Opciones de despliegue: libreria `flashcua` (daemon con arranque caliente en Apple Silicon), `mlx_vlm.load(..., adapter_path=...)`, y variante GGUF con llama.cpp/Ollama junto con el proyectar multimodal mmproj.
- Latencia y throughput estimados por el autor: 111 ms por paso en 0.8B, 218 ms en 2B y 322 ms en 4B (mediana), con 390-442 ms en el modo reflexivo sin etiquetas think y ~888 ms cuando se activa el pensamiento breve; 443 ms de mediana en tarea web en vivo.
- No se declaran requisitos de VRAM para H100/A100 ni soporte oficial de vLLM o TGI en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding UI (24) | Flujosformulario (8) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FlashCUA-Qwen3.5-4B-MLX-4bit (este) | 4B (4-bit MLX) | no disponible | 24/24 (100%) | 8/8 | Apache 2.0 | Apple Silicon MLX + variante GGUF y BF16 |
| Qwen/Qwen3.5-4B (modelo base) | 4B | no disponible | 14/24 (58,3%) | 6/8 | Apache 2.0 | HF BF16 generico |
| FlashCUA-Qwen3.5-2B (mismo autor) | 2B (4-bit MLX) | no disponible | 24/24 (100%) | 2/8 | Apache 2.0 | Apple Silicon MLX + GGUF y BF16 |
| FlashCUA-Qwen3.5-0.8B (mismo autor) | 0,8B (4-bit MLX) | no disponible | 24/24 (100%) | 2/8 | Apache 2.0 | Apple Silicon MLX + GGUF y BF16 |
| Qwen4-35B-A3B (referencia del autor) | MoE (datos no disponibles) | no disponible | no medido | no medido | no disponible | no disponible en esta ficha |

No se proporcionan resultados de benchmarks independientes (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo ha sido entrenado y auditado con datos de interfaz en chino e ingles; el rendimiento en interfaces en castellano u otros idiomas no esta documentado y puede degradarse por ausencia de datos.
- La resolucion de entrada usada en entrenamiento y evaluacion es fija a 1280×736; pantallas con escalado, densidades altas o resoluciones distintas pueden causar errores de grounding.
- Los benchmarks son mediciones internas del autor en Apple M5 Max sin replicacion externa; los numeros como 37/39 o 24/24 corresponden a conjuntos propios y no a suites publicas estandar.
- No hay datos publicados sobre alucinacion en texto o iconos, longitud de contexto real ni comportamiento con prompts adversariales; ademas, las pantallas de login, CAPTCHA y pagos QR se delegan a `human!` por diseno.
- Licencia Apache 2.0: uso comercial permitido, pero conviene revisar los terminos heredados del modelo base Qwen/Qwen3.5-4B.
- En produccion, el adaptador LoRA BF16 de 124 MB debe cargarse siempre (la cuantizacion 4-bit sin adaptador degrada el rendimiento segun el autor); omitirlo produce comportamiento impredecible en las acciones.
- El modo `--think auto` añade ~450 ms de latencia (888 ms frente a 390-442 ms) en los pasos que lo activan; para flujos de alta frecuencia hay que considerar el impacto.
- La inferencia en MLX esta restringida a Apple Silicon; fuera de esa plataforma es necesario migrar a la variante GGUF.
- El formato de salida RIL es propietario y requiere un runtime compatible (`flashcua`); no es un protocolo estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-MLX-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/fengye404/FlashCUA-GUI-RIL-Dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante BF16 universal: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B
- Variante GGUF multiplataforma: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-GGUF
- Tamanos menores: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-MLX-4bit y https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-MLX-4bit
- El README menciona el paquete de Python `flashcua` (`pip install "flashcua..."`, truncado) y capturas `multimodel-size-ladder.png` y `multimodel-training-curves.png` en el repositorio del modelo. No se han proporcionado otros enlaces a papers, blogs o demos.
