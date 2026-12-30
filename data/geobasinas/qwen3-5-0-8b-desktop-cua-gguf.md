# geobasinas/qwen3.5-0.8b-desktop-cua-gguf

## Resumen
`geobasinas/qwen3.5-0.8b-desktop-cua-gguf` es un conjunto de checkpoints en formato GGUF derivados de `Qwen/Qwen3.5-0.8B`, ajustados por el usuario `geobasinas` como agente de uso de ordenador (computer-use agent) para escritorios Windows y Ubuntu. El modelo recibe una captura de pantalla redimensionada y una instrucción en lenguaje natural, y devuelve una acción ejecutable en coordenadas normalizadas (clic, escritura, desplazamiento, arrastre, espera o finalización). El repositorio publica nueve iteraciones (`v1` a `v9`), cada una con `Q4_0.gguf`, `Q8_0.gguf` y un proyector multimodal `mmproj-Q8_0.gguf`.

La propuesta diferencial es la eficiencia: el autor reporta ~1,13 GiB de RAM en servidor con `llama.cpp` en CPU exclusivamente (8 vCPU AMD EPYC con AVX-512/VNNI), sin OCR, con latencias de 0,36-0,65 s por turno según resolución y versión. La versión `v9` incorpora ajuste fino del torre de visión y del proyector multimodal, entrenamiento multirresolución con recortes ampliados y 650 pasos de GRPO (RLVR) con recompensas verificables de clic dentro de la caja delimitadora.

