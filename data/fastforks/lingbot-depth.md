# fastforks/lingbot-depth

## Resumen

LingBot-Depth es un modelo de estimación de profundidad monocular y de completado de profundidad métrica (depth completion) desarrollado por Robbyant. A partir de una imagen RGB y, opcionalmente, un mapa de profundidad métrica incompleto o ruidoso (RGB-D), el modelo genera un mapa de profundidad denso y métrico. Se trata de una tarea relevante en robótica, conducción autónoma y reconstrucción 3D, donde los sensores de profundidad (LiDAR, estereoscopía, sensores de tiempo de vuelo) suelen producir mapas dispersos o con huecos que necesitan densificarse de forma fiable.

Arquitectura basada en un backbone DINOv2 ViT-L que atiende conjuntamente sobre tokens de imagen y de profundidad, combinado con el cuello convolucional de MoGe y cabezas específicas de profundidad y máscara. El repositorio `fastforks/lingbot-depth` no aloja pesos: actúa como tarjeta de modelo y orquestador que descarga los pesos originales de Robbyant y los verifica mediante SHA-256. Existen dos variantes: `lingbot-depth` (preentrenada) y `lingbot-depth-dc` (postentrenada para completado de profundidad).

El modelo es relevante por su licencia Apache-2.0 (uso comercial permitido), su capacidad para procesar resoluciones muy altas (probado hasta 3000x4000) y su soporte de múltiples backends de inferencia (`portable`, `kernels`, TensorRT), con aceleraciones de hasta 1,8x frente al código original. Está marcado como de nivel experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-L con atención conjunta imagen-profundidad, cuello convolucional de MoGe y cabezas de profundidad y máscara |
| Parámetros totales | no disponible (backbone ViT-L, aproximadamente 300 M en el backbone; total no confirmado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de cualquier H x W >= 1, parche ViT de 14) |
| Tipos de cuantización | fp16 (portable), fp32 (original), TensorRT fp16; no se documentan GGUF ni int8 |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `model.pt` (PyTorch); verificado por SHA-256 |
| Tarea | Estimación de profundidad monocular y completado de profundidad métrica (RGB-D) |
| Salidas | `depth` (mapa de profundidad o profundidad inversa) y `mask` |
| Tipos de profundidad (`kind`) | `metric` (metros), `scale_invariant`, `affine_invariant`, `affine_invariant_log`, `affine_invariant_inverse` |
| Backends | `portable`, `kernels` |
| Entrada | Una imagen RGB; opcionalmente intrínsecos de cámara K `[3,3]` |
| Nivel | experimental |

## Arquitectura y entrenamiento

El modelo emplea un transformer de visión DINOv2 ViT-L que procesa conjuntamente tokens de imagen y tokens de profundidad, permitiendo que la información de ambos modalidades se fusione mediante atención. Sobre el backbone se sitúa el cuello convolucional de MoGe y cabezas específicas que producen el mapa de profundidad y una máscara de validez. La entrada admite cualquier resolución H x W >= 1, redimensionándose o rellenándose internamente según el parche de 14 píxeles del ViT.

El entrenamiento se realizó sobre datos RGB-D reales y sintéticos a gran escala, empleando modelado de profundidad enmascarado (masked depth modelling), según el informe técnico del autor. No se documentan en la información disponible detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de visión). La variante `-dc` está postentrenada específicamente para completado de profundidad. Entre las innovaciones destacables figuran el soporte de intrínsecos de cámara para modelos métricos y la verificación de integridad de pesos mediante SHA-256 en el orquestador fastforks.

## Capacidades

- Estimación de profundidad monocular a partir de una sola imagen RGB.
- Completado de profundidad métrica (depth completion) a partir de RGB-D con mapas incompletos o ruidosos.
- Producción de mapas de profundidad métricos en metros (variantes `metric`).
- Producción de mapas de profundidad relativos (invariantes a escala o afinidad, incluida profundidad logarítmica e inversa).
- Generación de máscara de validez junto al mapa de profundidad.
- Procesamiento de resoluciones muy altas (probado hasta 3000x4000 píxeles).
- Uso opcional de intrínsecos de cámara (K `[3,3]`) para obtener metros correctos.
- Soporte de múltiples backends de inferencia: `portable`, `kernels` y TensorRT.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente de visión).

## Casos de uso

- Robótica móvil y manipulación: el modelo densifica mapas de profundidad dispersos de sensores LiDAR o de tiempo de vuelo para que el robot planifique trayectorias y evite obstáculos con mapas métricos completos.
- Conducción autónoma y ADAS: completado de profundidad a partir de cámaras y sensores RGB-D para percepción de distancias y detección de obstáculos en tiempo real, aprovechando la aceleración con kernels y TensorRT.
- Reconstrucción 3D y fotogrametría: generación de mapas de profundidad densos a partir de imágenes de alta resolución (hasta 3000x4000) para reconstruir escenas y modelos 3D.
- Realidad aumentada: estimación de profundidad por fotograma para oclusión correcta de objetos virtuales sobre la escena real, usando la variante métrica con intrínsecos de cámara.
- Inspección industrial y medición: medición de distancias métricas en entornos controlados donde se dispone de calibración de cámara y un mapa de profundidad parcial de referencia.
- Investigación en visión por computador: evaluación de técnicas de depth completion y estimación monocular sobre datasets públicos, con soporte de profundidad relativa y métrica.
- Preprocesado para pipelines de segmentación o detección: enriquecer imágenes RGB con información de profundidad para mejorar modelos downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (AbsRel, delta1, MMLU, HumanEval, etc.) con cifras concretas en la información disponible; la model card menciona protocolos de evaluación sobre datasets públicos (alineado de escala y desplazamiento por mínimos cuadrados, AbsRel y delta1) pero no incluye los valores numéricos.

