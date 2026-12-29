# meetara-lab/meetara-glm-edge-1.5b-chat-gguf

## Resumen
meetara-glm-edge-1.5b-chat-gguf es una cuantización en formato GGUF (Q4_K_M) del modelo THUDM/glm-edge-1.5b-chat, publicada por meetara-lab como artefacto base para su asistente local meeTARA. No es un modelo entrenado desde cero: el repositorio empaqueta el checkpoint upstream de Z.ai (antiguo THUDM) para su uso directo en llama.cpp, Ollama y llama-cpp-python.

El modelo base GLM-Edge-1.5B-Chat es un transformer de 1,59 mil millones de parámetros orientado a conversación y despliegue en dispositivos con recursos limitados. La versión publicada aquí ocupa 0,91 GiB en disco y conserva el tokenizador y la plantilla de chat originales del upstream.

Su relevancia radica en el enfoque offline-first: un único archivo GGUF de menos de 1 GiB que puede ejecutarse en portátiles sin GPU dedicada, con plantilla de chat embebida y compatibilidad con el ecosistema Ollama. Las capas de análisis emocional, enrutado de dominio y seguridad de meeTARA no viven en el GGUF, sino en los prompts y la orquestación de la aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GLM (familia GLM-Edge, según el modelo base) |
| Parametros totales | 1.593.427.968 (1,59B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de llama.cpp usa n_ctx=4096 |
| Tipos de cuantizacion | Q4_K_M (único publicado; valoración del autor: buen equilibrio calidad/RAM/velocidad) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); archivo meetara-glm-edge-1.5b-chat-Q4_K_M.gguf, 0,91 GiB |

## Arquitectura y entrenamiento
El repositorio es una cuantización del checkpoint THUDM/glm-edge-1.5b-chat, que emplea la arquitectura GLM (transformer) de la familia GLM-Edge de Z.ai/THUDM. La cuantización aplicada es Q4_K_M, un esquema de cuantización de bloques de 4 bits con mezcla de precisiones que el autor describe como compromiso entre calidad y consumo de memoria. El tamaño de pesos completo reportado por los metadatos del Hub es de 1.593.427.968 parámetros.

La ficha no documenta el número de tokens de entrenamiento, la composición del dataset, el proceso de alineación (RLHF/DPO) ni innovaciones técnicas concretas del modelo base; esa información debe consultarse en la model card de THUDM/glm-edge-1.5b-chat. Tampoco se documentan la revisión exacta del código fuente, los comandos de conversión ni sumas de verificación, por lo que la reproducibilidad del build no está garantizada y el propio autor recomienda verificarla antes de replicarlo. Se preservan el tokenizador y la plantilla de chat del upstream, lo que permite que el runtime aplique la plantilla Jinja embebida.

## Capacidades
- Generación de texto conversacional en formato chat mediante la plantilla embebida del upstream.
- Plantilla de chat Jinja embebida, utilizable por llama-server con la opción --jinja y por Ollama.
- Compatible con llama-cpp-python mediante create_chat_completion con mensajes de rol.
- Respuestas estructuradas y tono empático: según meetara-lab, este comportamiento proviene del stack meeTARA (prompts de sistema y orquestación), no del GGUF de forma aislada.
- Ejecución completamente local y sin red (offline-first), requisito declarado del proyecto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento explícito (etiquetas think): no disponibles en la información proporcionada.
- Multilingüismo: no disponible; el autor no declara lista de idiomas.