Es relevante ahora porque demuestra que un modelo de 0,8B parámetros, cuantizado a 4 bits y ejecutado en CPU, puede servir como capa de grounding de interfaz gráfica para automatización de escritorio local, sin depender de API externas ni de motores OCR. Los números publicados son modestos en benchmarks difíciles (ScreenSpot-Pro 4K: 11,3 % en dos pasadas en `v8`, 3,6 % en una pasada en `v9`), pero muy altos en escenarios sintéticos controlados (100 % de aciertos de clic en rejillas de 9 botones a 288×162).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3.5-0.8B (torre de vision + proyector multimodal + LLM); detalles de capas y atencion no disponibles |
| Parametros totales | 0,8B (modelo base); el proyector multimodal ajustado en `v8`/`v9` tiene 100,6M de parametros según el autor |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en la configuracion de servidor recomendada (`-c 4096`) |
| Tipos de cuantizacion | Q4_0 y Q8_0 para los pesos del LLM; Q8_0 para el proyector multimodal (`mmproj-Q8_0.gguf`) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; las instrucciones de ejemplo estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Q4_0.gguf`, `Q8_0.gguf`, `mmproj-Q8_0.gguf`), compatible con `llama.cpp` |

## Arquitectura y entrenamiento
El modelo es un ajuste fino del LLM Qwen3.5-0.8B al que se acopla un proyector multimodal y una torre de vision. En `v1`-`v7` el proyector procede del modelo base (SHA-256 `37800be2...`); a partir de `v8` el autor descongela la torre de vision y el proyector (100,6M de parametros) y los entrena, publicando un `mmproj-Q8_0.gguf` nuevo (SHA-256 `84b44090...`). El protocolo de accion es textual y compacto: coordenadas normalizadas en el rango 0-1000 (`C526,538`), `D` para `done()`, `W` para `wait()`, y llamadas literales para el resto de acciones (`click`, `move_to`, `drag`, `type_text`, `press_key`, `scroll`).

El entrenamiento combina SFT a varias resoluciones (12K, 18K, 40K, 55K, 64K y 80K muestras según la version) con RLVR mediante GRPO: 220 pasos en `v8` y 650 pasos multi-OS en `v9` con 15.600 rollouts y recompensas verificables de clic dentro de la caja delimitadora, con un 40 % de los rollouts de `v9` sobre recortes. Los datos provienen exclusivamente de conjuntos publicos de GUI de escritorio y web (`xlangai/AgentNet`, `smolagents/aguvis-stage-1` con `seeclick`, `omniact` y `webui350k`, `OS-Atlas Linux`, `UGround-V1`, `GUI-360`, `GroundCUA` con 87 aplicaciones, `ScaleCUA-Data` para Ubuntu y Windows), sin datos Android o moviles; `likaixin/ScreenSpot-Pro` se mantiene estrictamente fuera del entrenamiento como evaluacion held-out. Se emplea historial simetrico con etiquetas `Prev:` y, en `v4`, una señal `Changed: yes/no`.

## Capacidades
- Grounding de interfaz grafica: localizacion de elementos en capturas de pantalla y prediccion de acciones en coordenadas normalizadas 0-1000.
- Agente de escritorio multi-paso: encadenamiento de acciones con historial (`Prev:`) y soporte de finalizacion explicita (`D` / `done()`), espera (`W`) y comprobacion de estado.
- Conjunto de acciones: `click` (con boton y repeticiones), `move_to`, `drag`, `type_text`, `press_key`, `scroll`.
- Entrada multimodal de imagen y texto; resoluciones de trabajo 288×162, 384×216 y 512×288.
- Modo de razonamiento desactivable mediante `chat_template_kwargs: {"enable_thinking": false}` o `--reasoning off` (la model card menciona etiquetas think internas de Qwen3.5).
- Ejecucion en CPU sin OCR y con latencias subsegundo por turno en el entorno medido por el autor.
- Multi-OS: entrenamiento y evaluacion sobre interfaces de Windows y Ubuntu.
- Compatibilidad con el endpoint de `llama-server` (formato conversacional con plantilla Jinja).

## Casos de uso
- Automatizacion de escritorio local sin GPU: el modelo corre en ~1,13 GiB de RAM en CPU y devuelve acciones en menos de un segundo, adecuado para entornos sin acelerador donde se necesita controlar aplicaciones nativas de Windows o Ubuntu.
- Agentes de navegacion web y formularios: con capturas a 512×288 y el protocolo `C x,y`/`type_text`/`press_key`, puede rellenar campos y pulsar botones en flujos de varios pasos manteniendo el historial `Prev:`.
- Pruebas de regresion de interfaz (UI smoke tests): un agente que verifica estados con `done()` y comprobaciones de estado (9/9 en las pruebas del autor a 288) encaja en pipelines de CI ligeros donde no se quiere levantar un navegador headless con OCR.
- Asistencia a usuarios por correo o chat con capturas: integrado tras un parser de acciones, puede recibir la captura que envia el usuario y proponer el siguiente clic, con la opcion de `wait()` cuando la interfaz esta cargando.
- Prototipado de agentes de investigacion sobre RLVR: el repositorio documenta versiones `v1`-`v9` con curvas de mejora, util como referencia reproducible de GRPO con recompensas verificables de caja delimitadora en tareas de grounding.
- Automatizacion de aplicaciones de escritorio profesionales en 4K con enfoque en dos pasadas: `v8` alcanza 11,3 % en ScreenSpot-Pro 4K con zoom grueso-a-fino, util para pipelines que pueden permitirse una segunda inferencia sobre recorte.
- Clasificacion rapida de acciones en tareas acotadas de rejilla (herramientas con nueve botones o menos): con 9/9 aciertos a 288 en 0,36-0,46 s, sirve como capa de bajo coste para macros de escritorio.

## Benchmarks y rendimiento
Resultados publicados por el autor en una VM de 8 vCPU AMD EPYC (AVX-512/VNNI), `llama.cpp` b13802, `Q4_0` + `mmproj-Q8_0`, 8 hilos, `--poll 0`, sin OCR:

| Version | Estrategia | Rejilla 288 | Rejilla 384 | Simple + rejilla 512 | Estado 288 | AgentNet 512 | ScreenSpot-Pro 4K (1 pasada / 2 pasadas) |
|---|---|---:|---:|---:|---:|---:|---:|
| v1 | SFT multi-res 12K | 1/9 | 5/9 | 4/6 + 8/9 | 9/9 | 345/500 | no disponible |
| v3 | SFT 40K + historial `Prev:` simetrico | 2/9 | 9/9 (0,65 s) | 6/6 + 9/9 + 9/9 done | 9/9 | 372/500 (24 falsos stops) | no disponible |
| v5 | SFT 80K + UGround-V1 + GUI-360 + GroundCUA | no disponible | 9/9 | 6/6 + 9/9 | 9/9 | 373/500 (15 falsos stops) | 10/416 (2,4 %) / no disponible |
| v7 | SFT 55K + ScaleCUA-Data | no disponible | 9/9 | 6/6 + 9/9 | 9/9 | 373/500 (11/32 done, 15 falsos) | 10/416 (2,4 %) / 20/416 (4,8 %) |
| v8 | Torre de vision descongelada + 35 % crop SFT + 220 pasos GRPO | 9/9 (0,36 s) | 9/9 (0,44 s) | 6/6 + 9/9 (0,53 s) | 9/9 | loss 1,353 (Stage 8A) | 13/416 (3,1 %) / 47/416 (11,3 %) |
| v9 | 650 pasos GRPO multi-OS (15.600 rollouts, 40 % crop) | 9/9 (0,46 s) + 6/6 simple (0,56 s) | 9/9 (0,65 s) | 6/6 + 9/9 | 9/9 | no disponible | 15/416 (3,6 %) / 44/416 (10,6 %) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks generales de lenguaje en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM para inferencia: ~1,13 GiB de pico en servidor con `Q4_0.gguf` (501 MB) + `mmproj-Q8_0.gguf` (116 MB); con `Q8_0.gguf` se anaden ~0,3 GiB y la inferencia en CPU es algo mas lenta.
- GPU: no disponible; el autor no publica mediciones en GPU y las cifras de latencia son en CPU (8 vCPU AMD EPYC con AVX-512/VNNI). Por tamano, el modelo cabe en cualquier GPU consumer con >=2 GB de VRAM, aunque no hay datos medidos.
- CPU: ejecucion verificada en CPU exclusivamente sin OCR; se recomiendan al menos 8 hilos (`-t 8 -tb 8`) y soporte AVX-512/VNNI para los tiempos indicados.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--mmproj`, `--jinja`, `--reasoning off`, `--flash-attn auto`, `--cache-prompt`, `-c 4096 -np 1`); el repo declara compatibilidad con endpoints (`endpoints_compatible`). Otros motores como vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: 0,36-0,65 s por turno en rejillas y paginas de prueba a 288, 384 y 512; ~0,46-0,56 s por turno en `v9` a 288. El throughput en tokens/s no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| `geobasinas/qwen3.5-0.8b-desktop-cua-gguf` (`v9`) | 0,8B + proyector 100,6M | 4096 | Agente GUI de escritorio, CPU-only, GGUF | apache-2.0 | ScreenSpot-Pro 4K 3,6 % (1 pasada) / 10,6 % (2 pasadas); 100 % en pruebas sinteticas 288 |
| `Qwen/Qwen3.5-0.8B` (base) | 0,8B | no disponible | LLM multimodal generalista | no disponible | no disponible |
| `v8` del mismo repo | 0,8B + proyector 100,6M | 4096 | Variante con mejor 2-pass zoom | apache-2.0 | ScreenSpot-Pro 4K 47/416 (11,3 %) en 2 pasadas |
| Otros modelos de computer-use en la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Rendimiento bajo en grounding sobre pantallas 4K reales: 3,6 % de acierto en una pasada y 10,6-11,3 % en dos pasadas sobre ScreenSpot-Pro 4K, muy lejos de usarse como unico controlador en entornos sin supervision.
- Las cifras del 100 % corresponden a conjuntos sinteticos pequenos (rejillas de 9 botones, 6 botones y comprobaciones de estado), no a escritorios reales.
- Tasas de falsos stops y recall bajo en `done()`: 15 falsos stops sobre 468 y 11/32 recall de `done()` en `v7` sobre AgentNet, lo que implica riesgo de que el agente declare terminada una tarea inacabada.
- Score de AgentNet limitado: ~373/500 en SFT y sin evaluacion publicada para `v9`, por lo que la mejora de RLVR en tareas reales no esta cuantificada.
- Sesgos: no disponibles; el dataset se limita a escritorio Windows y Ubuntu y a datos publicos, sin cobertura de idiomas o interfaces no representadas.
- Riesgo de alucinacion en coordenadas: salidas del tipo `C x,y` pueden apuntar a elementos inexistentes; se recomienda validar la accion antes de ejecutarla y acotar el area de actuacion.
- Restricciones de licencia: apache-2.0 en este repo; conviene reverificar la licencia del modelo base Qwen3.5-0.8B y de los datasets de entrenamiento antes de uso comercial en produccion.
- Uso de `mmproj-Q8_0.gguf` incorrecto: emparejar `v8`/`v9` con el proyector de `v1`-`v7` (SHA-256 `37800be2...`) degrada el grounding; debe usarse el `mmproj-Q8_0.gguf` de la carpeta correspondiente (SHA-256 `84b44090...`).
- Contexto corto (4096 tokens). Las capturas se reescalan a 288×162, 384×216 o 512×288, lo que pierde texto pequeno.
- Requiere desactivar el modo razonamiento (`--reasoning off` o `enable_thinking: false`) para el formato de accion documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y fecha de creacion el mismo dia, por lo que no hay validacion externa independiente de los resultados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/geobasinas/qwen3.5-0.8b-desktop-cua-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Guia de integracion en el repo: `AGENTS.md` (referenciado en la model card)
- Dataset `xlangai/AgentNet`: no se incluye URL en la informacion disponible
- Dataset `smolagents/aguvis-stage-1`: no se incluye URL en la informacion disponible
- Dataset `OS-Copilot/OS-Atlas`: no se incluye URL en la informacion disponible
- Dataset `likaixin/ScreenSpot-Pro`: no se incluye URL en la informacion disponible
