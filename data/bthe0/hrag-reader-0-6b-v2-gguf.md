# bthe0/hrag-reader-0.6b-v2-gguf

## Resumen

hrag-reader-0.6b-v2 es un modelo especializado en recuperación aumentada por generación (RAG) de tipo extractivo, desarrollado por el usuario bthe0 y afinado a partir de Qwen/Qwen3-0.6B. Su propósito es actuar como "lector" en un pipeline híbrido de RAG sobre código: en lugar de generar texto libre, el modelo devuelve punteros exactos de línea con el formato `<label> -> <exact_path>:<start>-<end>` o la cadena `NOT FOUND`, que después se resuelven de forma literal mediante el componente `hrag/reader.py`.

El modelo se ha entrenado sobre 3.400 ejemplos de crates de Rust de código abierto, sin ficheros de la categoría `hybrid-rag`, lo que lo orienta específicamente a tareas de extracción de fragmentos de código con cero alucinación. Se distribuye en formato GGUF con cuantización Q8_0, con un tamaño de repositorio de 0,6 GB y 596.049.920 parámetros según los metadatos del Hub.

Su relevancia actual radica en que propone un enfoque alternativo a los lectores generativos tradicionales: al restringir la salida a punteros verificables, elimina la necesidad de validación semántica posterior y permite integrar el modelo en flujos de búsqueda de código donde la trazabilidad exacta es un requisito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3-0.6B (arquitectura base del modelo original) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer de 0,6 mil millones de parámetros, y se afina para una tarea muy concreta: dado un fragmento de código y una consulta, devolver un puntero de línea exacto o `NOT FOUND`. El conjunto de entrenamiento consta de 3.400 ejemplos extraídos de crates de Rust de código abierto, excluyendo explícitamente ficheros de la categoría `hybrid-rag`. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal no está en la arquitectura, sino en la restricción del espacio de salida: el modelo se entrena para emitir únicamente el formato `<label> -> <exact_path>:<start>-<end>` o `NOT FOUND`, de modo que el componente `hrag/reader.py` puede resolver la respuesta de forma verbatim sin generación libre. Este diseño busca eliminar la alucinación en la fase de lectura del pipeline RAG.

## Capacidades

- Extracción de punteros de línea exactos sobre código fuente en formato `<label> -> <exact_path>:<start>-<end>`.
- Emisión de `NOT FOUND` cuando la información solicitada no está presente en el contexto.
- Lectura extractiva de fragmentos de código en pipelines RAG híbridos.
- Integración con el componente `hrag/reader.py` para resolución literal de punteros.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Soporte conversacional según la etiqueta `conversational` del Hub.
- Capacidad multilingüe: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Búsqueda de código en repositorios Rust: el modelo recibe una consulta y un fragmento de código y devuelve el puntero exacto de línea donde se encuentra la definición o el uso solicitado, lo que permite construir índices de navegación verificables sin generación libre.
- Pipelines de RAG híbrido sobre bases de código: al combinarse con un retriever (por ejemplo, búsqueda léxica o vectorial), el reader resuelve la fase final devolviendo ubicaciones exactas en lugar de texto sintetizado, lo que simplifica la validación de resultados.
- Asistentes de documentación técnica: integrado en un flujo que localiza fragmentos de código en crates de terceros, el modelo puede señalar la línea exacta donde se define una API, un trait o una función, facilitando la generación posterior de documentación con referencias verificables.
- Herramientas de análisis estático y auditoría: el modelo puede señalar ubicaciones concretas de patrones en código fuente, lo que permite a un sistema posterior aplicar reglas de seguridad o calidad sobre fragmentos identificados de forma determinista.
- Sistemas de preguntas y respuestas sobre código con trazabilidad: en entornos donde se exige citar la fuente exacta, el formato de puntero de línea permite enlazar cada respuesta a un fichero y rango de líneas concretos.
- Integración en flujos de CI/CD para revisión de código: el modelo puede utilizarse para localizar fragmentos relevantes en un diff o en un repositorio antes de aplicar comprobaciones automáticas, reduciendo el ruido de contexto enviado a etapas posteriores.
- Despliegue local en Ollama: gracias al formato GGUF Q8_0 y al tamaño de 0,6 GB, el modelo puede ejecutarse en estaciones de trabajo para prototipos de RAG sobre código sin depender de infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q8_0 ocupa 0,6 GB, por lo que la inferencia requiere aproximadamente 1 GB de VRAM o menos, dependiendo del backend y del contexto configurado.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; el modelo cabe en RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 sin problemas.
- Cabe en GPU consumer: sí, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: Ollama (el autor proporciona instrucciones con `ollama create` a partir del `Modelfile`), llama.cpp y otros backends compatibles con GGUF. También es compatible con endpoints según la etiqueta del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hrag-reader-0.6b-v2 | 596 M | no disponible | Reader extractivo RAG sobre código (Rust) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-0.6B | 0,6 B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Modelos reader RAG genericos | no disponible | no disponible | Generacion libre de respuestas | variable | variable |

La comparativa directa con otros readers extractivos especializados no está disponible en la información proporcionada. Frente a su modelo base Qwen3-0.6B, la diferencia principal es el afinado para emitir punteros de línea verificables en lugar de texto libre.

## Limitaciones y advertencias

- El modelo está afinado específicamente sobre crates de Rust, por lo que su rendimiento en otros lenguajes de programación no está documentado y probablemente sea inferior.
- El conjunto de entrenamiento excluye ficheros de la categoría `hybrid-rag`, lo que puede introducir sesgos hacia ciertos patrones de código y limitar la generalización a otros estilos.
- Riesgo de alucinación reducido por diseño (salida restringida a punteros o `NOT FOUND`), pero no eliminado: si el formato de salida se rompe, el componente `hrag/reader.py` podría no resolver el puntero correctamente.
- La longitud de contexto no está documentada, lo que dificulta planificar el tamaño de los fragmentos de código que se envían al modelo.
- Los idiomas soportados no están documentados; se desconoce si el modelo maneja consultas en castellano o solo en inglés.
- Uso comercial permitido bajo licencia Apache 2.0, con las obligaciones habituales de atribución y aviso de licencia.
- El modelo tiene 249 descargas y 0 likes en el Hub, lo que indica una validación comunitaria muy limitada; conviene evaluarlo en el caso de uso concreto antes de llevarlo a producción.
- No se han publicado benchmarks ni métricas de evaluación, por lo que no hay evidencia cuantitativa de su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/bthe0/hrag-reader-0.6b-v2-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del componente `hrag/reader.py`: no disponible en la información proporcionada.
