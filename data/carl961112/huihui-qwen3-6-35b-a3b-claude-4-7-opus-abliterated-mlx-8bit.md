# carl961112/Huihui-Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated-mlx-8bit

## Resumen

Huihui-Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated-mlx-8bit es un modelo de generacion de texto derivado de la familia Qwen3.5-MoE, publicado por el usuario carl961112 en Hugging Face. El nombre indica una cadena de derivaciones: parte de un modelo base Qwen3.6 de 35B de parametros totales con 3B activos (arquitectura Mixture of Experts), ha sido fusionado con pesos de un supuesto "Claude-4.7-Opus" y posteriormente sometido a un proceso de abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones). El resultado se ha convertido a formato MLX cuantizado a 8 bits para su ejecucion en hardware Apple Silicon.

El modelo cuenta con 34.660.608.768 parametros totales segun los tensores safetensors del repositorio, lo que confirma la arquitectura MoE con aproximadamente 3B de parametros activos por token. El repositorio ocupa 36,8 GB, coherente con una cuantizacion de 8 bits sobre pesos de 35B. La model card publicada es practicamente vacia: solo contiene metadatos de idioma y libreria, sin informacion sobre entrenamiento, datos, benchmarks ni limitaciones.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: se trata de un modelo derivado no oficial, sin documentacion tecnica, sin licencia declarada y con cero descargas en el momento de la consulta. Su interes principal es como ejemplo de la practica de fusion de pesos y abliteration sobre modelos MoE, y como caso de despliegue en MLX para equipos con chip Apple. No debe considerarse un modelo de referencia para produccion sin una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (tag `qwen3_5_moe`) |
| Parametros totales | 34.660.608.768 (~34,7B) |
| Parametros activos | ~3B (deducido del sufijo A3B del nombre; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); no se documentan otras variantes en este repo |
| Idiomas soportados | en (segun tag de idioma) |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas Mixture of Experts, segun el tag `qwen3_5_moe` y la convencion de nombres de la familia Qwen3.5-MoE. El modelo base seria un Qwen3.6 de 35B totales con 3B activos, aunque no se dispone de documentacion oficial que confirme la configuracion exacta de expertos, numero de capas ni dimension del hidden state. El proceso de derivacion incluye, segun el nombre del repositorio, una fusion con pesos de un modelo denominado "Claude-4.7-Opus" y una fase de abliteration, que consiste en identificar la direccion de activacion asociada a respuestas de rechazo y restarla de los pesos o activaciones para eliminar el comportamiento de negativa.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card no aporta ningun detalle sobre el proceso de fusion ni sobre la metodologia de abliteration empleada. La cuantizacion a 8 bits en MLX es una conversion post-entrenamiento realizada por el autor del repositorio, no un entrenamiento adicional.

## Capacidades

- Generacion de texto conversacional y de un solo turno, segun el tag `text-generation` y `conversational`.
- Razonamiento y generacion de codigo: capacidad heredada del modelo base Qwen3.5-MoE, aunque no verificada en este derivado.
- Soporte de tool calling y function calling: probable por herencia del base Qwen, no confirmado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingue: el tag de idioma solo declara `en`; no se confirma soporte de castellano ni de otros idiomas.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el pipeline es exclusivamente text-generation.

## Casos de uso

- Prototipado local en Apple Silicon: el formato MLX 8-bit permite ejecutar un MoE de 35B en equipos con memoria unificada amplia, util para experimentar con modelos grandes sin GPU dedicada.
- Investigacion sobre abliteration: sirve como caso de estudio para analizar como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo en tareas sensibles.
- Experimentos de fusion de pesos: permite estudiar el efecto de mezclar pesos de distintos modelos sobre las capacidades finales.
- Generacion de texto creativo sin filtros: el proceso de abliteration busca reducir las negativas del modelo, lo que puede interesar en entornos de escritura creativa controlados.
- Evaluacion comparativa de cuantizaciones: util para medir la perdida de calidad de 8-bit MLX frente a los pesos originales en tareas de razonamiento.
- Docencia y demostraciones: como ejemplo de cadena de derivacion (base, fusion, abliteration, cuantizacion) en cursos de IA open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~37 GB para los pesos en 8-bit, mas overhead de contexto y cache KV; se recomienda al menos 48 GB de memoria unificada.
- Hardware objetivo: chips Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Ultra, M4 Max con 64 GB o mas). El formato MLX no esta pensado para GPU NVIDIA.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en la mayoria de GPUs consumer por el tamano del repositorio.
- Despliegue: libreria `mlx` (mlx-lm) en macOS; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Huihui-Qwen3.6-35B-A3B abliterated MLX 8-bit) | ~34,7B totales / ~3B activos | no disponible | no disponible | MLX safetensors 8-bit | Hugging Face, 0 descargas |
| Qwen3-30B-A3B (base oficial) | ~30B totales / ~3B activos | 32K-128K segun variante | Apache 2.0 (segun version) | safetensors, GGUF | Amplia, oficial |
| Qwen3.5-MoE (familia base) | variable | no disponible | no disponible | safetensors | Oficial Qwen |
| Derivados abliterated de Qwen (p. ej. Huihui series) | variable | variable | variable, a menudo no declarada | safetensors, GGUF, MLX | Comunidad |

La comparativa es aproximada: no se dispone de datos de rendimiento del modelo evaluado ni de confirmacion de que el base sea exactamente Qwen3-30B-A3B. Los modelos oficiales Qwen ofrecen licencia y documentacion claras, ventaja significativa frente a este derivado.

## Limitaciones y advertencias

- Model card practicamente vacia: sin informacion de entrenamiento, datos, evaluacion ni limitaciones declaradas por el autor.
- Licencia no disponible: no se puede confirmar el uso comercial; ademas, la fusion con pesos de un supuesto "Claude-4.7-Opus" plantea dudas sobre la procedencia y los terminos de los pesos originales.
- La abliteration elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado sin filtros.
- Riesgo elevado de alucinacion no cuantificado; sin benchmarks no hay evidencia de calidad.
- Solo se declara idioma ingles; el rendimiento en castellano es desconocido.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Formato MLX exclusivo: no portable a ecosistemas CUDA sin conversion adicional.
- No apto para produccion sin una evaluacion independiente exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/carl961112/Huihui-Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated-mlx-8bit
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
