# Maani/ARNS.GMA4-E2B

## Resumen
ARNS.GMA4-E2B es una cuantizacion GGUF en formato dynamic 2.0 de Unsloth del modelo google/gemma-4-E2B-it, el modelo multimodal mas pequeno de la familia Gemma 4 de Google DeepMind. Lo publica el usuario Maani en Hugging Face con licencia Apache 2.0 y orientado a pipelines de tipo image-text-to-text, es decir, entrada de imagen y texto con salida de texto.

El modelo base pertenece a la gama E2B de Gemma 4, disenada para ejecucion local en portatiles y dispositivos moviles. Segun la model card del proyecto original, esta variante procesa texto, imagen y audio, cuenta con una ventana de contexto de 128K tokens y un vocabulario de 262.000 tokens, con soporte de mas de 140 idiomas y modos de razonamiento configurables.

Su relevancia practica reside en que permite desplegar un modelo multimodal de Google en hardware de consumo mediante llama.cpp u Ollama, sin depender de servidores externos, y con la ventaja de que la cuantizacion dynamic 2.0 de Unsloth prioriza los tensores mas sensibles para reducir la perdida de calidad respecto a cuantizaciones uniformes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de Gemma 4 con atencion hibrida (sliding window local + atencion global); capas globales con Keys y Values unificadas y Proportional RoPE (p-RoPE) |
| Parametros totales | 4.647.450.147 segun metadatos del Hub; la model card de Gemma 4 E2B indica 2,3B efectivos y 5,1B con embeddings |
| Parametros activos | no aplica (arquitectura densa) |
| Longitud de contexto | 128K tokens (segun la model card de Gemma 4 E2B) |
| Tipos de cuantizacion | GGUF (dynamic 2.0 de Unsloth, con fichero imatrix); niveles concretos no disponibles en la informacion proporcionada |
| Idiomas soportados | mas de 140 segun la model card de Gemma 4; la ficha del Hub no detalla la lista |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura transformer densa con un mecanismo de atencion hibrida: alterna capas de atencion local con ventana deslizante de 512 tokens y capas de atencion global, garantizando que la ultima capa sea siempre global. Las capas globales usan Keys y Values unificadas y Proportional RoPE para reducir el consumo de memoria en contextos largos. El modelo tiene 35 capas y un vocabulario de 262.000 tokens.

Segun la model card de Gemma 4, la familia se publica en variantes preentrenada e instruction-tuned, con modo de razonamiento configurable y soporte nativo del rol de sistema. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas concretas de alineacion como RLHF o DPO. Esta ficha concreta es una cuantizacion GGUF derivada de unsloth/gemma-4-E2B-it-GGUF, por lo que no incorpora entrenamiento adicional respecto al modelo base.

## Capacidades
- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprension multimodal de imagen con soporte de aspect ratio y resolucion variables.
- Entrada de audio nativa en los modelos pequenos E2B y E4B de la familia.
- Soporte de video segun la model card de Gemma 4.
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores.
- Function calling y tool calling nativos.
- Soporte de conversaciones multi-turno con rol de sistema nativo.
- Multilingue en mas de 140 idiomas.
- Ejecucion local en portatiles y dispositivos moviles gracias al diseno on-device.

