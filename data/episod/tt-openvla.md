# episod/tt-openvla

## Resumen

tt-openvla es una implementación ("bring-up") del modelo vision-language-action OpenVLA-7B sobre hardware Tenstorrent, concretamente sobre una malla de dos chips Blackhole P300. OpenVLA resuelve el problema de traducir una imagen de cámara más una instrucción en lenguaje natural en una acción de efector final de 7 grados de libertad (dx, dy, dz, droll, dpitch, dyaw y apertura del gripper). Este port permite ejecutar la inferencia del modelo fuera de GPUs convencionales, usando la pila TT-Metal/TTNN de Tenstorrent.

El modelo base, openvla/openvla-7b, combina un backbone visual fusionado (DINOv2 ViT-L/14 con 4 tokens de registro y SigLIP ViT-So400M/14, ambos a 224 px), un proyector GELU de 3 capas que mapea 2176 dimensiones a la dimensión de LLaMA, y un LLaMA-2-7B de 32 capas que reutiliza la atención, RoPE y KV cache de `tt_transformers` de tt-metal. La acción se emite como tokens adicionales del vocabulario y se decodifica mediante un mapeo de bins.

Es relevante ahora porque demuestra la viabilidad de ejecutar modelos de robótica de 7B parámetros en aceleradores Tenstorrent, un paso hacia alternativas de hardware para inferencia de VLA. El estado es experimental: en 2 de 4 entradas de prueba los tokens de acción coinciden exactamente con la referencia de Hugging Face, y en las otras dos la mayor diferencia es de 0,045 por deriva numérica en bf16. No se ha ejecutado ninguna evaluación de éxito de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: DINOv2 ViT-L/14 (4 tokens de registro) + SigLIP ViT-So400M/14 a 224 px, proyector GELU de 3 capas (2176 → dim LLaMA), LLaMA-2-7B de 32 capas con RoPE y KV cache |
| Parametros totales | Aproximadamente 7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se carga sin convertir; precisión bf16 en la malla) |
| Idiomas soportados | No disponible |
| Licencia | Código del port MIT; código tt-metal vendorizado Apache-2.0; pesos MIT según upstream, pero el backbone LLaMA-2 deriva en Llama 2 Community License y AUP |
| Formato de pesos | Checkpoint original de openvla/openvla-7b (revisión 47a0ec7, unos 15 GB), sin convertir; bundle "thin" v6 de tt-model-manager (instalación pip/venv) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño de OpenVLA: dos torres visuales (DINOv2 ViT-L/14 con tokens de registro y SigLIP ViT-So400M/14) procesan la imagen de 224×224 px, sus características se concatenan y un proyector GELU de 3 capas las proyecta a la dimensión de LLaMA. El backbone lingüístico es LLaMA-2-7B de 32 capas, que en este port reutiliza los kernels de atención, RoPE y KV cache de `tt_transformers` de tt-metal. La salida de acción se genera como tokens extra del vocabulario (un prefill más seis pasos de decodificación para los 7 grados de libertad) y se decodifica mediante un mapeo de bins.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en la información proporcionada. El modelo base OpenVLA se preentrena sobre la mezcla de Open X-Embodiment según indica la propia model card; el port no reentrena pesos, sino que carga los tensores del checkpoint original sin convertir. La innovación técnica destacable es la implementación en TTNN sobre una malla tensor-parallel 1×2 de dos chips Blackhole P300 (un solo chip desborda la L1 en decodificación), con un bundle de instalación reproducible que fija `ttnn==0.77.0` y Python 3.12.

## Capacidades

- Predicción de acciones robóticas de 7 grados de libertad (dx, dy, dz, droll, dpitch, dyaw, gripper) a partir de una imagen RGB y una instrucción en lenguaje natural.
- Comprensión visual mediante el backbone fusionado DINOv2 + SigLIP.
- Interpretación de instrucciones en lenguaje natural para manipulación robótica.
- Desnormalización de acciones configurable por dataset (por defecto `bridge_orig`).
- Interfaz Gradio para exploración interactiva y endpoint REST `POST /act` para predicción de acciones offline o en simulación.
- Inferencia en hardware Tenstorrent Blackhole P300 (malla 1×2).
- No soporta API compatible con OpenAI ni generación de texto conversacional: la salida es un vector de acción continuo.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni modo de razonamiento extendido.

## Casos de uso

