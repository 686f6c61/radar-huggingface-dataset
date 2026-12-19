# infosave/Qwen4-35B-A3B-OBLITERATED-cmf

## Resumen

Qwen4-35B-A3B-OBLITERATED-cmf es una cuantización en formato CMF del modelo Qwen4-35B-A3B-OBLITERATED, una versión con los mecanismos de rechazo eliminados (abliterated) del Qwen4-35B-A3B de Qwen. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales, aproximadamente 3.000 millones activos por token y una tabla de embeddings n-gram de 20.500 millones de parámetros adicionales. El repositorio lo publica el usuario infosave y contiene el modelo de texto como dos ficheros CMF independientes para `cortiq`, un motor de inferencia escrito en Rust sin Python ni frameworks de aprendizaje automático.

La relevancia de esta ficha radica en dos aspectos: por un lado, ofrece una vía de despliegue de un MoE de 35B en una GPU de 24 GB mediante cuantización q4tp; por otro, documenta métricas medidas de velocidad y calidad frente al modelo base original. El autor reporta que la perplejidad es un 2,2 % superior en prosa inglesa y un 1,5 % superior en código Rust respecto al Qwen4-35B-A3B original cuantizado en el mismo formato.

La licencia es Apache 2.0 y el idioma declarado es únicamente inglés. El contexto por defecto del servidor es de 32.768 tokens, configurable mediante la variable de entorno `CMF_MAX_SEQ`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atención, Gated DeltaNet, hyper-connections y tabla de embeddings n-gram |
| Parametros totales | 35B (más 20,5B de la tabla de embeddings n-gram) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 32.768 tokens por defecto (configurable con `CMF_MAX_SEQ`) |
| Tipos de cuantizacion | q4tp (expertos enrutados, compartidos y tabla n-gram) y q8_2f (todas las matrices); hyper-connections, normas y routers en f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (ficheros `.cmf` y `.mtp.cmf` para el draft head) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos derivada de Qwen4-35B-A3B, con 35B parámetros totales y unos 3B activos por token. La model card del modelo base indica que los pesos fueron editados sin fine-tuning para eliminar los mecanismos de rechazo (abliterated). La arquitectura incluye atención, capas Gated DeltaNet, hyper-connections, routers y una tabla de embeddings n-gram de 20,5B parámetros. En la cuantización q4tp, los expertos enrutados y compartidos y la tabla n-gram se almacenan en q4tp, mientras que atención, Gated DeltaNet, embeddings y `lm_head` usan q8_2f; hyper-connections, normas y routers se mantienen en f16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable en este repositorio es el uso de un draft head (`.mtp.cmf`) para decodificación especulativa en decodificación greedy, que acelera la generación de forma significativa en GPU. El modelo conserva la plantilla de chat oficial de Qwen4 y soporta niveles de esfuerzo de razonamiento (`xhigh`, `high`, `low`, `off`), con `high` como valor por defecto, además de la opción `--no-think` para respuestas directas.

## Capacidades