## Casos de uso
- Asistente multimodal en local para escritorio: el modelo recibe capturas de pantalla o fotografias junto con instrucciones de texto y responde en el mismo equipo, sin enviar datos a la nube, aprovechando la ventana de 128K tokens para mantener el historial de la sesion.
- Analisis de documentos escaneados en dispositivos moviles: al soportar imagen y texto, puede extraer informacion de facturas, tickets o formularios y devolver texto estructurado, con un tamano de 4,6B parametros que cabe en telefonos de gama alta.
- Agentes autonomos con function calling: el soporte nativo de tool calling y de razonamiento multi-paso permite construir agentes que consultan APIs, ejecutan busquedas o encadenan herramientas en flujos de automatizacion.
- Atencion al cliente multilingue: los mas de 140 idiomas y el rol de sistema nativo facilitan chatbots que mantienen tono y reglas de negocio consistentes en conversaciones multi-turno.
- Generacion y revision de codigo asistida: el modelo puede integrarse en editores o pipelines de CI para explicar errores, proponer parches o generar tests, con cuantizacion GGUF para ejecutarse en la misma maquina del desarrollador.
- Transcripcion y resumen de audio en local: la entrada de audio nativa de la variante E2B permite transcribir notas de voz o reuniones y resumirlas sin servicios externos.
- Prototipado rapido de aplicaciones de vision: al ser un GGUF ligero, se puede cargar en llama.cpp para validar ideas de clasificacion o descripcion de imagenes antes de invertir en modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a los benchmarks de cuantizacion de Unsloth Dynamic 2.0, pero no se incluyen cifras concretas en los datos proporcionados.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma exacta; el repo ocupa 9,5 GB, lo que sugiere ficheros GGUF de varios niveles. Con 4,6B parametros, una cuantizacion de 4 bits rondaria los 2,5-3 GB y una de 8 bits los 5 GB, pero son estimaciones no confirmadas en la informacion.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores, y en GPUs de datacenter como A100 o H100, aunque sin cifras oficiales.
- Cabe en consumer GPU: previsiblemente si, en tarjetas con 8 GB o mas segun el nivel de cuantizacion; no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama y Unsloth Studio (mencionado en la model card); compatibilidad con endpoints segun los tags del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARNS.GMA4-E2B (esta ficha) | 4,6B (metadatos Hub) / 2,3B efectivos (model card) | 128K | Texto, imagen, audio | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-E2B-it | 2,3B efectivos / 5,1B con embeddings | 128K | Texto, imagen, audio | Apache 2.0 | Pesos originales en Hugging Face |
| unsloth/gemma-4-E2B-it-GGUF | misma base | 128K | Texto, imagen, audio | Apache 2.0 | GGUF oficial de Unsloth |
| Gemma 4 E4B | 4,5B efectivos / 8B con embeddings | 128K | Texto, imagen, audio | Apache 2.0 | Pesos originales y GGUF |

La comparativa con modelos de otras familias (por ejemplo, variantes pequenas de Qwen o Llama) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Es una cuantizacion GGUF: la perdida de precision respecto a los pesos originales puede afectar a tareas sensibles como razonamiento numerico o generacion de codigo, aunque Unsloth Dynamic 2.0 busca minimizarla.
- La model card del proyecto original advierte de que la cuantizacion no es responsabilidad de Google; los resultados pueden diferir de los del modelo oficial.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de vision con imagenes de baja calidad o fuera de distribucion.
- El autor de esta ficha (Maani) no documenta la lista exacta de niveles de cuantizacion incluidos ni sus tamanos, lo que dificulta elegir el fichero adecuado.
- La licencia indicada es Apache 2.0, pero la model card enlaza a la licencia especifica de Gemma 4 de Google; conviene revisar ambos documentos antes de uso comercial.
- Los idiomas soportados se anuncian como mas de 140 en la familia, pero no hay evaluacion especifica de esta cuantizacion en castellano.
- El modelo esta disenado para tareas generales; no se recomienda su uso en aplicaciones medicas, legales o de seguridad sin supervision humana.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Maani/ARNS.GMA4-E2B
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- GGUF de origen: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Guia de ejecucion de Gemma 4 de Unsloth: https://docs.unsloth.ai/models/gemma-4
- Benchmarks de cuantizacion Dynamic 2.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Guia de MTP de Unsloth: https://unsloth.ai/docs/models/mtp
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Coleccion de Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Coleccion de GGUF de Gemma 4 de Unsloth: https://huggingface.co/collections/unsloth/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma 4: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
