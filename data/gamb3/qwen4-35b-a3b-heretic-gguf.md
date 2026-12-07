# Gamb3/Qwen4-35B-A3B-Heretic-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B de Qwen, modificado mediante un proceso de "decensoring" (eliminación de rechazos de seguridad) que el autor denomina Heretic. Lo publica el usuario Gamb3 en Hugging Face bajo licencia Apache-2.0 y está pensado para su uso con llama.cpp, con un enfoque declarado hacia la generación de código. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades multimodales (image-text-to-text), según los metadatos del repositorio.

El artefacto principal es un único archivo GGUF de 29,96 GB (27,9 GiB) con una media de 4,25 bits por peso, acompañado de un proyector de visión opcional en f16 (0,90 GB) y la matriz de importancia usada durante la cuantización (0,40 GB). La cuantización se optimizó por tensor mediante `llama-quantize --target-size` y una importance matrix generada a partir de aproximadamente 976.000 tokens de salidas del propio modelo bf16, con un 62 % de contenido de programación.

Su relevancia práctica es doble: por un lado, permite ejecutar un modelo MoE grande en GPUs de consumo de 16 GB manteniendo los expertos enrutados en RAM del sistema; por otro, elimina los rechazos de seguridad, lo que lo hace inadecuado para despliegues sin control de contenido. El autor advierte que el proceso de decensoring provoca que el modelo "piense en círculos" en tareas difíciles si se usa el esfuerzo de razonamiento alto, y recomienda `--reasoning-effort low`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); incluye atención lineal, hyper-connections y cabeza MTP según la model card |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según la nomenclatura A3B del nombre; no confirmado en la información disponible) |
| Longitud de contexto | 32.768 tokens (configuración medida por el autor con `-c 32768`); contexto máximo nativo no disponible |
| Tipos de cuantizacion | GGUF mixta: media 4,25 bpw; atención, atención lineal, hyper-connections, experto compartido, embeddings de token y salida en Q8_0; tabla de embeddings n-gram (PLE) en IQ4_NL; expertos enrutados gate/up mayoritariamente IQ3_S y down mayoritariamente IQ4_XS (algunos Q5_K/Q4_K); proyector de visión en f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/bf16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales, según la etiqueta `image-text-to-text` del repositorio. La model card menciona explícitamente atención lineal, hyper-connections, experto compartido, embeddings n-gram (PLE) y una cabeza MTP (multi-token prediction), lo que sugiere una arquitectura híbrida con componentes de atención eficiente y decodificación especulativa integrada. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La modificación Heretic consiste en un proceso de decensoring y "no-slop" aplicado sobre el modelo bf16, cuyos detalles remite el autor al repositorio bf16 (no incluido en la información disponible). La cuantización se realizó con una importance matrix de aproximadamente 976.000 tokens generados por el propio modelo bf16 en formato de chat: 62 % código (Python, JS/TS, SQL, Java, C/C++, Rust, Go, shell, C#, PHP y otros) y 38 % chat general, matemáticas y escritura, con esfuerzo de razonamiento mezclado alto/bajo/desactivado. Se eligió una variante entre cinco candidatas minimizando la divergencia KL frente al bf16 sobre código reservado, junto con HumanEval y MBPP.

## Capacidades

- Generación de texto y conversación multi-turno en formato chat (etiqueta `conversational`).
- Generación de código en múltiples lenguajes: Python, JavaScript/TypeScript, SQL, Java, C/C++, Rust, Go, shell, C#, PHP, entre otros, según la composición del dataset de calibración.
- Razonamiento con esfuerzo configurable (`--reasoning-effort` alto/bajo/desactivado), con etiquetas think internas.
- Capacidades de visión: el repositorio incluye un proyector multimodal (`mmproj`) opcional en f16, lo que habilita entrada de imagen y texto.
- Matemáticas y escritura general, presentes en el 38 % no-código del dataset de calibración.
- Compatibilidad con endpoints (`endpoints_compatible`) y con el ecosistema llama.cpp, incluido `--jinja` para plantillas de chat.
- Capacidad de decodificación multi-token mediante la cabeza MTP incluida en el archivo GGUF.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente de código en local sobre GPU de consumo: con `--n-cpu-moe 16` el modelo ocupa 13,7 GiB de VRAM en una tarjeta de 16 GB, lo que permite integrarlo en un IDE o CLI de programación sin depender de la nube; el ajuste de cuantización está sesgado hacia código y mantiene HumanEval pass@1 en 0,814.
- Generación y revisión de código en pipelines de CI/CD: el modelo puede producir parches y tests en varios lenguajes (Python, Rust, Go, SQL) y el autor reporta 12/12 tareas largas de código completadas con esfuerzo de razonamiento bajo, lo que encaja en flujos automatizados con presupuesto de tokens acotado.
- Análisis de capturas de pantalla o diagramas: gracias al proyector de visión en f16, se puede pasar una imagen junto con una pregunta de texto para extraer información estructurada o describir interfaces, útil en herramientas de documentación técnica.
- Prototipado de investigación sobre alineación y decensoring: al ser una variante sin rechazos de seguridad, sirve para estudiar el efecto del proceso Heretic sobre el comportamiento del modelo (por ejemplo, la tendencia a divagar con esfuerzo alto) en entornos controlados.
- Despliegue en servidores con poca VRAM y mucha RAM: con `--n-cpu-moe 99` el modelo baja a 5,3 GiB de VRAM, lo que permite servirlo en estaciones de trabajo con GPU modesta manteniendo contexto de 32k y atención flash.
- Experimentación multimodal con llama.cpp: el par de archivos (modelo + mmproj) permite probar flujos image-text-to-text en local sin infraestructura dedicada, útil para evaluar la calidad del proyector de visión del modelo base.
- Generación de documentación técnica y escritura asistida: el 38 % del dataset de calibración cubre chat general, matemáticas y escritura, por lo que el modelo puede redactar explicaciones y resúmenes junto al código en la misma sesión.

## Benchmarks y rendimiento

Datos publicados por el autor comparando el GGUF con el modelo bf16 en llama.cpp:

| Metrica | bf16 | Este GGUF |
|---|---|---|
| Divergencia KL en código reservado | 0 | 0,036 (mismo token top en 94,3 %) |
| Perplejidad en código | 1,643 | +2,3 % |
| HumanEval pass@1 (media de 2 ejecuciones) | 0,796 | 0,814 |
| MBPP pass@1 (media de 2 ejecuciones) | 0,586 | 0,585 |

No se han publicado resultados de benchmarks del modelo base (MMLU, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,3 GiB con todos los expertos enrutados en RAM (`--n-cpu-moe 99`); 13,7 GiB con `--n-cpu-moe 16` (recomendado para tarjeta de 16 GB); mediciones realizadas con contexto de 32k, atención flash y proyector de visión cargado.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 o cualquier GPU con 16 GB o más para el modo recomendado; GPUs con menos VRAM pueden funcionar aumentando `--n-cpu-moe` a costa de latencia.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB con expertos parcialmente en RAM; el archivo completo son 27,9 GiB, por lo que no cabe entero en una GPU de consumo.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), con soporte de `--jinja`, `-fa on` y `--reasoning-effort`; también Ollama si se importa el GGUF, y otros runners compatibles con GGUF. No se documenta soporte de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles; dependen del reparto de expertos entre VRAM y RAM y del ancho de banda de memoria del sistema.
- Comando de referencia del autor: `llama-server -m Qwen4-35B-A3B-Heretic-Q4-code.gguf --mmproj mmproj-Qwen4-35B-A3B-Heretic-f16.gguf -ngl 99 --n-cpu-moe 16 -c 32768 -fa on --jinja --reasoning-effort low`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-GGUF (este) | 56,4B totales (MoE, 3B activos según nombre) | 32k configurado | GGUF 4,25 bpw | Apache-2.0 | Sin rechazos de seguridad; enfoque a código; multimodal |
| Qwen4-35B-A3B (bf16, base) | 56,4B totales | no disponible | safetensors/bf16 | Apache-2.0 | Modelo original con rechazos de seguridad; referencia de calidad del GGUF |
| Otras cuantizaciones GGUF del mismo modelo base | 56,4B totales | según configuración | GGUF | Apache-2.0 | No disponibles en la información proporcionada |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Los rechazos de seguridad han sido eliminados deliberadamente; el modelo puede generar contenido dañino, ilegal o sesgado sin filtro. El usuario es responsable del uso.
- El autor advierte que, con el esfuerzo de razonamiento por defecto (alto), el modelo tiende a "pensar en círculos" en tareas difíciles como efecto secundario del decensoring; se recomienda `--reasoning-effort low`.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad en la información disponible.
- Idiomas soportados no documentados; el dataset de calibración está sesgado hacia código y chat en inglés, lo que puede degradar el rendimiento en castellano u otros idiomas.
- La cuantización introduce una divergencia KL de 0,036 y un aumento de perplejidad del 2,3 % en código respecto al bf16; las tareas sensibles a precisión numérica pueden verse afectadas.
- El contexto máximo nativo del modelo base no está documentado; la configuración medida es de 32.768 tokens.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de salvaguardas de seguridad puede incumplir políticas de plataformas o requisitos regulatorios en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente de los resultados reportados por el autor.
- El rendimiento depende críticamente del reparto de expertos entre VRAM y RAM; configuraciones con muchos expertos en CPU pueden tener latencia alta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gamb3/Qwen4-35B-A3B-Heretic-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio bf16 del autor (referenciado en la model card, no verificado): no disponible
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