- Evaluación de bring-up en hardware Tenstorrent: comparar las acciones generadas por el port contra la referencia de GPU OpenVLA mediante `POST /act`, verificando la paridad numérica (2 de 4 entradas coinciden exactamente; diferencia máxima de 0,045 en las demás).
- Investigación en manipulación robótica: probar instrucciones e imágenes del conjunto Open X-Embodiment en el simulador o de forma offline antes de plantear un despliegue físico.
- Exploración interactiva de políticas VLA: usar la interfaz Gradio para subir imágenes, escribir instrucciones y observar la acción decodificada, los IDs de tokens de acción y la latencia medida.
- Benchmarking de aceleradores: medir latencia de inferencia VLA en Blackhole P300 (aproximadamente 0,33 s en llamadas en caliente tras la compilación inicial de kernels de 55 s) frente a alternativas en GPU.
- Prototipado de pipelines de robótica en simulación: integrar el endpoint `/act` en bucles de control simulados con límites de espacio de trabajo y parada de emergencia externos.
- Validación de portabilidad de modelos multimodales: estudiar cómo se descompone un VLA (dos torres visuales, proyector y LLM) en kernels TTNN y qué limitaciones de memoria L1 aparecen en decodificación.
- Docencia e investigación sobre VLA: analizar el mapeo de acciones a tokens de vocabulario y la decodificación por bins sin necesidad de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (éxito en simulación o robot real) en la información disponible. Los únicos datos de rendimiento son de paridad numérica y latencia del port:

| Metrica | Valor |
|---|---|
| Paridad exacta de tokens de acción con la referencia HF | 2 de 4 entradas de prueba |
| Diferencia máxima de acción en las otras 2 entradas | 0,045 (deriva numérica bf16) |
| Evaluación de éxito de tarea | No ejecutada |
| Model CI v0 | No ejecutado |
| Arranque hasta listo (pesos ya descargados) | 55 s (incluye construcción de la caché de tensores en disco) |
| Arranque hasta listo (sin pesos) | 6,5 min (descarga de 15 GB) |
| Primera llamada a `/act` en instalación nueva | 55 s (mayormente compilación de kernels) |
| Llamadas en caliente | Aproximadamente 0,33 s |

## Requisitos de hardware

- Hardware objetivo: placa Tenstorrent P300 con 2 chips Blackhole en malla tensor-parallel 1×2 (`MESH_DEVICE=P300`, fabric 1D). Un solo chip desborda la L1 durante la decodificación.
- No se documentan requisitos de VRAM para GPU; el port está diseñado para Tenstorrent, no para CUDA.
- El checkpoint pesa unos 15 GB y se descarga en tiempo de instalación o servicio desde `openvla/openvla-7b` en la revisión fijada `47a0ec7`.
- Despliegue mediante la CLI `tt` (`tt model pull`, `tt serve`) o directamente con `tt-model` (`tt-model pull --with-weights`, `tt-model serve`); instalación en venv hermético con Python 3.12 y `ttnn==0.77.0`.
- Servidor uvicorn en el puerto 20000 (o el siguiente libre), con interfaz Gradio en `/` y REST en `/act`.
- Concurrencia limitada a una predicción simultánea: las peticiones a `/act` y a la UI comparten un lock y se encolan.
- No se dispone de datos de throughput más allá de la latencia en caliente de aproximadamente 0,33 s por predicción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Estado |
|---|---|---|---|---|---|
| tt-openvla (este) | Aproximadamente 7B | No disponible | 2 chips Blackhole P300 | Llama 2 Community License (pesos), port MIT | Experimental, sin evaluación de tarea |
| openvla/openvla-7b | Aproximadamente 7B | No disponible | GPU (referencia) | MIT en pesos, backbone Llama 2 | Modelo base publicado |
| Alternativas VLA de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación se limita al modelo base, ya que la información proporcionada no incluye datos de otros VLA comparables ni sus especificaciones.

## Limitaciones y advertencias

- Estado experimental: no se ha ejecutado ninguna evaluación de éxito de tarea en robot ni en simulador.
- Las acciones no son idénticas bit a bit a la referencia: en 2 de 4 entradas la diferencia máxima llega a 0,045 por deriva numérica en bf16.
- No debe usarse para pilotar un robot físico sin una capa de seguridad independiente (límites de espacio de trabajo, límites de velocidad y fuerza, parada de emergencia y supervisor humano).
- No generaliza zero-shot a morfologías o escenas fuera de la mezcla de preentrenamiento de Open X-Embodiment; se recomienda fine-tuning.
- La Llama 2 Acceptable Use Policy prohíbe usos como la operación de infraestructura crítica, tecnologías de transporte o maquinaria pesada, y cualquier actividad con riesgo de muerte o daño corporal.
- Uso prohibido en entornos críticos de seguridad, médicos o sin supervisión.
- No es una API compatible con OpenAI; no hay endpoint de chat completions.
- Concurrencia de una sola predicción; las peticiones concurrentes se encolan.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- Idiomas soportados: no disponible.
- Restricciones de licencia: el backbone LLaMA-2 impone la Llama 2 Community License y su AUP sobre los pesos derivados, lo que condiciona el uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/episod/tt-openvla
- Modelo base: https://huggingface.co/openvla/openvla-7b
- Repositorio del port: https://github.com/tsingletaryTT/tt-openvla
- Repositorio de OpenVLA: https://github.com/openvla/openvla
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Licencia Llama 2: https://github.com/meta-llama/llama/blob/main/LICENSE
- Política de uso aceptable de Llama 2: https://github.com/meta-llama/llama/blob/main/USE_POLICY.md
