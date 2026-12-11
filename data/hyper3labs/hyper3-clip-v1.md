# hyper3labs/hyper3-clip-v1

## Resumen

Hyper3-clip-v1 es un modelo de extraccion de caracteristicas vision-lenguaje desarrollado por hyper3labs. Su particularidad es que proyecta las representaciones conjuntas de imagen y texto en un espacio de embeddings hiperbolico en lugar del espacio euclideo habitual de CLIP. Esto permite representar jerarquias y relaciones semanticas de tipo arbol (por ejemplo, taxonomias de categorias) con mucha mayor fidelidad que los embeddings planos, algo relevante para recuperacion, clasificacion jerarquica y organizacion de grandes catalogos multimodales.

El modelo se distribuye a traves de la libreria transformers con codigo personalizado (`hyper3_clip`), pesos en safetensors y un total de 149.620.992 parametros (aproximadamente 150 millones, en la linea de un CLIP de tamano base). El repositorio ocupa 1,2 GB y esta sujeto a acceso restringido: es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Es relevante ahora porque la comunidad esta explorando alternativas a los embeddings euclideos para tareas de recuperacion y agrupamiento donde la estructura jerarquica importa. Un CLIP hiperbolico ofrece esa geometria sin cambiar el pipeline de inferencia habitual, aunque la documentacion publica disponible sobre su entrenamiento y rendimiento es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje tipo CLIP con proyeccion a espacio hiperbolico (tag `hyper3_clip`, `custom_code`) |
| Parametros totales | 149.620.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo de extraccion de caracteristicas vision-lenguaje con arquitectura de tipo CLIP, implementada mediante codigo personalizado (`hyper3_clip`) dentro de transformers. La innovacion declarada es la proyeccion de los embeddings conjuntos imagen-texto a un espacio hiperbolico, orientado a representar estructura jerarquica. No se especifican en la informacion proporcionada el tamano del encoder visual, el encoder de texto, la dimension del embedding, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Tampoco se documentan detalles sobre la funcion de perdida hiperbolica empleada, la curvatura del espacio o el procedimiento de entrenamiento. El tag `arxiv:2608.29313` apunta a un paper asociado, pero su contenido no forma parte de la informacion disponible.

## Capacidades

- Extraccion de embeddings conjuntos de imagen y texto en un espacio hiperbolico.
- Recuperacion imagen-texto y texto-imagen (image-text retrieval).
- Representacion de relaciones jerarquicas y taxonomicas entre conceptos.
- Agrupamiento y clasificacion en espacio hiperbolico.
- Pipeline de `feature-extraction` en transformers.
- Soporte multilingue: no disponible.
- Tool calling, agentes o razonamiento multi-paso: no disponible (no es un modelo generativo).

## Casos de uso

- Recuperacion multimodal en catalogos de producto: generar embeddings hiperbolicos de imagenes y descripciones para que productos de una misma rama taxonomica queden proximos, mejorando la precision en busquedas por categoria.
- Organizacion jerarquica de bibliotecas de imagenes: usar la geometria hiperbolica para construir arboles de categorias a partir de los embeddings sin supervision adicional.
- Moderacion y clasificacion de contenido visual: comparar la representacion de una imagen con prototipos textuales de categorias sensibles en el espacio hiperbolico.
- Deduplicacion y near-duplicate detection: agrupar imagenes semanticamente similares mediante distancias hiperbolicas.
- Enriquecimiento de motores de busqueda internos: indexar embeddings de imagenes y textos en una base vectorial compatible con metricas hiperbolicas para busqueda semantica.
- Investigacion en representacion del lenguaje y la vision: banco de pruebas para estudiar si la geometria hiperbolica mejora tareas de recuperacion frente a CLIP euclideo.
- Etiquetado asistido de datasets: asignar etiquetas jerarquicas a imagenes nuevas por proximidad a nodos del arbol aprendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB solo para pesos; en fp16/bf16, unos 0,3 GB. El consumo real dependera del encoder visual y del preprocesado de imagenes.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, entre otras.
- GPU de datacenter (A100, H100) no necesarias para inferencia; utiles para indexacion a gran escala por throughput.
- Despliegue mediante transformers con `trust_remote_code=True` por el codigo personalizado; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Espacio de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyper3-clip-v1 | 149,6 M | no disponible | Hiperbolico | openmdw-1.0 | Gated en HF |
| CLIP ViT-B/32 (OpenAI) | ~151 M | 77 tokens de texto | Euclideo | MIT | Abierto |
| SigLIP base | ~203 M | 64 tokens de texto | Euclideo | Apache 2.0 | Abierto |

La comparacion se limita a parametros y tipo de espacio de embedding, ya que no hay datos de rendimiento publicados para hyper3-clip-v1 en la informacion disponible.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de la descarga.
- No es un modelo generativo: no produce texto ni responde a instrucciones; solo genera embeddings.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del repositorio; conviene auditar antes de usarlo en produccion.
- No se documentan sesgos conocidos, pero al derivar de un enfoque tipo CLIP es probable que herede sesgos de los datos de entrenamiento, que no se detallan.
- No hay informacion sobre cobertura idiomatica ni sobre el comportamiento en idiomas distintos del ingles.
- La licencia openmdw-1.0 debe revisarse antes de uso comercial; no se detallan sus terminos en la informacion disponible.
- No se documentan tasas de error, calibracion ni robustez; el uso en produccion exige evaluacion propia.
- La geometria hiperbolica puede requerir adaptaciones en las bases vectoriales y en las metricas de distancia habituales (coseno, producto escalar), lo que complica la integracion con infraestructura existente.

## Enlaces

- Hugging Face: https://huggingface.co/hyper3labs/hyper3-clip-v1
- Paper referenciado (tag): arxiv:2608.29313 (no se dispone de URL verificada en la informacion proporcionada)
