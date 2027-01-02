# jjmm/Qwen3-VL-32B-Instruct

## Resumen

Qwen3-VL-32B-Instruct es la variante densa de 32.000 millones de parametros de la familia Qwen3-VL, el modelo de vision-lenguaje de la serie Qwen desarrollada por Alibaba Qwen Team. Resuelve tareas de comprension y generacion multimodal (image-text-to-text) con contexto nativo de 256K tokens ampliable a 1M, lo que permite procesar libros completos y videos de varias horas con indexacion a nivel de segundo. Esta ficha documenta el repositorio `jjmm/Qwen3-VL-32B-Instruct`, que es una copia (mirror) del modelo original `Qwen/Qwen3-VL-32B-Instruct` publicado bajo licencia Apache-2.0; el conteo de parametros en los metadatos del Hub es de 33.357.390.064 pesos y el tamano del repositorio es de 66,7 GB en safetensors.

La relevancia actual del modelo radica en sus capacidades de agente visual (operacion de interfaces graficas de PC y movil), percepcion espacial 2D/3D, OCR en 32 idiomas, generacion de codigo visual (Draw.io, HTML/CSS/JS a partir de imagenes o videos) y razonamiento multimodal en STEM y matematicas. Incorpora innovaciones arquitectonicas como Interleaved-MRoPE, DeepStack y alineacion texto-marca temporal. El repositorio mirror tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la fuente canonica es el repositorio de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL); ViT con DeepStack + LLM denso; Interleaved-MRoPE y alineacion texto-marca temporal |
| Parametros totales | 33.357.390.064 (aprox. 33,4B, segun metadatos del Hub) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256K nativo, ampliable a 1M |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible (OCR en 32 idiomas segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Qwen3-VL-32B-Instruct es un modelo denso de la familia Qwen3-VL con codificador visual ViT acoplado a un LLM de 32B parametros. La model card destaca tres actualizaciones arquitectonicas: Interleaved-MRoPE, que distribuye la frecuencia completa sobre tiempo, anchura y altura mediante embeddings posicionales robustos para razonamiento de video de largo horizonte; DeepStack, que fusiona caracteristicas ViT de multiples niveles para capturar detalles finos y mejorar el alineamiento imagen-texto; y alineacion texto-marca temporal, que sustituye a T-RoPE para localizacion precisa de eventos anclada a marcas de tiempo.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. Si se indica que el preentrenamiento visual ampliado permite reconocer celebridades, anime, productos, monumentos y flora/fauna, y que el OCR cubre 32 idiomas (frente a 19 en la generacion anterior), con mejoras en condiciones de baja luz, desenfoque e inclinacion.

## Capacidades

- Generacion de texto y comprension de lenguaje natural a la par que LLMs puros, segun la model card.
- Comprension de imagen y video (image-text-to-text), incluido razonamiento sobre video de varias horas.
- OCR ampliado a 32 idiomas con mejor tolerancia a baja luminosidad, desenfoque, inclinacion y caracteres raros o antiguos.
- Percepcion espacial avanzada: juicio de posiciones de objetos, puntos de vista y oclusiones, grounding 2D y grounding 3D para IA encarnada.
- Agente visual: reconoce elementos de GUIs de PC y movil, comprende funciones, invoca herramientas y ejecuta tareas.
- Generacion de codigo visual: Draw.io, HTML, CSS y JavaScript a partir de imagenes o videos.
- Razonamiento multimodal en STEM y matematicas, con analisis causal y respuestas basadas en evidencia.
- Reconstruccion textual y de nodos de grafos a partir de imagenes de geometria y problemas de matematicas.
- Reconocimiento visual ampliado de entidades (productos, anime, celebrities, landmarks, flora/fauna).
- Contexto largo de 256K tokens con recuperacion completa sobre libros y videos, con indexacion a nivel de segundo.

## Casos de uso

- Automatizacion de atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno que incluyan capturas de pantalla o fotos del producto, gracias al contexto de 256K tokens que permite mantener historicos extensos y adjuntos sin truncar.
- Agentes de automatizacion de GUI: reconoce elementos de interfaces de PC y movil, comprende su funcion e invoca herramientas para completar flujos de trabajo (rellenar formularios, navegar por menus, ejecutar acciones), lo que encaja en entornos de RPA y testing visual.
- Procesamiento documental y digitalizacion: el OCR en 32 idiomas con manejo de baja luz, desenfoque e inclinacion permite extraer texto y estructura de documentos escaneados de larga extension, con capacidad de parseo de la jerarquia del documento.
- Analisis de video de vigilancia o contenidos audiovisuales: el contexto de 256K ampliable a 1M y la indexacion a nivel de segundo permiten responder preguntas sobre eventos concretos en videos de varias horas con recuperacion completa.
- Generacion de prototipos de interfaz a partir de bocetos o capturas: produce codigo HTML/CSS/JS o diagramas Draw.io a partir de imagenes, util en equipos de diseno y front-end para acelerar la iteracion.
- Tutoria y resolucion de problemas STEM: analiza figuras de geometria, graficos y ecuaciones manuscritas para guiar la resolucion paso a paso con razonamiento matematico.
- IA encarnada y robotica: el grounding 2D y 3D y la capacidad de juzgar posiciones, puntos de vista y oclusiones son aplicables a la localizacion de objetos en escenas para planificacion de movimiento.
- Indexacion y busqueda en bibliotecas de imagen: el reconocimiento ampliado de entidades y el etiquetado multilingue permiten construir pipelines de catalogacion automatica de archivos visuales.

## Benchmarks y rendimiento

La model card incluye enlaces a dos graficas de rendimiento (rendimiento multimodal y rendimiento en texto puro, comparando los modelos 2B a 32B en la variante Instruct), pero no se proporcionan valores numericos tabulados en la informacion disponible. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 66,7 GB en safetensors, lo que corresponde aproximadamente a 33,4B parametros a 16 bits (bf16). En bf16 se requieren alrededor de 67 GB de VRAM para cargar los pesos, mas memoria para las activaciones y el cache KV.
- GPU recomendadas: configuraciones multi-GPU o GPU de centro de datos como H100 80GB o A100 80GB para inferencia en precision completa; el modelo no cabe en una RTX 4090 de 24 GB sin cuantizacion.
- Cabe en GPU de consumo: no en precision bf16; solo seria viable con cuantizacion de 4 bits o inferior, de la que no se dan detalles en la informacion disponible.
- Opciones de despliegue: transformers con `Qwen3VLForConditionalGeneration` y `AutoProcessor` (la model card recomienda `device_map="auto"` y `flash_attention_2` para aceleracion y ahorro de memoria en escenarios de multiples imagenes y video). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de generacion recomendados por la model card: para vision-lenguaje, `top_p=0.8`, `top_k=20`, `temperature=0.7`, `presence_penalty=1.5`, `out_seq_length=16384`; para texto puro, `top_p=1.0`, `top_k=40`, `presence_penalty=2.0`, `temperature=1.0`, `out_seq_length=32768`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL-32B-Instruct (jjmm mirror) | 33,4B | 256K, ampliable a 1M | Apache-2.0 | Hugging Face (mirror); repo canonico en Qwen/Qwen3-VL-32B-Instruct |
| Qwen3-VL-32B-Thinking | No disponible en la informacion | 256K, ampliable a 1M | Apache-2.0 | Variante de razonamiento de la misma familia (mencionada en la model card) |
| Qwen3-VL 2B a 32B (variantes Instruct) | Rango 2B-32B | 256K, ampliable a 1M | Apache-2.0 | Misma familia, escalado de edge a cloud (mencionado en la model card) |

No se dispone en la informacion proporcionada de datos numericos de modelos alternativos externos a la familia Qwen3-VL para una comparacion cuantitativa.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo generativo multimodal, puede producir descripciones de imagenes o videos no presentes en la entrada; no se aportan tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no se documentan sesgos especificos en la model card; el reconocimiento ampliado de entidades y el preentrenamiento visual amplio pueden heredar sesgos de los datos de entrenamiento.
- Limitaciones de idioma: la lista de idiomas soportados no esta disponible; el OCR se limita a 32 idiomas segun la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion y conservacion del aviso de licencia; no se indican restricciones adicionales.
- El repositorio es un mirror no oficial con 0 descargas y 0 likes; para produccion se recomienda usar el repositorio canonico `Qwen/Qwen3-VL-32B-Instruct` para garantizar integridad de pesos y actualizaciones.
- Requiere transformers reciente (instalacion desde git o version 4.57.0, no publicada segun la model card); versiones antiguas no son compatibles.
- El despliegue en bf16 exige ~67 GB de VRAM solo para pesos, lo que descarta GPU de consumo sin cuantizacion.
- El contexto ampliable a 1M puede implicar costes de memoria y latencia elevados; no se proporcionan datos de rendimiento con esa configuracion.

## Enlaces

- Hugging Face (mirror documentado): https://huggingface.co/jjmm/Qwen3-VL-32B-Instruct
- Modelo original: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Chat demo: https://chat.qwenlm.ai/
- Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Qwen2.5-VL Technical Report (referencia citada en la model card): https://arxiv.org/abs/2502.13923
- Qwen2-VL (referencia citada en la model card): https://arxiv.org/abs/2409.12191
- Qwen-VL (referencia citada en la model card): https://arxiv.org/abs/2308.12966
- Diagrama de arquitectura: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_arc.jpg
- Grafica de rendimiento multimodal: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_2b_32b_vl_instruct.jpg
- Grafica de rendimiento en texto: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_2b_32b_text_instruct.jpg
