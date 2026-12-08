# MarBad/metaclip-2-worldwide-m16-384-eng-16384-flickr30k-train

## Resumen

MarBad/metaclip-2-worldwide-m16-384-eng-16384-flickr30k-train es una variante del modelo MetaCLIP 2 Worldwide de Meta, concretamente del checkpoint con parche de 16 px y resolucion de imagen 384 px. La modificacion consiste en un recorte del vocabulario del tokenizador de texto: se conservan unicamente 16.384 tokens seleccionados a partir de su frecuencia en el split de entrenamiento de Flickr30k. El resto de pesos del modelo se mantiene identico a la base facebook/metaclip-2-worldwide-m16-384.

El modelo pertenece a la familia MetaCLIP 2, orientada a representaciones conjuntas imagen-texto (contrastive vision-language) entrenadas a escala web multilingue. Al tratarse de un recorte de vocabulario, el interes practico esta en reducir el tamano de la matriz de embeddings de texto y acelerar el preprocesado del tokenizador, manteniendo la promesa de que los textos cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base.

El checkpoint tiene 85.301.760 parametros en formato safetensors y ocupa 0,3 GB. Es un modelo de nicho, sin descargas ni likes en el momento de la consulta, y la model card esta redactada en frances. No se documentan resultados de evaluacion ni condiciones de licencia propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language contrastivo (MetaCLIP 2), parche 16 px, resolucion 384 px |
| Parametros totales | 85.301.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de representacion, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible; el recorte de vocabulario se hizo sobre textos en ingles de Flickr30k |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base facebook/metaclip-2-worldwide-m16-384 es un codificador dual imagen-texto de tipo CLIP, con un encoder visual de parche 16 px a 384 px de resolucion y un encoder de texto transformer. La variante aqui descrita no reentrena la red: parte de los pesos del modelo base y sustituye el vocabulario del tokenizador por un subconjunto de 16.384 tokens minados sobre el split de entrenamiento de Flickr30k. Segun la model card, los textos enteramente cubiertos por el vocabulario reducido generan exactamente los mismos vectores que la base.

No se proporciona informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset de MetaCLIP 2 ni si hubo etapas de alineacion adicionales. Tampoco se detalla el criterio exacto de minado mas alla de la frecuencia sobre flickr30k-train y el objetivo de 16.384 tokens.

## Capacidades

- Representaciones conjuntas imagen-texto para tareas de retrieval, zero-shot classification y similitud semantica entre modalidades.
- Extraccion de embeddings de imagen con parche de 16 px y entrada de 384 px.
- Extraccion de embeddings de texto con vocabulario reducido a 16.384 tokens.
- Equivalencia funcional con el modelo base para textos cuyos tokens esten todos presentes en el vocabulario recortado.
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Soporte multilingue: no disponible; el recorte se deriva de un corpus en ingles.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Busqueda semantica de imagenes por texto en ingles: indexar un catalogo con embeddings visuales y consultar con descripciones textuales cubiertas por el vocabulario reducido, obteniendo los mismos vectores que el modelo base.
- Filtrado y deduplicacion de datasets imagen-texto: calcular similitud coseno entre pares para descartar pares mal alineados en pipelines de curacion.
- Zero-shot classification de imagenes: construir clasificadores con prompts textuales en ingles y comparar embeddings sin entrenamiento supervisado.
- Moderacion de contenido visual asistida: puntuar la correspondencia entre una imagen y una politica de texto predefinida mediante similitud de embeddings.
- Prototipado en entornos con recursos limitados: al reducir el vocabulario, el tokenizador y la matriz de embeddings de texto ocupan menos, lo que facilita pruebas en maquinas modestas.
- Investigacion sobre recorte de vocabulario: comparar el comportamiento del modelo base frente a la variante recortada para estudiar el impacto del vocabulario en tareas downstream.
- Generacion de metadatos de imagen en ingles: etiquetado automatico por recuperacion del texto mas cercano de un banco de descripciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 0,3 GB en safetensors; la inferencia en fp32 requiere aproximadamente 0,4 GB solo para pesos, mas activaciones.
- Cabe en cualquier GPU consumer con al menos 2 GB de VRAM, incluidas GTX 1650, RTX 3060, RTX 4060 o superiores.
- GPU recomendadas para lotes grandes: A100, H100, L40S o RTX 4090 para maximizar throughput en indexacion masiva.
- Despliegue posible con PyTorch nativo, Hugging Face Transformers, ONNX Runtime o TensorRT; no se documentan integraciones con vLLM, llama.cpp u Ollama, que estan orientadas a modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-m16-384-eng-16384-flickr30k-train | 85,3 M | no aplica | 384 px | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-m16-384 | no disponible en la informacion | no aplica | 384 px | no disponible | Hugging Face |
| OpenAI CLIP ViT-B/32 | no disponible en la informacion | no aplica | 224 px | no disponible | Hugging Face |
| SigLIP base | no disponible en la informacion | no aplica | 224-384 px | no disponible | Hugging Face |

La comparativa se limita a la categoria de codificadores imagen-texto contrastivos. No se dispone de datos de rendimiento comparado para esta variante recortada.

## Limitaciones y advertencias

- El recorte de vocabulario implica que cualquier texto con tokens fuera del subconjunto de 16.384 puede tokenizarse de forma distinta al modelo base, degradando la equivalencia de embeddings.
- El vocabulario se mino sobre Flickr30k-train en ingles; su cobertura en otros dominios o idiomas es incierta.
- No hay datos de evaluacion que confirmen el rendimiento en retrieval, zero-shot o tareas downstream tras el recorte.
- Riesgo de sesgos heredados del modelo base MetaCLIP 2, no documentados en esta ficha.
- La licencia no esta declarada en la informacion disponible; verificar antes de cualquier uso comercial.
- Modelo de investigacion con cero descargas y cero likes: no hay evidencia de uso en produccion.
- No es apto para generacion de texto, agentes ni tareas de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-m16-384-eng-16384-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-m16-384
