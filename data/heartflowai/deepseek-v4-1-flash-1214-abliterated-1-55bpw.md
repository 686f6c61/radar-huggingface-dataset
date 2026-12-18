# HeartFlowAI/DeepSeek-V4.1-Flash-1214-abliterated-1.55bpw

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-1.55bpw es una cuantizacion extrema en formato EXL3 (libreria exllamav3) del modelo Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark, una variante "abliterated" (sin las direcciones de rechazo habituales) del modelo DeepSeek-V4.1-Flash. Lo publica el usuario HeartFlowAI en Hugging Face y esta pensado para ejecutarse en hardware con memoria muy limitada, en particular el DGX Spark de NVIDIA, segun indican las etiquetas del repositorio.

La ficha se basa unicamente en los metadatos publicados en Hugging Face: no hay model card con especificaciones detalladas, datos de entrenamiento ni resultados de benchmarks. El modelo pertenece a la familia DeepSeek V4.1 Flash, con arquitectura MoE (Mixture of Experts) segun las etiquetas, y soporta entrada de imagen y texto (pipeline image-text-to-text). El peso de 1.55 bits por parametro (bpw) es una cuantizacion agresiva orientada a reducir al maximo el uso de VRAM.

Es relevante ahora porque muestra el ecosistema de cuantizaciones de muy baja precision para modelos MoE grandes en equipos de escritorio o nodos compactos como el DGX Spark, aunque con las advertencias de calidad y licencia que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun etiquetas del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 1.55 bpw |
| Idiomas soportados | no disponible |
| Licencia | other (etiqueta license:other; texto de licencia no disponible) |
| Formato de pesos | EXL3 (exllamav3) |

## Arquitectura y entrenamiento

El modelo base es Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark, una variante de DeepSeek-V4.1-Flash. Las etiquetas confirman que se trata de un modelo MoE con capacidades de entrada de imagen y texto (image-text-to-text) y de conversacion. No se dispone de informacion sobre el numero de parametros totales o activos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF, DPO u otras.

La publicacion de HeartFlowAI aplica dos transformaciones sobre el modelo base: una "abliteration" (eliminacion de direcciones de activacion asociadas al rechazo, lo que produce un modelo "uncensored") y una cuantizacion EXL3 a 1.55 bits por parametro mediante la libreria exllamav3. La etiqueta "tensorfold" sugiere el uso de alguna tecnica de compresion o plegado de tensores propia del ecosistema exllamav3, pero no hay documentacion que la describa. No se dispone de informacion sobre innovaciones tecnicas adicionales, decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiquetas conversational y deepseek_v41).
- Entrada de imagen y texto (pipeline image-text-to-text), lo que implica capacidades de vision si el modelo base las conserva tras la cuantizacion.
- Razonamiento y generacion de codigo: se infiere de la familia DeepSeek V4.1, aunque no hay confirmacion explicita en la informacion disponible.
- Modo "abliterated" / "uncensored": el modelo ha sido modificado para reducir los rechazos ante peticiones sensibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo think, audio, etc.): no disponible.

## Casos de uso

- Inferencia local en DGX Spark: el modelo esta etiquetado explicitamente para DGX Spark y cuantizado a 1.55 bpw, lo que permite cargar un MoE grande en la memoria unificada de un nodo compacto para pruebas de desarrollo.
- Prototipado de asistentes conversacionales con vision: al soportar image-text-to-text, puede usarse para describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados en entornos de prueba.
- Experimentacion con modelos sin censura: util en investigacion sobre seguridad, red-teaming y evaluacion de sesgos, donde se necesita un modelo que no rechace peticiones para medir su comportamiento.
- Investigacion sobre cuantizacion extrema: sirve como caso de estudio para evaluar la perdida de calidad de EXL3 a 1.55 bpw frente a cuantizaciones de mayor precision (4, 6 u 8 bpw).
- Generacion de codigo en local para equipos de desarrollo con recursos limitados: si el modelo base conserva sus capacidades de codigo, puede integrarse en editores o scripts de automatizacion sin depender de la nube.
- Evaluacion comparativa de variantes abliterated: permite comparar el impacto de la abliteration sobre la calidad y la seguridad frente al modelo base Mia-AiLab.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que se desconocen los parametros totales. A 1.55 bpw, un modelo de 100.000 millones de parametros ocuparia aproximadamente 19-20 GB de pesos, mas overhead de contexto y cache KV; el modelo esta orientado a DGX Spark (128 GB de memoria unificada).
- GPU recomendadas: DGX Spark (etiqueta explicita). No hay recomendaciones para A100, H100 ni RTX 4090 en la informacion disponible.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamano real del modelo base, que no se indica.
- Opciones de despliegue: exllamav3 (libreria indicada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeartFlowAI/DeepSeek-V4.1-Flash-1214-abliterated-1.55bpw | no disponible | no disponible | EXL3 1.55 bpw | other | Hugging Face |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark (base) | no disponible | no disponible | sin cuantizar | no disponible | Hugging Face |
| Otras variantes abliterated de DeepSeek | no disponible | no disponible | variable | variable | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La cuantizacion a 1.55 bpw es extremadamente agresiva y previsiblemente degrada la calidad de generacion, el razonamiento y el seguimiento de instrucciones; no se han publicado evaluaciones que cuantifiquen esta perdida.
- La abliteration elimina mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado; no es apta para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: no evaluado; los modelos cuantizados a baja precision suelen incrementar este riesgo.
- Licencia "other": no se ha publicado el texto de la licencia, por lo que no se puede confirmar si se permite uso comercial; debe consultarse el repositorio del modelo base antes de cualquier uso en produccion.
- Idiomas y longitud de contexto: no disponibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.
- Compatibilidad limitada a exllamav3; no hay soporte documentado para otros motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/HeartFlowAI/DeepSeek-V4.1-Flash-1214-abliterated-1.55bpw
- Modelo base: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
