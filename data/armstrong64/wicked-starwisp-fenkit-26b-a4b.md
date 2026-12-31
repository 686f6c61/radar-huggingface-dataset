# armstrong64/Wicked-Starwisp-Fenkit-26B-A4B

## Resumen

Wicked-Starwisp-Fenkit-26B-A4B es un modelo de lenguaje multimodal de la familia Gemma 4, desarrollado por el usuario armstrong64 mediante la técnica de fusión de modelos (model merging). Se trata de un merge de cinco modelos preentrenados de arquitectura Gemma 4 26B-A4B, combinados con el método Karcher Mean (implementado en mergekit), que preserva la cabeza de salida independiente (untied output head) del modelo Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B mediante injerto residual alineado. El modelo está orientado a escritura creativa y conversación con personajes (role-play), incorporando capacidad de visión a través de su torre de imagen.

La relevancia del modelo radica en su enfoque de combinación selectiva: el autor busca equilibrar anclaje de personaje, prosa vívida, espontaneidad conversacional y solidez lógica, mezclando modelos con estilos divergentes. Al ser un merge de modelos Gemma 4 con arquitectura MoE (26B parámetros totales y 4B activos según el sufijo del nombre), ofrece la eficiencia computacional de un modelo de ~4B activos con la capacidad representacional de uno de 26B. El repositorio ocupa 53,1 GB en safetensors y cuenta con 213 descargas y 7 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con mezcla de expertos (MoE); torre de visión incluida |
| Parametros totales | 26B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 4B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q8_0 en embeddings, cabeza de salida, capas de atencion y MLPs densos compartidos), NVFP4-F8 (Basalt), imatrix GGUF (Bartowski) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16), GGUF, NVFP4-F8 |

## Arquitectura y entrenamiento

El modelo es un merge de cinco modelos base de la familia Gemma 4 26B-A4B: ReadyArt/Wicked-Stuff-26B-A4B-Final, Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B, TheDrummer/Orion-26B-A4B-v1.1, Vortex5/Fenrir-X-26B-A4B y SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP. Todas las capas del cuerpo (atención, routers, MLPs densos compartidos, expertos MoE, normalizaciones, torre de visión y embeddings de entrada) se fusionaron en precisión FP32 usando el método Karcher Mean sobre la hiperesfera unitaria con pesos iguales del 20%, y posteriormente se convirtieron a bfloat16.

La innovación técnica principal es el injerto residual alineado para preservar la cabeza de salida independiente (lm_head.weight), que solo el modelo Irrlicht posee entrenada por separado (los otros cuatro usan embeddings atados). Según el autor, la cabeza untied de Irrlicht se mantuvo al 85% de fuerza (con una mezcla leve) en lugar de diluirse al 20% como el resto, para conservar el anclaje de personaje. La inspección directa de pesos mostró que Wicked-Stuff, Irrlicht, Orion y Fenrir-X comparten embeddings de entrada bit-idénticos. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación como RLHF o DPO para los modelos base.

## Capacidades

- Generación de texto creativo en prosa y diálogo conversacional, con énfasis en escritura creativa y role-play.
- Capacidad de visión (image-text-to-text): el modelo incluye una torre de visión, lo que permite interpretar imágenes junto con texto.
- Anclaje de personaje reforzado: la preservación de la cabeza untied de Irrlicht ayuda a que los personajes mantengan su personalidad, incluyendo fricción, rechazo o rasgos negativos en lugar de plegarse a una complacencia por defecto.
- Razonamiento lógico y atención al detalle: heredado de Fenrir-X, con un estilo de razonamiento distinto al de Gemma.
- Espontaneidad y tono natural de chat: aportado por Kitchoon.
- Prosa vívida y estilo vivo: aportado por Orion.
- Contenido sin restricciones (uninhibited): aportado por Wicked-Stuff, con mayor apertura a temas intensos o desinhibidos.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o capacidades multilingües.

## Casos de uso

