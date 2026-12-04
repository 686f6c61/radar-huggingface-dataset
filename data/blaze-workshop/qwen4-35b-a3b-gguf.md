# Blaze-Workshop/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una compilación de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35 mil millones de parámetros totales y 3 mil millones activos por token, publicado por el usuario Blaze-Workshop. El repositorio no contiene el modelo original, sino versiones comprimidas listas para ejecutarse con llama.cpp y otros motores compatibles con GGUF, generadas mediante cuantización con matriz de importancia (imatrix).

El interés de esta ficha reside en que permite desplegar un MoE de 35B en hardware modesto: el fichero recomendado (IQ4_XS) ocupa 22,13 GiB, lo que lo hace viable en GPUs de consumo con 24 GB de VRAM o, mediante el runtime KineT-rex del mismo autor, en portátiles Windows con 4 GB de VRAM o incluso solo CPU. La licencia Apache 2.0 del modelo base facilita su uso comercial.

La información disponible se limita a la model card del repositorio de cuantización: no se detallan datos de entrenamiento, idiomas soportados ni resultados de benchmarks del modelo original, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (recomendada), Q3_K_M; tensores de salida y embeddings en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts: 35B parámetros totales con 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. La model card de la cuantización menciona que el modelo almacena tablas de embeddings de gran tamaño (denominadas PLE / N-gram embedding tables) y capas de atención que se mantienen en Q8_0 durante la cuantización para preservar la precisión en razonamiento y código.

Las cuantizaciones se generaron con llama.cpp usando `--imatrix qwen4-imatrix.dat` y `--output-tensor-type Q8_0 --token-embedding-type Q8_0`. El fichero de calibración imatrix (371,40 MiB) se incluye en el repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: el modelo base es de tipo text-generation; la cuantización preserva explícitamente la precisión en razonamiento y código mediante tensores Q8_0.
- Generación de código: el autor indica que los tensores en Q8_0 se mantienen para conservar la precisión en tareas de programación.
- Ejecución local eficiente: al ser un MoE con 3B activos, la inferencia requiere menos cómputo por token que un denso de 35B.
- Despliegue en hardware limitado: compatible con llama.cpp y con el runtime KineT-rex para portátiles Windows con 4 GB de VRAM o solo CPU.
- Tool calling, agentes, visión, audio y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en estación de trabajo con GPU de 24 GB: cargar el fichero IQ4_XS (22,13 GiB) con `llama-cli -ngl 99` permite ejecutar un MoE de 35B en una RTX 4090 o similar, aprovechando los 3B activos para mantener velocidad de generación aceptable.
- Portátiles Windows de gama media: mediante KineT-rex, el modelo puede ejecutarse en equipos con 4 GB de VRAM o solo CPU, lo que habilita asistentes de texto y código offline sin conexión a la nube.
- Asistencia de programación offline: la conservación de tensores Q8_0 en atención y embeddings busca mantener la calidad en generación de código, adecuada para autocompletado y explicación de fragmentos en entornos sin acceso a APIs externas.
- Prototipado de aplicaciones con llama.cpp: el formato GGUF y las instrucciones de uso incluidas permiten integrar el modelo en scripts y herramientas basadas en llama.cpp con una sola línea de comando.
- Evaluación comparativa de cuantizaciones: al incluir IQ4_XS y Q3_K_M con tamaño casi idéntico (diferencia de ~26 MiB), el repositorio sirve para medir la pérdida de calidad entre ambas en tareas de razonamiento y código.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 del modelo base permite uso comercial sin restricciones adicionales conocidas.
- Investigación sobre eficiencia de MoE: útil para estudiar el equilibrio entre parámetros totales y activos en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero IQ4_XS ocupa 22,13 GiB y Q3_K_M 22,11 GiB; se necesita VRAM suficiente para el fichero más el contexto (la model card sugiere `-c 16384`).
- GPU recomendadas: RTX 4090 (24 GB), A100 (40/80 GB), H100; en GPUs de 24 GB el modelo cabe completo con contexto moderado.
- GPU de consumo: sí, en tarjetas de 24 GB (RTX 3090, RTX 4090). En GPUs de 16 GB o menos sería necesario descargar capas a CPU.
- Hardware muy limitado: KineT-rex permite ejecución en Windows con 4 GB de VRAM o solo CPU, con rendimiento presumiblemente bajo.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), KineT-rex; otros motores compatibles con GGUF no confirmados en la información.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este, cuantizado) | 35B | 3B | no disponible | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (original) | 35B | 3B | no disponible | Apache 2.0 | safetensors (presumible) |
| Alternativas de otros MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Cuantización con pérdida: IQ4_XS y Q3_K_M degradan la precisión respecto al modelo original en FP16/BF16, especialmente en tareas de razonamiento complejo y matemáticas.
- Repositorio sin descargas ni validación comunitaria: 0 descargas y 2 likes en el momento de la consulta; no hay evidencia pública de calidad verificada.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas distintos del inglés.
- Longitud de contexto desconocida: la model card usa `-c 16384` como ejemplo, pero no confirma el contexto nativo del modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluación publicada que lo cuantifique.
- Sesgos: no documentados en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B en su repositorio original antes de producción.
- Dependencia de herramientas del autor: KineT-rex es un runtime de terceros sin auditoría independiente conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Blaze-Workshop/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- KineT-rex (web y benchmarks): https://kinet-rex.pages.dev/
- KineT-rex (instaladores Windows): https://huggingface.co/Blaze-Workshop/KineT-rex
- KineT-rex (documentación y repositorio): https://github.com/Blaze-Workshop/KineT-rex-Docs
