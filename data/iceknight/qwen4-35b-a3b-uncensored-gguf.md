# IceKnight/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF (Q4_K_M) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario IceKnight. Se trata de una variante "uncensored" y "abliterated" del modelo Qwen4-35B-A3B, es decir, una versión en la que se han eliminado o atenuado los mecanismos de rechazo y alineación de seguridad del modelo original. El resultado es un modelo conversacional que responde sin las restricciones típicas de contenido de los modelos alineados.

El modelo es de tipo Mixture of Experts (MoE), con 35.896.231.808 parámetros totales según los pesos reales en safetensors, y una designación "A3B" que indica aproximadamente 3.000 millones de parámetros activos por token. La cuantización Q4_K_M reduce el peso a unos 22 GB de repositorio, lo que lo hace desplegable en hardware de consumo de gama alta mediante llama.cpp.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un modelo MoE de gran tamaño, una variante sin censura y un formato GGUF listo para inferencia local. No obstante, la información publicada es muy escasa (cero descargas, cero likes, sin benchmarks ni model card detallada más allá de las instrucciones de uso), por lo que muchos datos técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; designación A3B (aprox. 3B parámetros activos) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | Aproximadamente 3.000 millones (según designación A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única publicada en este repo); el modelo base en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Qwen4-35B-A3B-Uncensored-no-ple-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo es un MoE con 35.896 millones de parámetros totales y una designación A3B que sugiere alrededor de 3.000 millones de parámetros activos por token, aunque este dato no está verificado en la documentación proporcionada. El modelo base es OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez derivado de Qwen/Qwen4-35B-A3B mediante técnicas de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) para producir una variante sin censura.

La cuantización se realizó desde BF16 a Q4_K_M usando llama.cpp, con la particularidad de que se exportó con la opción `--no-ple`, excluyendo el codificador de visión y la tabla de embeddings PLE (n-gram/engram). Según la model card, la tabla PLE del modelo base es byte-idéntica a la del Qwen4-35B-A3B original, por lo que el archivo GGUF puede reutilizar cualquier shard PLE/engram GGUF estándar de Qwen4-35B-A3B mediante el flag `--ple`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones sin los filtros de rechazo del modelo alineado original (variante "uncensored").
- Capacidad de código y matemáticas heredada del modelo Qwen4-35B-A3B base (no verificada en la información disponible).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidad de visión: excluida en esta cuantización (el codificador de visión se eliminó con `--no-ple`).
- Modo "thinking": no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de conversación sin restricciones: el modelo puede ejecutarse en llama.cpp en hardware de consumo de gama alta (gracias a los ~22 GB en Q4_K_M) para generar respuestas conversacionales sin los rechazos típicos de modelos alineados, útil en entornos de investigación sobre comportamiento de modelos.
- Investigación sobre alineación y seguridad: permite estudiar cómo varía el comportamiento de un modelo MoE de 35B tras la abliteración, comparándolo con el Qwen4-35B-A3B original en tareas de evaluación de sesgos y rechazos.
- Generación creativa sin filtros: escritura de ficción, guiones o contenido narrativo que requiera temáticas que los modelos alineados suelen rechazar, en un contexto controlado y con revisión humana.
- Prototipado de asistentes conversacionales especializados: al ser un MoE con ~3B activos, ofrece un equilibrio entre calidad y coste computacional para desplegar asistentes de dominio específico en local.
- Experimentación con cuantizaciones GGUF: sirve como caso de estudio del flujo `--no-ple` y reutilización de shards PLE/engram en llama.cpp para modelos MoE con tablas de embeddings separadas.
- Despliegue en estaciones de trabajo sin GPU de datacenter: con 22 GB en Q4_K_M puede caber en GPUs de consumo con 24 GB de VRAM o ejecutarse en CPU con suficiente RAM, permitiendo pruebas offline sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 22 GB para el archivo Q4_K_M (tamaño del repo), más overhead de contexto y caché KV.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para caber en VRAM con contexto moderado; A100/H100 para contexto largo o mayor throughput.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB de VRAM (RTX 4090, RTX 3090) en Q4_K_M; en GPUs de 16 GB requeriría cuantizaciones más agresivas no publicadas en este repo.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server); compatible con endpoints según los tags del repo; otras opciones como vLLM u Ollama no confirmadas para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IceKnight/Qwen4-35B-A3B-Uncensored-GGUF | 35,9B totales / ~3B activos | no disponible | apache-2.0 | GGUF Q4_K_M | Variante uncensored cuantizada |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35,9B totales / ~3B activos | no disponible | apache-2.0 | BF16 | Modelo base sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35,9B totales / ~3B activos | no disponible | no disponible en la información | safetensors | Modelo original alineado |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Al ser una variante "uncensored"/"abliterated", el modelo puede generar contenido inapropiado, ofensivo o dañino sin los filtros del modelo original; requiere supervisión humana y políticas de uso claras en producción.
- Riesgo elevado de alucinación y de respuestas plausibles pero incorrectas, especialmente en dominios técnicos, al no haber benchmarks publicados.
- Sin datos verificados sobre longitud de contexto, idiomas soportados ni capacidades de tool calling; no debe asumirse su funcionamiento en estos aspectos.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al BF16; la calidad puede degradarse en tareas sensibles.
- El codificador de visión y la tabla PLE se excluyeron del GGUF; para usar PLE es necesario descargar un shard adicional del Qwen4-35B-A3B original.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías y la responsabilidad del contenido generado recae en el usuario.
- Repo con cero descargas y cero likes: no hay evidencia de comunidad, validación ni soporte; tratar como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/IceKnight/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (herramienta de cuantización e inferencia): https://github.com/ggerganov/llama.cpp
