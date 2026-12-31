# ghua8088/Control-d1-2B-GGUF

## Resumen

Control (`d1-2B` Stage 2 `Q4_K_M`) es un ajuste fino QLoRA de 4 bits de LiquidAI/d1-2B, un modelo de la familia LFM3-VL-2B con arquitectura de decisión "System-One", orientado a grounding de interfaces de escritorio y clasificación de acciones en un único pase hacia adelante. Lo publica el usuario ghua8088 en Hugging Face y está pensado para automatización local de escritorio.

El modelo no genera texto ni coordenadas token a token: en lugar de ello devuelve, en un forward pass y con cero tokens generados, un objeto con `found`, `box` (coordenadas en milésimas) y `action` (click, double_click, right_click, type, scroll o noop). Esto reduce la latencia y evita que un pequeño LLM planificador tenga que parsear árboles UIA o DOM ruidosos.

Es relevante porque permite ejecutar un agente de computer-use en hardware modesto (la evaluación se hizo en una RTX 3050 Laptop de 4 GB) y porque el formato GGUF es compatible con `llama-server` de llama.cpp mediante el endpoint `/v1/systemone`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL-2B System-One decision architecture (multimodal vision-language con set-attention `d1`); base LiquidAI/d1-2B |
| Parametros totales | no disponible (el autor indica que el recuento de parámetros no está verificado; no se infiere del nombre del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 4096` y `-b 2048 -ub 2048` para encajar los 768 tokens visuales |
| Tipos de cuantizacion | Q4_K_M (modelo principal, 1.05 GB) y F16 para el proyector multimodal (379 MB); el ajuste se hizo en NF4 QLoRA |
| Idiomas soportados | no disponibles |
| Licencia | lfm1.0 (etiquetada como `other` en los metadatos) |
| Formato de pesos | GGUF (`d1-2b-stage2-Q4_K_M.gguf`, `d1-2b-mmproj-f16.gguf`); adaptador PEFT QLoRA en `adapter/`; el repo también incluye safetensors |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-2B, una arquitectura multimodal de visión-lenguaje con un mecanismo de atención de conjunto (`d1` set-attention) que permite responder consultas estructuradas (`box`, `boxes`, `choice`, `noul`) sin decodificación autoregresiva. Sobre esa base se aplicó un ajuste QLoRA de 4 bits en NF4 con el ViT y el proyector multimodal congelados, usando rango `r=16` y `alpha=32`.

El entrenamiento se dividió en dos etapas. La Stage 1 usó `agentsea/wave-ui-25k` con 425 filas de entrenamiento y 75 de validación, `lr=1e-4` y 2 épocas. La Stage 2 combinó `showlab/ShowUI-desktop` (1.000 filas) con un replay de `agentsea/wave-ui-25k` (500 filas) a `lr=5e-5`, con un límite de píxeles de 1280×720 durante el entrenamiento. En total, 1.925 filas de entrenamiento entre ambas etapas. El conjunto `rootsautomation/ScreenSpot` se emplea como benchmark de evaluación held-out (`n=200`).

## Capacidades

- Grounding de elementos de interfaz de escritorio: devuelve la caja delimitadora del elemento objetivo en milésimas (top/bottom/left/right).
- Clasificación de acciones de ratón y teclado: click, double_click, right_click, type, scroll y noop.
- Indicador de presencia (`found`) para saber si el objetivo existe en la pantalla.
- Inferencia en un único forward pass con cero tokens generados, lo que reduce latencia frente a enfoques de generación token a token.
- Entrada multimodal: imagen de pantalla (JPEG/PNG en base64) más instrucciones en lenguaje natural.
- Integración con `llama-server` de llama.cpp mediante el endpoint `/v1/systemone` con consultas de tipo `box` y `choice`.
- Compatibilidad con PyTorch a través de LiquidAI/d1-2B y el adaptador PEFT incluido.
- No se documentan capacidades de generación de texto libre, razonamiento general, código ni matemáticas; el modelo está especializado en decisión de UI.

## Casos de uso

- Automatización de escritorio local: un planificador en lenguaje natural ("pulsa Play Coach") delega en Control la localización del elemento y la acción a ejecutar, devolviendo caja y acción en un solo pase; encaja en equipos con GPU de 4 GB.
- Agentes computer-use en producción: el bajo coste por decisión (p50 de 557 ms para dos llamadas en una RTX 3050 Laptop) permite bucles de interacción rápidos sin saturar la GPU.
- Testing de interfaces gráficas: dado un conjunto de capturas, Control localiza botones y controles para validar que existen y son clicables, útil en pipelines de QA visual.
- RPA ligera: sustituye selectores frágiles de UIA/DOM por grounding visual, lo que simplifica la automatización de aplicaciones de escritorio que cambian de layout.
- Asistentes de accesibilidad: localizar controles a partir de descripciones en lenguaje natural para señalar al usuario dónde pulsar en pantalla.
- Automatización de flujos de formularios: combinar la clasificación `type` con la caja devuelta para enfocar un campo y escribir texto en una sola decisión.
- Evaluación de modelos de grounding: el repo incluye el adaptador y los GGUF para reproducir los resultados sobre ScreenSpot en un entorno controlado.

## Benchmarks y rendimiento

Evaluación sobre `rootsautomation/ScreenSpot`, split de test held-out con `n=200`, en formato GGUF mediante `llama-server /v1/systemone` sobre una RTX 3050 Laptop de 4 GB. Según la model card, `action_acc = 1.0000` corresponde a 200/200 aciertos de tipo de acción y `click_in_box = 0.9100` a 182/200.

| Modelo | Tamano (MB) | action_acc | found_acc | click_in_box | mean_iou | IoU@0.5 | center_dist | small click_in_box | small center_dist | p50 (2 llamadas, ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| d1-2b-base-Q8_0 | 1760.7 | 0.8300 | 0.7600 | 0.7900 | 0.5190 | 0.5950 | 0.2009 | 0.7273 | 0.2335 | 610.4 |
| Stage 1 (d1-2b-merged-Q4_K_M) | 1048.7 | 0.9550 | 0.9450 | 0.8950 | 0.6113 | 0.7100 | 0.0487 | 0.8636 | 0.0473 | 540.5 |
| Stage 2 (d1-2b-stage2-Q4_K_M) | 1048.7 | 1.0000 | 0.9750 | 0.9100 | 0.6418 | 0.7450 | 0.0381 | 0.8788 | 0.0346 | 557.0 |

## Requisitos de hardware

- VRAM estimada: el modelo principal en Q4_K_M ocupa 1.05 GB y el proyector multimodal F16 379 MB, lo que suma aproximadamente 1.4 GB de pesos; con el contexto y los 768 tokens visuales el consumo real es mayor, pero la evaluación se realizó en una GPU de 4 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM, como la RTX 3050 Laptop usada en la evaluación; en GPUs de gama superior (RTX 4090, A100, H100) el modelo queda sobradamente dimensionado y el cuello de botella pasa a ser la latencia del servidor.
- Cabe en GPU consumer: sí, en tarjetas de 4 GB o más.
- Opciones de despliegue: `llama.cpp` (upstream `ggml-org/llama.cpp` o el fork `Ghua8088/llama.cpp` con soporte completo de `box`, `boxes`, `choice` y `noul`), `llama-server` con el endpoint `/v1/systemone`, y PyTorch con LiquidAI/d1-2B más el adaptador PEFT.
- Latencia y throughput: p50 de 557 ms para dos llamadas en una RTX 3050 Laptop de 4 GB; no se publican cifras de throughput en tokens por segundo (no aplica, al no generar tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ScreenSpot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Control d1-2B Stage 2 Q4_K_M | no disponible | no disponible (ejemplo con 4096) | click_in_box 0.9100, mean_iou 0.6418, p50 557 ms | lfm1.0 | Hugging Face (GGUF + adaptador) |
| LiquidAI/d1-2B base (Q8_0) | no disponible | no disponible | click_in_box 0.7900, mean_iou 0.5190, p50 610.4 ms | lfm1.0 | Hugging Face |
| Stage 1 d1-2B merged Q4_K_M | no disponible | no disponible | click_in_box 0.8950, mean_iou 0.6113, p50 540.5 ms | lfm1.0 | Hugging Face (repo del autor) |

No se dispone en la información proporcionada de comparativas con otros modelos de grounding de UI (por ejemplo, ShowUI o ScreenSpot-Specialized), por lo que no se incluyen cifras de terceros.

## Limitaciones y advertencias

- El recuento de parámetros indicado en los metadatos está sin verificar; no debe inferirse tamaño de pesos ni VRAM a partir del nombre del repo.
- El modelo está especializado exclusivamente en grounding de UI y clasificación de acciones; no es un LLM general y no se documentan capacidades de generación de texto libre, código o matemáticas.
- La evaluación se limita a ScreenSpot (`n=200`) en un único entorno; el rendimiento en otras resoluciones, temas oscuros, aplicaciones nativas o pantallas de alta densidad de píxeles no está documentado.
- El límite de 1280×720 durante el entrenamiento puede degradar la precisión en capturas de mayor resolución si no se reescalan adecuadamente.
- Riesgo de alucinación de cajas: cuando `found` es falso o el objetivo no existe, el modelo puede devolver una caja plausible pero incorrecta; conviene validar el resultado con el indicador `found` y con umbrales de IoU.
- La licencia lfm1.0 (`other`) impone condiciones que deben revisarse antes de uso comercial; no se detallan en la información disponible.
- No se documentan idiomas soportados ni sesgos conocidos; las instrucciones de ejemplo están en inglés.
- El endpoint `/v1/systemone` requiere una versión de llama.cpp que soporte `lfm3-d1`; en versiones sin ese soporte el modelo no puede consultarse con el formato de decisión.
- La ventana de contexto efectiva no está documentada; el ejemplo de despliegue usa `-c 4096` y `-b 2048 -ub 2048` para encajar los 768 tokens visuales, lo que sugiere que contextos mayores pueden requerir ajustes.

## Enlaces

- Hugging Face: https://huggingface.co/ghua8088/Control-d1-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Licencia LFM1.0: https://huggingface.co/LiquidAI/d1-2B/blob/main/LICENSE
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
- Fork con soporte `lfm3-d1`: https://github.com/Ghua8088/llama.cpp
- Dataset `agentsea/wave-ui-25k`: https://huggingface.co/datasets/agentsea/wave-ui-25k
- Dataset `showlab/ShowUI-desktop`: https://huggingface.co/datasets/showlab/ShowUI-desktop
- Dataset `rootsautomation/ScreenSpot`: https://huggingface.co/datasets/rootsautomation/ScreenSpot
