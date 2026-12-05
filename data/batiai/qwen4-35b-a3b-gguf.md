# batiai/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Esta ficha describe la versión cuantizada publicada por BatiAI bajo el identificador `batiai/Qwen4-35B-A3B-GGUF`, distribuida en formato GGUF para su uso con llama.cpp y Ollama. El modelo original se publicó el 3 de diciembre de 2026 con licencia Apache 2.0, y esta cuantización se generó directamente a partir de los pesos BF16 oficiales.

La arquitectura combina atención híbrida Gated DeltaNet con Qwen Sparse Attention, incorpora una tabla de embeddings n-grama de aproximadamente 20.000 millones de parámetros y utiliza residuales con compuertas (hyper-connections). Dispone de una ventana de contexto nativa de 1 millón de tokens y un codificador de visión que lo habilita para tareas image-text-to-text. Aunque el modelo tiene 35.000 millones de parámetros totales, solo activa unos 3.000 millones por token, lo que lo sitúa en la clase de eficiencia de "3B activos".

La relevancia de esta publicación radica en que ofrece cuantizaciones calibradas con imatrix (de IQ3_XXS a Q6_K) pensadas para ejecución en dispositivo, con especial atención a Apple Silicon y a equipos con 32 GB de RAM o más. Cada cuantización superó una puerta de validación que incluye carga del modelo, firma del autor, generación en coreano (greedy y con muestreo), aritmética y análisis real de tool_calls.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet + Qwen Sparse Attention, con tabla de embeddings n-grama y residuales con compuertas (hyper-connections) |
| Parametros totales | 35B (aproximado, según denominación del modelo) |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | 1.000.000 tokens (nativa) |
| Tipos de cuantizacion | IQ3_XXS (imatrix), Q3_K_M (imatrix), IQ4_XS (imatrix), Q4_K_M (imatrix), Q6_K (imatrix); proyector de visión en BF16 |
| Idiomas soportados | en, ko, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye `mmproj-Qwen4-35B-A3B-BF16.gguf` e `imatrix.dat` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con atención híbrida que combina Gated DeltaNet (un mecanismo de atención lineal) con Qwen Sparse Attention. Esta combinación busca equilibrar eficiencia computacional y capacidad de modelado en secuencias largas, habilitando el contexto nativo de 1 millón de tokens. Una particularidad destacable es la incorporación de una tabla de embeddings n-grama de aproximadamente 20.000 millones de parámetros (bigramas y trigramas consultados en la capa 2): se trata de una tabla de búsqueda, no de cómputo, por lo que el rendimiento en tokens por segundo se mantiene en la clase de "3B activos", aunque ocupa espacio en disco y en memoria mapeada.

La cuantización de BatiAI se generó con imatrix a partir de un corpus de calibración mixto de 200 fragmentos (5,2 millones de caracteres, con un 19,2 % de hangul, además de inglés y código). Los tensores de hyper-connection (`hc_*`) no están cubiertos por la imatrix, por lo que en IQ3_XXS se mantienen en IQ4_NL. En la conversión se eliminó la cabeza MTP (multi-token prediction) de una capa mediante `--no-mtp` para mantener la coherencia de los metadatos entre versiones de llama.cpp y Ollama; el coste es que no está disponible la decodificación especulativa MTP (`--spec-type draft-mtp`, que según reportes de la comunidad aporta en torno a un 20 % de velocidad de decodificación adicional). No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento general en inglés, coreano, japonés y chino.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el proyector de visión incluido.
- Tool calling / function calling nativo; requiere el flag `--jinja` en llama.cpp para el análisis correcto de `tool_calls`.
- Capacidades orientadas a agentes y razonamiento multi-paso (etiqueta "agentic" en los tags del modelo).
- Generación de código (el corpus de calibración incluye código, aunque no se detalla su rendimiento específico).
- Aritmética básica, validada en la puerta de publicación de cada cuantización.
- Modo de pensamiento (thinking) disponible, con la posibilidad de desactivarlo mediante `think: false` en Ollama.
- Contexto largo de hasta 1 millón de tokens para documentos extensos y conversaciones multi-turno.

## Casos de uso

- Automatización local en macOS: el modelo está empaquetado para BatiFlow, una herramienta de automatización con IA en dispositivo para Mac; con `:iq4` cabe en equipos de 32 GB de RAM, lo que permite flujos de automatización sin conexión a la nube.
- Asistente de atención al cliente multi-turno: la ventana de 1 millón de tokens permite mantener historiales de conversación muy largos y adjuntar documentación de producto sin truncar el contexto.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, formularios escaneados o diagramas combinándolos con texto en una misma consulta.
- Agentes con tool calling: integrable en pipelines de automatización que requieran invocar funciones externas, con análisis real de `tool_calls` verificado en la puerta de publicación.
- Generación y revisión de código en local: el corpus de calibración incluye código y el modelo soporta tool calling, lo que facilita su integración en asistentes de desarrollo que operen sin conexión.
- Prototipado de investigación multilingüe en asiático oriental: cubre inglés, coreano, japonés y chino, útil para experimentos que requieran estos cuatro idiomas en un solo modelo.
- Inferencia en dispositivo con presupuesto de memoria ajustado: las variantes `:iq3` y `:q3` (23,7 y 26,6 GiB) apuntan a equipos de 32 GB, con la posibilidad teórica (no verificada por el autor) de funcionar en Macs de 24 GB gracias al mapeo de la tabla n-grama.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí se publican métricas de velocidad y de calidad de generación en coreano de la puerta de validación:

