# draven123/sn92-gen-r2-k17

## Resumen

`draven123/sn92-gen-r2-k17` es un modelo multimodal de tipo image-text-to-text publicado en Hugging Face por el usuario draven123, con un total de 31.273.088.876 parametros (aproximadamente 31,3 mil millones) segun los metadatos de sus pesos en safetensors. El modelo se distribuye bajo licencia Apache 2.0, utiliza la libreria transformers y declara la arquitectura `gemma4` en sus etiquetas, lo que lo situa en la familia de modelos abiertos de Google. El repositorio ocupa 62,6 GB y su acceso esta restringido: es necesario aceptar condiciones en Hugging Face antes de descargarlo.

El identificador del modelo (`sn92`, `gen-r2`, `k17`) y la etiqueta `bittensor-sn92` apuntan a que se trata de un checkpoint producido en el contexto de la subred 92 de Bittensor, una red descentralizada de mineros que entrenan y sirven modelos de IA. La etiqueta `reax` sugiere un pipeline de entrenamiento o evaluacion propio de esa subred. Se trata, por tanto, de un modelo derivado y ajustado, no de un lanzamiento oficial de Google, y su relevancia practica es limitada: apenas 4 descargas y 0 likes en el momento de la consulta.

La ficha se elabora exclusivamente con los metadatos disponibles en Hugging Face. No hay model card publica con detalles de entrenamiento, datos, benchmarks ni idiomas soportados, por lo que muchos apartados se marcan como "no disponible". Cualquier uso en produccion deberia ir precedido de una evaluacion propia del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4` (segun etiquetas del repo); familia transformer multimodal image-text-to-text |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 62,6 GB |
| Acceso | restringido (gated): requiere aceptar condiciones en Hugging Face |
| Pipeline declarado | image-text-to-text |
| Etiquetas adicionales | reax, bittensor-sn92, conversational, endpoints_compatible, region:us |

## Arquitectura y entrenamiento

El modelo declara la arquitectura `gemma4` en sus etiquetas y el pipeline `image-text-to-text`, lo que implica un transformer multimodal con torre de vision y proyector hacia el decodificador de lenguaje, capaz de aceptar imagenes y texto y generar texto. El recuento de parametros (31,3 B) es coherente con un modelo de la familia Gemma de gran tamano, aunque no se especifica si se trata de un modelo denso o de una variante con mezcla de expertos.

No hay informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, la resolucion de imagen soportada, la longitud de contexto nativa ni innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.). La etiqueta `bittensor-sn92` sugiere que el checkpoint procede de un ciclo de entrenamiento o ajuste de la subred 92 de Bittensor, y `reax` podria referirse al framework o pipeline de evaluacion usado en esa subred, pero no se aporta documentacion que lo confirme.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Entrada multimodal image-text-to-text: acepta imagenes junto con texto y produce respuestas textuales.
- Compatibilidad declarada con endpoints (`endpoints_compatible`), lo que facilita su despliegue en infraestructuras tipo Hugging Face Inference Endpoints.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking, audio u otras capacidades especiales: no disponible.
- Capacidades de codigo y matematicas: no disponible (no hay benchmarks ni model card que lo documenten).

## Casos de uso

- Prototipado de asistentes multimodales: al ser un modelo image-text-to-text de 31,3 B, puede usarse para construir demos de chat que acepten capturas de pantalla o fotografias y respondan en texto, siempre que se valide su calidad con datos propios.
- Analisis de documentos escaneados en laboratorio: integrable en pipelines de extraccion de informacion de facturas o formularios, aunque sin benchmarks publicados conviene medir la tasa de error antes de automatizar.
- Descripcion de imagenes para accesibilidad: generacion de texto alternativo en catalogos o plataformas de contenido, con revision humana por el riesgo de alucinacion visual.
- Experimentacion en el ecosistema Bittensor: util como checkpoint de referencia para mineros o validadores de la subred 92 que quieran comparar su propio modelo contra una generacion previa (`gen-r2`).
- Fine-tuning posterior: al estar en safetensors y licencia Apache 2.0, sirve como base para ajuste supervisado en dominios verticales (medico, legal, industrial) con datasets propios.
- Investigacion sobre modelos multimodales de ~30 B: util para estudiar el comportamiento de la familia Gemma en tareas vision-lenguaje y para reproducir experimentos de la subred.
- Despliegue en endpoints gestionados: la etiqueta `endpoints_compatible` permite servirlo con relativamente poca configuracion en plataformas que acepten transformers y safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 62,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se necesitan 70-80 GB o mas para inferencia comoda.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 32-35 GB.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 16-20 GB, aunque no se publican pesos GGUF/AWQ/GPTQ oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o multiples GPU de 24-48 GB con tensor parallelism (2x RTX 4090 24 GB en BF16 no es suficiente para pesos completos; si para 4 bits).
- Cabe en GPU de consumo: solo con cuantizacion agresiva (4 bits) en RTX 4090 24 GB o RTX 3090 24 GB; en BF16 no cabe en una unica GPU de consumo.
- Opciones de despliegue: transformers (libreria declarada), Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`), vLLM y TGI si el soporte de `gemma4` esta disponible en esas herramientas; llama.cpp/Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| draven123/sn92-gen-r2-k17 | 31,3 B | no disponible | si (image-text-to-text) | Apache 2.0 | gated, 4 descargas |
| Gemma 3 27B (Google) | 27 B | 128 K (segun documentacion oficial) | si (variante multimodal) | Gemma Terms of Use | publico, ampliamente usado |
| Qwen2.5-VL 32B (Alibaba) | ~32 B | 128 K (segun documentacion oficial) | si | Apache 2.0 | publico, ampliamente usado |
| InternVL 2.5 26B (OpenGVLab) | ~26 B | no disponible en esta ficha | si | MIT (segun repo) | publico |

La comparativa es orientativa: no hay benchmarks del modelo de draven123 que permitan situarlo frente a Gemma 3 27B, Qwen2.5-VL 32B o InternVL 2.5 26B. En la practica, los tres alternativos cuentan con model cards detalladas, evaluaciones publicas y comunidades activas, mientras que `sn92-gen-r2-k17` carece de esa documentacion.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, sesgos, idiomas ni evaluaciones, lo que impide estimar su calidad real.
- Riesgo de alucinacion elevado y no medido, especialmente en tareas visuales donde no hay benchmarks publicados.
- Sesgos conocidos: no disponibles; al desconocerse la composicion del dataset no se puede evaluar sesgo de genero, raza, idioma o geografia.
- Limitaciones de contexto e idioma: no disponibles; no se declara ventana de contexto ni cobertura linguistica.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para uso comercial y para integracion en pipelines automatizados.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; conviene revisar si los pesos derivan de Gemma y si las condiciones de la familia Gemma aplican en cascada.
- Procedencia dudosa para produccion: 4 descargas y 0 likes, sin paper ni blog asociado; no hay evidencia de validacion independiente.
- Compatibilidad de herramientas: al declarar `gemma4`, el soporte en vLLM, TGI o llama.cpp dependera de la version de esas herramientas; no se publican pesos GGUF.
- Repositorio de 62,6 GB: la descarga y el almacenamiento tienen un coste considerable antes de cualquier prueba.

## Enlaces

- Hugging Face: https://huggingface.co/draven123/sn92-gen-r2-k17
- Pagina de la subred 92 de Bittensor (referencia contextual de la etiqueta, no enlazada en la informacion proporcionada): no disponible
- Paper, blog o repositorio asociado: no disponible
- Demo o espacio de inferencia: no disponible
