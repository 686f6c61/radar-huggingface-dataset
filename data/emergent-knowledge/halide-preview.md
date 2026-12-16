# Emergent-Knowledge/halide-preview

## Resumen

Halide Preview es un modelo experimental de generación de imágenes a partir de texto (text-to-image) desarrollado por Emergent-Knowledge. Se trata de un checkpoint de investigación de 194 millones de parámetros, entrenado desde cero a una resolución de 768×768 píxeles, que emplea una formulación de flow-matching rectificado en lugar de la difusión clásica. Su principal aportación es la separación explícita entre planificación semántica global y síntesis espacial local: un "thinker" basado en Perceiver recurrente se encarga de la composición y un renderizador puro ConvNeXt V2 se encarga del denoising a nivel de píxel.

El modelo está pensado como una sonda arquitectónica para comprobar si este desacoplamiento puede generar escenas coherentes y detalladas con una fracción de los parámetros de los grandes Transformers de difusión. No pretende competir con modelos frontera de miles de millones de parámetros; se publica de forma abierta como un checkpoint autocontenido e inspeccionable. El entrenamiento se detuvo en el paso 291.000 (unos 4,66 millones de pares imagen-texto vistos) y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida thinker-renderer: Perceiver Transformer recurrente (planificador) + ConvNeXt V2 SpatialMod U-Net (denoiser), flow-matching rectificado |
| Parámetros totales | 194.328.196 (192.230.532 generador + 2.097.664 adaptador de texto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionamiento de texto vía DistillT5; longitud máxima de tokens no especificada) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (pesos EMA, decay 0.9995; repositorio de 0,8 GB) |

## Arquitectura y entrenamiento

El modelo separa la composición de alto nivel del denoising fino en PyTorch puro (`halide_modeling.py`), sin extensiones CUDA personalizadas. El componente "thinker" (planificador global) es un Transformer estilo Perceiver que opera sobre una rejilla de plan espacial de 24×24 y 16 tokens globales (`p_dim = 256`, `dim = 640`), con 4 bloques Perceiver: 3 de preludio, 3 bloques de núcleo recurrente repetidos 4 veces y 2 bloques de coda. Incorpora RoPE 2D, QK-RMSNorm y una rama ConvRead multirresolución. El componente "renderer" (denoiser local) es un U-Net puro ConvNeXt V2 SpatialMod con GRN, anchos `[288, 832, 1664]`, profundidades `[4, 6, 2]`, expansión 3, steering de bajo rango `[128, 256, 256]`, un upsampler guiado `PlanUp` e inyección de coordenadas `CoordIn`.

La síntesis a 768×768 se realiza mediante el VAE congelado `stabilityai/sd-vae-ft-mse` (rejilla latente 96×96×4, escala 0.18215). El condicionamiento de texto usa `LifuWang/DistillT5` congelado (tokenizador `google-t5/t5-base`), proyectado a un contexto de 512 dimensiones mediante un adaptador `ctx_proj` aprendido. El entrenamiento emplea flow-matching rectificado (de t = 0 ruido a t = 1 dato, predicción de velocidad) hasta el paso 291.000 (4.656.000 muestras vistas, pérdida EMA de flow 0.679).

## Capacidades

- Generación de imágenes a partir de descripciones textuales en inglés a 768×768 píxeles.
- Composición de escenas complejas con múltiples elementos (paisajes, arquitectura, iluminación atmosférica), según la galería de muestras publicada.
- Flow-matching rectificado con predicción de velocidad, muestreable con solver Euler (configuración de ejemplo: 50 pasos, CFG 4.0, resolution shift 2.5).
- Condicionamiento de texto en inglés mediante DistillT5.
- No consta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explícito (etiquetas think no mencionadas).
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Generación de arte conceptual y paisajes: el modelo produce escenas detalladas de paisajes naturales (montañas, auroras, desiertos, costas) con iluminación coherente, adecuado para prototipado visual y moodboards.
- Investigación en arquitecturas generativas: al ser un checkpoint autocontenido en PyTorch puro, sirve para estudiar el desacoplamiento thinker-renderer y comparar frente a Transformers de difusión.
- Prototipado de ilustraciones de fondo para aplicaciones y web: a 768×768 y con 194M de parámetros, es ligero para generar fondos en entornos de desarrollo.
- Educación y divulgación técnica: la implementación sin extensiones CUDA facilita inspeccionar el flujo completo (VAE, DistillT5, planificador, renderizador) en un entorno de aprendizaje.
- Experimentación con flow-matching rectificado: permite validar recetas de entrenamiento y muestreo (Euler, CFG, resolution shift) en un modelo pequeño.
- Generación de datos sintéticos para aumento de datasets de visión por computador en dominios de paisaje, con la cautela de que las imágenes no son fotorrealistas de nivel frontera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la pérdida EMA de flow (0.679) tras 291.000 pasos de entrenamiento y una galería cualitativa de 10 prompts.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 194M de parámetros en precisión completa (fp32) rondaría ~0,8 GB de pesos más activaciones del VAE y del renderizador a 768×768, por lo que es viable en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs de consumo tipo RTX 3060/4090 y también en A100/H100 para lotes mayores.
- Cabe en GPU de consumo: sí, previsiblemente, dado el reducido número de parámetros.
- Opciones de despliegue: PyTorch puro (`halide_modeling.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a text-to-image).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Por categoría (text-to-image de pequeño tamaño y flow-matching), alternativas habituales serían modelos como SD 1.5 o SDXL-Turbo, pero no hay datos de rendimiento del autor para establecer una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halide Preview | 194M | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigación temprano (paso 291.000), no un modelo de producción; la calidad no compite con modelos frontera de miles de millones de parámetros.
- Solo admite prompts en inglés; no hay soporte multilingüe declarado.
- Riesgo de alucinación visual y de incoherencias en escenas complejas, propio de un modelo de este tamaño y grado de entrenamiento.
- Sesgos conocidos: no documentados por el autor; cabe esperar los sesgos del dataset de pares imagen-texto empleado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de componentes congelados (`sd-vae-ft-mse`, `DistillT5`, `t5-base`) cuyas licencias deben verificarse por separado.
- No se especifican tipos de cuantización ni requisitos de hardware oficiales.
- La resolución está fijada a 768×768 en el entrenamiento; no se documenta generalización a otras resoluciones.

## Enlaces

- Hugging Face: https://huggingface.co/Emergent-Knowledge/halide-preview
- Paper FCDM: arXiv:2603.09408
- VAE: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Text encoder: https://huggingface.co/LifuWang/DistillT5
- Tokenizador: https://huggingface.co/google-t5/t5-base
