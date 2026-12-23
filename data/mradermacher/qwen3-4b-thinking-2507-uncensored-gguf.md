# mradermacher/Qwen3-4B-Thinking-2507-Uncensored-GGUF

## Resumen

Qwen3-4B-Thinking-2507-Uncensored-GGUF es una coleccion de cuantizaciones en formato GGUF de un modelo de lenguage de 4.022 millones de parametros derivado de Qwen3-4B-Thinking-2507, publicado por el usuario mradermacher. El modelo base (hletrd/Qwen3-4B-Thinking-2507-Uncensored) es una variante "abliterated" o "uncensored" del Qwen3-4B-Thinking-2507 de Alibaba, en la que se han eliminado o reducido los mecanismos de rechazo del modelo original.

El repositorio ofrece cuantizaciones estaticas en un rango de 1,8 GB (Q2_K) a 8,2 GB (f16), lo que permite ejecutar el modelo en hardware consumer con llama.cpp, Ollama u otros motores compatibles con GGUF. La licencia es Apache 2.0 y el unico idioma declarado en los metadatos es ingles.

La relevancia de esta ficha radica en que combina dos tendencias: los modelos de razonamiento en modo "thinking" (heredados de Qwen3) y las variantes sin filtros de contenido, orientadas a investigadores que necesitan evaluar el comportamiento del modelo sin restricciones de alineamiento. No obstante, el repositorio no incluye benchmarks ni documentacion tecnica detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, no disponible en detalle) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

La model card del repositorio no describe la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste. Por los metadatos y la nomenclatura del modelo base se infiere que se trata de un transformer denso de ~4 B de parametros derivado de la familia Qwen3, en su variante "Thinking-2507", que incorpora un modo de razonamiento extendido mediante etiquetas think.

El modelo base fue modificado mediante una tecnica de "abliteration" para reducir los rechazos de contenido (variante "Uncensored"). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Modo de razonamiento extendido ("thinking"), heredado de la variante Thinking-2507 de Qwen3, con etiquetas think.
- Reduccion de rechazos de contenido respecto al modelo original (variante uncensored/abliterated).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible) y con motores como vLLM y llama.cpp.
- Soporte de cuantizacion GGUF para despliegue en CPU y GPU consumer.
- Capacidades de tool calling, agentes o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad y alineamiento: investigadores que estudian el efecto de la abliteration pueden comparar este modelo con el Qwen3-4B-Thinking-2507 original en tareas de rechazo, sesgo y generacion de contenido sensible.
- Despliegue local en equipos consumer: gracias a las cuantizaciones Q4_K_M (2,6 GB) o Q5_K_M (3,0 GB), el modelo puede ejecutarse en un portatil con 8-16 GB de RAM mediante llama.cpp u Ollama para prototipado rapido.
- Generacion de texto en ingles sin restricciones de filtrado: util en pipelines de investigacion donde los rechazos del modelo interfieren con la recoleccion de datos o la generacion de datasets sinteticos.
- Razonamiento en modo thinking para tareas de analisis: el modelo puede emplearse en entornos de investigacion para explorar cadenas de razonamiento extendidas en problemas de logica o matematicas, siempre que se valide su calidad frente al modelo original.
- Integracion en servidores de inferencia compatibles con GGUF: despliegue mediante vLLM (tag vllm) o llama.cpp server para exponer una API compatible con OpenAI en entornos de laboratorio.
- Comparativa de cuantizaciones: el repositorio permite evaluar el impacto de distintas cuantizaciones (Q2_K a f16) en la calidad de salida, util para calibrar el compromiso tamano-calidad en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): ~2 GB (Q2_K), ~2,6 GB (Q4_K_M), ~3,0 GB (Q5_K_M), ~4,4 GB (Q8_0), ~8,2 GB (f16), mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU con >=4 GB de VRAM para cuantizaciones Q4/Q5 (RTX 3050, RTX 4060, RTX 4090); A100/H100 no son necesarias para un modelo de 4 B.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4-8 GB de VRAM; tambien en CPU con 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (tag vllm), servidores compatibles con GGUF y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Uncensored-GGUF (este) | ~4,02 B | no disponible | Apache 2.0 | GGUF | Variante uncensored cuantizada |
| hletrd/Qwen3-4B-Thinking-2507-Uncensored | ~4,02 B | no disponible | Apache 2.0 | safetensors (base) | Modelo base sin cuantizar |
| Qwen3-4B-Thinking-2507 (original) | ~4 B | no disponible | Apache 2.0 | safetensors/GGUF | Modelo original con alineamiento completo |
| Qwen3-4B (no thinking) | ~4 B | no disponible | Apache 2.0 | safetensors/GGUF | Variante sin modo thinking |

## Limitaciones y advertencias

- La variante "uncensored/abliterated" elimina o reduce los rechazos de contenido, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; no es apta para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a modelos de 4 B de parametros; no se han publicado evaluaciones que cuantifiquen este riesgo.
- Idioma declarado unicamente ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto no documentada en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo abliterated puede incumplir politicas de uso aceptable de plataformas o clientes.
- No se dispone de benchmarks que permitan comparar la calidad de las cuantizaciones respecto al modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3-4B-Thinking-2507-Uncensored-GGUF
- Modelo base: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3-4B-Thinking-2507-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
