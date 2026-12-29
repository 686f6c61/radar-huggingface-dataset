# 1bit-MONSTER/qwen3.5-4b-mtp-loom

## Resumen

`1bit-MONSTER/qwen3.5-4b-mtp-loom` es un paquete de inferencia en formato Loom (`.loom` y un `model.json` de configuracion) generado a partir del checkpoint GGUF sin modificar `Qwen3.5-4B-Q5_K_M.gguf` de `unsloth/Qwen3.5-4B-MTP-GGUF`. Lo publica el usuario 1bit-MONSTER y esta orientado a su despliegue en GPU integrada AMD Radeon 8060S, es decir, en plataformas Ryzen AI Max+ 395 conocidas como Strix Halo, usando el runtime `loom-serve` del ecosistema Loom (ROCM/hrx-system).

El modelo subyacente es Qwen3.5 de 4B parametros en su variante MTP (multi-token prediction), con soporte de vision y pipeline `image-text-to-text`. El autor justifica la eleccion de la cuantizacion Q5_K_M con una metodologia reproducible de divergencia KL frente al BF16 de referencia: Q5_K_M obtiene un 95,39 % de coincidencia en el token top-1 con una desviacion de 0,33 puntos, frente al 92,79 % de la cuantizacion UD-Q4_K_XL que usaba la ficha anterior. Frente a llama.cpp ROCm, el paquete reporta mejoras medidas de entre el 13 % y el 26 % en decodificacion y de hasta el 89 % en prefill, aunque esas cifras de rendimiento se midieron sobre el paquete Q4_K_XL anterior y no se han vuelto a medir en Q5_K_M.

Su relevancia ahora es practica: permite ejecutar un modelo Qwen3.5 de 4B con vision sobre hardware AMD integrado con un flujo reproducible de cuantizacion, verificacion estadistica de fidelidad y despliegue en un servidor compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5) con prediccion multi-token (MTP); el detalle exacto de capas y atencion no esta disponible en la informacion proporcionada |
| Parametros totales | 4B (segun el nombre del modelo base, Qwen3.5-4B) |
| Parametros activos | No es MoE segun la informacion disponible |
| Longitud de contexto | No disponible como dato explicito; las mediciones del autor llegan a 32k tokens, lo que confirma soporte de al menos 32k en la practica |
| Tipos de cuantizacion | Q5_K_M (paquete de esta ficha); el ladder comparativo incluye BF16, Q8_0, Q6_K, UD-Q4_K_XL y Q3_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado en un paquete Loom con `.loom` y `model.json`); checkpoint fuente en safetensors/GGUF segun el repositorio de Unsloth |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B en variante MTP, lo que implica que el modelo incorpora una cabeza de prediccion multi-token orientada a decodificacion especulativa. Este paquete Loom expone esa capacidad con una profundidad de borrador de 3 tokens cuando se ejecuta en modo de un solo stream. El pipeline declarado es `image-text-to-text`, por lo que el checkpoint incluye capacidades de vision.

En cuanto al entrenamiento, esta ficha no aporta datos propietarios: el repositorio es un empaquetado y verificacion de un checkpoint existente de Unsloth, no un fine-tuning nuevo. La innovacion tecnica documentada es la metodologia de seleccion de cuantizacion: se evaluo cada cuantizacion con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2-raw frente a los logits de referencia del BF16 (perplejidad 10,9758 ± 0,48056), eligiendo la cuantizacion mas pequeña que superase el 95 % de coincidencia top-1 con al menos un error estandar de margen. Q5_K_M (3,21 GB) cumple con 95,39 ± 0,33 % y KLD medio de 0,0117; Q8_0 (4,61 GB) alcanza 98,43 ± 0,20 % con KLD 0,0011; Q6_K (3,64 GB) llega a 96,81 ± 0,28 % con KLD 0,0040. Las cuantizaciones UD-Q4_K_XL (2,99 GB, KLD 0,0173, 92,79 %) y Q3_K_M (2,37 GB, KLD 0,0748, 85,73 %) quedan por debajo del umbral fijado por el autor.

## Capacidades

- Generacion de texto y razonamiento conversacional multirrojo con plantilla de chat de Qwen, incluyendo un modo de pensamiento opcional que se desactiva con el parametro `enable_thinking`.
- Capacidades de vision: el pipeline es `image-text-to-text` y las etiquetas incluyen `vision`, por lo que acepta entradas de imagen y texto.
- Decodificacion especulativa mediante la cabeza MTP del modelo base, con profundidad de borrador de 3 en el preset del paquete.
- Servidor local compatible con la API `/v1/chat/completions` mediante `loom-serve`, con soporte de multiples streams concurrentes (se han medido 4 streams).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Ejecucion en GPU AMD de arquitectura RDNA 3.5 (Strix Halo) mediante el runtime Loom/IREE.

## Casos de uso

