# Episte/gpt-oss-20b-nullspace-forge

## Resumen

GPT-OSS-20B NullSpace-Forge es un adaptador LoRA publicado por el usuario Episte para el modelo base unsloth/gpt-oss-20b-BF16, una versión en precisión BF16 del modelo gpt-oss-20b de OpenAI. El adaptador se presenta como la contribución del autor a la competición White Circle Halo Competition, en la categoría ft-gpt-oss, y su interés técnico reside en el método de entrenamiento: una concatenación secuencial de tres etapas de ajuste supervisado (SFT) con rango 16 cada una, combinadas en un único adaptador de rango 48 y alpha 96 sobre las proyecciones q, k, v y o de la atención.

El repositorio incluye además un control AdamW emparejado, entrenado con los mismos datos, semilla, rango LoRA y receta de SFT, lo que permite una comparación metodológica entre la propuesta NullSpaceEchelon y el ajuste convencional. El conjunto de datos empleado se publica por separado con un hash SHA-256 verificable, lo que facilita la reproducibilidad del experimento.

Se trata, por tanto, de un artefacto de investigación orientado a experimentación en aprendizaje continuo y ajuste eficiente de parámetros, no de un modelo listo para producción. El repositorio ocupa 0,1 GB, coherente con un adaptador LoRA y no con pesos completos, y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer gpt-oss-20b; concatenación secuencial de 3 etapas r=16 en proyecciones q/k/v/o |
| Parámetros totales | no disponible (adaptador LoRA; el modelo base gpt-oss-20b tiene 20 000 millones según su denominación) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantización | no disponible para el adaptador; el modelo base se distribuye en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en BF16 |
| Rango LoRA | 48 (alpha 96), resultante de concatenar 3 etapas de r=16 |
| Módulos objetivo | proyecciones q, k, v, o |
| Tamaño del repositorio | 0,1 GB |
| Modelo base | unsloth/gpt-oss-20b-BF16 (commit cc89b3e7fd423253264883a80a4fa5abc619649f) |

## Arquitectura y entrenamiento

El adaptador se construye sobre gpt-oss-20b, un transformer de 20 000 millones de parámetros del que no se detallan en la información disponible ni la composición del dataset original ni el contexto máximo. La contribución del autor es el procedimiento NullSpaceEchelon: tres etapas secuenciales de SFT con LoRA de rango 16 sobre las proyecciones q, k, v y o, cuyos deltas se concatenan exactamente para dar un adaptador efectivo de rango 48 con alpha 96. Este esquema busca preservar la información aprendida en cada etapa sin sobrescribirla en las siguientes, un problema clásico del aprendizaje continuo.

El entrenamiento se realizó sobre el dataset Episte/gpt-oss-20b-nullspace-forge-data, identificado con el hash de suite d8bbe9d87ee11d3bf44711467a116115fd5c705330261d49ba19d154bfb46f09. Para aislar el efecto del método, el repositorio incluye un control AdamW entrenado con datos, semilla, rango LoRA y receta de SFT idénticos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base gpt-oss-20b, sujetos a la evaluación pendiente del adaptador.
- Ajuste fino orientado a tareas de la competición ft-gpt-oss, cuyo contenido específico no se detalla en la model card.
- Capacidad de aprendizaje continuo por etapas, gracias al esquema de concatenación secuencial de adaptadores.
- Comparación controlada frente a AdamW mediante el adaptador adamw_control incluido en el repositorio.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada para este adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en aprendizaje continuo: el adaptador permite estudiar si la concatenación secuencial de etapas LoRA reduce el olvido catastrófico frente al ajuste AdamW equivalente, usando el control incluido como referencia.
- Reproducción de experimentos: el dataset publicado con hash SHA-256 y el commit fijado del modelo base permiten reconstruir el entrenamiento de forma verificable en entornos de investigación.
- Evaluación de métodos PEFT: sirve como punto de partida para comparar NullSpaceEchelon con otras técnicas de fusión de adaptadores (TIES, DARE, concatenación simple) sobre el mismo modelo base.
- Ajuste eficiente en hardware limitado: al ser un adaptador de 0,1 GB sobre un modelo de 20 000 millones, se puede cargar y combinar con el base en GPUs de gama alta sin almacenar pesos completos adicionales.
- Experimentación con rangos efectivos: el adaptador de rango 48 resultante de tres etapas de rango 16 permite analizar el compromiso entre capacidad expresiva y coste de entrenamiento.
- Docencia y formación técnica: el par adaptador/control y la receta documentada constituyen un ejemplo didáctico de diseño experimental con variables controladas en ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB, pero requiere cargar el modelo base gpt-oss-20b en BF16, lo que implica del orden de 40 GB de VRAM si se mantiene en precisión completa; esta cifra es una estimación por tamaño de parámetros y no un dato publicado.
- GPU recomendadas para el modelo base en BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU; no disponible la confirmación oficial para este adaptador.
- En GPUs de consumo (RTX 4090 de 24 GB) no cabe el base en BF16; sería necesario recurrir a cuantización del modelo base, cuya compatibilidad con el adaptador no está documentada.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el base; vLLM, llama.cpp, Ollama o TGI no están confirmados para este adaptador en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GPT-OSS-20B NullSpace-Forge (este) | Adaptador LoRA sobre base de 20 000 M | no disponible | Apache 2.0 | safetensors (PEFT) | Incluye control AdamW y dataset con hash |
| gpt-oss-20b (modelo base) | 20 000 M | no disponible | no disponible en esta ficha | BF16 | Referencia sin ajuste |
| unsloth/gpt-oss-20b-BF16 | 20 000 M | no disponible | no disponible en esta ficha | BF16 | Base exacta usada por el adaptador |

No se dispone de datos de rendimiento comparado con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado evaluaciones de rendimiento ni benchmarks del adaptador; su calidad real es desconocida.
- El repositorio no registra descargas ni interacciones, lo que sugiere ausencia de validación por parte de la comunidad.
- No se especifican los idiomas soportados ni el contexto máximo efectivo tras el ajuste.
- El adaptador está entrenado para una competición concreta; su generalización fuera de ese dominio no está documentada.
- Riesgo de alucinación y sesgos heredados del modelo base, no evaluados en esta ficha.
- Aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones del modelo base y del dataset antes de un uso comercial.
- El adaptador requiere el commit exacto del modelo base indicado; otras versiones pueden producir incompatibilidades.
- No hay garantías de soporte ni mantenimiento del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Episte/gpt-oss-20b-nullspace-forge
- Dataset: https://huggingface.co/datasets/Episte/gpt-oss-20b-nullspace-forge-data
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
