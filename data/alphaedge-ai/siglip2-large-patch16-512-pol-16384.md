# alphaedge-ai/siglip2-large-patch16-512-pol-16384

## Resumen

`siglip2-large-patch16-512-pol-16384` es una version recortada (trimmed) del encoder vision-lenguaje `google/siglip2-large-patch16-512` de Google, publicada por `alphaedge-ai`. El modelo aplica la tecnica de trimming de vocabulario para reducir el vocabulario del tokenizador de 256.000 a 16.384 tokens, optimizandolo para el idioma polaco. El resultado es un modelo un 27,81% mas pequeno en numero de parametros (636.946.434 frente a 882.313.218) y con una huella de memoria notablemente menor, manteniendo un comportamiento esperado similar al original en tareas de vision-lenguaje en polaco.

El modelo se distribuye en formato `safetensors` bajo la libreria `sentence-transformers` y esta pensado para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen. Su relevancia actual radica en que permite desplegar un encoder SigLIP 2 de calidad en entornos con recursos limitados cuando el unico idioma de interes es el polaco, a costa de perder cobertura en otros idiomas cuyos tokens fueron eliminados del vocabulario.

La arquitectura subyacente es SigLIP 2, un encoder vision-lenguaje con patch size 16 y resolucion de entrada 512, descrito en el paper arXiv:2502.14786. La reduccion de vocabulario se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder vision-lenguaje, patch size 16, resolucion 512) |
| Parametros totales | 636.946.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base figura como cuantizado en los metadatos del Hub) |
| Idiomas soportados | pl (polaco) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (reduccion del 93,60% respecto a los 256.000 del original) |
| Tamano del repo | 2,5 GB |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google, un encoder vision-lenguaje disenado para comprension semantica, localizacion y caracteristicas densas, con mejoras sobre SigLIP original en tareas multilingues. El modelo base `google/siglip2-large-patch16-512` emplea parches de 16x16 sobre imagenes de 512x512 y un tokenizador con 256.000 tokens.

La innovacion principal de esta variante es el trimming de vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en polaco y se recorto el vocabulario a 16.384 tokens. Esto reduce el numero de parametros en 27,81% y disminuye el consumo de memoria, manteniendo el resto de la arquitectura y los pesos del encoder visual y de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Clasificacion de imagenes zero-shot: permite asignar etiquetas candidatas en polaco a una imagen sin entrenamiento adicional.
- Similitud texto-imagen: genera embeddings de imagenes y textos para calcular similitudes coseno, util en recuperacion y busqueda multimodal.
- Comprension semantica de imagenes en polaco.
- Localizacion y caracteristicas densas heredadas de SigLIP 2 (segun el paper del modelo base).
- Soporte de pipeline `zero-shot-image-classification` en Transformers.
- Integracion con `sentence-transformers` para codificacion de imagenes y textos.
- Capacidades multilingues limitadas: solo polaco; el resto de idiomas puede degradarse por la eliminacion de tokens.
- No se dispone de informacion sobre tool calling, agentes o modos de razonamiento (no aplica a un encoder vision-lenguaje).

## Casos de uso

- Clasificacion automatica de imagenes en polaco: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en polaco para categorizar productos, documentos o imagenes sin entrenar un clasificador especifico. Adecuado por su reducido tamano y soporte nativo de polaco.
- Busqueda multimodal en polaco: generar embeddings de imagenes y textos en polaco con `sentence-transformers` y calcular similitudes para construir un motor de busqueda texto-imagen en aplicaciones con contenido polaco.
- Moderacion de contenido visual: clasificar imagenes en categorias definidas en polaco para filtrar contenido en plataformas dirigidas al mercado polaco, aprovechando la ventana de contexto visual de 512x512.
- Etiquetado automatico de catalogos: asignar etiquetas en polaco a imagenes de productos en comercio electronico, reduciendo el coste de anotacion manual gracias a la inferencia zero-shot.
- Sistemas de recomendacion visual: calcular embeddings de imagenes y descripciones en polaco para recomendar productos o contenido similar en funcion de similitud semantica.
- Accesibilidad y descripcion de imagenes: emparejar imagenes con descripciones textuales en polaco para generar alternativas o clasificar contenido visual en aplicaciones de accesibilidad.
- Analisis de documentos escaneados: clasificar imagenes de documentos en polaco por tipo (factura, recibo, formulario) mediante etiquetas candidatas, con un modelo ligero desplegable en infraestructura modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 636.946.434 parametros; en precision completa (fp32) requiere aproximadamente 2,5 GB de VRAM, en fp16/bf16 alrededor de 1,3 GB, y en cuantizacion de 8 bits aproximadamente 0,7 GB. No se dispone de cifras oficiales de latencia ni throughput.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; GPU de datacenter como A100 o H100 no son necesarias para inferencia estandar, aunque pueden usarse para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con 8 GB o mas de VRAM; tambien en GPUs integradas con suficiente memoria compartida para inferencia en fp16 o cuantizada.
- Opciones de despliegue: Transformers (`pipeline`), `sentence-transformers`, y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no confirmado en la informacion disponible). vLLM y TGI no estan confirmados para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-pol-16384` | 636.946.434 | 16.384 | pl | apache-2.0 | Version trimmed para polaco |
| `google/siglip2-large-patch16-512` | 882.313.218 | 256.000 | multilingue | apache-2.0 | Modelo base original |
| `google/siglip2-base-patch16-512` | no disponible en la informacion | no disponible | multilingue | apache-2.0 | Variante base de SigLIP 2 |
| `google/siglip-so400m-patch14-384` | no disponible en la informacion | no disponible | multilingue | apache-2.0 | Generacion anterior de SigLIP |

El modelo trimmed ofrece un 27,81% menos de parametros que el original y una reduccion del 93,60% en vocabulario, a cambio de perder cobertura multilingue. Frente a variantes base de SigLIP 2, el modelo trimmed large conserva la capacidad del encoder large pero con menor huella de memoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de informacion especifica sobre sesgos del modelo; al derivar de SigLIP 2, hereda los sesgos del modelo base y del dataset de mineria.
- Riesgo de alucinacion: al ser un encoder vision-lenguaje para clasificacion y similitud, no genera texto libre; el riesgo de alucinacion se limita a clasificaciones erroneas en etiquetas candidatas.
- Limitaciones de contexto o idioma: el modelo esta optimizado exclusivamente para polaco; el rendimiento en otros idiomas puede degradarse significativamente porque los tokens no comunes en polaco fueron eliminados del vocabulario.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribucion y sin garantias; revisar los terminos del modelo base `google/siglip2-large-patch16-512` por si aplican condiciones adicionales.
- Caveats para produccion: el modelo tiene 19 descargas y 0 likes en el Hub, lo que sugiere poca validacion comunitaria; se recomienda evaluar en el dominio objetivo antes de desplegar. La reduccion de vocabulario puede afectar a la tokenizacion de terminos tecnicos o extranjeros en polaco. No se dispone de datos de benchmarks que confirmen el rendimiento esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-pol-16384
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Imagen de estadisticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/siglip2-large-patch16-512-16384.png
