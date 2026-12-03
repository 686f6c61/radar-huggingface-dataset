# Emergent-Knowledge/halide-preview

## Resumen

Halide Preview es un modelo experimental de generación de imágenes a partir de texto (text-to-image) desarrollado por Emergent-Knowledge, entrenado desde cero en inglés y a una resolución de 768×768 píxeles. Se trata de la primera vista previa de investigación publicada de la familia Halide, concebida para validar una hipótesis arquitectónica concreta: que un planificador global recurrente de tipo Perceiver (el "thinker") combinado con un renderizador puramente convolucional ConvNeXt V2 puede generar imágenes coherentes de alta resolución con una fracción del cómputo de los transformers de difusión convencionales.

El modelo totaliza 194.328.196 parámetros (192.230.532 del generador más 2.097.664 del adaptador de texto) y emplea flow-matching rectificado sobre el espacio latente del VAE `stabilityai/sd-vae-ft-mse`. El checkpoint liberado corresponde a los pesos EMA (decay 0,9995) tras 291.000 pasos de entrenamiento, equivalentes a aproximadamente 4,66 millones de muestras imagen-caption vistas.

Su relevancia actual es doble: por un lado, explora una separación explícita entre planificación semántica global y renderizado espacial local, una idea poco común en el panorama dominado por DiT y U-Net con atención; por otro, se publica bajo licencia Apache-2.0 con pesos en PyTorch puro, sin extensiones CUDA personalizadas, lo que lo convierte en una base reproducible para investigación. El propio autor lo describe como un checkpoint temprano y transparente, no como un competidor de los modelos de miles de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching text-to-image con planificador Perceiver recurrente ("thinker") + renderizador ConvNeXt V2 SpatialMod U-Net ("renderer") |
| Parametros totales | 194.328.196 (192.230.532 generador + 2.097.664 adaptador de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionamiento de texto vía DistillT5, sin longitud de contexto especificada) |
| Tipos de cuantizacion | No disponible (pesos liberados en PyTorch; no se documentan variantes GGUF, FP8 ni INT8) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`halide_modeling.py`), pesos EMA; repositorio de 0,8 GB |

## Arquitectura y entrenamiento

El modelo separa dos etapas. El **thinker** es un transformer de estilo Perceiver que opera sobre una rejilla de planificación espacial de 24×24 más 16 tokens globales (`p_dim = 256`, `dim = 640`). Consta de 4 bloques Perceiver: 3 de preludio, un núcleo recurrente de 3 bloques ejecutado 4 veces (12 pasos efectivos) y 2 bloques de coda. Incorpora RoPE 2D, QK-RMSNorm y una rama ConvRead multirresolución. El **renderer** es un U-Net ConvNeXt V2 puramente convolucional con GRN, anchos `[288, 832, 1664]`, profundidades `[4, 6, 2]`, factor de expansión 3, steering de bajo rango `[128, 256, 256]`, un upsampler guiado `PlanUp` y una inyección de coordenadas `CoordIn`.

