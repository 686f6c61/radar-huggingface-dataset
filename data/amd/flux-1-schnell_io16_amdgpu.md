# amd/FLUX.1-schnell_io16_amdgpu

## Resumen

FLUX.1-schnell_io16_amdgpu es una conversión a ONNX del modelo de generación de imágenes FLUX.1-schnell de Black Forest Labs, optimizada por AMD para su ejecución en GPUs Radeon y aceleradores AMD. El modelo original es un transformer de flujo (flow matching) de tipo rectified flow para text-to-image, destilado para generar imágenes de alta calidad en solo 4 pasos de inferencia, lo que lo hace especialmente adecuado para despliegue en hardware de consumo. Esta variante mantiene la licencia Apache 2.0 del original y añade una ruta de cuantización FP8 (W8A8) pensada para las unidades matriciales FP8 de las GPUs Radeon de arquitectura gfx12.

El repositorio incluye los pesos del transformer en dos formatos: FP16 (23,8 GB) y FP8 E4M3 con escala por tensor (15,2 GB), además de los text encoders, el VAE, los tokenizadores y el scheduler compartidos. La interfaz `_io16` indica que la entrada y la salida del grafo ONNX son fp16, con operaciones internas en fp16, lo que simplifica la integración en runtimes que no soportan fp32 nativo en toda la cadena.

La relevancia de esta ficha radica en que es una de las pocas distribuciones oficiales de FLUX.1-schnell en formato ONNX con optimización específica para AMD, lo que permite ejecutar un modelo de difusión de última generación en GPUs Radeon sin depender de CUDA. El tamaño del repositorio (74,5 GB) refleja que incluye todos los componentes del pipeline en varios formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión con flow matching (rectified flow), basado en FLUX.1-schnell |
| Parametros totales | no disponible (el modelo base FLUX.1-schnell tiene 12B, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; la longitud de prompt no se especifica) |
| Tipos de cuantizacion | FP16 (transformer completo) y FP8 E4M3 con escala por tensor (W8A8) |
| Idiomas soportados | no disponible (los prompts se procesan mediante el text encoder del modelo base; no se detalla cobertura linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx), con variante FP8 en transformer/fp8-w8a8/ |

## Arquitectura y entrenamiento

El modelo es una conversión ONNX del FLUX.1-schnell original, que emplea una arquitectura de transformer de difusión con formulación de flow matching (rectified flow). FLUX.1-schnell es la variante destilada del modelo FLUX.1, entrenada para producir imágenes en 4 pasos de inferencia con guidance scale 1.0 y scheduler FlowMatchEulerDiscrete. Esta conversión no reentrena el modelo: preserva los pesos del original y los reorganiza en grafos ONNX con interfaz fp16.

La innovación técnica principal de esta variante es la cuantización FP8 del transformer: 418 pesos matriciales (MatMul/Gemm) se almacenan como `float8e4m3fn` con una escala fp16 por tensor calculada como `absmax / 448`, seguida de un nodo `DequantizeLinear`. Los 89 pesos matriciales sensibles (embeddings de tiempo y texto, y las capas de modulación `norm*.linear`) permanecen en FP16. En runtimes sin soporte nativo de FP8, los nodos de dequantización se ejecutan y el cálculo se realiza en fp16 (cuantización solo de pesos). En GPUs AMD Radeon con núcleos matriciales FP8 (gfx12), AMICA fusiona la dequantización en un GEMM FP8 x FP8 con escalado dinámico de activaciones por token (W8A8). No se proporcionan datos sobre el dataset de entrenamiento original ni sobre el proceso de destilación en la información disponible.

## Capacidades