- Generación de texto en inglés con soporte de modo de razonamiento configurable (etiquetas think y niveles de esfuerzo `xhigh`, `high`, `low`, `off`).
- Generación de código: el autor evalúa el modelo con tareas de escritura de funciones Python y Rust.
- Decodificación especulativa mediante draft head en GPU para decodificación greedy.
- Servidor con API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`).
- Plantilla de chat oficial de Qwen4 incluida en los ficheros.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Generación de código en local: el modelo puede escribir funciones Python o Rust en un equipo con GPU de 24 GB usando el fichero q4tp, con velocidades de 81 a 111 tok/s con draft head, adecuado para asistentes de programación autoalojados.
- Asistente de chat autoalojado sin censura: al ser una versión abliterated, resulta adecuado para entornos de investigación que necesitan respuestas sin rechazos por política de contenido, siempre que se asuma la responsabilidad legal y ética del despliegue.
- Servidor de inferencia compatible con OpenAI: mediante `cortiq serve` se expone una API compatible con clientes existentes, útil para integrar el modelo en aplicaciones que ya consumen la API de OpenAI.
- Procesamiento de prompts largos: con 32.768 tokens de contexto por defecto y tiempos de primer token de 2,67 s para 5.289 tokens y 9,92 s para 17.232 tokens en una L4, es viable para tareas de resumen o análisis de documentos extensos.
- Evaluación de cuantizaciones: el repositorio incluye dos niveles (q4tp y q8_2f) con hashes SHA-256 y la herramienta `cortiq verify`, lo que facilita estudios comparativos de calidad y rendimiento entre cuantizaciones.
- Despliegue en hardware modesto: el fichero q4tp cabe en una GPU de 24 GB con un pico de 20,8 GiB, lo que permite ejecutar un MoE de 35B en tarjetas como la L4 o la RTX 4090.
- Investigación sobre modelos abliterated: útil para estudiar el efecto de la eliminación de rechazos en la calidad del modelo, con métricas de perplejidad publicadas frente al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de velocidad y calidad en una NVIDIA L4 (24 GB), con cortiq 0.9.36 y CUDA:

| Prompt (tokens) | Primer token (s) | Decodificación con draft head (tok/s) | Decodificación sin draft head (tok/s) |
|---:|---:|---:|---:|
| 116 | 0,13 | 108,8 | 57,9 |
| 1.467 | 0,73 | 92,2 | 57,5 |
| 5.289 | 2,67 | 92,5 | 53,1 |
| 17.232 | 9,92 | 81,2 | 47,8 |

- Memoria pico en GPU: 20,8 GiB con draft head y 19,8 GiB sin él.
- En una ejecución greedy de 256 tokens con `cortiq run`, el draft head elevó la decodificación de 58,0 a 114,0 tok/s, con 165 de 196 borradores aceptados.
- Calidad frente a Qwen4-35B-A3B original (q4tp, mismos 1.024 tokens): perplejidad un 2,2 % superior en prosa inglesa y un 1,5 % superior en código Rust.
- q8_2f no cabe en la L4 con 52 GB de RAM y se ejecutó en CPU a 1,1 tok/s.
- Los draft heads solo funcionan en GPU; en CPU con 8 vCPU no se generó ningún borrador.

## Requisitos de hardware

- VRAM estimada: 20,8 GiB en pico con el fichero q4tp y draft head; 19,8 GiB sin draft head. El fichero q8_2f requiere 64 GB de memoria o más.
- GPU recomendadas: NVIDIA L4 (24 GB) es la plataforma medida por el autor; cualquier GPU con 24 GB o más debería poder ejecutar q4tp, aunque no se han publicado mediciones en otras tarjetas.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB como la RTX 4090, aunque no hay mediciones publicadas en esa tarjeta.
- Opciones de despliegue: `cortiq` (motor en Rust) con soporte CUDA, Vulkan, DX12 o Metal; modo servidor con API compatible con OpenAI; se requiere cortiq 0.9.29 o superior.
- Latencia y throughput: primer token de 0,13 s para 116 tokens y 9,92 s para 17.232 tokens; decodificación de 81 a 111 tok/s con draft head y de 47 a 58 tok/s sin él en una L4.
- En CPU: q8_2f a 1,1 tok/s en la configuración medida; los draft heads no funcionan en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-cmf (este) | 35B totales, ~3B activos, +20,5B n-gram | 32.768 por defecto | Apache 2.0 | Hugging Face, formato CMF para cortiq |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B totales, ~3B activos | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | no disponible | Hugging Face |
| infosave/Qwen4-35B-A3B-cmf | 35B totales, ~3B activos | 32.768 por defecto | no disponible | Hugging Face, formato CMF para cortiq |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. La única comparación cuantitativa publicada es la perplejidad frente al Qwen4-35B-A3B original en q4tp (2,2 % peor en inglés y 1,5 % peor en Rust).

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo han sido eliminados editando los pesos, lo que implica que el modelo puede generar contenido dañino o inapropiado sin filtros. El despliegue en producción requiere controles externos.
- Sesgos conocidos: no se documentan sesgos específicos, pero al derivar de un modelo entrenado principalmente en inglés y sin datos de entrenamiento publicados, es probable que herede los sesgos del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; como cualquier modelo de lenguaje, puede generar información falsa con apariencia plausible.
- Limitaciones de idioma: solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Limitaciones de contexto: el contexto por defecto es de 32.768 tokens; no se indica si el modelo soporta ventanas mayores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la condición de modelo abliterated puede conllevar responsabilidades legales según la jurisdicción.
- Caveat de decodificación especulativa: en CUDA, una respuesta greedy con draft head puede divergir de la obtenida sin él tras unas frases.
- Dependencia de herramienta: el formato CMF solo es compatible con el motor `cortiq`; no se indica conversión a GGUF ni soporte en vLLM, llama.cpp u Ollama.
- El fichero q8_2f no cabe en GPU de 24 GB y requiere 64 GB de memoria o más.
- Los draft heads solo funcionan en GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-OBLITERATED-cmf
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio CMF: https://github.com/infosave2007/cmf
- Repositorio relacionado: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Perfil del autor: https://huggingface.co/infosave
- Crate cortiq-core: https://crates.io/crates/cortiq-core
