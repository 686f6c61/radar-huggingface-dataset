# LaertesAI/Nostos-0.6B-GGUF

## Resumen

Nostos-0.6B-GGUF es la publicacion de cuantizaciones GGUF oficiales de Nostos-0.6B, un modelo de 596.049.920 parametros desarrollado por LaertesAI y construido sobre Qwen3-0.6B. Su proposito declarado es actuar como router de tool calling con salida JSON estricta y capacidad de abstencion, es decir, decidir la llamada a herramienta correcta y abstenerse cuando la peticion no es resoluble. La ficha del repositorio lo etiqueta como small language model orientado a edge AI.

El modelo se distribuye en cuatro cuantizaciones (F16, Q8_0, Q6_K y Q4_K_M) con pesos en formato GGUF, compatibles con llama.cpp, Ollama y LM Studio, con archivos que van de 378 MB a 1,12 GB. La licencia es Apache 2.0 y los idiomas declarados son ingles y aleman, sin soporte de castellano.

Es relevante ahora porque permite ejecutar un router de funciones en hardware muy limitado y en local, algo habitual en pipelines de agentes donde la fase de seleccion de herramienta debe ser barata y determinista en formato. El modelo base pesado en BF16 esta disponible en el repositorio LaertesAI/Nostos-0.6B, y el autor publica ademas un harness en Rust (Penelope) y una demo en un Space de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen3-0.6B; familia decoder-only segun el modelo base) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | ingles, aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en BF16 en LaertesAI/Nostos-0.6B) |

## Arquitectura y entrenamiento

Nostos-0.6B toma como base Qwen3-0.6B, segun indica la propia descripcion del repositorio ("Strict JSON Tool-Calling & Abstention Router (Qwen3-0.6B)"). La cuantizacion GGUF ha sido realizada por LaertesAI (campo `quantized_by: LaertesAI`) con relacion `base_model_relation: quantized` respecto a LaertesAI/Nostos-0.6B. No se detallan en la informacion disponible la configuracion de capas, cabezas de atencion, tipo de atencion ni el esquema de cuantizacion del modelo base.

Tampoco se han publicado en esta ficha el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. Los datos concretos de entrenamiento, benchmarks y detalles del denominado "agent trio" (formado por Nostos 0.6B y Telemach 1.5B/7B) remiten a la ficha del modelo BF16 original, no incluida en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y aleman (`conversational` como tag de pipeline y `text-generation`).
- Tool calling y function calling con salida JSON estricta, es el eje del modelo.
- Mecanismo de abstencion: el modelo puede declinar resolver una peticion en lugar de forzar una llamada.
- Integracion con harness de agentes: se cita Penelope, un harness en Rust del mismo autor.
- Uso como router de seleccion de herramientas dentro de flujos de agente.
- Ejecucion local en entornos tipo edge AI por su tamano de 0,6B y sus cuantizaciones.
- Compatibilidad con los endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, razonamiento multi-paso complejo ni modo de pensamiento explicito en la informacion disponible.
- Cobertura multilingue limitada a los dos idiomas declarados; no consta soporte de castellano.

## Casos de uso

- Router de herramientas en un agente: el modelo recibe la pregunta del usuario y un catalogo de funciones y devuelve una llamada JSON concreta, o se abstiene. Es adecuado porque su entrenamiento y su tamano estan orientados precisamente a esa tarea, y corre en CPU o GPU consumer.
- Despliegue en dispositivos con recursos limitados (edge AI): con Q4_K_M en 378 MB cabe en portatiles, mini-PC y dispositivos con pocos GB de memoria, lo que permite routing local sin salida a la nube.
- Prefiltrado de consultas antes de un modelo grande: usar Nostos como primera etapa que decide si la peticion requiere una herramienta o un LLM mayor; reduce coste y latencia en el enrutado.
- Orquestacion de agentes multi-herramienta: dado un esquema de API, seleccionar el endpoint correcto y los argumentos en un formato estricto, lo que simplifica el parseo en pipelines automatizados.
- Integracion en herramientas de escritorio: ejecucion con Ollama (`ollama run hf.co/LaertesAI/Nostos-0.6B-GGUF:Q8_0`), llama.cpp o LM Studio dentro de aplicaciones locales que necesitan function calling sin servidor remoto.
- Automatizacion de recuperacion de informacion o consultas a bases de datos: el modelo elige entre operaciones tipadas y evita ejecutar acciones cuando la entrada es ambigua gracias a la abstencion.
- Test de harness y agentes en CI: por su tamano y su salida JSON estricta sirve para validar integraciones de agentes en entornos de integracion continua sin coste de GPU grande.
- Uso en mercados de habla inglesa y alemana: aplicaciones de asistencia en ambos idiomas con routing de herramientas por delante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del repositorio GGUF remite explicitamente a la ficha del modelo BF16 (LaertesAI/Nostos-0.6B) para el detalle completo de benchmarks, y esa informacion no forma parte del material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto y KV cache): entre 378 MB (Q4_K_M) y 1,12 GB (F16); sumar aproximadamente 200 a 500 MB adicionales segun longitud de contexto, no disponible.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cualquier GPU con 2-4 GB de VRAM es suficiente.
- Caben en GPU consumer de gama baja y media: RTX 3060, RTX 4060, RTX 4090, portatiles con GTX/RTX, y tambien en GPUs integradas y CPU por su reducida huella.
- Opciones de despliegue: llama.cpp (`llama-cli -hf LaertesAI/Nostos-0.6B-GGUF:Q8_0`), Ollama (`ollama run hf.co/LaertesAI/Nostos-0.6B-GGUF:Q8_0`), LM Studio (busqueda directa del repositorio y seleccion de Q8_0), y en general cualquier runtime compatible con GGUF. No se documentan recetas para vLLM o TGI.
- Latencia y throughput estimados: no disponible. No hay mediciones publicadas en la informacion proporcionada.

