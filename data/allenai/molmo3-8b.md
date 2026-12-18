# allenai/Molmo3-8B

## Resumen

Molmo3-8B es un modelo de vision-lenguaje (VLM) completamente abierto desarrollado por el Allen Institute for AI (Ai2), disenado especificamente para comprension espacial y 3D, grounding 2D/3D y razonamiento encarnado (embodied reasoning). Se construye sobre el modelo de lenguaje Qwen/Qwen3-8B y el codificador visual google/siglip2-so400m-patch14-384, combinando percepcion geometrica, grounding 2D y 3D, razonamiento espacial y capacidades conversacionales de imagen, video y multiples imagenes en un unico modelo.

Con 8.695.178.240 parametros totales, Molmo3-8B destaca por utilizar cabezas dedicadas para pointing y segmentacion en lugar de escribir coordenadas como texto, lo que permite devolver puntos en pixeles, mascaras, profundidades y normales de superficie directamente desde el modelo. Es relevante ahora porque ofrece una alternativa open source (licencia Apache 2.0) a modelos propietarios para tareas de robatica, agentes encarnados y analisis espacial de imagenes, con soporte nativo en Transformers 5.26 o superior y en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: LLM Qwen/Qwen3-8B + codificador visual SigLIP2-so400m-patch14-384, con cabezas de grounding dedicadas (pointing y segmentacion) |
| Parametros totales | 8.695.178.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Molmo3-8B combina un modelo de lenguaje Qwen3-8B con el codificador visual SigLIP2-so400m-patch14-384. A diferencia de los VLM que emiten coordenadas como texto, Molmo3 utiliza cabezas separadas para pointing y segmentacion: la generacion devuelve, junto a los tokens, la salida de estas cabezas en `out.grounding`, y `processor.post_process_grounding` decodifica los elementos de grounding (puntos en pixeles, mascaras, profundidades y normales) combinando los ids de localizacion con los tokens generados y las entradas del procesador. El modelo devuelve metadatos de tamano (alto y ancho) de cada imagen y video para que las coordenadas se expresen en pixeles.

Segun la model card, Molmo3 se entrena con conjuntos de datos publicos de terceros y un conjunto de nuevos datasets que Ai2 tiene previsto publicar. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo forma parte de la familia Molmo3, que incluye tambien una variante de 4B, y mantiene las capacidades generales de imagen, video y multiples imagenes de Molmo2.

## Capacidades

- Estimacion de propiedades 3D de bajo nivel: campo de vision de camara, profundidad metrica en un punto, normales de superficie y puntos correspondientes entre vistas.
- Grounding 2D y 3D: puntos, mascaras de segmentacion, puntos con profundidad o normal de superficie y cajas delimitadoras 3D, todos a partir de expresiones referenciales en lenguaje libre.
- Razonamiento espacial y sobre acciones: pointing de affordances, instrucciones paso a paso ancladas en puntos y direcciones de movimiento (DoPoints), trayectorias y QA espacial y encarnado.
- Comprension de imagenes, videos y multiples imagenes: QA, captioning, conteo, pointing y tracking en video.
- Capacidad conversacional multi-turno (pipeline image-text-to-text).
- Grounding devuelto como elementos estructurados (puntos, mascaras, profundidades) mediante cabezas dedicadas, no como texto.
- Soporte nativo en Transformers (version 5.26 o superior) y en vLLM.
- Capacidades de tool calling, function calling y agentes multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Robatica y agentes encarnados: el modelo puede estimar profundidad metrica, normales de superficie y cajas 3D a partir de una imagen, lo que permite a un robot interpretar la geometria de su entorno y planificar interacciones con objetos.
- Anclaje de instrucciones en imagenes (affordance pointing): dado un comando en lenguaje natural, Molmo3 identifica el punto exacto de la imagen donde debe aplicarse una accion y la direccion de movimiento (DoPoints), util para interfaces de control de manipuladores.
- Segmentacion guiada por lenguaje: el modelo genera mascaras de segmentacion a partir de expresiones referenciales libres, adecuado para pipelines de anotacion automatica o edicion de imagen por regiones.
- Analisis de video con tracking: gracias al soporte de video y pointing/tracking, puede seguir objetos a lo largo de fotogramas, util en vigilancia, analisis deportivo o inspeccion industrial.
- QA espacial y encarnado: responde preguntas sobre relaciones espaciales, distancias y posiciones relativas entre objetos, aplicable a asistentes de accesibilidad o sistemas de navegacion asistida.
- Correspondencia entre vistas: estima puntos correspondientes entre imagenes de la misma escena, util para reconstruccion 3D, fotogrametria o verificacion de cambios entre capturas.
- Inspeccion de imagenes tecnicas: con capacidad de contar objetos y describir escenas, puede emplearse en control de calidad visual donde se requiera localizar y contar elementos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 34.8 GB en safetensors (pesos en precision completa). En bfloat16, los 8.695 millones de parametros requieren aproximadamente 17.4 GB solo para pesos, mas memoria para el codificador visual y el cache de atencion.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo en bfloat16 no cabe en GPUs consumer de 16 GB; requiere GPUs de 24 GB o superiores (por ejemplo, RTX 4090, A100, H100) o cuantizacion.
- Cabe en consumer GPU: no disponible de forma confirmada; con cuantizacion de 8 bits o 4 bits podria caber en GPUs de 24 GB, pero no se documentan tipos de cuantizacion soportados.
- Opciones de despliegue: Transformers (>= 5.26, con PyTorch 2.11 probado), vLLM (repositorio oficial allenai/molmo3-vllm), y revision anterior con `trust_remote_code=True` para versiones antiguas de Transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo3-8B | 8.695 M | No disponible | VLM espacial y 3D, grounding 2D/3D | Apache 2.0 | Hugging Face, Transformers, vLLM |
| Molmo3-4B | No disponible | No disponible | Variante menor de la misma familia | Apache 2.0 | Hugging Face |
| Molmo2 | No disponible | No disponible | VLM general (imagen, video, multi-imagen) | No disponible | Hugging Face (coleccion allenai/molmo2) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para conversaciones o documentos muy largos.
- Riesgo de alucinacion: no se documenta en la informacion disponible; como VLM generativo, es esperable en tareas de descripcion y QA abierto.
- Sesgos conocidos: no disponibles.
- Licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- Requiere Transformers 5.26 o superior para uso nativo; con versiones anteriores es necesario usar una revision concreta del repo con `trust_remote_code=True`.
- El repo pesa 34.8 GB, lo que implica requisitos de almacenamiento y descarga considerables.
- No se documentan tipos de cuantizacion soportados ni requisitos de hardware oficiales, por lo que el despliegue en produccion requiere validacion propia.
- Las capacidades de tool calling y agentes multi-paso no estan confirmadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/allenai/Molmo3-8B
- Paper: https://allenai.org/papers/molmo3
- Blog: https://allenai.org/blog/molmo3
- Codigo: https://github.com/allenai/molmo3
- vLLM: https://github.com/allenai/molmo3-vllm
- Demo: https://playground.allenai.org/?model=molmo3-8b
- Coleccion de modelos Molmo3: https://huggingface.co/collections/allenai/molmo3
- Variante 4B: https://huggingface.co/allenai/Molmo3-4B
- Molmo2: https://huggingface.co/collections/allenai/molmo2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
