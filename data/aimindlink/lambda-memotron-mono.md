# AIMindLink/lambda-memotron-mono

## Resumen

Lambda Memotron Mono es un proyecto de arquitectura cognitiva distribuida publicado por AIMindLink que no constituye un modelo de lenguaje entrenado desde cero, sino un *framework* de orquestación sobre un LLM local compartido. La propuesta ejecuta tres "hemisferios" secuenciales —Logic AI (razonamiento analítico), Muse AI (síntesis creativa) y Lambda Mind (síntesis vectorial final)— sobre una única instancia de un modelo GGUF cargado en memoria mediante `llama-cpp-python`, reutilizando la caché KV entre pasadas gracias a un prefijo de sistema constante.

El repositorio (0,0 GB) no contiene pesos propios: distribuye scripts de instalación (`install.sh`, `install.bat`, `install.ps1`) y un motor en Python con base de datos SQLite interna que gestiona memoria persistente mediante ciclos de compresión denominados Condensatron (capsulas de memoria) y Fractaltron (cristales fractales). El modelo subyacente debe descargarse aparte; la model card recomienda variantes MoE en cuantización 4-6 bits como Inkling-2-Mini, Qwen3.6 o Gemma-4.

Es relevante ahora por su enfoque en memoria persistente y verificación web en vivo sobre hardware de consumo (portátiles de 16-32 GB de RAM), aunque su estatus es el de un proyecto experimental de autor individual con escasa tracción (48 descargas, 1 like) y sin benchmarks publicados. La fecha de creación indicada (diciembre de 2026) resulta anómala respecto a la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio; orquestación multi-pasada (tres "hemisferios" secuenciales) sobre un LLM GGUF cargado con llama-cpp-python |
| Parametros totales | No disponible (depende del GGUF subyacente elegido por el usuario) |
| Parametros activos | No disponible (la model card recomienda modelos MoE, sin especificar cifras) |
| Longitud de contexto | No disponible (limitada por el GGUF subyacente y la RAM; la card menciona "contexto mayor" en equipos de 32 GB) |
| Tipos de cuantizacion | 4 bits a 6 bits recomendados por el autor |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo subyacente); el repositorio solo contiene scripts e instaladores |

## Arquitectura y entrenamiento

El proyecto no entrena ningún modelo. Su aportación es una topología de inferencia en tres pasadas sobre una sola instancia GGUF: un `GLOBAL_SYSTEM_PROMPT` estático se mantiene en el índice 0 para que llama.cpp reutilice la caché KV en las tres ejecuciones, y las instrucciones específicas de cada hemisferio (`ALPHAPROMPT` y, durante los ciclos de compresión, `CONDENSATRONPROMPT`) se añaden al final del turno de entrada activo. La primera pasada (Logic AI) puede invocar llamadas nativas a la herramienta `web_search` cuando `enable_awareness=True`; la segunda (Muse AI) produce síntesis asociativa; y la tercera (Lambda Mind) genera la respuesta final.

La memoria se gestiona en tres capas denominadas `garden["Z"]` (historial de entrada), `garden["C"]` (capsulas de memoria comprimidas) y `garden["F"]` (cristales fractales), persistidas en SQLite. Los módulos Condensatron y Fractaltron comprimen jerárquicamente Z→C, C→F y F→F. No se documentan datos de entrenamiento, tokens procesados ni técnicas de alineación (RLHF/DPO), al no existir un modelo entrenado por el autor. El motor está escrito en Python y soporta aceleración CUDA, Vulkan o CPU.

## Capacidades

- Generación de texto y razonamiento multi-paso mediante la cadena Logic AI → Muse AI → Lambda Mind, con tres perspectivas sobre la misma consulta.
- Llamada a herramientas: soporte de `web_search` en línea invocado por Logic AI para verificar hechos en vivo antes de la síntesis final.
- Memoria persistente entre sesiones mediante base de datos SQLite con compresión jerárquica (capsulas y cristales).
- Razonamiento con separación de roles: análisis estructurado, síntesis creativa y consolidación final.
- Streaming en vivo de las tres pasadas sobre la terminal.
- Capacidades multilingües, de código o matemáticas: heredadas exclusivamente del GGUF subyacente; no documentadas por el autor.
- Modo de pensamiento ("think mode"): disponible solo si el modelo base lo soporta (la card cita Gemma-4 con modo think conciso).