| Cuantizacion | Tamano | Tabla n-grama | Resto de pesos | RAM minima | GPU tg t/s* | Hangul en greedy coreano |
|---|---:|---:|---:|---:|---:|---:|
| IQ3_XXS (imatrix) | 23,7 GiB | 10,7 GiB | 12,9 GiB | 32 GB | 176 | 66,2 % |
| Q3_K_M (imatrix) | 26,6 GiB | 10,7 GiB | 15,8 GiB | 32 GB | 173 | 64,6 % |
| IQ4_XS (imatrix) | 28,4 GiB | 10,7 GiB | 17,7 GiB | 32 GB | 170 | 64,7 % |
| Q4_K_M (imatrix) | 33,1 GiB | 13,1 GiB | 20,0 GiB | 48 GB | 170 | 65,5 % |
| Q6_K (imatrix) | 47,1 GiB | 20,3 GiB | 26,8 GiB | 64 GB | 154 | 64,4 % |

\* Medido con `llama-bench -p 512 -n 128` en una NVIDIA RTX 6000 Ada (48 GB) con descarga completa; es un indicador relativo entre cuantizaciones, no una cifra para Mac. El porcentaje de hangul corresponde a la proporción de caracteres hangul en una respuesta greedy en coreano dentro de la puerta de publicación (0 caracteres han/kana en todas las cuantizaciones a temperatura 0 con el prompt de la puerta).

## Requisitos de hardware

- VRAM/RAM estimada: de 32 GB (IQ3_XXS, Q3_K_M, IQ4_XS) a 48 GB (Q4_K_M) y 64 GB (Q6_K), según el tamaño completo del archivo residente.
- GPU recomendadas: RTX 6000 Ada (48 GB) es la referencia de las mediciones; con descarga completa caben IQ4_XS y Q4_K_M en 48 GB. Para Q6_K se necesitan 64 GB.
- En GPU de consumo: no hay datos verificados; por tamaño, IQ3_XXS (23,7 GiB) podría intentarse en GPUs de 24 GB, pero no se ha confirmado en la información disponible.
- Apple Silicon: el foco del autor; `:iq4` recomendado para Mac de 32 GB o más, `:q6` para 64 GB o más. El autor señala que `:iq3`/`:q3` podrían funcionar en Macs de 24 GB gracias al mapeo de la tabla n-grama, pero no lo ha verificado.
- Opciones de despliegue: Ollama (`ollama pull batiai/qwen4-35b:iq4`) y llama.cpp (se requiere una compilación con soporte Qwen4, PR #33626 del 3 de diciembre de 2026 o posterior; `--jinja` obligatorio para tool calling). Para visión, añadir `--mmproj mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Latencia y throughput: 154–176 tokens/s en generación en la RTX 6000 Ada según cuantización (indicador relativo); no hay cifras publicadas para Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16, upstream) | 35B totales, ~3B activos | 1M | Apache 2.0 | Pesos BF16 en Hugging Face | Original sin cuantizar; mezcla idiomas en coreano según el autor |
| batiai/Qwen4-35B-A3B-GGUF (este) | 35B totales, ~3B activos | 1M | Apache 2.0 | GGUF, Ollama | Cuantizado con imatrix; sin cabeza MTP |
| batiai/Qwen3.6-35B-A3B-GGUF (predecesor) | 35B totales, ~3B activos | no disponible | Apache 2.0 (presumiblemente) | GGUF, Ollama | Generación anterior de la misma familia y mismo footprint MoE |

No se dispone en la información proporcionada de comparaciones con modelos de otros desarrolladores (por ejemplo, alternativas MoE de tamaño similar) ni de resultados de benchmarks que permitan una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Mezcla de idiomas en coreano: el modelo original (BF16) inserta palabras sueltas en chino (a veces japonés o inglés) en respuestas en coreano. En 20 prompts cotidianos en greedy, el BF16 original mostró al menos un carácter han/kana en 11 de 20 respuestas; las cuantizaciones, entre 10 y 12 de 20. Con muestreo (temp 0,7, pensamiento activado, 18 muestras) la tasa fue del 39–67 % sin tendencia por anchura de bits. El mismo comportamiento se reporta en japonés, chino y alemán sobre BF16/FP8.
- Bucle de repetición: Q6_K mostró un bucle de repetición en greedy en uno de los 20 prompts de la puerta de publicación; con muestreo se comportó como las demás.
- Sin decodificación especulativa MTP: la cabeza MTP se eliminó en la conversión, por lo que no está disponible `--spec-type draft-mtp` (aproximadamente un 20 % de velocidad de decodificación adicional según reportes de la comunidad).
- Riesgo de alucinación: no se han publicado evaluaciones específicas de veracidad; aplican los riesgos habituales de los modelos generativos, especialmente en contextos largos.
- Cobertura idiomática limitada: solo se declaran en, ko, ja y zh; no hay soporte declarado para español.
- Requisitos de memoria elevados: incluso la cuantización más pequeña ocupa 23,7 GiB, y la tabla n-grama de ~20B parámetros añade 10,7–20,3 GiB según la variante.
- Disponibilidad: en el momento de la información, los archivos GGUF aún no estaban subidos a Hugging Face (aprobación de almacenamiento pendiente); las cinco cuantizaciones están disponibles en Ollama.
- Compatibilidad: requiere una compilación de llama.cpp con soporte Qwen4 (PR #33626 o posterior); versiones anteriores no cargarán el modelo correctamente.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/batiai/Qwen4-35B-A3B-GGUF
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ollama: https://ollama.com/batiai/qwen4-35b
- BatiAI: https://bati.ai
- BatiFlow: https://flow.bati.ai
- Predecesor: https://huggingface.co/batiai/Qwen3.6-35B-A3B-GGUF
- Issue upstream sobre mezcla de idiomas: https://huggingface.co/Qwen/Qwen4-35B-A3B (referencia #45 en la model card)
