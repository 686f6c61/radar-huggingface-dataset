# Jialuo21/Imago-4B

## Resumen

Imago-4B es un modelo de generación de imágenes texto-a-imagen derivado de FLUX.2-klein-base-4B mediante un post-entrenamiento completo con aprendizaje por refuerzo (RL). Lo desarrolla el autor identificado como Jialuo21, con pesos publicados en el repositorio `Jialuo21/Imago-4B` y referencias al proyecto `shi-labs`. El objetivo declarado es mejorar la generación visual composicional: relaciones espaciales, recuento de objetos, atributos ligados y consistencia entre múltiples elementos de un prompt, aspectos donde los modelos de difusión suelen fallar.

Técnicamente es un transformer DiT (Diffusion Transformer) de aproximadamente 3.875 millones de parámetros, inicializado desde el modelo base de Black Forest Labs y ajustado con una receta de RL en dos fases sobre dos conjuntos de datos de prompts cortos y largos. Se distribuye únicamente como pesos del transformer en formato safetensors para la librería `diffusers`, y requiere cargarse junto al pipeline `Flux2KleinPipeline` del modelo base.

Su relevancia actual reside en que demuestra que el RL sobre un modelo de difusión de 4B puede mejorar de forma medible benchmarks de composicionalidad sin cambiar la arquitectura ni el pipeline de inferencia. El autor reporta una mejora de la media agregada de 73,8 a 82,7 puntos frente al modelo base, evaluada con un juez automático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT), familia FLUX.2 Klein |
| Parametros totales | 3.875.544.576 (~3,88B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionamiento por prompt de texto, sin longitud máxima publicada) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible (los prompts de ejemplo están en inglés) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`diffusion_pytorch_model.safetensors` + `config.json`) |
| Libreria | diffusers (`Flux2KleinPipeline`, `Flux2Transformer2DModel`) |
| Tamano del repositorio | 16,1 GB |
| Modelo base | black-forest-labs/FLUX.2-klein-base-4B |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base FLUX.2 Klein: un Diffusion Transformer que procesa el prompt de texto como condicionamiento y genera la imagen mediante un proceso iterativo de eliminación de ruido. Imago-4B no introduce cambios estructurales; es un ajuste de todos los parámetros del transformer (full-parameter) sobre los pesos originales. La inferencia se realiza con el pipeline estándar de `diffusers`, sustituyendo el transformer por los pesos ajustados y manteniendo el resto de componentes (VAE y codificador de texto) del modelo base.

La receta de entrenamiento combina varias técnicas. La recompensa es un "ProbScore" zero-shot calculado con Qwen3.5-9B, es decir, un modelo juez que puntúa la alineación entre prompt e imagen. El currículo es secuencial en dos etapas: 500 pasos sobre `shi-labs/Imago-Short` y 500 pasos sobre `shi-labs/Imago-Long`, con una tasa de aprendizaje de 1e-6. El algoritmo es DiffusionNFT con Tree Sampling (muestreo restringido a t en [0,8, 1,0]), DAVE aplicado en el bloque 14 de 25 y regularización NormReg con beta = 0,07. Destaca la ausencia explícita de classifier-free guidance y de penalización KL durante el entrenamiento.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts descriptivos, con soporte de resolución configurable (el ejemplo usa 1024x1024).
- Generación en múltiples relaciones de aspecto, desde 21:9 hasta 9:21, según la comparativa cualitativa del autor.
- Mejora específica en composicionalidad: relaciones espaciales, recuento, atributos y combinación de múltiples objetos en una misma escena.
- Mayor fidelidad a prompts largos y detallados, gracias a la segunda fase de entrenamiento sobre `Imago-Long`.
- Estilos artísticos diversos, según los ejemplos cualitativos publicados.
- Control de semilla mediante `torch.Generator`, lo que permite reproducibilidad.
- No se documentan capacidades de edición de imagen, inpainting, control por referencia, tool calling ni agentes.

## Casos de uso

- Ilustración editorial con requisitos composicionales estrictos: el modelo está optimizado para respetar relaciones espaciales y recuento de objetos, lo que resulta útil en encargos donde el brief especifica posiciones y cantidades concretas.
- Generación de material para prototipado de producto: escenas con varios elementos descritos en un prompt largo, aprovechando la fase de entrenamiento sobre prompts extensos.
- Contenido para formatos panorámicos y verticales: la mejora se mantiene en relaciones de aspecto de 21:9 a 9:21, adecuado para banners, stories y cabeceras web.
- Creación de fondos y escenarios complejos: prompts con iluminación, materiales y composición detallada, donde el ajuste RL mejora la coherencia global frente al base.
- Investigación en RL para modelos de difusión: los pesos y la receta publicada permiten reproducir o comparar variantes del algoritmo DiffusionNFT sobre una base de 4B.
- Evaluación comparativa de modelos T2I: sirve como referencia de un modelo de 4B ajustado con RL para contrastar con el base sin ajustar en benchmarks de composicionalidad.
- Generación de imágenes en pipelines locales con `diffusers`: al ser un transformer de 4B en bfloat16, puede integrarse en flujos de trabajo Python existentes sin cambiar la API del pipeline.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con Kimi-K2.6 como juez:

