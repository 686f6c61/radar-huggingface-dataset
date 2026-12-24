# difflabai/unjev-poc

## Resumen

`difflabai/unjev-poc` es un checkpoint de investigación en fase de prueba de concepto (POC) que implementa una política de "computer use" basada en una GAN pura ("ParticleGAN") acoplada a un VLM congelado. Lo desarrolla el equipo de DiffLab (difflabai) y se publica bajo licencia Apache-2.0. El modelo no genera texto ni decodifica de forma autorregresiva: extrae mapas de atención QKV multimodales de una única pasada de `Hcompany/Holo-3.1-9B` (9B de parámetros, congelado y con la `lm_head` eliminada) y los pasa por una cabeza generadora de 11,90 M de parámetros que emite acciones de interfaz gráfica (clics, teclado, etc.).

Lo relevante del experimento es su planteamiento: la cabeza GAN (11,90 M en el generador, 7,53 M en el crítico y un prior de partículas de 2,10 M, total 19,43 M) se entrena sin pérdida supervisada de acciones, sin refuerzo (RL) y sin capas de normalización en ninguno de los dos módulos. Según el autor, la política puede controlar aplicaciones web no vistas, juegos zero-shot y un escritorio Linux virtualizado mediante NVIDIA NOCA a ~5 acciones por segundo extremo a extremo, de las cuales 169,3 ms corresponden al codificador VLM congelado y solo 5,34 ms al generador (a K=1).

