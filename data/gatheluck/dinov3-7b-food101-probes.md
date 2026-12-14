# gatheluck/dinov3-7b-food101-probes

## Resumen

`gatheluck/dinov3-7b-food101-probes` es un conjunto de sondas de clasificación (probes) sobre el modelo de visión `facebook/dinov3-vit7b16-pretrain-lvd1689m`, orientadas a la tarea de clasificación de imágenes del dataset Food-101 (101 clases de platos de comida). Lo publica el usuario `gatheluck` en Hugging Face bajo la etiqueta `vision-model-baselines`, lo que sugiere que forma parte de una batería de líneas base para comparar extractores de características visuales.

El modelo no es un modelo generativo ni un LLM: es un clasificador de imágenes derivado de un Vision Transformer de tipo DINOv3, con pipeline `image-classification`. El repo tiene un tamaño declarado de 0.0 GB, lo que indica que probablemente contiene únicamente los pesos de las sondas (cabezas lineales o similares) y no el backbone completo, que se referencia como modelo base externo.

Su relevancia es acotada: sirve como referencia reproducible para evaluar la calidad de las representaciones de DINOv3 ViT-7B/16 en una tarea concreta de clasificación fine-grained. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face, y la licencia declarada es `dinov3` (marcada como `other` en los tags), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-7B/16) DINOv3 como backbone, con sondas de clasificación para Food-101 |
| Parametros totales | No disponible (el backbone de referencia es ViT-7B/16; el tamaño exacto de las sondas no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de clasificación de imágenes; las etiquetas de Food-101 están en inglés) |
| Licencia | dinov3 (tag `license:other`) |
| Formato de pesos | No disponible (tamaño de repo 0.0 GB; presumiblemente safetensors o similar, no confirmado) |

## Arquitectura y entrenamiento

El modelo se construye sobre `facebook/dinov3-vit7b16-pretrain-lvd1689m`, un Vision Transformer de la familia DINOv3 con parche de 16x16 y aproximadamente 7.000 millones de parámetros, preentrenado con el objetivo de auto-supervisión de DINOv3 sobre el corpus LVD-1689M. DINOv3 produce representaciones visuales densas de alta calidad que se usan habitualmente como extractor congelado para tareas downstream.

El artefacto publicado por `gatheluck` consiste en sondas de clasificación entrenadas sobre esas representaciones para las 101 clases de Food-101. No se dispone de información sobre el número de épocas, la estrategia de congelación del backbone, el optimizador, la aumentación de datos ni si se aplicó algún tipo de fine-tuning parcial. Tampoco se documenta si las sondas son lineales, MLP o de otro tipo. No hay datos sobre RLHF, DPO ni entrenamiento por refuerzo, ya que no es un modelo de lenguaje.

## Capacidades

- Clasificación de imágenes en 101 categorías de comida (Food-101).
- Extracción de características visuales de alta dimensión mediante el backbone DINOv3 ViT-7B/16.
- Uso como línea base (`vision-model-baselines`) para comparar extractores visuales en tareas fine-grained.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica; las etiquetas de salida están en inglés.
- No dispone de modo de pensamiento (thinking) ni capacidades de audio.

## Casos de uso

- Clasificación automática de platos en aplicaciones de registro dietético: el modelo asigna una de las 101 clases de Food-101 a una foto de comida, lo que permite estimar categorías de alimentos en apps de nutrición o seguimiento calórico.
- Moderación y etiquetado de contenido gastronómico: en plataformas de recetas o redes sociales culinarias, clasificar imágenes subidas por usuarios para organizarlas por tipo de plato y detectar contenido fuera de categoría.
- Evaluación comparativa de extractores visuales: usar las sondas como referencia para medir si un backbone alternativo (CLIP, SigLIP, ViT clásico) iguala o supera a DINOv3 ViT-7B/16 en Food-101 bajo el mismo protocolo.
- Investigación en representaciones auto-supervisadas: analizar qué información semántica capturan las capas de DINOv3 en una tarea fine-grained con clases visualmente próximas (por ejemplo, distintos tipos de pasta o postres).
- Automatización de inventario en hostelería: clasificar fotos de platos servidos para auditar menús, control de porciones o verificación de estándares de presentación.
- Generación de datasets etiquetados: usar el modelo para pre-etiquetar imágenes nuevas de comida y acelerar la anotación humana en pipelines de curación de datos.
- Control de calidad en cadenas de restauración: clasificar imágenes de producto enviadas por franquicias para verificar que el plato servido corresponde al menú declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El backbone ViT-7B/16 tiene ~7.000 millones de parámetros, por lo que en precisión completa (fp32) requeriría del orden de 28 GB solo para pesos, y en bf16/fp16 unos 14 GB, más activaciones; las sondas en sí son ligeras.
- GPU recomendadas: no disponible en la documentación. Por tamaño del backbone, serían razonables A100 40/80 GB, H100 o L40S para inferencia cómoda en bf16; en consumer GPU solo cabría con cuantización agresiva o descarga parcial de capas.
- Cabe en consumer GPU: no disponible de forma confirmada; con el backbone completo en bf16 no cabe en GPUs de 24 GB sin técnicas de offload o cuantización.
- Opciones de despliegue: no disponible. Al ser un modelo de visión con pipeline `image-classification`, podría servirse con `transformers` o `timm` si los pesos son compatibles, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-food101-probes | No disponible (backbone ViT-7B/16) | No aplica | Clasificación Food-101 | dinov3 (`other`) | Gated en Hugging Face |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | ~7B (ViT-7B/16) | No aplica | Backbone visual auto-supervisado | DINOv3 | Público en Hugging Face |
| CLIP ViT-L/14 (OpenAI) | ~428M | No aplica | Visión-lenguaje zero-shot | MIT (según versión) | Público |
| SigLIP ViT-SO400M | ~877M | No aplica | Visión-lenguaje zero-shot | Apache 2.0 (según versión) | Público |

La comparativa es orientativa: el artefacto de `gatheluck` es una sonda específica de Food-101, mientras que los alternativos son backbones o modelos visión-lenguaje genéricos. No se dispone de métricas comparativas publicadas para este artefacto concreto.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede bloquear pipelines automatizados.
- Licencia `dinov3` marcada como `other`: hay que revisar los términos exactos de DINOv3 antes de cualquier uso comercial, ya que pueden imponer restricciones.
- El repositorio tiene tamaño 0.0 GB, lo que sugiere que no incluye el backbone completo; el usuario debe descargar `facebook/dinov3-vit7b16-pretrain-lvd1689m` por separado y verificar compatibilidad de las sondas.
- Sin documentación de entrenamiento: no se conoce el protocolo de entrenamiento de las sondas, lo que dificulta reproducir resultados o evaluar robustez.
- Dominio muy acotado: solo clasifica 101 clases de Food-101; fuera de ese dominio las predicciones no son fiables.
- Riesgo de sesgo de dataset: Food-101 tiene una distribución concreta de platos y estilos de fotografía; el modelo puede degradarse con cocinas no representadas (por ejemplo, platos asiáticos o latinoamericanos poco presentes).
- Sin información sobre calibración de probabilidades ni umbrales de confianza; en producción habría que validar el comportamiento ante imágenes ambiguas o fuera de distribución.
- No se han publicado benchmarks ni métricas de precisión en la información disponible, por lo que no se puede afirmar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-food101-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
