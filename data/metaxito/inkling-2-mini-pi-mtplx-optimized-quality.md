# metaxito/Inkling-2-Mini-pi-MTPLX-Optimized-Quality

## Resumen

Inkling-2-Mini-pi-MTPLX-Optimized-Quality es un paquete de pesos optimizado para inferencia local en Apple Silicon, publicado por el usuario metaxito. No es un modelo entrenado desde cero: es el resultado de fusionar un LoRA de adaptación al agente `pi` sobre un pack de cuantización mixta (NVFP4/MXFP8 para expertos enrutados, BF16 para atención y embeddings) del modelo base `thinkingmachines/Inkling-2-Mini`. El objetivo es convertir un Mac con suficiente memoria en un agente local capaz de ejecutar tareas de código y automatización sin coste por token.

El modelo subyacente es un MoE con 26.388.646.440 parámetros totales, 24 capas, 128 expertos enrutados de los que se activan 8 por token, y una ventana de contexto nativa de 1.048.576 tokens. La innovación clave del pack es que la fusión del LoRA no rompe la predicción multi-token (MTP) del motor MTPLX, lo que permite decodificación especulativa con una tasa de aceptación del 59,6 % (frente al 60,2 % del modelo stock) y un rendimiento de 44 tok/s con MTP frente a 29,73 tok/s en modo autorregresivo.

Es relevante ahora porque demuestra que un MoE de 26B puede ejecutarse en un Mac mini M4 Pro con 64 GB a velocidades interactivas y con calidad comparable al modelo original en la nube (22,0 frente a 22,3 sobre 25 en el benchmark Benchito 1.3), a coste cero por inferencia. El pack ocupa unos 19 GB en disco y alcanzó un pico de 19,2 GB de RAM con prompts cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped MoE), 24 capas, 128 expertos enrutados (8 activos por token), torre de visión, sidecar MTP |
| Parametros totales | 26.388.646.440 |
| Parametros activos | 8 de 128 expertos enrutados por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens nativos; 65.536 configurados en los benchmarks |
| Tipos de cuantizacion | Mixta: expertos enrutados en NVFP4/MXFP8 (15,67 GB); 96 proyecciones de atención en BF16 (1,31 GB); embeddings y head en BF16 (1,86 GB); sidecar MTP en BF16 (606 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pack MTPLX para MLX en Apple Silicon) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con estructura de bucle: 24 capas, 128 expertos enrutados con 8 activos por token, más una torre de visión de 422 tensores y un sidecar de predicción multi-token (`mtp.safetensors`). El pack parte de `thinkingmachines/Inkling-2-Mini` y aplica encima un LoRA de `harness-hub/Inkling-2-Mini-pi-adapted-preview` con rango `r=32`, `lora_alpha=64` y escala 2,0 (53,5 MB), ajustado para el agente `pi`. La fusión se realiza añadiendo `(alpha / r) · B · A` en float32 y escribiendo con un único redondeo a BF16, afectando únicamente a las 96 proyecciones de atención; los expertos MoE, la torre de visión y el sidecar MTP permanecen byte-idénticos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La innovación técnica destacable es la preservación de la predicción multi-token (MTP) tras la fusión del LoRA: el motor MTPLX aplica decodificación especulativa con profundidad 3 (DSpark MTP depth 3), logrando 44,04 tok/s con MTP frente a 29,73 tok/s autorregresivo (1,48×), con una tasa de aceptación del 59,6 % tras la fusión.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (`--reasoning on`, `--reasoning-effort low`).
- Generación de código y tareas de programación agéntica.
- Visión: pipeline `image-text-to-text` con torre de visión dedicada.
- Tool calling y function calling, integrable con harnesses compatibles con la API de OpenAI.
- Ejecución de agentes multi-paso con herramientas reales, con guardas anti-bucle en el proxy `itopi_harness`.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Decodificación especulativa mediante predicción multi-token (MTP depth 3).
- Adaptación específica al agente `pi` (y a T3 Code mediante su proveedor `pi`).

## Casos de uso

- Agente de código local en Mac: el pack se sirve con `mtplx serve` y se conecta a `pi` o T3 Code mediante API compatible con OpenAI, permitiendo refactorizaciones y correcciones de código sin coste por token y con los datos en la máquina.
- Automatización de tareas en el escritorio: el LoRA `pi` y el proxy `itopi_harness` están diseñados para que el modelo ejecute herramientas reales (shell, edición de ficheros) con guardas contra llamadas repetidas, lo que encaja en flujos de automatización personal.
- Evaluación de agentes con herramientas: el benchmark Benchito 1.3 ejecuta 25 tareas en sandbox con tests ocultos y herramientas reales, por lo que el pack sirve como banco de pruebas reproducible de agentes locales.
- Asistente de análisis de imágenes y documentos: al soportar `image-text-to-text`, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales.
- Desarrollo asistido en CI/CD local: con contexto de hasta 65.536 tokens configurados en los benchmarks, puede analizar repositorios o logs extensos dentro de un pipeline previo al commit.
- Prototipado de agentes sin conexión: al ejecutarse completamente offline a coste cero, es adecuado para entornos con requisitos de privacidad o sin acceso a la nube.
- Investigación sobre decodificación especulativa: el pack permite medir el impacto real de MTP sobre un MoE cuantizado en Apple Silicon con scripts reproducibles.

