# IndiaAILabs/starfish-v1-4b-uncensored-GGUF

## Resumen

Starfish-v1 4B (GGUF) es la version cuantizada en formato GGUF del modelo IndiaAILabs/starfish-v1-4b-uncensored, desarrollado por IndiaAILabs. Se trata de un modelo de generacion de texto de aproximadamente 4.000 millones de parametros (3.659.737.600 segun los metadatos del Hub), disenado para conversacion y con un ajuste orientado a reducir los rechazos de seguridad ("uncensored"). Su relevancia practica radica en que puede ejecutarse localmente con llama.cpp, Ollama, LM Studio y llama-cpp-python, lo que permite desplegarlo en hardware de consumo sin depender de APIs externas.

La distribucion se limita, en el momento de la consulta, a una unica cuantizacion Q4_K_M de 2,2 GB, lo que facilita su integracion en entornos con memoria limitada. El modelo declara soporte para ingles (en) e hindi (hi) y se publica bajo licencia Apache 2.0, lo que permite uso comercial con atribucion. Al ser un modelo "uncensored", sus filtros de rechazo estan debilitados o eliminados, por lo que requiere salvaguardas adicionales si se expone a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer decoder-only, inferido por el pipeline text-generation; no confirmado en la model card) |
| Parametros totales | 3.659.737.600 (~4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en los ejemplos de llama.cpp y llama-cpp-python de la model card; no se declara un maximo oficial) |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | en, hi |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica informacion estructural disponible es que el pipeline es text-generation y que el modelo base es IndiaAILabs/starfish-v1-4b-uncensored, del cual esta publicacion es una cuantizacion (base_model_relation: quantized) realizada por el mismo autor.

La innovacion tecnica destacable de esta publicacion no esta en el modelo en si, sino en el formato: la cuantizacion Q4_K_M reduce el peso a 2,2 GB, lo que permite ejecutar un modelo de ~4B en GPU de consumo y en CPU. La model card indica que las cuantizaciones de menor bit pierden algo de calidad respecto a los pesos originales, y que el template de prompt/chat esta pendiente de documentar ("TODO: paste the prompt/chat template format, if not embedded in the GGUF"), por lo que conviene verificar si el GGUF incluye el chat template embebido antes de integrarlo en produccion.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a preguntas generales en ingles e hindi.
- Generacion de codigo: no confirmada explicitamente en la model card; no disponible como capacidad declarada.
- Matematicas: no confirmada explicitamente; no disponible como capacidad declarada.
- Tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingues: ingles e hindi declarados en los metadatos.
- Modo "uncensored": rechazos de seguridad debilitados o eliminados, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido danino.
- Vision, audio o thinking mode: no disponibles (no se mencionan).

## Casos de uso

- Asistente conversacional local en ingles o hindi: el modelo puede gestionar dialogos multi-turno con una ventana de 4096 tokens usando llama-server con API compatible con OpenAI, adecuado para prototipos y entornos sin conexion.
- Procesamiento de texto en el borde (edge) o en equipos sin GPU: al pesar 2,2 GB en Q4_K_M, puede ejecutarse en CPU con llama.cpp u Ollama, lo que lo hace util para aplicaciones de escritorio o dispositivos con memoria limitada.
- Generacion de contenido creativo sin filtros restrictivos: el ajuste "uncensored" permite explorar guiones, ficcion o debate sobre temas que otros modelos rechazan, siempre con moderacion y revision humana.
- Evaluacion de riesgos y red teaming: investigadores pueden usar el modelo para estudiar el comportamiento de sistemas sin filtros de rechazo y disenar mejores salvaguardas, dado que la propia model card advierte de que no es apto para usuarios finales sin moderacion.
- Clasificacion y etiquetado de texto en hindi: el soporte declarado de hindi permite tareas de resumen, extraccion o clasificacion en ese idioma, aunque sin benchmarks que respalden la calidad.
- Integracion en pipelines de CI/CD para pruebas de prompts: al exponer una API compatible con OpenAI via llama-server, puede usarse como modelo de sustitucion en tests automatizados de aplicaciones LLM.
- Educacion y demostraciones: su tamano reducido y licencia Apache 2.0 facilitan su uso en talleres y cursos sobre despliegue local de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantizacion Q4_K_M (2,2 GB de pesos mas overhead de contexto y KV cache para 4096 tokens).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio y llama-cpp-python, segun los ejemplos de la model card.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica comparacion posible es con el modelo base sin cuantizar:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndiaAILabs/starfish-v1-4b-uncensored-GGUF | ~4B | 4096 (ejemplos) | GGUF Q4_K_M | apache-2.0 | Hugging Face |
| IndiaAILabs/starfish-v1-4b-uncensored | ~4B | no disponible | pesos originales | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo tiene el comportamiento de rechazo debilitado o eliminado y puede generar contenido danino, ofensivo, sesgado o factualmente incorrecto.
- No es apto para despliegue a usuarios finales sin salvaguardas adicionales (moderacion, filtrado de entrada/salida, registro).
- Las cuantizaciones de menor bit pierden calidad respecto a los pesos originales; Q4_K_M es la unica opcion publicada.
- Riesgo de alucinacion: la model card advierte de que las salidas pueden ser inventadas y deben verificarse antes de usarse en decisiones medicas, legales o financieras.
- El template de prompt/chat no esta documentado en la model card ("TODO"), lo que puede causar problemas de formato si no esta embebido en el GGUF.
- Cobertura linguistica limitada a ingles e hindi; no se declaran otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero los usuarios son responsables de cumplir las leyes aplicables y los terminos de la licencia.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente a alternativas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/IndiaAILabs/starfish-v1-4b-uncensored-GGUF
- Modelo base: https://huggingface.co/IndiaAILabs/starfish-v1-4b-uncensored
- Repositorio llama.cpp (runtime compatible): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
