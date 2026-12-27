# fengye404/FlashCUA-Qwen3.5-4B-GGUF

## Resumen

FlashCUA-Qwen3.5-4B-GGUF es un modelo vision-language de 4.205 millones de parametros (4B) especializado en computer use y operacion de interfaces graficas (GUI agents), desarrollado por el usuario fengye404 a partir del modelo base Qwen/Qwen3.5-4B. Se trata de un post-entrenamiento sobre el dataset propio FlashCUA-GUI-RIL-Dataset, compuesto por 16.879 transiciones SFT auditadas visualmente a 1280x736 y 8.706 prompts de RL online verificables, cubriendo macOS, Windows, Linux e interfaces web.

Su rasgo diferencial es que abandona el razonamiento en cadena (zero-CoT) y emite un lenguaje de instrucciones reducido denominado RIL (Reduced Instruction Language) con acciones atomicas como `click!`, `type!`, `drag!`, `scroll!`, `key!`, `noop!`, `done!` y `fail!`, expresadas en coordenadas normalizadas 0..999 sobre la pantalla. Esto permite ejecucion local de baja latencia (en torno a 150-350 ms por paso segun el propio autor), lo que lo hace relevante para automatizacion de escritorio en entornos donde no se puede depender de APIs en la nube.

Se distribuye en formato GGUF en cuatro precisiones (F16, Q8_0, Q5_K_M, Q4_K_M) mas un proyector de vision separado en F16, compatible con llama.cpp, LM Studio y el daemon propio flashcua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen/Qwen3.5-4B); detalles internos de la torre de vision no disponibles |
| Parametros totales | 4.205.751.296 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de CLI usa `-c 4096` |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M (mas `mmproj` de vision en F16) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el repo ocupa 38.2 GB |
| Pipeline | image-text-to-text |
| Tamano de ficheros | Q4_K_M 2.74 GB; Q5_K_M 3.09 GB; Q8_0 4.48 GB; F16 8.42 GB; mmproj F16 0.67 GB |
| Memoria activa medida | 3.03 GB (4-bit, Apple M5 Max) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de 4B parametros, y se post-entrena sobre el dataset FlashCUA-GUI-RIL-Dataset. El entrenamiento combina dos fases: supervisado (SFT) con 16.879 transiciones de interfaz auditadas visualmente a resolucion 1280x736, y RL online con 8.706 prompts verificables. El conjunto total abarca 29.417 capturas de pantalla con acciones RIL sobre macOS, Windows, Linux y UI web, y segun el autor no existe solapamiento con el conjunto de evaluacion (zero holdout overlap).

La innovacion tecnica principal es el formato de salida RIL: en lugar de generar texto libre o cadenas de razonamiento, el modelo emite comandos compactos con coordenadas unificadas en el rango 0..999, incluyendo acciones compuestas como `type!"...">key!return`. Esto reduce el numero de tokens por paso y permite un bucle de control cerrado rapido. El proyector de vision se mantiene en F16 de forma deliberada para no degradar bordes finos de UI ni texto de 11 px. No se detallan en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas como DPO o RLHF mas alla de la fase de RL mencionada.

## Capacidades

- Generacion de acciones GUI en lenguaje RIL (click, double, right, move, drag, scroll, type, key, noop, done, fail) con coordenadas normalizadas 0..999.
- Grounding visual de elementos de interfaz a partir de capturas de pantalla en vision pura (sin arbol de accesibilidad).
- Ejecucion de flujos multi-paso en bucle cerrado con autocorreccion visual (se reporta 5/7 hitos en una consulta zero-shot de 12 pasos sobre kyfw.12306.cn).
- Acciones compuestas encadenadas en una sola salida (por ejemplo, escribir texto y pulsar return).
- Soporte de entrada image-text-to-text (imagen + instruccion textual).
- Capacidades multilingues limitadas a chino e ingles.
- No se documenta soporte de tool calling generico, function calling ni modo de razonamiento extendido; el diseno es explicitamente zero-CoT.

## Casos de uso

- Automatizacion de escritorio local: el modelo puede operar ventanas y formularios en Windows, Linux o macOS emitiendo acciones RIL directamente sobre capturas de pantalla, con latencia de ~150-350 ms por paso, lo que permite bucles de control en tiempo real sin salida a red.
- RPA ligero en entornos sin acceso a APIs externas: al ejecutarse con llama.cpp o el daemon flashcua en local, encaja en equipos con politicas de confidencialidad que prohiben enviar capturas de pantalla a servicios en la nube.
- Asistentes de accesibilidad: el grounding visual a 100% en 24 objetivos con 3.1 px de error mediano lo hace util para localizar botones y campos en pantallas de baja resolucion o con texto pequeno.
- Pruebas automatizadas de UI: puede integrarse en pipelines de QA para recorrer formularios multi-paso (8/8 episodios completados en la evaluacion del autor) y detectar regresiones visuales.
- Agentes web de proposito especifico: con 5/7 hitos en la consulta zero-shot a 12306.cn, sirve como base para flujos de reserva o consulta en portales con estructura estable.
- Prototipado de agentes de computer use en investigacion: al ser un modelo de 4B con licencia Apache 2.0 y cuantizaciones desde 2.74 GB, es viable experimentar en una GPU de consumo o en Apple Silicon sin coste de API.
- Automatizacion de tareas repetitivas en back-office: rellenado de formularios, extraccion de datos de pantallas y navegacion entre aplicaciones con instrucciones en chino o ingles.