Tabla resumen de los archivos disponibles:

| Archivo | Cuantizacion | Tamano | Comando Ollama |
|---|---|---:|---|
| `Nostos-0.6B-F16.gguf` | F16 | 1,12 GB | `ollama run hf.co/LaertesAI/Nostos-0.6B-GGUF:F16` |
| `Nostos-0.6B-Q8_0.gguf` | Q8_0 | 610 MB | `ollama run hf.co/LaertesAI/Nostos-0.6B-GGUF:Q8_0` |
| `Nostos-0.6B-Q6_K.gguf` | Q6_K | 472 MB | `ollama run hf.co/LaertesAI/Nostos-0.6B-GGUF:Q6_K` |
| `Nostos-0.6B-Q4_K_M.gguf` | Q4_K_M | 378 MB | `ollama run hf.co/LaertesAI/Nostos-0.6B-GGUF:Q4_K_M` |

## Comparativa con modelos similares

La informacion proporcionada solo permite una comparativa parcial dentro de la propia familia del autor y frente al modelo base. No hay datos de rendimiento para contrastar con alternativas de otros fabricantes.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nostos-0.6B-GGUF | 596.049.920 | no disponible | no disponible | Apache 2.0 | GGUF en HF |
| Nostos-0.6B (BF16) | 596.049.920 | no disponible | ficha remitida por el autor | Apache 2.0 | BF16 en HF |
| Telemach-1.5B (BF16 y GGUF) | 1.5B (segun nombre) | no disponible | no disponible | no disponible | BF16 y GGUF en HF |
| Telemach-7B (BF16 y GGUF) | 7B (segun nombre) | no disponible | no disponible | no disponible | BF16 y GGUF en HF |

Comparativa con modelos externos de tamano similar (por ejemplo, otras variantes de 0,5B-1B orientadas a tool calling): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Tamano de 0,6B: la capacidad de razonamiento y de generar argumentos complejos en JSON es limitada, con mayor probabilidad de errores de formato o de seleccion de herramienta en esquemas con muchas funciones.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad ni de tasa de alucinacion; en produccion conviene validar el JSON contra un esquema y aplicar reintentos o fallbacks.
- Idiomas: solo ingles y aleman; no se garantiza comportamiento correcto en castellano ni en otras lenguas, ni siquiera para la tarea de routing.
- Longitud de contexto: no disponible en la informacion proporcionada, por lo que no se puede garantizar el manejo de conversaciones largas o catalogos extensos de herramientas.
- Licencia Apache 2.0: permite uso comercial y modificacion con obligaciones habituales de aviso de copyright y de cambios; no se mencionan restricciones adicionales en la informacion disponible.
- Cuantizacion: las mediciones y el comportamiento del modelo se describen para el modelo BF16; en Q4_K_M pueden degradarse la fiabilidad del JSON y la precision en la seleccion de herramientas, aunque no hay datos publicados al respecto.
- Dependencia del harness: el autor recomienda usar Penelope, un harness en Rust; el modelo esta disenado para ese formato de interaccion y puede rendir peor con plantillas de chat arbitrarias.
- Metadatos incompletos: faltan datos de contexto, entrenamiento, benchmarks y requisitos, lo que impide verificar el rendimiento declarado en el repositorio base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LaertesAI/Nostos-0.6B-GGUF
- Modelo base BF16: https://huggingface.co/LaertesAI/Nostos-0.6B
- Demo en Hugging Face Space: https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo
- Harness Penelope (Rust): https://github.com/LaertesAI/Penelope
- Telemach 1.5B (BF16): https://huggingface.co/LaertesAI/Telemach-1.5B
- Telemach 1.5B (GGUF): https://huggingface.co/LaertesAI/Telemach-1.5B-GGUF
- Telemach 7B (BF16): https://huggingface.co/LaertesAI/Telemach-7B
- Telemach 7B (GGUF): https://huggingface.co/LaertesAI/Telemach-7B-GGUF
