# alphaedge-ai/siglip2-so400m-patch16-512-spa-32768

## Resumen

`siglip2-so400m-patch16-512-spa-32768` es una version recortada (trimmed) del codificador vision-lenguaje `google/siglip2-so400m-patch16-512`, publicada por el usuario `alphaedge-ai`. Se ha reducido el vocabulario del tokenizador de 256.000 a 32.768 tokens eliminando los tokens poco frecuentes en espanol, lo que reduce el numero de parametros en un 22,63% (de 1.136.555.698 a 879.392.434) y el tamano del repositorio a 3,5 GB. El objetivo es obtener un modelo de similitud imagen-texto y clasificacion zero-shot mas ligero y orientado al idioma espanol.

El modelo mantiene la arquitectura SigLIP 2 con parches de 16x16 a resolucion 512, pero con un vocabulario especifico para espanol. Es relevante para desarrolladores que necesitan un codificador multimodal compacto, con licencia Apache 2.0 y despliegue sencillo mediante `sentence-transformers` o `transformers`, en aplicaciones de recuperacion imagen-texto, etiquetado automatico y clasificacion zero-shot en castellano.

La mineria del vocabulario se realizo sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El modelo se distribuye como cuantizacion del modelo base (relacion `quantized` en los metadatos del Hub).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, ViT con parches 16x16 a 512 px) |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo es una version trimmed del base, no una cuantizacion numerica) |
| Idiomas soportados | es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-so400m-patch16-512`, un codificador vision-lenguaje de la familia SigLIP 2 presentada en el paper arXiv:2502.14786 ("SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features"). La arquitectura emplea un codificador de vision basado en transformer con parches de 16x16 y resolucion de entrada de 512, junto con un codificador de texto, entrenados con la funcion de perdida sigmoidea caracteristica de SigLIP.

La innovacion de esta version concreta es el proceso de *trimming* del vocabulario: se minaron 200.000 textos en espanol del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas frecuentes y recortar el vocabulario de 256.000 a 32.768 tokens (una reduccion del 87,20%). Esto elimina las filas correspondientes de la matriz de embeddings del codificador de texto, reduciendo el total de parametros en un 22,63%. No se especifican en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificacion de imagenes zero-shot mediante etiquetas candidatas en espanol.
- Similitud imagen-texto (embeddings conjuntos para recuperacion y ranking).
- Generacion de embeddings de imagen y de texto por separado con `sentence-transformers`.
- Recuperacion multimodal (busqueda texto-a-imagen e imagen-a-texto) en espanol.
- Soporte de pipeline `zero-shot-image-classification` en `transformers`.
- Capacidad multilingue limitada: el vocabulario recortado esta optimizado para espanol y puede degradarse en otros idiomas.
- No dispone de generacion de texto, tool calling, agentes ni modo de razonamiento (es un codificador, no un modelo generativo).

## Casos de uso

- Etiquetado automatico de catalogos de producto: el modelo permite clasificar imagenes de producto contra etiquetas candidatas en espanol sin entrenamiento adicional, gracias a la clasificacion zero-shot.
- Busqueda visual en comercio electronico: generando embeddings de imagen y de consultas de texto en castellano, se puede implementar recuperacion imagen-texto con un modelo de 879 millones de parametros y 3,5 GB de pesos.
- Moderacion de contenido visual: clasificacion zero-shot de imagenes contra categorias definidas en espanol, con despliegue en GPU de gama media.
- Organizacion de archivos multimedia: similitud imagen-texto para etiquetar y agrupar imagenes por descripciones en castellano.
- Sistemas de recomendacion multimodal: uso de los embeddings conjuntos para calcular afinidad entre imagenes y descripciones textuales de usuario.
- Accesibilidad: generacion de descripciones o etiquetas de imagen en espanol mediante ranking de candidatos textuales.
- Investigacion en vision-lenguaje en espanol: modelo ligero y con licencia Apache 2.0 para experimentos de retrieval y clasificacion con menos requisitos de memoria que el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en fp16 para los 879 millones de parametros, mas el overhead de activaciones y del procesador de imagenes a 512 px; el repositorio ocupa 3,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en fp16; A100, H100 o L4 para despliegues por lotes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090 o superiores.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y servidores de inferencia compatibles con modelos de `transformers`; no se documentan integraciones especificas con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia |
|---|---|---|---|---|
| `alphaedge-ai/siglip2-so400m-patch16-512-spa-32768` | 879.392.434 | 32.768 | es | apache-2.0 |
| `google/siglip2-so400m-patch16-512` | 1.136.555.698 | 256.000 | multilingue | apache-2.0 (segun el modelo base) |
| Otros codificadores SigLIP 2 recortados | no disponible | no disponible | no disponible | no disponible |

El modelo comparado directamente es su base `google/siglip2-so400m-patch16-512`: este ultimo tiene un 22,63% mas de parametros y un vocabulario 7,8 veces mayor, pero no esta especializado en espanol. La version trimmed sacrifica cobertura multilingue a cambio de menor huella de memoria.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens poco frecuentes en espanol; el rendimiento en otros idiomas puede degradarse notablemente.
- Al ser un modelo derivado por trimming, puede presentar diferencias de rendimiento respecto al modelo base no documentadas en la informacion disponible.
- No es un modelo generativo: no produce texto libre, solo embeddings y puntuaciones de similitud o clasificacion.
- Riesgo de sesgos heredados del modelo base y del corpus de mineria (`lbourdois/fineweb-2-trimming`); no se documentan analisis de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/siglip2-so400m-patch16-512`.
- El modelo tiene pocas descargas (24) y ningun "like" en el Hub, por lo que su validacion en produccion es limitada.
- No se documentan resultados de benchmarks que respalden el rendimiento tras el recorte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-spa-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
