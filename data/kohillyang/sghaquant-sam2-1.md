# kohillyang/SGHAQuant-SAM2.1

## Resumen

SGHAQuant-SAM2.1 es un conjunto de artefactos de inferencia cuantizados (W4A4 y W8A8) para los encoders de visión de SAM 2.1 (Segment Anything Model 2.1) de Meta, desarrollado por Keshan Yang y colaboradores en el marco de su trabajo sobre la inestabilidad de las rotaciones de Hadamard en Vision Transformers de 4 bits (arXiv:2611.37100). El modelo base SAM 2.1 es un sistema de segmentación de imágenes y vídeo basado en un encoder jerárquico Hiera y un decoder de máscaras; este repositorio distribuye los pesos cuantizados del encoder junto con los checkpoints de referencia en FP32 necesarios para el decoder.

La relevancia del proyecto radica en que demuestra que es posible cuantizar a 4 bits (pesos y activaciones, W4A4) el encoder de un ViT de segmentación sin pérdida apreciable de calidad (mIoU prácticamente idéntico al baseline W8A8) y con latencias de encoder del orden de 1,87 ms por imagen en una RTX 4090 para la variante más pequeña. El paquete cubre cuatro variantes de encoder (Hiera-T, Hiera-S, Hiera-B+ y Hiera-L), cinco semillas de calibración W4A4 y los baselines W8A8.

No se trata de un checkpoint estándar de Transformers: los ficheros `.bin` son artefactos binarios propietarios del motor CUDA SGHAQuant y no deben cargarse con `torch.load` ni con `AutoModel`. El repositorio ocupa 8,1 GB y su licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer jerárquico Hiera (SAM 2.1) con encoder cuantizado y decoder de máscaras en FP32 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada no especificada) |
| Tipos de cuantizacion | W4A4 (pesos y activaciones a 4 bits) y W8A8 (pesos y activaciones a 8 bits); decoder en FP32 |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo procesa imágenes, no texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | Artefactos binarios propietarios del motor CUDA SGHAQuant (`.bin`) más `reference.pt` (checkpoints PyTorch originales de SAM 2.1 para el decoder FP32) |

## Arquitectura y entrenamiento

El modelo subyacente es SAM 2.1, que combina un encoder de imágenes Hiera (jerárquico, con etapas de resolución decreciente) con un neck y un decoder de máscaras basado en atención. SGHAQuant cuantiza únicamente las operaciones `qkv`, `fc1` y `fc2` del encoder; el decoder permanece en coma flotante. Para W4A4 se aplican rotaciones de Hadamard agrupadas, escalado por canal, corrección afín y escalas estáticas para `fc2`, técnicas descritas en el paper para mitigar la inestabilidad numérica que las rotaciones de Hadamard introducen en ViTs de 4 bits.

No se dispone de información sobre el dataset de entrenamiento original de SAM 2.1 en esta ficha (el repositorio no lo documenta). El proceso de cuantización se basa en calibración con cinco semillas (20261010–20261014) para W4A4, y se incluyen baselines W8A8. Los artefactos son un espejo sin modificar del release `sam21-v1` del repositorio GitHub del autor, con hashes SHA-256 registrados en `release-manifest.json` y `checksums.json`.

## Capacidades

- Generación de máscaras de segmentación a partir de prompts de punto (point-prompt mask generation), la tarea declarada del pipeline.
- Segmentación con los cuatro tamaños de encoder Hiera: T, S, B+ y L.
- Inferencia cuantizada W4A4 y W8A8 sobre GPU Ampere (arquitecturas 80/86) y Ada (89).
- Ejecución con CUDA graphs para reducir latencia en el encoder.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No soporta texto ni audio; el campo de idioma `en` es meramente administrativo.
- No incluye modo thinking ni capacidades generativas de texto.

## Casos de uso

- Segmentación interactiva en herramientas de anotación: el modelo acepta prompts de punto y devuelve máscaras; su encoder W4A4 de baja latencia (1,87 ms en Hiera-T sobre RTX 4090) permite respuesta casi instantánea mientras el usuario hace clic.
- Pre-etiquetado a gran escala de datasets de visión: procesar lotes de imágenes con Hiera-L W4A4 (57,53 ms por lote de 8) para generar máscaras candidatas que luego se revisan manualmente.
- Investigación en cuantización de ViTs: reproducir los resultados del paper con las cinco semillas de calibración incluidas y comparar W4A4 frente a W8A8 en el mismo hardware.
- Benchmarking de kernels CUDA: el motor SGHAQuant sirve como referencia para medir latencia de kernels INT4 nativos en GPUs Ampere y Ada.
- Segmentación en pipelines de visión embebidos o de borde con GPUs de consumo: al caber en RTX 3090 y RTX 4090, es viable en estaciones de trabajo sin aceleradores de datacenter.
- Evaluación comparativa de precisión de segmentación: usar los checkpoints `reference.pt` en FP32 como ground truth para medir la degradación introducida por la cuantización en dominios de imagen concretos.

