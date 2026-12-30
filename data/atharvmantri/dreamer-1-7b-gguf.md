# atharvmantri/dreamer-1-7b-gguf

## Resumen

Dreamer-1-7B GGUF es la version cuantizada en formato GGUF de Dreamer-1-7B, un modelo de 7.615.616.512 parametros desarrollado por atharvmantri y pensado especificamente para escribir memorias dentro de OpenDream, un framework de agentes con memoria persistente. No es un modelo conversacional de proposito general: su tarea es extraer y redactar informacion relevante de conversaciones para almacenarla como memoria estructurada, y depende de que OpenDream le proporcione el prompt adecuado.

El repositorio publica tres cuantizaciones (Q8_0 de 8.1 GB, Q6_K de 6.3 GB y Q4_K_M de 4.7 GB), generadas con llama.cpp v1.2.0 sin importance matrix, lo que permite ejecutar el modelo en llama.cpp, Ollama y LM Studio con hardware de consumo. La relevancia practica esta en que habilita pipelines de memoria para agentes en entornos locales, aunque el propio autor advierte de perdida de calidad respecto a los pesos completos, especialmente a 4 bits.

La licencia es Apache 2.0 y los idiomas declarados se limitan al ingles. El repo ocupa 19.0 GB en total y fue publicado el 30 de diciembre de 2026, sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.615.616.512 (7,62 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de lanzamiento con llama-server; no se especifica como limite oficial) |
| Tipos de cuantizacion | Q8_0 (8 bits, 8.1 GB), Q6_K (6 bits, 6.3 GB), Q4_K_M (4 bits, 4.7 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capa de normalizacion, etc.): solo se conoce el numero total de parametros, 7.615.616.512, y que el modelo base es atharvmantri/dreamer-1-7b. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion: las tres variantes GGUF se generaron con llama.cpp v1.2.0 sin importance matrix (imatrix), lo que implica que la asignacion de bits por tensor es la predeterminada del metodo y no esta calibrada con datos de ejemplo del dominio. El autor indica que el 6-bit es el punto de partida recomendado y que el 4-bit solo deberia usarse si la memoria es escasa.

## Capacidades

- Generacion de texto orientada a la escritura de memorias para el framework OpenDream.
- Extraccion de informacion (tag "information-extraction") a partir de conversaciones.
- Integracion como componente de agentes con memoria persistente (tag "agents").
- Ejecucion local en llama.cpp, Ollama y LM Studio mediante formato GGUF.
- Compatible con endpoints (tag "endpoints_compatible").
- No es un modelo de chat general: el autor indica explicitamente que sin OpenDream aportando el prompt no resulta util.
- Capacidades de codigo, matematicas, vision, audio, tool calling o modo de razonamiento: no disponibles en la informacion.

## Casos de uso

- Memoria de agentes conversacionales: OpenDream envia la conversacion como prompt y el modelo devuelve las memorias a persistir; el modelo esta entrenado para esa tarea concreta y evita el coste de pedirselo a un LLM general.
- Despliegue local en un asistente personal con Ollama: usando `ollama run hf.co/atharvmantri/dreamer-1-7b-gguf:Q6_K` se puede añadir memoria a un asistente que corre en un portatil o un equipo de sobremesa sin GPU dedicada de gran tamano.
- Pipeline de extraccion de informacion en backend de agentes: exponer llama-server en `http://localhost:8000/v1` y apuntar el `LLMClient` de OpenDream a ese endpoint para que la escritura de memorias ocurra en la misma maquina que el orquestador.
- Prototipado rapido de arquitecturas de memoria: al ser un modelo pequeno y de licencia Apache 2.0, permite iterar sobre esquemas de memoria, prompts y formatos de almacenamiento sin depender de APIs de terceros.
- Investigacion academica en memoria de agentes: util como baseline reproducible y autoalojado frente a modelos cerrados, con pesos descargables y sin coste por token.
- Integracion en LM Studio para pruebas manuales: permite cargar el GGUF y probar manualmente la calidad de las memorias generadas con Q6_K o Q8_0 antes de integrar el modelo en un sistema mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor menciona que OpenDream publico puntuaciones de benchmark obtenidas con los pesos completos, pero no incluye cifras en esta ficha y advierte de que los ficheros cuantizados no han sido evaluados en esos benchmarks. Como unica comprobacion cualitativa, sobre cinco chats cortos:

- Q8_0 genero las mismas memorias que el modelo original.
- Q6_K difirio solo en la redaccion.
- Q4_K_M anadio detalles inexistentes: incluyo a una segunda persona que no aparecia en la conversacion y afirmo que una persona lectora habia disfrutado de un libro.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8.1 GB para Q8_0, 6.3 GB para Q6_K y 4.7 GB para Q4_K_M, mas la memoria de la ventana de contexto (el ejemplo usa -c 8192) y los tensores de KV cache.
- GPU consumer: Q4_K_M y Q6_K caben con holgura en tarjetas de 8 GB, 12 GB y 16 GB; Q8_0 cabe en 12 GB o mas, en 8 GB queda muy justo con contexto largo.
- GPU profesionales: A100, H100 y similares no son necesarias para un modelo de este tamano; el modelo esta pensado para hardware modesto.
- Opciones de despliegue documentadas: llama.cpp (llama-server), Ollama y LM Studio.
- Ejemplo de lanzamiento: `llama-server -hf atharvmantri/dreamer-1-7b-gguf:Q6_K -c 8192 --port 8000`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible realizar una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dreamer-1-7B GGUF (Q6_K) | 7,62 mil millones | 8192 en el ejemplo | Apache 2.0 | GGUF | Especializado en memorias para OpenDream |
| Dreamer-1-7B (base) | 7,62 mil millones | no disponible | Apache 2.0 | no disponible | Pesos completos; el autor indica que las puntuaciones de benchmark de OpenDream se obtuvieron con estos |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos comparables |

## Limitaciones y advertencias

- Modelo de tarea especifica: no es un chat general; sin OpenDream generando el prompt los resultados no son utiles, segun el propio autor.
- Perdida de calidad por cuantizacion: el 4-bit, segun la comprobacion del autor, invento detalles no presentes en la conversacion (una segunda persona y una afirmacion sobre un libro), lo que es un riesgo directo de alucinacion en memorias persistidas.
- Las cuantizaciones no han sido evaluadas con los benchmarks de OpenDream; se desconoce la degradacion exacta frente a los pesos completos.
- Idiomas: solo ingles declarado; no hay soporte documentado de castellano.
- Sin datos sobre sesgos, toxicidad o rendimiento en dominios ajenos a la extraccion de memorias.
- Licencia Apache 2.0: permite uso comercial y modificacion, sin restricciones adicionales documentadas en la ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad que haya validado los ficheros.
- Ventana de contexto: los 8192 tokens corresponden al parametro del comando de ejemplo, no a un limite oficial declarado.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/atharvmantri/dreamer-1-7b-gguf
- Modelo base: https://huggingface.co/atharvmantri/dreamer-1-7b
- Proyecto OpenDream (GitHub): https://github.com/atharvmantri/opendream
