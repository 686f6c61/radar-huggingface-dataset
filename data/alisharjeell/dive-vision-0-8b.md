# alisharjeell/dive-vision-0.8b

## Resumen

Dive-Vision-0.8B v2.5 es un modelo vision-lenguaje multimodal de 853 millones de parámetros (0,8 B) desarrollado por alisharjeell para computer-use y grounding de interfaces gráficas (GUI). Está construido sobre OmniJev/OneJev-0.8B (a su vez derivado de Qwen/Qwen3.5-0.8B) y se distribuye con licencia Apache-2.0 en Hugging Face.

El modelo resuelve un problema muy concreto: sustituir cinco componentes independientes de un agente de escritorio (reflejo DOM, localizador de píxeles, controlador de movimiento de dos fotogramas, juez de voz/visual y observador continuo de pantalla) por un único modelo local de 620 MiB en GGUF que corre completamente offline en CPU de portátil y GPU integradas (Vulkan/Metal). Su entrenamiento se realizó con fine-tuning completo en BF16 sobre NVIDIA A100, con el codificador visual descongelado.

Es relevante ahora porque los agentes de escritorio en tiempo real exigen latencia baja y ejecución local: un modelo de menos de mil millones de parámetros que alcanza un 90,67 % de acierto zero-shot en ScreenSpot (desktop + web) sin salir del dispositivo es una alternativa práctica frente a modelos VLM mucho más grandes servidos por API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (familia Qwen3.5, tipo `qwen3_5`), con codificador visual y `temporal_patch_size=2` |
| Parametros totales | 852.985.920 (0,8 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (pack de 620 MiB con `mmproj` fine-tuned y gramática GBNF); pesos BF16 en safetensors |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal) y GGUF (repo `dive-vision-0.8b-gguf`) |

## Arquitectura y entrenamiento

Se trata de un modelo de la familia Qwen3.5 de 0,8 B de parámetros con torre visual, adaptado a tareas de grounding visual y reflejo de interfaz. La model card indica que v2.5 incorpora `temporal_patch_size=2` para el modo de flujo de movimiento de dos fotogramas, un límite de resolución visual de 896 px (hasta 768 tokens de visión) y recortes foveados nativos de 448×448 px en proporción 1:1.

El entrenamiento se hizo con fine-tuning de parámetros completos en BF16 sobre NVIDIA A100, con el codificador visual descongelado a una tasa de aprendizaje de 0,35×. Esto supone un salto respecto a v1, que usaba LoRA (r=32) en FP16 sobre T4 con el ViT congelado. Los conjuntos de datos declarados son `osunlp/Mind2Web`, `agentsea/wave-ui`, `showlab/ShowUI-desktop`, `OS-Copilot/OS-Atlas-data` y `rootsautomation/ScreenSpot`. No se especifican el número de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Grounding de elementos GUI zero-shot sobre pantallas de escritorio y web, con salida de caja delimitadora y métricas de error L2.
- Reflexión sobre árboles de accesibilidad (UIA/AT-SPI DOM) sin imagen, en formato de una línea y sin modo de razonamiento ("zero-think single-line RIL").
- Observación continua de escena ("Live Eyes") en una sola línea para el modo observador.
- Control de movimiento y juegos con flujo de dos fotogramas (DXGI).
- Recorte foveado 1:1 de 448×448 px como etapa de zoom de segunda pasada.
- Juicio de voz y de bloqueo visual (modo "OneJev Voice + Visual Judge").
- Soporte de gramática GBNF para restringir la salida en modo DOM.
- Capacidades conversacionales y multimodales de imagen-texto a texto (pipeline `image-text-to-text`).
- Solo inglés.

## Casos de uso

- Agente de escritorio en tiempo real: el modelo sustituye al conjunto de cinco componentes de BUA Dive, ejecutando reflejos DOM y localización visual en el propio dispositivo con un GGUF de 620 MiB.
- Automatización de tareas repetitivas de escritorio: localización de botones y campos mediante grounding zero-shot (90,67 % de acierto en ScreenSpot) para ejecutar clics y formularios sin API en la nube.
- Control de juegos y flujos con movimiento: el modo de dos fotogramas (`temporal_patch_size=2`) permite decidir acciones a partir de cambios entre fotogramas consecutivos con un 85,62 % de acierto declarado.
- Asistente de accesibilidad para entornos Windows/Linux: uso del reflejo DOM (UIA/AT-SPI) sin imagen para interpretar la jerarquía de accesibilidad y sugerir la siguiente acción.
- Monitorización continua de pantalla: el modo observador "Live Eyes" describe el estado de la pantalla en una línea con un 92,50 % de acierto, útil para alertas y seguimiento de flujos largos.
- Verificación visual en pipelines de QA: el juez visual de voz/bloqueo (100 % declarado sobre el conjunto held-out) puede filtrar respuestas o bloqueos antes de continuar un flujo automatizado.
- Prototipado offline en portátil: al correr en CPU y GPU integradas con Vulkan/Metal, permite desarrollar agentes de computer-use sin GPU dedicada ni conexión.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente) según el model-index de la model card. Conjunto "BUA Dive v2.5 Held-Out Evaluation Suite", n=160 por modo salvo indicación.