- Asistente conversacional con vision en equipos de escritorio AMD: el paquete permite ejecutar un modelo 4B que acepta imagenes y texto sobre una GPU integrada Radeon 8060S, sin GPU discreta ni CUDA, usando `loom-serve` como endpoint local.
- Descripcion y analisis de capturas de pantalla o documentos escaneados: con el pipeline `image-text-to-text` y un contexto medido de hasta 32k tokens, encaja en tareas de extraccion de informacion de imagenes en flujos locales de productividad.
- Desarrollo de aplicaciones con API compatible con OpenAI: el servidor expone `/v1/chat/completions` con `model: Qwen/Qwen3.5-4B`, lo que permite cambiar de un endpoint en la nube a uno local cambiando la URL base.
- Evaluacion comparativa de motores de inferencia: las mediciones del autor comparan Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, por lo que el paquete sirve como referencia reproducible para quien quiera medir su propio hardware.
- Servicio multiusuario ligero en una maquina de escritorio: el paquete documenta 214,0 tok/s agregados con 4 streams simultaneos, adecuado para prototipos internos de baja concurrencia.
- Escenario educativo y de investigacion: el ladder de cuantizaciones con KLD y coincidencia top-1 documentada es un ejemplo reproducible de como evaluar la perdida de fidelidad al cuantizar un modelo, util en cursos o articulos tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos facilitados son de fidelidad de cuantizacion y de rendimiento del runtime.

Ladder de cuantizacion medido por el autor (llama.cpp fork `345dbad3c`, CPU solo, 16 ventanas de 512 tokens de wikitext-2-raw, referencia BF16 de `unsloth/Qwen3.5-4B-MTP-GGUF` @ `86835bf9`):

| Archivo | Tamano | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| Qwen3.5-4B-BF16.gguf (referencia) | 8,67 GB | 0,0000 | 100,00 % |
| Qwen3.5-4B-Q8_0.gguf | 4,61 GB | 0,0011 | 98,43 ± 0,20 % |
| Qwen3.5-4B-Q6_K.gguf | 3,64 GB | 0,0040 | 96,81 ± 0,28 % |
| Qwen3.5-4B-Q5_K_M.gguf (este paquete) | 3,21 GB | 0,0117 | 95,39 ± 0,33 % |
| Qwen3.5-4B-UD-Q4_K_XL.gguf (ficha anterior) | 2,99 GB | 0,0173 | 92,79 ± 0,41 % |
| Qwen3.5-4B-Q3_K_M.gguf | 2,37 GB | 0,0748 | 85,73 ± 0,55 % |

Rendimiento frente a llama.cpp ROCm (medido sobre el paquete anterior UD-Q4_K_XL, no re-medido en Q5_K_M; AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04, carga de la maquina 3,7 a 6,67 en 32 nucleos):

|metrica|llama.cpp|Loom|margen vs mejor llama.cpp|roofline|Loom % roofline|
|---|---|---|---|---|---|
|decode tok/s, prompt corto|73,5|82,7|+13 %|76,5|108 %|
|decode tok/s, contexto 2k|63,2|78,3|+24 %|74,9|105 %|
|decode tok/s, contexto 32k|62,3|74,1|+19 %|56,6|131 %|
|prefill tok/s, documento 1k|1657,0|2783,4|+68 %|5882,0|47 %|
|prefill tok/s, documento 2k|1566,6|2810,2|+79 %|5830,7|48 %|
|prefill tok/s, documento 8k|1554,3|2876,6|+85 %|5540,6|52 %|
|prefill tok/s, documento 16k|1377,2|2598,0|+89 %|5196,0|50 %|
|prefill tok/s, documento 32k|1176,2|2083,8|+77 %|4621,2|45 %|
|4 streams, decode agregado tok/s|169,2|214,0|+26 %|303,0|71 %|
|decodificacion especulativa, tokens aceptados|no medido|no medido|n/a|n/a|n/a|

