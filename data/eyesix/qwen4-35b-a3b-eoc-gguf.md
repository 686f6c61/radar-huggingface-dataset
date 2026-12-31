# Eyesix/Qwen4-35B-A3B-eoc-GGUF

## Resumen

Qwen4-35B-A3B-eoc-GGUF es una redistribución cuantizada en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Eyesix dentro de la serie "EoC" (Eyesix on Consumer). El objetivo declarado de la serie es reducir drásticamente la huella de memoria de modelos abiertos con pesos de gran tamaño para hacerlos viables en hardware de consumo, como sistemas con 16 GB de memoria unificada.

El repositorio contiene un único archivo `Qwen4-35B-A3B-eoc.gguf` de 11,98 GB (11.982,8 MB), con un peso efectivo de 1,727 bits por peso (bpw), lo que representa una reducción del 89,2 % frente a una representación de 16 bits. La cuantización se realizó a partir de los pesos oficiales en Q8_0 distribuidos por ggml-org, usando `llama.cpp` con asignación personalizada de precisión mixta y cuantización calibrada.

El modelo está pensado para su uso con llama.cpp y Ollama en tareas de generación de texto conversacional, y se redistribuye bajo licencia Apache-2.0. La ficha técnica del modelo base (contexto, número de parámetros activos, idiomas, benchmarks) no está incluida en la información disponible del repositorio, por lo que los campos correspondientes se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen4-35B-A3B; el nombre sugiere una arquitectura MoE con 35B totales y 3B activos, dato no confirmado en la información proporcionada) |
| Parámetros totales | 55.518.065.792 (según metadatos del Hub para el modelo base); el nombre comercial indica 35B |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF con 1,727 bpw efectivos (precisión mixta personalizada); repositorio hermano `eoc-min-GGUF` con cuantización más agresiva |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único `Qwen4-35B-A3B-eoc.gguf`, 11,98 GB) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base. El modelo Qwen/Qwen4-35B-A3B procede de Qwen; por la convención de nombres "35B-A3B" cabe esperar un transformer de mezcla de expertos (MoE) con unos 35.000 millones de parámetros totales y unos 3.000 millones activos por token, pero esto no puede confirmarse con los datos proporcionados. Los metadatos del Hub indican 55.518.065.792 parámetros en los pesos completos, cifra que no coincide con el nombre comercial y cuya relación con el modelo cuantizado no se detalla.

En cuanto al proceso de cuantización, el autor indica que los pesos se derivaron de los pesos oficiales Q8_0 publicados por ggml-org (`ggml-org/Qwen4-35B-A3B-GGUF`) usando `llama.cpp` con asignación de precisión mixta personalizada y cuantización calibrada. El resultado es una representación de 1,727 bits por peso efectivos, que comprime el modelo un 89,2 % respecto a 16 bits. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base aplicó RLHF o DPO.

## Capacidades

- Generación de texto en modo conversacional, según la etiqueta `conversational` y el pipeline `text-generation`.
- Ejecución local con llama.cpp y Ollama, con soporte de cuantización GGUF y offload total a GPU (`-ngl 99`).
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Razonamiento, generación de código, matemáticas, tool calling, agentes, capacidades multilingües o modo de razonamiento extendido: no disponible en la información proporcionada.
- El nombre del modelo sugiere soporte de contexto largo y eficiencia MoE, pero nadie de los datos del repositorio lo confirma.

## Casos de uso