Rendimiento de inferencia (RTX 5060 Ti 16 GB, sm_120, entrada 994x1482):

| Modelo | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|
| `lingbot-depth` | 297 | 280 | 161 | 1,8x | 1559 / 1872 | 1453 / 1590 |
| `lingbot-depth-dc` | 297 | 281 | 161 | 1,8x | 1559 / 1872 | 1453 / 1590 |

Otras métricas de rendimiento:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `lingbot-depth` | 4,81 | 1,38 | 1,36 | 1,38 | 0,53 | 0,33 |
| `lingbot-depth-dc` | 7,54 | 1,29 | 1,33 | 1,36 | 0,53 | 0,34 |

Con `torch.compile` y TensorRT (entrada 994x1482):

| Modelo | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Compilación en frío (s) | Construcción ONNX + engine (s) |
|---|---|---|---|---|---|---|
| `lingbot-depth` | 280 | 251 | 188 | 161 | 28,0 | 65,5 |
| `lingbot-depth-dc` | 281 | 252 | 188 | 161 | 32,4 | 67,3 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5-2,3 GiB de memoria pico en fp16 para entradas de 994x1482; probado con 1,7 GiB asignados y 2,1 GiB reservados a 3000x4000 en una RTX 5060 Ti de 16 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para resoluciones moderadas; RTX 5060 Ti 16 GB es la referencia de las pruebas publicadas; GPU de datacenter (A100, H100) no documentadas pero compatibles por tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 5060 Ti, etc.).
- Opciones de despliegue: backend `portable` (PyTorch fp16), backend `kernels` (kernels optimizados de fastforks), TensorRT fp16, `torch.compile`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput: 161 ms por imagen a 994x1482 con backend `kernels`; 280 ms con `portable`; 188 ms con TensorRT fp16. Carga del modelo en torno a 1,3 s con `portable` o `kernels`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Tipo de profundidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingBot-Depth (este) | ViT-L (no confirmado) | Cualquier H x W, probado hasta 3000x4000 | Métrica y relativa | Apache-2.0 | Hugging Face (pesos en Robbyant) |
| Depth Pro | no disponible | no disponible | Métrica | no disponible | Hugging Face |
| UniDepth v2 ViT-L/14 | ViT-L/14 | no disponible | Métrica con estimación de cámara | no disponible | Hugging Face |
| Metric3D ViT-Large | ViT-Large | no disponible | Métrica con intrínsecos | no disponible | Hugging Face |
| MoGe | no disponible | no disponible | Métrica con estimación de cámara | no disponible | Hugging Face |

Los datos de parámetros, contexto y licencia de los modelos comparables no se detallan en la información proporcionada; la comparación se limita a la categoría funcional (estimación de profundidad) y a las variantes mencionadas en la model card.

## Limitaciones y advertencias

- Modelo marcado como experimental; no recomendado para producción crítica sin validación adicional.
- Los modelos métricos que dependen de la longitud focal requieren pasar `intrinsics=K` para obtener metros correctos; sin ellos se asume una focal de 300 píxeles, lo que produce errores en cámaras reales.
- Los modelos relativos (`scale_invariant`, `affine_invariant`, etc.) no devuelven metros, sino profundidad con escala o desplazamiento desconocidos.
- No se documentan sesgos específicos, pero al ser un modelo de visión entrenado con datos RGB-D reales y sintéticos puede heredar sesgos de los datasets de entrenamiento (sesgo de dominio, condiciones de iluminación, tipos de escena).
- Riesgo de alucinación en regiones sin información de profundidad: el modelo puede generar profundidades plausibles pero incorrectas en zonas ocluidas o sin datos.
- Sin capacidades de lenguaje, tool calling ni agentes; no es un modelo multimodal general.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte que es un paquete de uso de investigación y recomienda revisar las cadenas de licencia originales antes de cualquier otro uso.
- El repositorio `fastforks/lingbot-depth` no aloja pesos; depende de la disponibilidad de los repositorios de Robbyant y de la verificación SHA-256.
- No se documentan cuantizaciones GGUF ni int8, lo que limita el despliegue en entornos con restricciones de memoria muy estrictas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/lingbot-depth
- Pesos variante preentrenada: https://huggingface.co/robbyant/lingbot-depth-pretrain-vitl-14-v0.5
- Pesos variante depth completion: https://huggingface.co/robbyant/lingbot-depth-postrain-dc-vitl14
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels de fastforks: https://huggingface.co/fastforks/kernels
- Código original de LingBot-Depth: https://github.com/robbyant/lingbot-depth
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Tarjeta de modelo en TOML: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/lingbot_depth/card.toml
- Licencia original: https://github.com/robbyant/lingbot-depth/blob/main/LICENSE