Nota metodologica del autor: los margenes dentro de ±3 % se consideran empate; las filas de un stream usan profundidad MTP 3 en Loom y sin borrador en llama.cpp ROCm; las de 4 streams se midieron con borrador desactivado en ambos motores; los argumentos exactos del servidor llama.cpp no se registraron.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,21 GB de pesos en Q5_K_M, mas overhead de contexto KV y pool de memoria; el paquete usa `--pool_backing=fixed`, que reserva el pool al arranque. El presupuesto total de memoria no esta cuantificado en la ficha.
- GPU recomendada: AMD Radeon 8060S (Ryzen AI Max+ 395, Strix Halo), unica plataforma validada en la documentacion. No hay datos de otras GPU.
- GPU de consumo: el modelo esta pensado para GPU integrada de portatiles y mini-PC con memoria unificada; no hay mediciones en RTX 4090 u otras GPU de consumo, por lo que no se puede confirmar su comportamiento en ellas.
- Despliegue: `loom-serve` mediante `pipx install "hrx-loom[hf]==0.3.0"`, con `loom-fetch` para descargar el paquete y `--device=amdgpu://?completion_spin_ns=4294967295` para espera activa en las finalizaciones de GPU. En hosts con limite de memlock de 8 MiB hay que lanzar `loom-serve` con `systemd-run --user` y `SystemCallFilter=~io_uring_setup`, o subir `ulimit -l`.
- No hay instrucciones de despliegue en la ficha para vLLM, Ollama o TGI; solo Loom. El checkpoint GGUF fuente de Unsloth podria usarse en otros motores GGUF, pero esta ficha no lo documenta.
- Latencia y throughput estimados: 82,7 tok/s de decodificacion con prompt corto y 2783,4 tok/s de prefill con documento de 1k en el paquete UD-Q4_K_XL; 214,0 tok/s agregados con 4 streams. Las cifras para Q5_K_M no estan medidas.
- Requisito de memoria del sistema implicito: el flujo de medicion uso `-ngl 0 -t 4` en CPU para el ladder de cuantizacion, y la ejecucion en GPU requiere el backend ROCm del fork de Loom.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/qwen3.5-4b-mtp-loom (esta ficha) | 4B | >=32k (medido) | Si | Apache 2.0 | Hugging Face, paquete Loom |
| unsloth/Qwen3.5-4B-MTP-GGUF (modelo base) | 4B | no disponible | Si | Apache 2.0 | Hugging Face, GGUF en varias cuantizaciones |
| Qwen3.5-4B en BF16 (referencia del ladder) | 4B | no disponible | Si | Apache 2.0 | Checkpoint de referencia |
| UD-Q4_K_XL del mismo modelo (ficha anterior) | 4B | >=32k (medido) | Si | Apache 2.0 | Paquete anterior, 92,79 % de coincidencia top-1 |

No hay modelos de otros fabricantes comparables documentados en la informacion proporcionada. La comparativa se limita a variantes de cuantizacion del mismo checkpoint y al motor de inferencia (Loom frente a llama.cpp ROCm, con las cifras de rendimiento ya recogidas en la seccion de benchmarks).

## Limitaciones y advertencias

- Ficha de autor unico con 0 likes y 203 descargas: el paquete no tiene validacion de la comunidad ni revision independiente de la metodologia.
- Las cifras de rendimiento comparadas con llama.cpp se midieron sobre el paquete UD-Q4_K_XL y no se han vuelto a medir en Q5_K_M; los argumentos exactos del servidor llama.cpp no se registraron, lo que limita la reproducibilidad de la comparacion.
- El ladder de fidelidad se ejecuto en CPU con `-ngl 0 -t 4`, no en GPU; no hay datos de calidad de salida en el hardware objetivo.
- Veces el margen de 95 % top-1 se calcula a partir de 16 ventanas de 512 tokens de un unico corpus (wikitext-2-raw), una muestra pequena y no representativa de todos los dominios.
- Las mediciones tienen ruido mismo-runner de ±3 % y la maquina tenia carga externa de 3,7 a 6,67, lo que puede afectar a las cifras.
- Compatibilidad limitada: la ejecucion documentada es exclusivamente en AMD Strix Halo con el runtime Loom; otros entornos, como CUDA, Apple Silicon o llama.cpp estandar, no estan validados para este paquete en concreto.
- Las cuantizaciones Q5_K_M y Q6_K estan dentro del umbral, pero el ladder muestra una degradacion monotona de fidelidad al bajar de Q6_K; por debajo de Q5_K_M la fidelidad cae por debajo del 95 % y Q3_K_M llega a 85,73 %.
- Riesgo de alucinacion: no cuantificado en la ficha; un modelo de 4B cuantizado a Q5_K_M tiene capacidad reducida frente a modelos mayores, pero no hay evaluaciones de tarea que lo avalen.
- Sesgos e idiomas: no se documentan. El idioma espanol y cualquier idioma distinto del ingles no estan validados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el empaquetado Loom y la licencia del runtime `hrx-loom` y del fork de llama.cpp usado en las mediciones son compatibles con el despliegue previsto.
- En hosts con limite de memlock bajo (8 MiB), `loom-serve` necesita un arranque especifico con `systemd-run` o un `ulimit -l` elevado, lo que complica el despliegue en entornos gestionados.
- No hay datos de tool calling, agentes, matematicas ni codigo; cualquier decision de produccion basada en esas capacidades debe validarse con medidas propias.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-4b-mtp-loom
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B-MTP-GGUF
- Runtime Loom y sistema hrx (ROCM): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Corpus de evaluacion wikitext-2-raw (referencia usada en el ladder, sha256 `173c87a53759e0201f33e0ccf978e510c2042d7f2cb78229d9a50d79b9e7dd08`): no disponible como enlace directo en la informacion proporcionada.