- Despliegue local en equipos de 16 GB de memoria unificada: el objetivo declarado de la serie es permitir modelos capaces en hardware de consumo; con 11,98 GB de archivo, el modelo cabe en MacBooks con 16 GB, GPUs de 12-16 GB o sistemas con RAM suficiente.
- Prototipado con Ollama: el comando `ollama run hf.co/Eyesix/Qwen4-35B-A3B-eoc-GGUF` permite probar el modelo rápidamente en un portátil o estación de trabajo sin infraestructura de servidor.
- Asistentes conversacionales offline: la etiqueta `conversational` y el formato GGUF lo hacen apto para asistentes de chat que deben funcionar sin conexión y sin GPU dedicada de gama alta.
- Evaluación y desarrollo de pipelines de IA generativa: investigar el comportamiento de la cuantización extremadamente agresiva (1,727 bpw) como referencia para técnicas de compresión.
- Generación de texto en entornos con presupuesto de memoria estricto: contenedores, edge computing o servidores sin acelerador de gama alta donde no es viable cargar un modelo en 16 bits.
- Pruebas comparativas frente a la versión `eoc-min-GGUF`: el autor publica un tier de menor tamaño, lo que permite comparar calidad y huella entre cuantizaciones sobre un mismo modelo base.
- Inference engines de desarrolladores: como artefacto compatible con llama.cpp y endpoints, se puede integrar en aplicaciones que ya consume llama.cpp, sin cambios de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor aporta únicamente la métrica de huella (1,727 bpw, 89,2 % de reducción frente a 16 bits) y no hay evaluación de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 11,98 GB, de modo que se necesita algo más de 12 GB de memoria (VRAM o memoria unificada) más el margen para la ventana de contexto y el estado de ejecución.
- GPU recomendadas: cualquier GPU con 16 GB o más de VRAM (por ejemplo RTX 4080, RTX 4090, A6000) puede hacer offload completo; con GPUs de 12 GB es posible el offload parcial o completo con contexto reducido.
- Cabe en GPU de consumo: el objetivo declarado es sistemas con 16 GB de memoria unificada (MacBook o Mini con 16 GB) y GPU de consumo de 16 GB o superiores. El modelo no cabe cómodamente en GPUs de 8 GB sin offload a RAM.
- Opciones de despliegue: llama.cpp (`llama-cli -m Qwen4-35B-A3B-eoc.gguf -ngl 99 -fa on -p "Hello!"`), Ollama (`ollama run hf.co/Eyesix/Qwen4-35B-A3B-eoc-GGUF`). Para vLLM o TGI no hay soporte indicado en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-eoc-GGUF | 55,5B (metadatos hub); nombre 35B-A3B | No disponible | 11,98 GB (1,727 bpw) | Apache-2.0 | Hugging Face (Eyesix) |
| Qwen4-35B-A3B-eoc-min-GGUF | No disponible | No disponible | No disponible (tier inferior) | Apache-2.0 | Hugging Face (Eyesix) |
| ggml-org/Qwen4-35B-A3B-GGUF (base Q8_0) | 55,5B (metadatos hub) | No disponible | No disponible | Apache-2.0 | Hugging Face (ggml-org) |
| Qwen/Qwen4-35B-A3B (pesos originales) | 55,5B (metadatos hub) | No disponible | No disponible | Apache-2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- La cuantización a 1,727 bpw (precisión mixta calibrada) es extremadamente agresiva; se debe esperar degradación de calidad frente al modelo base y al Q8_0, aunque el autor afirma preservar la capacidad del día a día sin aportar evidencias numéricas.
- No hay benchmarks publicados que cuantifiquen la pérdida de rendimiento en el modelo cuantizado.
- La ficha del Hub no incluye información sobre idiomas soportados, contexto máximo, sesgos conocidos ni límites de uso.
- La arquitectura y el número real de parámetros activos no están documentados en el repositorio enlazado; el nombre "35B-A3B" sugiere MoE, pero no se confirma.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no tiene comunidad ni validación externa todavía.
- Licencia Apache-2.0: permisiva para uso comercial, siempre que se conserve la atribución y el aviso de licencia; al ser una redistribución derivada de Qwen, deben respetarse también los términos del modelo base.
- El formato GGUF requiere convertidores y versiones recientes de llama.cpp u Ollama; versiones antiguas pueden no reconocer las precisiones mixtas personalizadas.
- Como todo modelo generativo, propenso a alucionaciones; no hay evaluación ni mitigación documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Eyesix/Qwen4-35B-A3B-eoc-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier inferior de la serie: https://huggingface.co/Eyesix/Qwen4-35B-A3B-eoc-min-GGUF
- GGUF oficial Q8_0 de referencia: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