## Benchmarks y rendimiento

Resultados publicados en la model card (Mac mini M4 Pro, 64 GB):

| Benchmark / métrica | Resultado |
|---|---|
| Benchito 1.3 (25 tareas de agente con herramientas, offline) | 22,0 / 25 |
| Inkling-2-Mini original sin cuantizar en la nube (referencia) | 22,3 / 25 |
| Throughput con MTP (`mtplx forge verify --stamp`) | 44,04 tok/s |
| Throughput autorregresivo | 29,73 tok/s |
| Mediana de 848 generaciones nocturnas de más de 200 tokens | 45,5 tok/s (rango 35,0–57,0) |
| Tasa de aceptación MTP (fusionado) | 59,6 % |
| Tasa de aceptación MTP (stock) | 60,2 % |
| Throughput en tareas de agente | ~36 tok/s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Disco: ~19 GB (18 GB de pesos + 606 MB de sidecar MTP).
- RAM: pico medido de 19,2 GB con prompts cortos; no se ha medido el pico con contexto completo de 64K o superior, por lo que conviene verificar el margen antes de ampliar `--context-window`.
- Hardware validado: Mac mini M4 Pro con 64 GB. Los tags indican compatibilidad con Apple Silicon M3, M4 y M5.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable; el pack está construido para MLX en Apple Silicon y no se documenta soporte CUDA.
- Despliegue: motor MTPLX (`mtplx serve`), con API compatible con OpenAI en `http://127.0.0.1:8080/v1`; harness `pi` o T3 Code como clientes. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 44 tok/s con MTP y ~36 tok/s en tareas de agente sobre M4 Pro; con `--reasoning-effort low` la evaluación de 20 tareas terminó un 26 % más rápido en tiempo de reloj que con razonamiento desactivado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-MTPLX-Optimized-Quality (este pack) | 26,4B totales (MoE, 8/128 activos) | 1.048.576 nativos; 65.536 en benchmarks | 22,0/25 en Benchito 1.3; 44 tok/s con MTP en M4 Pro | Apache 2.0 | Hugging Face, motor MTPLX |
| thinkingmachines/Inkling-2-Mini (base, BF16) | 26,4B totales (MoE) | 1.048.576 nativos | 22,3/25 en Benchito 1.3 (en la nube) | Apache 2.0 | Hugging Face |
| Youssofal/Inkling-2-Mini-MTPLX-Optimized-Quality (pack sin LoRA) | 26,4B totales (MoE) | 1.048.576 nativos | no disponible | Apache 2.0 | Hugging Face |
| harness-hub/Inkling-2-Mini-pi-adapted-preview (LoRA sin fusionar) | 26,4B totales (MoE) + adaptador de 53,5 MB | 1.048.576 nativos | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El pico de memoria con contexto completo de 64K o de 1M tokens no se ha medido; ampliar `--context-window` sin comprobar el margen de RAM puede provocar fallos por falta de memoria.
- El rendimiento está validado únicamente en un Mac mini M4 Pro con 64 GB; no hay datos publicados para M3, M5 ni otras configuraciones de memoria.
- El pack depende del motor MTPLX y de MLX; no es portable a CUDA ni a otros runtimes de inferencia documentados.
- La fusión del LoRA modifica las 96 proyecciones de atención; aunque la tasa de aceptación MTP apenas cambia (59,6 % frente a 60,2 %), cualquier ajuste adicional del adaptador requeriría repetir la fusión y revalidar.
- El LoRA está ajustado específicamente para el agente `pi`; su comportamiento con otros harnesses puede degradarse.
- No se especifican idiomas soportados, sesgos conocidos ni tasas de alucinación; al ser un derivado de un modelo base, hereda los riesgos de sesgo y alucinación de este, que no están documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes intermedios.
- El benchmark Benchito 1.3 es propio del autor (25 tareas, tests ocultos, tiempos límite de 180–240 s por tarea); no es directamente comparable con benchmarks académicos estándar.
- El proxy `itopi_harness` trunca salidas de herramientas de más de 4.000 caracteres, lo que puede perder información en tareas con salidas extensas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metaxito/Inkling-2-Mini-pi-MTPLX-Optimized-Quality
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pack MTPLX de origen: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Quality
- LoRA `pi` adaptado: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Motor MTPLX: https://mtplx.com
- Repositorio GitHub (scripts de fusión, benchmark y harness): https://github.com/metaxito/inkling-pi-mtplx
- Agente `pi`: https://github.com/badlogic/pi-mono
- Leaderboard Benchito 1.3: https://metaxito.com/bench/
- Sitio del autor: https://metaxito.com
- Perfil en X: https://x.com/metaxito
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