- Generación de imágenes text-to-image de alta resolución (hasta 1024x1024 en los ejemplos proporcionados).
- Inferencia en 4 pasos con guidance scale 1.0, gracias a la destilación del modelo original.
- Ejecución en GPUs AMD Radeon mediante ONNX Runtime y la aplicación Amuse GUI.
- Aceleración con núcleos matriciales FP8 en GPUs Radeon de arquitectura gfx12 (W8A8 con escalado dinámico por token).
- Compatibilidad con el pipeline de diffusers y con la librería OnnxStack (C#).
- Soporte de scheduler FlowMatchEulerDiscrete.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking (no aplica a un modelo de difusión).

## Casos de uso

- Generación de imágenes en estaciones de trabajo con GPU Radeon: el modelo permite crear imágenes fotorrealistas en 4 pasos usando la variante FP8, que en una Radeon AI PRO R9700 a 1024x1024 tarda 2918 ms frente a 3938 ms en FP16, lo que lo hace viable para iteración interactiva.
- Prototipado rápido de conceptos visuales: con 4 pasos de inferencia y guidance 1.0, un equipo de diseño puede generar decenas de variaciones por minuto en hardware de consumo sin necesidad de GPUs de datacenter.
- Integración en aplicaciones de escritorio: la aplicación Amuse GUI y la librería OnnxStack permiten incorporar generación de imágenes en apps nativas de Windows con GPUs AMD, usando el modelo `_io32` para Amuse.
- Pipelines de generación por lotes en servidores con aceleradores AMD: la variante FP8 reduce el peso del transformer de 23,8 GB a 15,2 GB, lo que disminuye los requisitos de VRAM y permite mayor concurrencia por GPU.
- Investigación en cuantización de modelos de difusión: el repositorio documenta la receta exacta (418 pesos FP8, 89 en FP16, escala absmax/448) y métricas de calidad (SSIM medio 0,87 sobre 5 semillas), lo que sirve como referencia para experimentos de cuantización W8A8.
- Generación de imágenes en entornos con restricciones de licencia: al ser Apache 2.0, puede integrarse en productos comerciales sin las restricciones de la licencia no comercial de otras variantes de FLUX.
- Evaluación comparativa de backends ONNX frente a PyTorch: permite medir latencia y calidad de la conversión ONNX en hardware AMD frente a la implementación original en diffusers.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los de latencia y calidad de la variante FP8 frente a FP16 en una Radeon AI PRO R9700:

| Metrica | FP16 | FP8 W8A8 |
|---|---|---|
| Latencia (1024x1024, 4 pasos, Radeon AI PRO R9700) | 3938 ms | 2918 ms |
| SSIM frente a FP16 (5 semillas, 1024x1024) | referencia | media 0,87 (mín. 0,81) |

No se han publicado resultados de benchmarks estándar (FID, CLIP score, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el transformer FP16 ocupa 23,8 GB en disco; el FP8 ocupa 15,2 GB. A esto hay que sumar los text encoders, el VAE y el scheduler, por lo que se recomienda al menos 24 GB de VRAM para FP16 y alrededor de 16 GB para FP8, aunque no se proporciona una cifra oficial de VRAM total en inferencia.
- GPU recomendadas: AMD Radeon AI PRO R9700 (con núcleos matriciales FP8, gfx12) para la ruta W8A8; otras GPUs Radeon con soporte ONNX Runtime para la ruta FP16.
- Cabe en GPU de consumo: sí, en GPUs AMD Radeon de gama alta con suficiente VRAM; no se documenta compatibilidad con GPUs NVIDIA en esta conversión (el modelo está optimizado para AMD).
- Opciones de despliegue: ONNX Runtime, aplicación Amuse GUI (usando el modelo `_io32`), librería OnnxStack (C#), y el pipeline de diffusers para la carga del modelo.
- Latencia y throughput: 2918 ms por imagen en FP8 y 3938 ms en FP16 a 1024x1024 con 4 pasos en Radeon AI PRO R9700; no se proporcionan datos de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.1-schnell_io16_amdgpu (este) | no disponible (base 12B) | no aplica | ONNX (FP16/FP8) | Apache 2.0 | Hugging Face (amd) |
| FLUX.1-schnell (original) | 12B (dato no confirmado en la información) | no aplica | safetensors | Apache 2.0 | Hugging Face (black-forest-labs) |
| FLUX.1-dev | no disponible | no aplica | safetensors | no comercial | Hugging Face (black-forest-labs) |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada. La comparativa se limita a parámetros, formato y licencia; el rendimiento relativo no está documentado.

## Limitaciones y advertencias

- La cuantización FP8 puede alterar la composición de la imagen respecto a FP16: el SSIM medio es 0,87 (mínimo 0,81), lo que indica diferencias perceptibles en algunas semillas, aunque la adherencia al prompt se preserva según el autor.
- Los runtimes sin soporte nativo de FP8 ejecutan los nodos de dequantización y calculan en fp16, por lo que la ganancia de velocidad solo se obtiene en GPUs con núcleos matriciales FP8 (gfx12).
- El modelo está optimizado para hardware AMD; no se documenta su funcionamiento en GPUs NVIDIA ni en CPU.
- No se especifican los idiomas soportados por el text encoder; la cobertura multilingüe del prompt no está garantizada.
- Riesgo de alucinación visual y de artefactos propios de los modelos de difusión, especialmente en composiciones complejas o prompts ambiguos.
- Aunque la licencia es Apache 2.0, el modelo base FLUX.1-schnell tiene sus propios términos; conviene revisar la licencia del original antes de uso comercial.
- El tamaño del repositorio (74,5 GB) implica requisitos de almacenamiento considerables y tiempos de descarga elevados.
- No se proporcionan datos sobre sesgos del modelo original ni sobre el dataset de entrenamiento, por lo que no es posible evaluar sesgos específicos.

## Enlaces

- Hugging Face: https://huggingface.co/amd/FLUX.1-schnell_io16_amdgpu
- Modelo original: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Aplicación Amuse GUI: https://www.amuse-ai.com/
- Demo de inferencia (OnnxStack): https://github.com/TensorStack-AI/OnnxStack
