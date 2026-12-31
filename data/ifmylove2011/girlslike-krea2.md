# ifmylove2011/girlslike-krea2

## Resumen

GirlsLike-Krea2 (repo `ifmylove2011/girlslike-krea2`) es una colección de adaptadores LoRA/LoKR de rango completo entrenados sobre los modelos de difusión Krea-2 (`krea/Krea-2-Raw` y `krea/Krea-2-Turbo`) para la generación texto-imagen de retratos de personas concretas. Cada adaptador asocia una palabra clave —normalmente el nombre propio de la persona en chino, o en inglés cuando se indica en el propio fichero LoRA— a la identidad visual de esa persona, de modo que el modelo base pueda reproducir su rostro y estilo en lugar de generar un rostro genérico.

El autor (ifmylove2011) lo presenta explícitamente como un experimento de entrenamiento para «testear» LoKR/LoRA训练 sobre Krea-2 Raw en cuantizaciones int8/fp8, guiado por su propio criterio estético. El repositorio concentra decenas de adaptadores identificados por claves abreviadas (`girlslikekrea2_KimJiwon`, `girlslikekrea2_MomoHirai`, `girlslikekrea2_ljy`, `girlslikekrea2_zbz`, etc.), con ejemplos visuales y prompts asociados.

El interés técnico está en la estrategia de entrenamiento: pese a probar otras configuraciones, el autor mantiene LoKR de rango completo por su equilibrio entre generalización, detalle y similitud, más robusto cuando el material de entrenamiento es de baja calidad. Con 59.447 descargas y 195 likes, es un repositorio de uso práctico en flujos de trabajo con `diffusers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoKR/LoRA sobre un modelo de difusion texto-imagen (Krea-2) |
| Parametros totales | no disponible (el repo ocupa 7,6 GB y agrupa multiples adaptadores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | int8 y fp8 documentados en el entrenamiento/ejemplos; el modelo base se usa en fp8 en los ejemplos |
| Idiomas soportados | no disponible (no indicado en la ficha) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos compatibles con `diffusers` (formato LoRA/LoKR); no se especifica safetensors/GGUF en la informacion disponible |

## Arquitectura y entrenamiento

Se trata de adaptadores paramétricamente eficientes (LoRA/LoKR, concretamente LoKR de rango completo) entrenados sobre la familia Krea-2, en concreto sobre `krea/Krea-2-Raw` en cuantizaciones int8/fp8 y compatibles también con `krea/Krea-2-Turbo`. La técnica LoKR (Kronecker product LoRA) reduce el número de parámetros entrenables frente a un fine-tuning completo, manteniendo un compromiso entre generalización, fidelidad de detalle y similitud facial, según explica el autor.

El entrenamiento es de tipo identidad: cada adaptador se entrena para una persona concreta y utiliza su nombre como palabra de activación (trigger word). El autor señala que la mayoría de los triggers son en chino, mientras que un subconjunto usa triggers en inglés marcados en las imágenes de ejemplo mediante marcas de agua con el formato `girlslikekrea2 for xxx`. No se documenta en la información disponible el número de tokens, la composición del dataset ni si hubo etapas de RLHF/DPO (no aplica a modelos de difusión).

## Capacidades

- Generación texto-imagen de retratos y escenas con personas concretas mediante adaptadores LoRA/LoKR entrenados por identidad.
- Palabras de activación (trigger words) para invocar una identidad concreta; el trigger es normalmente el nombre de la persona, sin prefijos ni sufijos.
- Compatibilidad declarada tanto con `krea/Krea-2-Raw` como con `krea/Krea-2-Turbo`.
- Funciona con prompts en inglés con mejor adherencia; con prompts en chino puede mejorar la precisión en conceptos específicos chinos, aunque con reservas que el propio autor señala.
- Parámetros recomendados por el autor para ilustrar: modelo Krea-2 Turbo fp8, 8 pasos, sampler euler con beta/beta57, CFG=1, intensidad LoRA 1.0, resolución 960×1280.
- No incluye capacidades de tool calling, agentes, visión, audio ni razonamiento textual: es un adaptador de generación de imágenes.

## Casos de uso

- Producción de retratos sintéticos consistentes para un mismo personaje en una serie de imágenes: se permite mantener la apariencia de una persona concreta a lo largo de varias generaciones usando su trigger word y una intensidad de LoRA adecuada (0,8–1,5).
- Pruebas de entrenamiento y evaluación de adaptadores LoRA/LoKR: sirve como referencia para analizar el comportamiento de LoKR de rango completo y su equilibrio entre similitud y generalización.
- Investigación sobre prompts en inglés frente a chino en modelos de difusión tipo Krea/Flux: el repositorio documenta diferencias de adherencia y fallos conocidos (por ejemplo, que el modelo dibuje «manzana» cuando se pide «melocotón» en chino).
- Generación de imagen en entornos de edición con `diffusers`: al ser adaptadores estándar, pueden cargarse en pipelines de difusión con Python y combinarse con el modelo base Krea-2 cargado en fp8.
- Creación de ilustraciones de personajes en flujos de trabajo de storyboard o previsualización con una identidad consistente y prompts detallados.
- Evaluación cualitativa de identidad en distintos planos (primeros planos, planos medios y planos generales) para estudiar la degradación de similitud según la escala del plano y la resolución.
- Generación de variantes de estilo y escenario con una misma persona manteniendo la identidad, con ajustes de intensidad de LoRA para modular la fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta métricas cuantitativas (FID, CLIP, similitud facial, etc.) en la información proporcionada.

## Requisitos de hardware

- No se indica VRAM específica en la ficha; el modelo base Krea-2 en cuantización fp8, con adaptadores LoRA/LoKR de rango completo, se ejecuta razonablemente en GPUs de consumo con 12–24 GB de VRAM (no disponible como cifra oficial). El repo ocupa 7,6 GB almacenando múltiples adaptadores.
- GPU recomendadas: no disponibles; por el tamaño del base Krea-2 y la cuantización fp8, serían esperables GPUs tipo RTX 3090/4090 o superiores, y A100/H100 en entornos de producción (esto es inferencia razonada, no dato oficial).
- Cabe en GPU de consumo con cuantizaciones fp8 y resolución moderada (por ejemplo, 960×1280 como en los ejemplos), siempre que el modelo base se cargue en un formato adecuado.
- Opciones de despliegue: `diffusers` (librería declarada), con cargadores LoRA de `diffusers`; otros entornos (llama.cpp, Ollama, TGI, vLLM) no son aplicables al tratarse de un modelo de difusión. Para inferencia se asume un backend de difusión habitual (por ejemplo, un pipeline con `diffusers` y un sampler como euler beta).
- Latencia y throughput: no disponibles; los ejemplos usan 8 pasos con CFG=1, lo que reduce el coste de inferencia frente a configuraciones con más pasos o CFG alto.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|
| Krea-2 (Raw / Turbo) | Modelo base texto-imagen | no disponible en la informacion | Hugging Face (`krea/Krea-2-Raw`, `krea/Krea-2-Turbo`) | Modelo base sobre el que se aplican los adaptadores de este repo. |
| Flux 系列 | Modelo base texto-imagen | no disponible en la informacion | Hugging Face | El autor lo compara como referencia evolutiva: Krea-2 se percibe con mayor comprensión del chino que la serie Flux, aunque persisten errores (por ejemplo, «melocotón»/«manzana»). |
| Otros LoRA de identidad sobre Krea-2 | Adaptadores LoRA | no disponible | Hugging Face | No disponible en la informacion; no se han encontrado comparables concretos en la información proporcionada. |

## Limitaciones y advertencias

- Uso declarado por el autor para pruebas; pide explícitamente no emplearlo para suplantación, engaño u otros fines inadecuados.
- Similitud dependiente del plano: el propio autor señala que en primeros y medios planos la similitud es aceptable, pero en planos generales es pobres; la calidad a 1 megapíxel es menor y mejora aumentando la resolución.
- Inestabilidad para personajes de épocas antiguas, donde la similitud del material original es limitada.
- Intensidad de LoRA: uso recomendado entre 0,8 y 1,5; por encima de 2,0 aparecen deformaciones faciales visibles.
- Adherencia a prompts: mejor en inglés; con chino pueden mejorar algunos conceptos concretos, pero el autor advierte de que la comprensión sigue siendo limitada (por ejemplo, tiende a generar manzanas cuando se pide el concepto chino de melocotón).
- Los triggers son habitualmente en chino; en algunas identidades se usa un trigger en inglés que aparece en marcas de agua de los ejemplos, con formato `girlslikekrea2 for xxx`.
- Riesgo de alucinación de rasgos y de combinaciones irreales de identidad y cuerpo; no hay métricas publicadas para cuantificarlo.
- Datos de idioma, sesgos y contexto de entrenamiento no disponibles en la ficha.
- Licencia Apache-2.0 en el repositorio, pero deben verificarse también las condiciones de uso del modelo base Krea-2 antes de cualquier despliegue comercial.

## Enlaces

- Hugging Face: https://huggingface.co/ifmylove2011/girlslike-krea2
- Galería/app de nombres abreviados: https://huggingface.co/spaces/ifmylove2011/girlslike_lora_gallery/blob/main/app.py
- Espacio de la galería: https://huggingface.co/spaces/ifmylove2011/girlslike_lora_gallery
- Prompts de referencia en Civitai: https://civitai.com/models/2231696
- Modelos base: `krea/Krea-2-Raw` y `krea/Krea-2-Turbo` (referenciados en la ficha del repositorio)
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs o repos adicionales).
