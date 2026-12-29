# meetara-lab/meetara-gemma4-12b-it-gguf

## Resumen

meeTARA Gemma 4 12B IT (GGUF) es una distribucion cuantizada en formato GGUF del modelo google/gemma-4-12B-it, publicada por meetara-lab dentro de la familia de modelos meeTARA. El modelo cuenta con 11.907.350.576 parametros (aproximadamente 12.000 millones) y esta orientado a inferencia local y offline, con tags que destacan llama-cpp, ollama y un enfoque "offline-first" y "privacy-focused".

El repositorio se ha creado el 21 de junio de 2026 y se ha actualizado el 29 de diciembre de 2026, acumulando 504 descargas y 1 like. El pipeline declarado es text-generation, el idioma soportado es ingles (en) y la licencia es Apache 2.0, la misma que el modelo base.

La relevancia de esta distribucion reside en que empaqueta el modelo Gemma 4 12B instruct en un unico fichero GGUF Q4_K_M de 6,87 GiB, lo que permite ejecutar un modelo de ~12B con capacidades de razonamiento y conversacion en equipos con recursos moderados mediante Ollama, llama.cpp o llama-cpp-python, sin depender de conectividad externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-12B-it; arquitectura no descrita en la informacion proporcionada) |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de Python usa n_ctx=4096, pero la ventana maxima del modelo base no se documenta) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `meetara-gemma4-12B-it-Q4_K_M.gguf`, 6,87 GiB) |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna del modelo base google/gemma-4-12B-it: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o innovaciones tecnicas concretas. La model card confirma unicamente la relacion con el modelo base (base_model_relation: quantized) y que el modelo es de tipo instruction-tuned.

Tampoco se detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO o SFT). El autor de la distribucion GGUF no documenta la revision exacta del modelo fuente, los comandos de conversion ni checksums de verificacion; la propia model card insta a verificar estos datos antes de reproducir el build.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, etiqueta conversational).
- Razonamiento y resolucion de problemas multi-paso, descrito por el autor como mejorado respecto a variantes mas pequenas.
- Estilo de comunicacion adaptativo, claro, conciso y orientado a la accion.
- Manejo de solicitudes largas y matizadas (long-form).
- Funciones de asistente local: soporte emocional no clinico, productividad y guia cotidiana.
- Plantilla de chat embebida en el GGUF (Jinja), compatible con llama-server `--jinja` y llama-cpp-python donde el runtime la soporte.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Asistente personal offline: ejecucion local mediante Ollama (`ollama run hf.co/meetara-lab/meetara-gemma4-12b-it-gguf:Q4_K_M`) para responder consultas cotidianas sin enviar datos a servicios en la nube.
- Planificacion de tareas y productividad: peticiones tipo "dame tres formas practicas de planificar mi dia"; el modelo devuelve respuestas estructuradas y accionables gracias a su ajuste instruct y su plantilla de chat embebida.
- Conversaciones de apoyo emocional no clinico: la model card declara explicitamente esta orientacion, con respuestas empativas y derivacion a profesionales en situaciones de riesgo.
- Estimacion rapida de calidad en entornos locales: con un unico fichero GGUF Q4_K_M de 6,87 GiB, un desarrollador puede probar el comportamiento de un modelo de ~12B en llama.cpp/llama-cpp-python antes de invertir en infraestructura mayor.
- Integracion en aplicaciones Python: llama-cpp-python permite invocar `create_chat_completion` con la plantilla del modelo para prototipar chatbots de escritorio o scripts de automatizacion.
- Servidor HTTP local con llama-server: exponer el modelo en el puerto 8080 con `--jinja` para que otras herramientas del entorno de desarrollo consuman la API compatible con OpenAI.
- Entornos con requisitos de privacidad: al ser una distribucion "offline-first" y "privacy-focused", encaja en escenarios donde no se permite exfiltrar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no medida por el autor ("Not measured"). El fichero Q4_K_M ocupa 6,87 GiB; el consumo real dependera del runtime, la longitud de contexto, el offload a GPU y otros factores.
- Tamano del repositorio completo: 7,4 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; con ~6,87 GiB de pesos en Q4_K_M, el modelo se situa en el rango de GPUs de consumo con 8-12 GB de VRAM o superiores, pero el autor no aporta mediciones.
- Opciones de despliegue: Ollama (`ollama run hf.co/meetara-lab/meetara-gemma4-12b-it-gguf:Q4_K_M`), llama.cpp (`llama-server -hf ... --jinja --port 8080`), llama-cpp-python. El autor recomienda versiones recientes que soporten la arquitectura y la plantilla de chat embebida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| meeTARA Gemma 4 12B IT GGUF | 11.907.350.576 (~12B) | no disponible | Apache 2.0 | GGUF Q4_K_M | Distribucion cuantizada de google/gemma-4-12B-it, solo ingles |
| google/gemma-4-12B-it (base) | ~12B (no confirmado) | no disponible | Apache 2.0 | no disponible | Modelo upstream sin cuantizar; card no incluida en la informacion |
| meeTARA MedGemma 2 E4B IT GGUF | no disponible | no disponible | no disponible | GGUF | Variante de la familia meeTARA enlazada en la card, orientada a dominio medico |
| meeTARA EmbeddingGemma 2 GGUF | no disponible | no disponible | no disponible | GGUF | Modelo de embeddings de la misma familia, no comparable como generador |

Comparativa detallada de rendimiento: no disponible, al no haberse publicado benchmarks ni datos de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion puede alterar la calidad de las respuestas; el autor recomienda validar calidad, seguridad y compatibilidad del runtime antes de desplegar.
- El modelo esta declarado solo para ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion y de respuestas inexactas: la card advierte que las respuestas no deben sustituir asesoramiento profesional medico, legal, financiero ni de emergencia.
- Las conversaciones de apoyo emocional son no clinicas; en situaciones de alto riesgo debe escalarse a profesionales cualificados.
- Soporte de tool calling, agentes, vision y otras capacidades avanzadas: no declarado en la informacion disponible.
- Trazabilidad incompleta: no se documentan la revision exacta del modelo fuente, los comandos de conversion ni checksums, por lo que la reproducibilidad del build no esta garantizada.
- Licencia Apache 2.0 heredada del modelo base; conviene revisar los terminos del modelo upstream google/gemma-4-12B-it por si imponen condiciones adicionales.
- La arquitectura y la ventana de contexto del modelo base no estan documentadas en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/meetara-lab/meetara-gemma4-12b-it-gguf
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Busqueda de modelos Gemma: https://huggingface.co/models?search=gemma
- meeTARA MedGemma 2: https://huggingface.co/meetara-lab/meetara-medgemma-2-e4b-it-gguf
- meeTARA EmbeddingGemma 2: https://huggingface.co/meetara-lab/meetara-embeddinggemma-2-gguf
- meeTARA EmbeddingGemma for Biomedicine: https://huggingface.co/meetara-lab/meetara-embeddinggemma-biomed-gguf
- Repositorio de la aplicacion meeTARA: https://github.com/rbasina/meetara
- Space meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
