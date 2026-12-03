# mradermacher/smolgpt-fables-GGUF

## Resumen
smolgpt-fables es un modelo de lenguaje pequeno (1.711 millones de parametros) especializado en generacion creativa de historias y fabulas, desarrollado originalmente por neonforestmist y cuantizado a formato GGUF por mradermacher. El modelo base esta disenado para escritura creativa, generacion de relatos y generacion controlada, con capacidad de seguir instrucciones, y ha sido entrenado sobre el dataset neonforestmist/smolgpt-markdown-stories.

Esta ficha documenta la version cuantizada publicada por mradermacher, que ofrece el modelo en multiples niveles de cuantizacion GGUF (desde Q2_K hasta f16) para facilitar su despliegue en hardware de consumo. El modelo esta pensado para tareas de generacion de texto narrativo en ingles, no para razonamiento general ni codigo.

Su relevancia actual radica en que demuestra que modelos de menos de 2.000 millones de parametros pueden especializarse en tareas creativas concretas y ejecutarse en GPUs de consumo o incluso en CPU, con un coste de inferencia muy bajo. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante en la informacion disponible) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un transformer de 1.711 millones de parametros. El modelo base (neonforestmist/smolgpt-fables) fue entrenado sobre el dataset neonforestmist/smolgpt-markdown-stories, orientado a historias en formato Markdown. No se especifica en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version aqui documentada es una cuantizacion estatica realizada por mradermacher con herramientas de conversion a GGUF (convert_type: hf, output_tensor_quantised: 1, quantize_version: 2). Existe tambien una variante con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/smolgpt-fables-i1-GGUF. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto narrativo y creativo: fabulas, relatos e historias en formato Markdown.
- Generacion controlada y seguimiento de instrucciones basicas (instruction-following).
- Generacion de texto conversacional (tag conversational en el modelo).
- Capacidades multilingues: limitadas al ingles segun la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso
- Generacion de fabulas y cuentos infantiles: el modelo esta entrenado especificamente sobre historias en Markdown, por lo que puede producir relatos estructurados con titulos, parrafos y dialogos de forma coherente para su publicacion en blogs o apps educativas.
- Prototipado rapido de narrativa creativa: al pesar apenas 1,7 GB en Q4_K_M, se puede integrar en herramientas de escritura asistida que generen borradores de historias en local sin depender de APIs externas.
- Generacion de contenido para juegos de rol o aventuras de texto: su especializacion en narrativa permite producir descripciones de escenas y dialogos de personajes en tiempo real con baja latencia.
- Educacion y aprendizaje de ingles: al generar historias sencillas y controladas, puede usarse en aplicaciones de lectura graduada o practica de comprension lectora.
- Investigacion sobre modelos pequenos especializados: sirve como caso de estudio de fine-tuning de modelos de menos de 2.000 millones de parametros para una tarea concreta, comparando con modelos generalistas.
- Despliegue en entornos con recursos limitados: su tamano permite ejecutarlo en CPU o en GPUs de consumo (por ejemplo, una GTX 1650 o superior) para demos y pruebas de concepto de generacion creativa.
- Generacion de contenido Markdown estructurado: util para pipelines que necesiten producir documentacion narrativa o ejemplos de texto con formato Markdown de manera automatizada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB en cuantizaciones Q4 (Q4_K_S: 1,1 GB; Q4_K_M: 1,2 GB); alrededor de 2 GB en Q8_0 (1,9 GB); unos 3,5 GB en f16.
- GPU recomendadas: cualquier GPU de consumo con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna e incluso en sistemas integrados con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en GPU de consumo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| smolgpt-fables (este) | 1.711 M | no disponible | Apache 2.0 | GGUF / safetensors | Especializado en historias y fabulas en ingles |
| Modelos generalistas de ~1-2B (p. ej. TinyLlama, Qwen2.5-1.5B) | ~1.100-1.500 M | variable (2K-32K) | variable (Apache 2.0 / otras) | GGUF / safetensors | Uso general, no especializados en narrativa; datos no verificados en esta ficha |
| Modelos especializados en creatividad de mayor tamano | >7.000 M | variable | variable | GGUF / safetensors | Mayor calidad narrativa pero mayores requisitos de hardware |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias
- El modelo solo soporta ingles; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- No se especifica la longitud de contexto, lo que dificulta planificar su uso en conversaciones o documentos largos.
- Riesgo de alucinacion y de deriva narrativa: al ser un modelo pequeno especializado en ficcion, puede inventar detalles o perder coherencia en textos extensos.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un dataset concreto de historias, puede reflejar los sesgos de ese corpus.
- No hay evidencia de soporte para tool calling, agentes ni razonamiento multi-paso; no debe usarse para tareas que requieran estas capacidades.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el rendimiento del modelo.
- El repositorio tiene pocas descargas (51) y ningun like, lo que sugiere poca validacion por parte de la comunidad; conviene evaluar su calidad antes de usarlo en produccion.

## Enlaces
- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/smolgpt-fables-GGUF
- Modelo base: https://huggingface.co/neonforestmist/smolgpt-fables
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/smolgpt-fables-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#smolgpt-fables-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/neonforestmist/smolgpt-markdown-stories
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