## Benchmarks y rendimiento

Datos publicados por el autor, evaluados en vision pura 1280x736 con cuantizacion 4-bit sobre Apple M5 Max:

| Modelo | Memoria activa | Paso mediano | UI grounding (24) | Formularios (8) | Escritorio full-action (24) | Aim 10 objetivos | 12306.cn zero-shot |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (sin post-entrenar) | 34.71 GB | 690 ms | — | — | — | 5.43 s (10/10) | 7/7 (13.0 s) |
| Qwen3.5-4B (sin post-entrenar) | 3.03 GB | 388 ms | 14/24 (58.3%) | 6/8 | 9/24 (37.5%) | 4.17 s (10/10) | 0/7 |
| FlashCUA-0.8B (post-entrenado) | 0.99 GB | 111 ms | 24/24 (100.0%) | 2/8 | 14/24 (58.3%) | 1.78 s (10/10) | 0/7 |
| FlashCUA-2B (post-entrenado) | 2.45 GB | 218 ms | 24/24 (100.0%) | 2/8 | 20/24 (83.3%) | 2.34 s (10/10) | 2/7 |
| FlashCUA-4B (post-entrenado) | 3.03 GB | 322 ms | 24/24 (100.0%) | 8/8 (100.0%) | 21/24 (87.5%) | 3.49 s (10/10) | 5/7 |

Otras metricas reportadas: error mediano de 3.1 px en grounding de botones y 3.49 s para 10 clics continuos de tipo reflex en la prueba Aim. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~3.0 GB con Q4_K_M (2.74 GB de pesos + 0.67 GB de mmproj F16), ~3.4 GB con Q5_K_M, ~5.2 GB con Q8_0 y ~9.1 GB con F16.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) usando Q4_K_M o Q5_K_M; en Apple Silicon con 8 GB unificados en adelante.
- GPU de datacenter: A100, H100 y similares no son necesarias; el modelo esta pensado para ejecucion local.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` o `llama-server`), LM Studio y el daemon propio flashcua (`pip install git+https://github.com/fengye404/flashcua-mlx.git`).
- Latencia y throughput: ~322 ms por paso mediano en Apple M5 Max con 4-bit; el autor cita 150-350 ms por reflex atomico en el quickstart; 111 ms y 218 ms por paso para las variantes 0.8B y 2B respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding UI (24) | Escritorio (24) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FlashCUA-Qwen3.5-4B | 4.2B | No disponible | 24/24 (100%) | 21/24 (87.5%) | Apache 2.0 | GGUF, MLX 4-bit, BF16 |
| Qwen3.5-4B (base) | 4.2B | No disponible | 14/24 (58.3%) | 9/24 (37.5%) | Apache 2.0 | BF16, GGUF |
| FlashCUA-Qwen3.5-2B | ~2B | No disponible | 24/24 (100%) | 20/24 (83.3%) | Apache 2.0 | GGUF, MLX 4-bit, BF16 |
| FlashCUA-Qwen3.5-0.8B | ~0.8B | No disponible | 24/24 (100%) | 14/24 (58.3%) | Apache 2.0 | GGUF, MLX 4-bit, BF16 |

El modelo base sin post-entrenar muestra un rendimiento notablemente inferior en tareas de operacion GUI (37.5% frente a 87.5% en el benchmark de escritorio), lo que confirma el efecto del post-entrenamiento sobre el dataset RIL. No se dispone de comparacion con otros agentes GUI de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento se limita a chino e ingles y a resolucion 1280x736, por lo que el rendimiento fuera de ese rango de resolucion o en otros idiomas no esta evaluado.
- Riesgo de alucinacion: el modelo emite acciones sin cadena de razonamiento, de modo que un error de grounding puede traducirse directamente en un clic erroneo; la autocorreccion visual solo se demuestra en un caso (5/7 hitos en 12306.cn).
- Limitaciones de contexto: la longitud de contexto no esta especificada en la model card; el ejemplo de CLI usa `-c 4096`.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B y del dataset FlashCUA-GUI-RIL-Dataset antes de un despliegue productivo.
- Requisito de emparejamiento: es obligatorio usar el `mmproj` en F16 junto con la cuantizacion de lenguaje; cuantizar el proyector degrada texto de 11 px y bordes de UI.
- Caveat de produccion: el repo pesa 38.2 GB por incluir todas las precisiones; descargar solo los ficheros necesarios. El modelo no incluye salvaguardas documentadas frente a acciones destructivas en el escritorio del usuario.
- Metricas autocontenidas: todos los resultados proceden del autor del modelo; no hay evaluaciones independientes disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/fengye404/FlashCUA-GUI-RIL-Dataset
- Variante BF16: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B
- Variante MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-MLX-4bit
- Variantes 2B y 0.8B (GGUF): https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-GGUF y https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-GGUF
- Repositorio del daemon flashcua: https://github.com/fengye404/flashcua-mlx
