# gatilin/nemochonk-nano-95b-a7b-preview-vision-encoder

## Resumen

`gatilin/nemochonk-nano-95b-a7b-preview-vision-encoder` es un checkpoint de componente extraido de la rama visual del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Lo publica el usuario de la comunidad `gatilin` y contiene unicamente el codificador de vision (vision encoder) y el conector (adapter) que proyecta las caracteristicas visuales hacia el espacio del modelo de lenguaje; los pesos de lenguaje y el codigo de generacion quedan excluidos. El repositorio se publico el 21 de diciembre de 2026 y no registra descargas ni "likes" en el momento de la consulta.

El componente ocupa 1.669.615.616 parametros en BF16 (unos 3,3 GB repartidos en 17 ficheros safetensors) y su proposito es la extraccion de caracteristicas de imagen (`feature-extraction`) para analisis de representaciones e integracion con arquitecturas compatibles. Se trata de un artefacto tecnico de investigacion, no de un modelo listo para generar texto ni para tareas de vision-lenguaje de extremo a extremo.

Su relevancia es acotada pero util: permite estudiar o reutilizar la torre visual de un modelo Mistral de gran escala sin descargar el checkpoint completo, con nombres de tensor originales preservados y metadatos de validacion incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (30 bloques, 16 cabezas, anchura 2048, parches RGB 14x14) con RMSNorm pre-proyector, fusion de parches 2x2 aprendida y adaptador de dos capas |
| Parametros totales | 1.669.615.616 |
| Parametros activos | no disponible (no es un modelo MoE; el checkpoint base si lo es, pero este componente no) |
| Longitud de contexto | no disponible (es un codificador de vision, no un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (tensores nativos en BF16; el ejemplo de carga usa FP32 en CPU) |
| Idiomas soportados | no disponibles (componente visual sin capacidad linguistica) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other` en el Hub) |
| Formato de pesos | safetensors (17 ficheros, indice en `model.safetensors.index.json`) |
| Dimension de salida | 3072 |
| Bloques transformer | 30 |
| Tensores BF16 nativos | 276 |

## Arquitectura y entrenamiento

El componente reproduce la ruta visual del modelo base: un Vision Transformer de 30 capas con 16 cabezas de atencion, anchura de 2048 y parches RGB de 14x14. Antes del proyector se aplica un RMSNorm y una fusion de parches 2x2 aprendida; a continuacion, un adaptador de dos capas proyecta las caracteristicas hasta una anchura de salida de 3072. El cargador de referencia emplea la implementacion Pixtral de Transformers con activacion SiLU y GELU aproximada por tangente hiperbolica en el adaptador.

No se dispone de informacion sobre el entrenamiento de este componente: la model card no detalla numero de tokens, composicion del dataset ni si hubo etapas de ajuste tipo RLHF o DPO. Lo que si se documenta es el proceso de extraccion: los tensores se filtraron y re-fragmentaron conservando los nombres originales y los bytes BF16, con lecturas por rangos desde el checkpoint upstream de Hugging Face y un espejo de ModelScope de tamano y SHA-256 coincidentes. Se verificaron cabeceras y muestras de bytes por fragmento, pero no se recalculo el digest completo del fichero padre.

La validacion incluida cubre la carga estricta de todos los tensores por modulo y una pasada en FP32 sobre CPU con cuatro imagenes de COCO128 redimensionadas a 56x56. Todas las capas y la salida final fueron finitas; cada imagen produjo cuatro tokens fusionados y la salida empaquetada tuvo forma [16, 3072]. La propia model card advierte de que esta prueba de humo no mide precision, rendimiento en video ni paridad con el modelo completo.

## Capacidades

- Extraccion de caracteristicas visuales: genera tokens de imagen (embeddings) a partir de entradas RGB.
- Tokenizacion visual con fusion de parches 2x2: reduce la secuencia de parches antes de proyectar al espacio de 3072 dimensiones.
- Integracion en arquitecturas de vision-lenguaje compatibles mediante un cargador visual externo.
- Analisis de representaciones: util para inspeccionar las activaciones de la torre visual de un modelo Mistral de gran escala.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, agentes ni capacidades multilingues: es un componente, no un modelo conversacional.
- No incluye codigo de generacion ni pesos de lenguaje; requiere un loader especifico (`component.py`).

## Casos de uso

- Analisis de representaciones visuales: cargar el modelo con `component.py` y extraer los tokens de salida para estudiar como se distribuyen las caracteristicas de imagen en el espacio de 3072 dimensiones, por ejemplo para diagnostico de capas o visualizacion de embeddings.
- Investigacion de arquitecturas VLM: reutilizar la torre visual y el adaptador como bloque congelado al prototipar nuevos conectores o cabezas de tarea sobre un backbone Mistral, evitando descargar el checkpoint completo de 95B.
- Auditoria de componentes upstream: comparar los tensores extraidos con el checkpoint original usando `extraction.json` y `validation.json` para verificar integridad en flujos de reproducibilidad.
- Extraccion de caracteristicas para recuperacion de imagenes: generar embeddings por imagen (salida de 3072 dimensiones tras la fusion 2x2) y usarlos en indices vectoriales para busqueda por similitud en conjuntos pequenos o medianos.
- Prototipado de clasificadores lineales sobre caracteristicas visuales: congelar el encoder y entrenar cabezas ligeras para tareas de clasificacion o deteccion sobre datasets propios.
- Integracion en pipelines de evaluacion de modelos: usar el componente como referencia de la rama visual al comparar variantes del modelo base o al medir el impacto de cambios en el adaptador.
- Estudio de eficiencia de tokenizacion visual: analizar el efecto de la fusion 2x2 (cuatro tokens fusionados por imagen en la prueba de humo con 56x56) sobre el coste computacional en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es una prueba de humo cualitativa (cuatro imagenes de COCO128 a 56x56, salida [16, 3072], valores finitos), que la propia model card indica que no mide precision ni paridad con el modelo completo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,3 GB en BF16 para los pesos; en FP32 (configuracion por defecto del cargador en CPU) el requisito se duplica hasta unos 6,7 GB, mas activaciones.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 son suficientes y dejan margen para lotes mayores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 8 GB o mas en BF16; en FP32 conviene disponer de 12 GB o mas.
- Opciones de despliegue: el ejemplo oficial usa PyTorch con Transformers 5.21.1, safetensors, NumPy, Pillow y torchvision, cargando desde el directorio del snapshot con `component.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un componente visual sin codigo de generacion no son aplicables directamente.
- Latencia y throughput estimados: no disponibles. La validacion solo reporta una pasada en FP32 sobre CPU con imagenes de 56x56, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/nemochonk-nano-95b-a7b-preview-vision-encoder | 1.669.615.616 (solo torre visual + adaptador) | no disponible | sin benchmarks publicados | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | no disponible en la informacion (modelo base multimodal de 95B, MoE A7B) | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (upstream) |
| Codificadores de vision de VLMs comparables (p. ej. Pixtral, Llama 3.2 Vision) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que procede el componente, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de componente: no genera texto ni ejecuta tareas de vision-lenguaje por si solo; necesita un cargador visual y, para uso completo, el modelo de lenguaje correspondiente.
- La prueba de humo incluida no mide precision, rendimiento en video ni paridad con el modelo completo; no debe interpretarse como validacion funcional.
- No se recalculo el digest completo del fichero padre durante la extraccion; la integridad se verifico por cabeceras, muestras de bytes y SHA-256 publicados de los ficheros upstream.
- Licencia `mistral-5-ecosystem-open-weight-license` con condiciones comerciales separadas para operadores de modelo como servicio y grandes organizaciones; revisar `LICENSE.md` antes de cualquier uso comercial.
- Al ser un modelo de la comunidad con 0 descargas y 0 "likes", no hay evidencia de uso en produccion ni soporte mantenido.
- No se documentan sesgos, tasas de alucinacion ni cobertura idiomatica; al no incluir modulo linguistico, estas categorias no aplican directamente, pero los sesgos del dataset de entrenamiento visual upstream podrian persistir en las representaciones.
- El ejemplo de carga fija la entrada a 224x224 con normalizacion CLIP y la validacion uso 56x56; no se especifican resoluciones nativas soportadas ni comportamiento con otras relaciones de aspecto.
- Requiere Transformers 5.21.1 y versiones concretas de dependencias; la compatibilidad con versiones anteriores o posteriores no esta garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatilin/nemochonk-nano-95b-a7b-preview-vision-encoder
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revision concreta del modelo base citada en la model card: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/001e8a39c5a0559a4da5683056bcc5547f0a2a18
- Ficheros de referencia en el repositorio: `component.py`, `model.safetensors.index.json`, `source_config.json`, `extraction.json`, `validation.json`, `LICENSE.md` (dentro del snapshot del repositorio)