- Role-play y personajes persistentes: el modelo está diseñado para mantener la coherencia de personaje con una cabeza de salida untied que refuerza la adherencia a la personalidad, útil en aplicaciones de chat con personajes que deben mostrar carácter propio, fricción o posturas negativas.
- Escritura creativa y narrativa interactiva: la combinación de prosa vívida (Orion) y espontaneidad conversacional (Kitchoon) lo hace adecuado para generación de ficción, guiones y narrativa ramificada donde se busca estilo literario y fluidez.
- Plataformas de chat conversacional general: el merge busca un equilibrio entre inteligencia (Fenrir-X) y naturalidad (Kitchoon), adecuado para asistentes conversacionales con tono humano y espontáneo.
- Análisis de imágenes con descripción creativa: al incluir una torre de visión, puede procesar entradas image-text-to-text para describir imágenes con estilo narrativo o generar contenido a partir de ellas.
- Generación de contenido de ficción para adultos: la herencia de Wicked-Stuff aporta una orientación desinhibida hacia temas intensos, útil para plataformas de contenido creativo sin filtros.
- Experimentación en investigación sobre model merging: el modelo sirve como caso de estudio de fusión Karcher Mean con preservación de cabeza untied mediante injerto residual, así como de estrategias de cuantización (GGUF refinado con Hessian, DKL, NVFP4-F8).
- Despliegue en hardware consumer con GGUF cuantizados: con 4B parámetros activos y versiones GGUF de 14,20 GB a 18,24 GB, puede ejecutarse en GPUs de consumo para prototipado local de aplicaciones de chat y role-play.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio en safetensors ocupa 53,1 GB, por lo que la carga en precisión bfloat16 requieren aproximadamente 53 GB de VRAM. Las cuantizaciones GGUF disponibles reduce el tamaño a 14,20 GB, 15,75 GB y 18,24 GB, lo que permite inferencia con ~14-18 GB de VRAM.
- Pack NVFP4-F8 Basalt de 17,16 GiB orientado a GPUs RTX 50-series (Blackwell) con soporte NVFP4 nativo.
- GPUs recomendadas: A100/H100 (80 GB) para bfloat16 completo; RTX 4090 (24 GB) o RTX 4080 (16 GB) para cuantizaciones GGUF de menor tamaño; RTX 50-series para el pack NVFP4-F8.
- Cabe en GPU consumer: sí, con cuantizaciones GGUF (14,20 GB - 18,24 GB), en GPUs de 16 GB o superiores; la versión completa en bfloat16 no cabe en consumer.
- Opciones de despliegue: llama.cpp y Ollama mediante GGUF; vLLM y TGI no confirmados para la arquitectura Gemma 4 concretamente, aunque el pipeline image-text-to-text y la librería transformers sugieren compatibilidad con frameworks estándar. El pack NVFP4-F8 emplea Basalt (github.com/jesdga95/basalt).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wicked-Starwisp-Fenkit-26B-A4B (este) | 26B totales / 4B activos (no verificado) | no disponible | Benchmarks no publicados | no disponible | HF (213 descargas, 7 likes) |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B | 26B / 4B (según nombre) | no disponible | Parte de este merge; base con cabeza untied | no disponible | HF |
| TheDrummer/Orion-26B-A4B-v1.1 | 26B / 4B (según nombre) | no disponible | Parte de este merge; backbone RP | no disponible | HF |
| Vortex5/Fenrir-X-26B-A4B | 26B / 4B (según nombre) | no disponible | Parte de este merge; razonamiento y lógica | no disponible | HF |
| ReadyArt/Wicked-Stuff-26B-A4B-Final | 26B / 4B (según nombre) | no disponible | Parte de este merge; contenido sin filtros | no disponible | HF |
| SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP | 26B / 4B (según nombre) | no disponible | Parte de este merge; chat natural | no disponible | HF |

Los cinco modelos base son el término de comparación más directo, al ser los componentes de esta fusión; no se dispone de datos de benchmarks que permitan comparar su rendimiento relativo.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo ni de los cinco parentes, por lo que el uso comercial debe verificarse en los repositorios de origen antes de su empleo en producción.
- Benchmarks no publicados: no hay datos cuantitativos de rendimiento (MMLU, HumanEval, GSM8K, etc.) que permitan validar la calidad frente a alternativas.
- Idiomas no disponibles: no se confirma el conjunto de idiomas soportados, lo que limita la evaluación para aplicaciones multilingües.
- Longitud de contexto no disponible: se desconoce la ventana máxima, relevante para planificar casos de uso con contextos largos.
- Tamaño y parámetros: los datos de 26B totales y 4B activos provienen del nombre del modelo y no han sido verificados; el autor advierte que el recuento de parámetros no está verificado y no debe inferirse la VRAM del tamaño de los pesos.
- Riesgo de alucinación y lógica: uno de los parentes (Kitchoon) se describe como menos robusto estructuralmente y propenso a alucinar detalles; el merge busca mitigarlo con Fenrir-X, pero no hay evaluación cuantitativa del resultado.
- Comportamiento variable: al ser una fusión de modelos con estilos divergentes (incluido Wicked-Stuff, descrito como difícil de dirigir por sí solo), el comportamiento del resultado final puede variar según la configuración de muestreo; se recomienda temperatura 0.8-1.0, min-p 0.05 y top-k 64.
- Confusión de nombre: la model card del autor titula el modelo "Voidspark-26B-A4B", mientras que el ID del repositorio es Wicked-Starwisp-Fenkit-26B-A4B; conviene verificar la correspondencia entre nombres y versiones.
- Cuantizaciones: las versiones GGUF reducen el tamaño a 14-18 GB con posible pérdida de calidad respecto al bfloat16; el pack NVFP4-F8 requiere hardware Blackwell para funcionar de forma nativa.

## Enlaces

- Hugging Face (repositorio): https://huggingface.co/armstrong64/Wicked-Starwisp-Fenkit-26B-A4B
- GGUF propios: https://huggingface.co/armstrong64/Voidspark-26B-A4B-GGUF
- GGUF de Bartowski: https://huggingface.co/bartowski/armstrong64_Voidspark-26B-A4B-GGUF
- Pack NVFP4-F8 Basalt: https://huggingface.co/Chadwarden/armstrong64_Voidspark-26B-A4B-NVFP4-F8-basalt
- Modelo base: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Modelo base: https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-Final
- Modelo base: https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1
- Modelo base: https://huggingface.co/Vortex5/Fenrir-X-26B-A4B
- Modelo base: https://huggingface.co/SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP
- Paper del método Karcher Mean: https://arxiv.org/abs/2603.04972
- Repositorio mergekit: https://github.com/arcee-ai/mergekit
- Herramienta gguf-refine: https://github.com/AesSedai/gguf-refine
- Proyecto Basalt: https://github.com/jesdga95/basalt