Es un modelo de investigación, no de producción: el propio autor lo etiqueta como "proof-of-concept" y advierte de sus límites arquitectónicos y de conjunto de datos, además de recomendar ejecutarlo únicamente dentro de la máquina virtual aislada de NOCA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM congelado (`Hcompany/Holo-3.1-9B`, etiquetado como Qwen3.5) + cabeza de política GAN pura ("ParticleGAN") con generador, crítico y prior de partículas; sin capas de normalización (0 LayerNorm, RMSNorm, BatchNorm, QK-Norm, AdaLN) |
| Parametros totales | 19,43 M en la cabeza de política (11,90 M generador + 7,53 M crítico + 2,10 M prior) acoplada a un VLM congelado de 9 B |
| Parametros activos | 8,74 M activos por token en el generador; 11,90 M totales en el generador; 7,53 M en el crítico |
| Longitud de contexto | No disponible (no hay decodificación autorregresiva; depende de la ventana del VLM congelado) |
| Tipos de cuantizacion | No disponible (el checkpoint `model.pt` está en BF16; no se documentan formatos cuantizados) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.pt` (bundle PyTorch, 86,4 MB / 86.430.987 bytes), con `config.json`, `config.toml`, `model.sha256` y `eval_summary.json` |

## Arquitectura y entrenamiento

El sistema no es un modelo generativo de texto convencional. En una única pasada BF16 del VLM congelado `Hcompany/Holo-3.1-9B` (sin `lm_head`, lo que reduce su huella a ~15,6 GiB de VRAM), se extraen mapas de atención QKV multimodales con dos rejillas de atención: `attn_grid` de 18×30 = 540 posiciones y `h_vis_grid` de 9×15, junto con `h_txt` y `h_ans`. Esos mapas alimentan una cabeza de política ultrapequeña compuesta por un generador "FullRes-610" (11,90 M de parámetros, 8,74 M activos por token), un crítico "FullRes-609" (7,53 M) y un prior de partículas aprendido de 16.384×128 (2,10 M). En inferencia se pueden generar K candidatos y reranquearlos con el crítico (`K=16 argmax D`).

El entrenamiento, según la model card, es una "ParticleGAN pura" (`unified_v20`) con únicamente dos pérdidas: adversarial (weight=1,0, penalty=1,0) y prior. No se emplea pérdida supervisada de acciones (cross-entropy/L1/MSE), ni RL con recompensas, ni ninguna capa de normalización en G o D. El checkpoint publicado corresponde a `wait-v6 @ step 40.000` con pesos EMA. Se mencionan como conjuntos de datos asociados `martyn/unjev-md-qkv-cache`, `OS-Atlas-data`, `Aria-UI_Data`, `GUIAct`, `aguvis-stage2`, `ScreenSpot-v2`, `omniact` y `ServiceNow/ui-vision`; no se publican el número de tokens ni la composición exacta del dataset de entrenamiento. El autor lo describe como un esquema de GAN "federada" (en el blog) y etiqueta la arquitectura con los descriptores "particlegan", "hypergan", "hndl", "moe", "zero-norm" y "nvidia-noca".

## Capacidades

- Control de interfaz gráfica (GUI agent) a partir de capturas de pantalla y texto: emisión de acciones sobre aplicaciones web no vistas y escritorio Linux.
- Grounding visión-acción en una sola pasada: extrae mapas de atención multimodales sin decodificación autorregresiva.
- Reranqueo de acciones en tiempo de test mediante K=16 candidatos y `argmax` del crítico (`K=16 argmax D`).
- Política de juego zero-shot (según el material promocional del autor).
- Integración con NVIDIA NOCA para virtualización de escritorio de manera aislada.
- No se documenta soporte de tool/function calling, ni cuenta con capacidades textas generativas propias (la generación de texto es del VLM congelado, no de esta cabeza).
- No se documentan capacidades multilingües, visión general (fuera de screenshot), audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de aplicaciones web internas: grabar sesiones sobre una aplicación y reproducir flujos recurrentes (rellenar formularios, navegar entre secciones) usando la cabeza de política sobre capturas del VLM congelado, con la ventaja de no necesitar entrenamiento por tarea ni pérdidas supervisadas.
- Investigación en aprendizaje por refuerzo sin recompensa: banco de pruebas reproducible para comparar GAN pura frente a RLHF/DPO/imitación en tareas de computer use, con implementación Apache-2.0 y código en GitHub.
- Evaluación de agentes de escritorio en entornos aislados: integrar Unjev en la VM NOCA para comparar políticas (K=1 frente a K=16 argmax D) midiendo tasa de finalización en apps no vistas.
- Reranqueo ligero de acciones: usar el crítico de 7,53 M (3,32 ms para 16 candidatos en una RTX A6000) como módulo de reranqueo sobre las propuestas de otro agente de UI, independientemente del generador principal.
- Prototipado de asistentes de test de interfaz: dado un objetivo textual, usar las acciones emitidas para generar scripts de regresión E2E que luego se revisan y versionan en un pipeline de CI.
- Demostración interactiva en un Space: el proyecto publica el Space `difflabai/unjev-poc-demo`, pensado para inspección académica del comportamiento del modelo sobre juegos y aplicaciones web.
- Investigación sobre atención intermodal: los mapas QKV (18×30 `attn_grid`, 9×15 `h_vis_grid`, `h_txt`, `h_ans`) pueden reutilizarse como features para analizar cómo un VLM de 9B localiza elementos de UI sin generar texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, ScreenSpot-V2, etc.) en la información disponible. El autor reporta únicamente métricas de latencia y throughput:

| Métrica | Valor |
|---|---|
| Generador (11,90 M) en RTX A6000, 960×576, K=1 | 5,34 ms (187,2 FPS) |
| Crítico (7,53 M) puntuando 16 candidatos | 3,32 ms (300,9 FPS) |
| Generador + crítico, K=16 argmax D (FP32) | 28,38 ms (35,2 FPS) |
| Generador + crítico, K=16 argmax D (BF16) | 24,12 ms (41,5 FPS) |
| K=16 con `chunk=16`, batch único | 19,77 ms (50,6 FPS) |
| Latencia extremo a extremo NOCA | ~5 FPS (174,6–181,4 ms a K=1; 197,6–203,7 ms a K=16) |
| Porcentaje del códec VLM en latencia total | 85,6%–96,9% (169,3 ms) |

## Requisitos de hardware

- VRAM: 18–20 GB en BF16 (VLM `Holo-3.1-9B` sin `lm_head`, ~15,6 GiB, más los 19,43 M de política).
- GPU recomendadas: se han medido latencias en una RTX A6000 (48 GB); una A100 o H100 cumplen de sobra. No cabe en GPU consumer por debajo de ~20 GB; una RTX 4090 (24 GB) es el mínimo realista si se ajusta el gestor de memoria, pero no se documentan pruebas en ella.
- Despliegue: el proyecto lo distribuye mediante PyPI `hypergan` + `particlegan` + `hndl`, un repositorio GitHub y una VM NVIDIA NOCA basada en Ubuntu 24.04 Xfce4 sobre Podman/Docker. No se mencionan scripts de despliegue con vLLM, TGI, llama.cpp ni Ollama (el formato `model.pt` no es compatible con esos motores sin conversión).
- El autor indica que ~5 FPS extremo a extremo está dominado por el codificador VLM (169,3 ms de 174,6–203,7 ms), por lo que la cabeza de política aporta muy poco coste adicional.
- Disco: ~2 GiB para la imagen de la VM NOCA; el bundle del modelo ocupa 86,4 MB.
- Se requiere Python 3.11+.
- Se menciona el setting `WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS=1` y `WEBKIT_DISABLE_DMABUF_RENDERER=1` dentro del contenedor, exclusivamente para que Epiphany (WebKitGTK 2.44+) renderice bajo TigerVNC en Podman rootless; es higiene de contenedor, no de producción.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de computer use con esta arquitectura (cabeza GAN pura sobre VLM congelado). Los modelos de referencia que suelen citarse en la tarea (por ejemplo, `aguvis-stage2`, `OS-Atlas-data` o `Hcompany/Holo-3.1-9B` como modelo base) aparecen en la model card únicamente como conjunto de datos o base congelada, sin datos de rendimiento comparables publicados.

## Limitaciones y advertencias

- Es una prueba de concepto de investigación (`wait-v6 @ step 40.000`) y el autor lo declara explícitamente no apto para producción.
- Licencia Apache-2.0 para el bundle; el uso del VLM base `Hcompany/Holo-3.1-9B` queda sujeto a la licencia de ese modelo, no detallada en la información disponible.
- No se han publicado resultados de benchmarks de precisión, tasas de éxito en tareas ni evaluación humana; solo latencias.
- El autor documenta "límites arquitectónicos y de dataset" sin especificarlos.
- Riesgo de alucinación y acciones erróneas sobre la UI: la política emite acciones sin verificación semántica, lo que puede producir clics destructivos o pérdida de datos si se ejecuta sobre entornos reales.
- Advertencia de seguridad explícita: ejecutar solo dentro de la VM aislada de NVIDIA NOCA (`scripts/launch_noca_vm.sh`), nunca contra un escritorio anfitrión ni sesiones con credenciales, cuentas o archivos personales.
- La variable `WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS=1` está limitada al contenedor; no debe trasladarse a ningún otro entorno.
- El VLM base está congelado y se usa sin `lm_head`; no puede generar texto libre ni respuestas naturales por sí mismo.
- No se documentan tipos de cuantización, idiomas ni longitud de contexto soportada.
- El número de descargas (24) y de likes (0) es muy bajo, por lo que hay poca validación independiente.
- El pipeline y la etiqueta de tarea del Hub figuran como "no disponibles".
- La model card menciona múltiples datasets de entrenamiento, pero no aclara la composición final ni el número de tokens efectivamente usados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/difflabai/unjev-poc
- Blog del autor: https://difflab.ai/news/unjev-federated-gan/
- Space de demo: https://huggingface.co/spaces/difflabai/unjev-poc-demo
- Repositorio de código: https://github.com/difflabai/unjev
- Dataset QKV de entrenamiento: https://huggingface.co/datasets/martyn/unjev-md-qkv-cache
- Modelo base congelado: https://huggingface.co/Hcompany/Holo-3.1-9B
- NVIDIA NOCA: https://github.com/NVIDIA/NOCA
- Datasets citados: https://huggingface.co/datasets/OS-Copilot/OS-Atlas-data, https://huggingface.co/datasets/Aria-UI/Aria-UI_Data, https://huggingface.co/datasets/yiye2023/GUIAct, https://huggingface.co/datasets/xlangai/aguvis-stage2, https://huggingface.co/datasets/OS-Copilot/ScreenSpot-v2, https://huggingface.co/datasets/Writer/omniact, https://huggingface.co/datasets/ServiceNow/ui-vision
- Contacto para patrocinio de cómputo: martyn@difflab.ai