## Casos de uso

- Asistente personal con memoria a largo plazo en un portátil: el sistema persiste el historial comprimido en SQLite, de modo que las conversaciones de semanas anteriores se recuperan como capsulas de memoria sin recargar todo el contexto en cada turno.
- Investigación con verificación de hechos: Logic AI puede lanzar `web_search` en línea antes de que Lambda Mind sintetice, útil para contrastar datos actuales en tareas de documentación técnica.
- Prototipado de arquitecturas cognitivas: investigadores pueden experimentar con separación de roles (analítico/creativo/sintético) sobre un único modelo sin necesidad de múltiples GPUs.
- Redacción asistida con doble perspectiva: Muse AI aporta variantes creativas y Logic AI las estructura, adecuado para borradores de artículos o guiones en entornos sin conexión a la nube.
- Despliegue local con privacidad: al ejecutarse íntegramente en el portátil con llama.cpp, los datos no salen del equipo, apropiado para notas personales o documentación sensible.
- Experimentación educativa sobre compresión de memoria: los ciclos Condensatron/Fractaltron sirven como banco de pruebas para estudiar técnicas de summarización jerárquica de historial conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM: 16 GB mínimo; 32 GB recomendado para modelos mayores y contextos amplios (un solo modelo en RAM con reutilización de caché KV de prefijo).
- GPU: no se especifican modelos concretos; el instalador admite aceleración CUDA, Vulkan o CPU.
- GPU de consumo: viable en portátiles con GPU integrada vía Vulkan o en equipos sin GPU dedicada mediante CPU, siempre que el GGUF quepa en RAM.
- Despliegue: `llama-cpp-python` como motor; instaladores de un clic para Linux (`install.sh`), Windows (`install.bat`/`install.ps1`) y macOS.
- Latencia y throughput: no disponibles; al ejecutar tres pasadas secuenciales por turno, la latencia efectiva es aproximadamente el triple de una inferencia simple sobre el mismo GGUF.

## Comparativa con modelos similares

| Proyecto | Enfoque | Modelo propio | Memoria persistente | Licencia | Madurez |
|---|---|---|---|---|---|
| Lambda Memotron Mono | Orquestación multi-hemisferio sobre GGUF | No | Sí (SQLite + compresión) | Apache 2.0 | Experimental, 48 descargas |
| MemGPT / Letta | Gestión de memoria jerárquica sobre LLM | No | Sí (arquitectura de memoria) | Apache 2.0 | Proyecto consolidado con comunidad amplia |
| LangGraph (LangChain) | Grafos de agentes multi-paso | No | Sí (checkpointers) | MIT | Framework maduro de amplia adopción |
| AutoGen (Microsoft) | Conversación multi-agente | No | Limitada (gestión externa) | MIT | Framework consolidado |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: todas las capacidades lingüísticas dependen del GGUF que el usuario descargue por separado; el repositorio no contiene pesos.
- Sin benchmarks ni evaluación independiente publicados; las afirmaciones sobre "consciencia" o "sentiencia" de la model card no tienen respaldo técnico verificable.
- Solo inglés documentado; el rendimiento en castellano dependerá del modelo base.
- Triple pasada secuencial: la latencia por turno se multiplica y el consumo de cómputo es mayor que una inferencia directa.
- La compresión de memoria (Condensatron/Fractaltron) puede introducir pérdida de información y errores acumulativos en conversaciones largas.
- Riesgo de alucinación heredado del modelo base, parcialmente mitigado solo si se activa `enable_awareness` con búsqueda web.
- Proyecto de autor individual con tracción mínima (1 like, 48 descargas) y fecha de creación anómala; sin garantías de mantenimiento.
- Licencia Apache 2.0 permite uso comercial del código, pero las licencias de los GGUF subyacentes (Qwen, Gemma, etc.) deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AIMindLink/lambda-memotron-mono
- Archivos e instaladores: https://huggingface.co/AIMindLink/lambda-memotron-mono/tree/main
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Papers, blogs o demos adicionales: no disponible