La generación se realiza en el espacio latente del VAE congelado `sd-vae-ft-mse` (rejilla latente de 96×96×4, escala 0,18215), lo que produce salidas de 768×768. El condicionamiento textual usa el encoder congelado `LifuWang/DistillT5` (tokenizador de `google-t5/t5-base`), proyectado a un contexto de 512 dimensiones mediante un adaptador lineal aprendido `ctx_proj`. El entrenamiento emplea flow-matching rectificado (de `t = 0` ruido a `t = 1` dato, predicción de velocidad) durante 291.000 pasos, con una pérdida EMA de flow de 0,679. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de imágenes fotorrealistas a partir de descripciones textuales en inglés, a resolución nativa de 768×768.
- Escenas naturales complejas: paisajes, iluminación atmosférica, reflejos en agua, niebla y cielos detallados.
- Composición guiada por planificación espacial global gracias a la rejilla de 24×24 del thinker.
- Muestreo con flow-matching: 50 pasos Euler y CFG 4,0 en los ejemplos publicados, con resolution shift de 2,5.
- Inferencia en PyTorch puro, sin kernels CUDA personalizados.
- No se documenta soporte de tool calling, agentes, visión de entrada, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en arquitecturas text-to-image: el modelo sirve como banco de pruebas reproducible para estudiar la separación thinker/renderer frente a DiT y U-Net con atención, al estar liberado en PyTorch puro y Apache-2.0.
- Generación de arte conceptual de paisajes: los prompts de la galería (Alpes, auroras islandesas, Provenza) muestran un rendimiento razonable en escenas naturales con iluminación atmosférica, útil para moodboards y previsualización rápida.
- Prototipado de pipelines de difusión personalizados: al usar flow-matching rectificado y un VAE estándar (`sd-vae-ft-mse`), se puede integrar en frameworks existentes para experimentar con schedulers, CFG y shifts de resolución.
- Docencia y divulgación: su tamaño de 194M parámetros y su código autocontenido lo hacen adecuado para explicar flow-matching, planificación latente y renderizado convolucional en cursos de visión por computador.
- Generación de fondos e ilustraciones para entornos controlados: con 0,8 GB de pesos, se puede desplegar en hardware modesto para pruebas internas de producto sin depender de APIs externas.
- Base para fine-tuning de dominios concretos: el adaptador de texto entrenable (`ctx_proj`, 2,1M parámetros) permite adaptar el condicionamiento a vocabularios o estilos específicos con coste reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la pérdida EMA de flow (0,679) tras 291.000 pasos y una galería cualitativa de 10 prompts. No se proporcionan FID, CLIP score, MMLU ni métricas comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 194M parámetros en FP32 los pesos ocupan aproximadamente 0,78 GB, y en FP16/bf16 alrededor de 0,39 GB, a lo que hay que sumar el VAE, el encoder DistillT5 y las activaciones del renderer a 768×768.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU consumer con 8 GB o más debería ser suficiente; una RTX 4090 o A100 aportarían mayor throughput.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con al menos 8 GB de VRAM, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: inferencia en PyTorch puro mediante `halide_modeling.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM y este es un modelo de imagen).
- Latencia y throughput: no disponibles. Los ejemplos usan 50 pasos Euler con CFG 4,0, lo que implica del orden de 50 evaluaciones del renderer por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto de texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halide Preview | 194M | 768×768 | DistillT5 (adaptador 512-dim) | Apache-2.0 | Hugging Face, PyTorch |
| Stable Diffusion 1.5 | ~860M (U-Net) | 512×512 | CLIP text encoder | CreativeML OpenRAIL-M | Amplia, con ecosistema maduro |
| SDXL-Turbo | ~2.600M (U-Net) | 1024×1024 | Doble text encoder | OpenRAIL++-M | Hugging Face, difusión |
| PixArt-α | ~600M | 1024×1024 | T5 | OpenRAIL | Hugging Face |

La comparación es orientativa: no se han publicado métricas cuantitativas de Halide Preview que permitan situarlo frente a estos modelos en FID o CLIP score. Su interés diferencial es arquitectónico (thinker/renderer) y su licencia permisiva, no el rendimiento absoluto.

## Limitaciones y advertencias

- Modelo en fase de vista previa: entrenado solo hasta 291.000 pasos y descrito por el autor como incapaz de rivalizar con modelos de miles de millones de parámetros.
- Solo inglés: no se documenta soporte multilingüe.
- Riesgo de alucinación visual y de composición incorrecta en escenas con múltiples objetos o relaciones espaciales complejas; no hay evaluación cuantitativa publicada.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento (4,66M muestras imagen-caption), por lo que no se pueden evaluar sesgos demográficos, culturales o de estilo.
- Sin datos de benchmarks: no es posible verificar calidad objetiva frente a alternativas.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye "tal cual".
- Dependencia de componentes con licencias propias: `sd-vae-ft-mse`, `DistillT5` y `t5-base` deben revisarse por separado antes de un despliegue comercial.
- No apto para producción crítica sin evaluación previa: ausencia de filtros de seguridad documentados y de métricas de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emergent-Knowledge/halide-preview
- Paper FCDM citado: arXiv:2603.09408
- VAE: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Encoder de texto: https://huggingface.co/LifuWang/DistillT5
- Tokenizador: https://huggingface.co/google-t5/t5-base