## Benchmarks y rendimiento

Resultados reportados en el paper y el release de GitHub (no una evaluación nueva de este espejo). Evaluación COCO point-prompt: 1.000 imágenes, 4.629 instancias; W4A4 como media ± desviación estándar muestral sobre cinco semillas de calibración. Latencias en RTX 4090 con CUDA graphs, cubriendo solo encoder y neck (excluyen decoder FP32, preprocesado y UI web).

| Encoder | W8A8 mIoU | W4A4 mIoU | Latencia encoder W4A4, B1 / B8 (ms) |
|---|---:|---:|---:|
| Hiera-T | 60,71 | 60,74 ± 0,12 | 1,87 / 15,01 |
| Hiera-S | 62,15 | 62,40 ± 0,19 | 2,19 / 16,90 |
| Hiera-B+ | 60,40 | 60,62 ± 0,17 | 3,38 / 27,47 |
| Hiera-L | 68,63 | 68,34 ± 0,18 | 7,17 / 57,53 |

## Requisitos de hardware

- GPU compatibles: Ampere (`--arch 80` o `86`) y Ada (`--arch 89`). Los kernels INT4 nativos actuales no soportan Hopper ni Blackwell.
- Hardware de referencia de las mediciones: RTX 3090 y RTX 4090.
- VRAM estimada: no disponible en la información proporcionada; el repositorio completo ocupa 8,1 GB, pero no se detalla el consumo en inferencia por variante.
- Cabe en GPU de consumo (RTX 3090/4090) según las mediciones reportadas; no se confirma compatibilidad con GPUs de gama inferior.
- Software: Linux, Python 3.11, CUDA 12.9, PyTorch 2.9.0, torchvision 0.24.0; compilación del motor con `python build.py --arch <80|86|89>`.
- Despliegue: exclusivamente mediante el motor CUDA SGHAQuant del repositorio del autor; no es compatible con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Throughput/latencia: ver tabla de benchmarks (latencia de encoder en B1 y B8 sobre RTX 4090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mIoU (COCO point-prompt) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SGHAQuant-SAM2.1 (Hiera-L, W4A4) | no disponible | no aplica | 68,34 ± 0,18 | Apache-2.0 | Hugging Face (artefactos binarios) |
| SAM 2.1 original (Hiera-L, FP32) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Meta / GitHub oficial |
| SAM 2.1 W8A8 (Hiera-L) | no disponible | no aplica | 68,63 | Apache-2.0 | Incluido en este repositorio |

No se dispone de datos de otros modelos de segmentación cuantizados comparables en la información proporcionada.

## Limitaciones y advertencias

- Los artefactos `.bin` son binarios propietarios del motor SGHAQuant: no deben pasarse a `torch.load` ni cargarse con `AutoModel`; requieren el motor CUDA del repositorio del autor.
- Sin soporte para Hopper (H100) ni Blackwell: limita el despliegue en clústeres de datacenter modernos.
- W4A4 se refiere solo a las operaciones seleccionadas del encoder (`qkv`, `fc1`, `fc2`), no a todo el sistema de visión; el decoder sigue en FP32.
- Los resultados pueden ser inexactos en dominios de imagen no familiares y con prompts ambiguos, según advierte el autor.
- No se ha validado el despliegue en entornos de seguridad crítica.
- El campo de idioma `en` no implica capacidades lingüísticas: el modelo no procesa texto.
- Sin datos publicados sobre sesgos, tasa de alucinación (no aplica en el sentido generativo) ni comportamiento fuera de distribución.
- La licencia Apache-2.0 cubre este repositorio, pero la arquitectura y los checkpoints originales son de Meta (Segment Anything); deben respetarse `LICENSE` y `NOTICE` para la atribución.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/kohillyang/SGHAQuant-SAM2.1
- Paper (arXiv): https://arxiv.org/abs/2611.37100
- Paper en Hugging Face: https://huggingface.co/papers/2611.37100
- Código y compilación: https://github.com/kohillyang/SGHAQuant
- Commit del código: https://github.com/kohillyang/SGHAQuant/tree/ac7e25e47a76398e1f4c56586ee6f16e87cb3611
- SAM 2 oficial (Meta): https://github.com/facebookresearch/sam2