| Benchmark / modo | n | Precision principal | BBox estricta | Error L2 medio |
|---|---:|---:|---:|---:|
| ScreenSpot Desktop + Web (zero-shot, etapa 1) | 150 | 90,67 % | 84,00 % | 0,0654 |
| ScreenSpot Desktop + Web (zero-shot, etapa 2 foveada) | 150 | 87,33 % | 82,67 % | 0,0753 |
| Juez de voz y bloqueo visual (`onejev`) | 160 | 100,00 % | — | — |
| Reflejo DOM UIA/AT-SPI (`dom_ril`) | 160 | 96,25 % | — | — |
| Observador de escena continuo (`live_eyes`) | 160 | 92,50 % | — | — |
| Flujo de movimiento de dos fotogramas (`stream_ril`) | 160 | 85,62 % | — | — |
| Recorte foveado 448×448 (`vision_ril_crop`) | 160 | 75,62 % | 74,38 % | 0,0902 |
| Grounding multifuente a marco completo 896 px (`vision_ril`) | 160 | 63,75 % | 58,13 % | 0,1439 |

La model card también reporta una validación dura sin redimensionar de dos etapas (`foveated_2stage_val`, n=120) con 54,17 % en la etapa 1 pasando a 53,33 % en la etapa 2; el dato de BBox estricta aparece truncado en la información disponible.

## Requisitos de hardware

- El pack cuantizado GGUF + `mmproj` ocupa 620 MiB, por lo que la inferencia es viable en CPU de portátil y GPU integradas con Vulkan o Metal.
- Los pesos BF16 del repositorio ocupan 3,4 GB, lo que permite cargarlos en GPU consumer de gama media (por ejemplo, 8 GB de VRAM) sin cuantizar.
- No se especifican GPU recomendadas por el autor; el entrenamiento se hizo sobre NVIDIA A100.
- El despliegue previsto es local vía GGUF (llama.cpp y motores compatibles); el repositorio también es compatible con `transformers` (safetensors).
- No se publican cifras de latencia ni throughput.
- El autor describe el modelo como "ultra-fast" y de ejecución completamente offline, sin cuantificar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Dive-Vision-0.8B v2.5 | 853 M | no disponible | VLM de grounding GUI y computer-use | Apache-2.0 | 90,67 % en ScreenSpot zero-shot (dato del autor) |
| OmniJev/OneJev-0.8B | 0,8 B | no disponible | Modelo base multimodal | Apache-2.0 | Antecesor directo; Dive-Vision es fine-tuning completo |
| Qwen/Qwen3.5-0.8B | 0,8 B | no disponible | LLM base de la familia Qwen3.5 | Apache-2.0 | Antecesor del que deriva OneJev |
| Otros VLM de grounding GUI | no disponible | no disponible | grounding de interfaz | no disponible | No se dispone de datos comparativos verificados en la información |

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe declarado.
- Los benchmarks son autoinformados (`verified: false` en el model-index) y evaluados con parsers propios sobre conjuntos held-out del propio autor; no hay verificación independiente.
- El rendimiento cae de forma marcada en escenarios duros: 63,75 % en grounding de marco completo 896 px y 54,17 % → 53,33 % en la validación dura sin redimensionar de dos etapas.
- La longitud de contexto no está publicada, lo que dificulta planificar conversaciones o flujos de larga duración.
- Es un modelo especializado en computer-use; su rendimiento en tareas generales de razonamiento, código o matemáticas no está documentado.
- No se especifican sesgos conocidos ni tasas de alucinación.
- El modo DOM requiere gramática GBNF para alcanzar el 100 % de sintaxis válida según el autor (98,12 % en bruto).
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia de los conjuntos de datos de entrenamiento (Mind2Web, WaveUI, ShowUI-desktop, OS-Atlas, ScreenSpot) antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alisharjeell/dive-vision-0.8b
- Pesos BF16 (alias del autor): https://huggingface.co/AliSharjeell/Dive-Vision-0.8B
- Pack GGUF + mmproj + GBNF: https://huggingface.co/alisharjeell/dive-vision-0.8b-gguf
- Código de entrenamiento y exportación: https://github.com/AliSharjeell/BUADive/tree/main/training/dive_vision
- Proyecto BUA Dive: https://github.com/AliSharjeell/BUADive
- Modelo base OneJev: https://huggingface.co/OmniJev/OneJev-0.8B
- Modelo base Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Métricas de visión: https://huggingface.co/AliSharjeell/Dive-Vision-0.8B/blob/main/vision_metrics.json
- Datasets citados: https://huggingface.co/datasets/osunlp/Mind2Web, https://huggingface.co/datasets/agentsea/wave-ui, https://huggingface.co/datasets/showlab/ShowUI-desktop, https://huggingface.co/datasets/OS-Copilot/OS-Atlas-data, https://huggingface.co/datasets/rootsautomation/ScreenSpot