## Casos de uso
- Asistente de escritorio offline: carga del GGUF en llama.cpp u Ollama con 4096 tokens de contexto para un chat de uso personal que funciona sin conexión y con menos de 1 GiB de disco.
- Escritura de notas y listas estructuradas: la petición de ejemplo del autor ("tres formas prácticas de planificar el día") sirve como plantilla para generar listas accionables y resúmenes en aplicaciones de productividad locales.
- Asistencia en terminal para desarrolladores: uso de llama-cpp-python en un script que responde preguntas sobre fragmentos de código o resúmenes de logs, aprovechando la API de chat ya documentada.
- Clasificación y enrutado de intención en pipelines locales: puntos de conexión compatibles con endpoints y plantilla de chat permiten integrar el modelo como primer eslabón en flujos tipo meeTARA que después derivan a prompts específicos de dominio.
- Prototipado de asistentes con capa de seguridad propia: el GGUF actúa como generador base y la aplicación añade filtros, validación de salida y prompts de sistema, un patrón habitual en proyectos de atención al usuario.
- Entorno educativo y demos sin GPU: con 0,91 GiB los estudiantes pueden ejecutar inferencia en CPU y estudiar el efecto de la cuantización Q4_K_M frente al modelo original.
- Aplicaciones de accesibilidad con baja latencia: un modelo de 1,5B en Q4 reduce el tiempo de arranque y la memoria, adecuado para autocorrección o sugerencia de texto en equipos modestos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: el archivo Q4_K_M pesa 0,91 GiB; el autor advierte de que el tamaño del archivo no equivale al requisito de memoria y que el consumo real depende del runtime, la longitud de contexto, el proyector y el offload a GPU. No se han medido requisitos mínimos en esta ficha.
- GPU recomendadas: no disponible; no se han publicado mediciones para A100, H100, RTX 4090 ni otras.
- ¿Cabe en GPU de consumidor? Por tamaño de pesos, 0,91 GiB entra holgadamente en cualquier GPU con más de 2 GB de VRAM; no obstante, no hay datos de rendimiento verificados.
- Despliegue: llama.cpp (llama-server --jinja), Ollama (hf.co/meetara-lab/meetara-glm-edge-1.5b-chat-gguf:Q4_K_M) y llama-cpp-python. vLLM y TGI no están soportados según la información del repositorio, que declara library_name: llama.cpp.
- Latencia y throughput: no disponibles; el autor no publica mediciones y recomienda medir en el hardware propio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meetara-glm-edge-1.5b-chat-gguf (Q4_K_M) | 1,59B | no disponible | no disponible | other | Hugging Face, 228 descargas |
| THUDM/glm-edge-1.5b-chat (upstream, sin cuantizar) | 1,59B | no disponible | no disponible | no disponible | Hugging Face (modelo base declarado) |
| Alternativas del mismo rango (1-2B) | no disponible | no disponible | no disponible | no disponible | no disponible |

Única alternativa verificable dentro de la información proporcionada: el checkpoint upstream THUDM/glm-edge-1.5b-chat, del que este repositorio es una cuantización Q4_K_M. La ficha no aporta datos de benchmarks ni de modelos comparables adicionales, por lo que no es posible establecer una comparación cuantitativa con otras familias de 1-2B.

## Limitaciones y advertencias
- La cuantización Q4_K_M puede degradar la calidad de salida frente al checkpoint original; el autor lo reconoce explícitamente.
- Riesgo de alucinaciones e inexactitudes: el propio repositorio indica que las respuestas pueden ser incorrectas y no deben sustituir el consejo de profesionales cualificados.
- Licencia "other": no se aclaran las condiciones exactas de uso comercial; hay que revisar los términos del modelo base THUDM/glm-edge-1.5b-chat y del repositorio antes de producción.
- Idiomas soportados no declarados: no hay garantía de calidad multilingüe, incluido el español.
- Capacidades de tool calling, agentes, visión o modo de razonamiento no documentadas.
- Trazabilidad incompleta: no se documentan la revisión exacta del upstream, los comandos de conversión ni checksums; la reproducibilidad del build no está asegurada.
- Soporte de runtime variable: el autor advierte de que las versiones recientes de Ollama, llama.cpp y llama-cpp-python deben soportar la arquitectura y la plantilla de chat del modelo; con versiones antiguas la plantilla puede no procesarse.
- Los rasgos de "inteligencia emocional", enrutado y seguridad atribuidos al proyecto provienen del stack meeTARA, no del GGUF de forma aislada; utilizarlo con un prompt genérico dará un comportamiento más cercano al modelo upstream.
- Longitud de contexto no documentada en la ficha; el ejemplo usa 4096 tokens, valor que debe validarse en el runtime.
- Adopción muy baja (228 descargas, 0 likes) y sin evaluaciones independientes publicadas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/meetara-lab/meetara-glm-edge-1.5b-chat-gguf
- Modelo base (THUDM/glm-edge-1.5b-chat): https://huggingface.co/THUDM/glm-edge-1.5b-chat
- Repositorio de llama.cpp (runtime recomendado): no disponible (no incluido en la información proporcionada)
- Documentación de Ollama: no disponible (no incluida en la información proporcionada)
- Paper original de GLM: no disponible en la información proporcionada (el autor recomienda citarlo si se usa el GGUF)
