# mradermacher/DeltixCoder-3B-GGUF

## Resumen

DeltixCoder-3B-GGUF es la colección de cuantizaciones en formato GGUF del modelo DeltixCoder-3B, un modelo de 3.085.938.688 parámetros orientado a código, agentes y uso de herramientas (tool use), desarrollado por poliyenko-maks y cuantizado por mradermacher. La ficha del repositorio lo etiqueta como compatible con Ollama, transformers y endpoints, y declara soporte de ruso (ru) e inglés (en).

El modelo base es poliyenko-maks/DeltixCoder-3B y la licencia declarada es qwen-research, con enlace a la licencia de Qwen2.5-Coder-3B-Instruct, lo que sugiere que el modelo deriva de la familia Qwen2.5-Coder. El repositorio GGUF ofrece 12 variantes de cuantización estática (desde Q2_K de 1,4 GB hasta f16 de 6,3 GB), lo que permite desplegarlo en GPU de consumo y en entornos con poca VRAM.

Su relevancia práctica radica en que combina un tamaño manejable (3B) con capacidades declaradas de agente, tool calling y código, y en que las cuantizaciones permiten ejecutarlo localmente con llama.cpp u Ollama. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no publica benchmarks ni detalles de entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; probablemente decoder-only tipo Qwen2.5-Coder, no confirmado) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ru, en |
| Licencia | qwen-research (licencia de Qwen2.5-Coder-3B-Instruct, enlace en el README) |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en formato HF/transformers |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el número de capas, la dimensión del modelo, la ventana de contexto ni el mecanismo de atención. El modelo se distribuye bajo la librería transformers y el autor lo etiqueta como "conversational", "code", "agent", "agentic", "tool-use" y "cross-platform", pero no se detalla si emplea attention lineal, decodificación especulativa u otra innovación técnica.

Tampoco se han publicado datos sobre el entrenamiento: no se indica el número de tokens, la composición del dataset, si hubo RLHF, DPO o ajuste por instrucciones, ni si se realizó destilación desde Qwen2.5-Coder. La única referencia estructural es el enlace a la licencia de Qwen2.5-Coder-3B-Instruct, que apunta a una base de la familia Qwen2.5-Coder, pero no se confirma oficialmente en la información proporcionada. Las cuantizaciones son estáticas (quantize_version 2, output_tensor_quantised 1) y el autor indica que no hay cuantizaciones ponderadas o imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto y código en ruso e inglés, según los idiomas declarados.
- Soporte declarado de tool calling / function calling (etiquetas "tool-use", "agent", "agentic").
- Capacidades de agente y razonamiento multi-paso, según las etiquetas del repositorio.
- Uso conversacional (etiqueta "conversational").
- Compatibilidad con endpoints y con el ecosistema Ollama, según las etiquetas "ollama" y "endpoints_compatible".
- Enfoque "cross-platform" declarado por el autor.
- No se mencionan capacidades de visión, audio, modo pensamiento (etiquetas think) ni otros modos especiales.

## Casos de uso

- Asistente de código local: el modelo puede ejecutarse con llama.cpp u Ollama en una GPU de consumo usando Q4_K_M (2,0 GB) y generar o completar código en inglés y ruso, adecuado para entornos de desarrollo sin conexión o con requisitos de privacidad.
- Agente de tool calling en pipelines internos: las etiquetas "agent" y "tool-use" indican que el modelo está diseñado para invocar funciones; se integraría en un orquestador que exponga herramientas (APIs, búsqueda, ejecución de comandos) y use el modelo para decidir llamadas.
- Automatización de tareas de CI/CD: con 3B parámetros y cuantización Q4_K_S (1,9 GB), puede desplegarse en runners con GPU modesta para revisar diffs, generar mensajes de commit o sugerir correcciones en pipelines.
- Atención al cliente en ruso e inglés: el soporte bilingüe ru/en y el formato conversacional permiten gestionar diálogos multi-turno, aunque la longitud de contexto no está documentada y limita el diseño de conversaciones largas.
- Prototipado de agentes multi-paso: para equipos que investigan flujos agénticos, el modelo ofrece una alternativa ligera para validar bucles de razonamiento y llamadas a herramientas antes de escalar a modelos mayores.
- Despliegue en dispositivos de borde: las cuantizaciones Q2_K (1,4 GB) y Q3_K_S (1,6 GB) permiten ejecutar el modelo en equipos con poca memoria, útil para asistentes de código embebidos o entornos con CPU y GPU integrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB con Q2_K, 1,9-2,0 GB con Q4_K_S/Q4_K_M, 3,4 GB con Q8_0 y 6,3 GB con f16, según los tamaños de archivo publicados (más overhead de contexto y KV cache).
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño, cualquier GPU con 4 GB o más de VRAM puede ejecutar Q4_K_M, y GPUs como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutar todas las variantes incluida f16.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 4-8 GB de VRAM usando cuantizaciones Q4 o Q5; Q8_0 requiere unos 4 GB y f16 unos 7 GB.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta "ollama"), transformers con soporte GGUF, y servidores compatibles con endpoints (etiqueta "endpoints_compatible"). No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeltixCoder-3B-GGUF | 3,09B | no disponible | qwen-research | GGUF en HF (0 descargas) | Cuantizaciones estáticas Q2_K a f16 |
| Qwen2.5-Coder-3B-Instruct | ~3B | no disponible en esta ficha | qwen-research (referenciada) | HF oficial | Base probable según el enlace de licencia |
| Alternativas de 3B para código | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de benchmarks ni de datos de rendimiento que permitan una comparación cuantitativa con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Licencia qwen-research: es una licencia de investigación, no una licencia permisiva estándar; debe revisarse el enlace a la licencia de Qwen2.5-Coder-3B-Instruct antes de cualquier uso comercial.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa del rendimiento en código, matemáticas o tool calling.
- No se documenta la longitud de contexto, lo que impide planificar casos de uso que requieran ventanas largas.
- Idiomas limitados a ruso e inglés; no hay soporte declarado de castellano.
- Riesgo de alucinación no evaluado; al ser un modelo de 3B, la fiabilidad en tareas complejas de razonamiento y agentes es incierta.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2027-01-01), por lo que no hay validación comunitaria.
- El autor indica que no hay cuantizaciones ponderadas/imatrix disponibles; las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad.
- No se especifica si el modelo soporta etiquetas think u otros modos de razonamiento explícito.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/DeltixCoder-3B-GGUF
- Modelo base: https://huggingface.co/poliyenko-maks/DeltixCoder-3B
- Página de descarga del autor: https://hf.tst.eu/model#DeltixCoder-3B-GGUF
- Licencia referenciada: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Preguntas frecuentes del cuantizador: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