| Modelo | Media | T2I-CompBench | TIIF-Bench | SpatialGenEval | T2I-CoReBench | LPD-Bench | Arena-T2I-Hard | LongBench-T2I | DrawBench PickScore |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Imago-4B | 82,7 | 4,09 | 84,7 | 80,9 | 88,7 | 93,0 | 80,0 | 3,50 | 22,8 |
| FLUX.2-Klein-Base (4B) | 73,8 | 3,84 | 77,1 | 71,6 | 77,2 | 88,8 | 67,7 | 2,88 | 22,4 |

La mejora más pronunciada se da en Arena-T2I-Hard (+12,3 puntos), T2I-CoReBench (+11,5) y SpatialGenEval (+9,3). En DrawBench PickScore la diferencia es mínima (+0,4). No se han publicado resultados frente a modelos de otros laboratorios en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 8 GB solo para los pesos del transformer, más el codificador de texto y el VAE del pipeline base; en la práctica se recomienda un mínimo de 16 GB para ejecutar el pipeline completo a 1024x1024.
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090 (24 GB) para uso individual con margen.
- GPU de consumo: cabe en tarjetas de 24 GB; en tarjetas de 16 GB puede requerir descarga parcial de módulos o precisión reducida. No se documentan cuantizaciones oficiales que permitan bajar de ese umbral.
- Opciones de despliegue: `diffusers` con `Flux2KleinPipeline` es la vía documentada. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que en general no cubren modelos de difusión de este tipo.
- Latencia y throughput: no disponibles. El ejemplo usa 50 pasos de inferencia con `guidance_scale=4.0`, lo que sitúa la generación en el orden de segundos por imagen en GPU de gama alta, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Imago-4B | ~3,88B | Resolucion configurable; ratios 21:9 a 9:21 | Media 82,7 (juez Kimi-K2.6) | No disponible | Hugging Face, solo transformer |
| FLUX.2-klein-base-4B | ~4B | No disponible en la informacion | Media 73,8 (mismo juez) | No disponible | Hugging Face |
| Alternativas de 4B para T2I | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa publicada es contra el modelo base del que deriva. No se aportan datos frente a otros modelos de tamaño similar de otros autores.

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible; antes de cualquier uso comercial debe verificarse la licencia del repositorio y, por herencia, la del modelo base FLUX.2-klein-base-4B.
- El repositorio contiene únicamente los pesos del transformer; es imprescindible descargar el pipeline completo del modelo base, lo que incrementa el espacio en disco y las dependencias.
- Los benchmarks han sido generados por el propio autor con un juez automático (Kimi-K2.6); no se han validado con evaluaciones humanas independientes.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir elementos no solicitados, texto ilegible en la imagen o anatomías incorrectas, especialmente en escenas muy cargadas.
- No se documentan sesgos demográficos, culturales ni de estilo; al derivar de un modelo base no auditado en esta ficha, los sesgos de este se heredan.
- El soporte multilingüe no está documentado; los ejemplos y el entrenamiento parecen centrados en inglés, por lo que los prompts en castellano pueden rendir peor.
- No se especifican límites de longitud de prompt ni comportamiento con prompts muy largos más allá del conjunto `Imago-Long`.
- El número de descargas (62) y de likes (0) indica una adopción muy temprana; no hay evidencia de uso en producción ni informes de terceros.
- No hay cuantizaciones oficiales ni soporte documentado para herramientas de inferencia de bajo nivel, lo que limita el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jialuo21/Imago-4B
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Repositorio referenciado en la receta (ruta alternativa): https://huggingface.co/shi-labs/Imago-4B
- Conjunto de datos de la primera fase: https://huggingface.co/shi-labs/Imago-Short
- Conjunto de datos de la segunda fase: https://huggingface.co/shi-labs/Imago-Long
- Paper citado: "Unlocking Compositional Visual Generation via Reinforcement Learning" (no se proporciona URL en la información disponible)
- Documentación de diffusers: https://huggingface.co/docs/diffusers
