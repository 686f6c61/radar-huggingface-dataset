# AnkitNayak-dev/QJev-1.5B

## Resumen

QJev-1.5B es un modelo de decisión ligero de 1.500 millones de parámetros desarrollado por AnkitNayak-dev sobre la base de Qwen2.5-1.5B-Instruct. Su propósito no es la generación de texto libre, sino la selección estructurada de acciones dentro de flujos de trabajo de agentes de IA: dado un contexto y un conjunto de entre 2 y 10 opciones candidatas, el modelo devuelve una distribución de probabilidad calibrada sobre esas opciones en un único paso hacia delante.

La innovación principal reside en su cabeza de decisión: en lugar de generar tokens de forma autorregresiva (con latencias típicas de 300 a 600 ms y varianza de muestreo), acopla un perceptrón multicapa (MLP) de dos capas a la representación oculta final del transformer. Esto permite obtener una inferencia de aproximadamente 31 ms en GPUs de consumo, lo que se traduce en unas 32 decisiones por segundo por instancia.

El modelo está afinado con QLoRA sobre el corpus SargeDev/jev-distill-corpus-v3 y se distribuye con licencia Apache 2.0. Está pensado para investigación en selección probabilística de acciones, enrutamiento de agentes y sistemas de baja latencia, no como sustituto de un LLM conversacional general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con cabeza MLP de decisión de 2 capas |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos nativos en bfloat16 para el backbone y float32 para la cabeza MLP) |
| Idiomas soportados | inglés (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros, al que se le añade una cabeza MLP de dos capas que opera sobre la representación oculta final. La cabeza produce directamente una distribución normalizada sobre las opciones candidatas, con enmascaramiento dinámico de logits que permite manejar cardinalidades variables de 2 a 10 opciones. Los pesos del backbone se mantienen en bfloat16 y la cabeza en float32.

El ajuste se realizó con QLoRA sobre el dataset SargeDev/jev-distill-corpus-v3. La model card menciona una fase de regularización de consistencia (Phase 3) basada en una pérdida de consistencia simétrica entre formatos con objetivos suaves, diseñada para estabilizar las salidas ante permutaciones de opciones, sondas booleanas y subconjuntos engrosados. También se documenta una metodología de "abliteration" con verificación empírica, aunque la información disponible no detalla el procedimiento completo ni sus resultados cuantitativos. No se especifican el número de tokens de entrenamiento ni la composición detallada del corpus.

## Capacidades

- Selección de acciones entre 2 y 10 opciones candidatas con salida de probabilidad calibrada.
- Decisión en un único paso hacia delante, sin generación autorregresiva.
- Enrutamiento de agentes y clasificación de intenciones en pipelines multi-paso.
- Razonamiento probabilístico sobre alternativas discretas.
- Estabilidad ante permutaciones de opciones y reformateos de la consulta gracias a la regularización de consistencia.
- Soporte de clasificación de texto (pipeline `text-classification` en Hugging Face).
- Integración con endpoints compatibles y text-embeddings-inference según los tags del repositorio.
- Capacidad demostrada de control en tiempo real en un agente de visión (ejemplo Snake) con latencias de unos 28 ms en intersecciones.
- No dispone de tool calling generativo ni de modo de razonamiento extendido al uso: su función es decidir, no conversar.

## Casos de uso

- Enrutamiento de consultas en sistemas de atención al cliente: el modelo recibe la consulta y una lista de departamentos o intents y devuelve la probabilidad de cada uno, permitiendo derivar el caso al equipo adecuado con una latencia de decenas de milisegundos.
- Selección de herramientas en agentes: dado un conjunto de funciones disponibles y el estado de la conversación, el modelo elige qué herramienta invocar antes de que un LLM mayor ejecute la acción, reduciendo coste y latencia.
- Control de agentes en tiempo real: el ejemplo Snake demuestra su uso como "System 1" para decisiones reflejas en bucles de juego o robótica simulada, consultando al modelo solo en puntos críticos.
- Triaje de tickets y moderación: clasificación probabilística de contenido en categorías discretas con umbrales de confianza configurables.
- Decisión multi-rama en pipelines de CI/CD: seleccionar entre acciones de despliegue (rollback, promoción, espera) en función de señales de telemetría, aprovechando la salida calibrada para fijar políticas.
- Investigación en sistemas de decisión: banco de pruebas para estudiar calibración, consistencia ante permutaciones y selección probabilística de acciones con un modelo pequeño y reproducible.
- Filtrado previo en arquitecturas de dos niveles: usar QJev como primera etapa barata que descarta opciones antes de invocar un modelo mayor, reduciendo el coste por decisión.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| JevBench Strict | 62,53 % | tolerancia = 0,05 |
| JevBench Relaxed | 71,50 % | tolerancia = 0,10 |
| Latencia de inferencia | ~31 ms | GPU de consumo, configuración documentada |

Las cifras proceden del arnés metamórfico JevBench (`jevbench-mini`, 240 casos de evaluación, 50 relaciones puntuadas, 1.468 ensayos) reproducido localmente por el autor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,1 GB en bfloat16 para los 1.543 millones de parámetros, más overhead de activaciones y de la cabeza MLP en float32.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090, entre otras.
- GPUs de datacenter recomendadas para producción: A100, H100, L40S.
- Despliegue: transformers de forma nativa; compatible con text-embeddings-inference y endpoints compatibles según los tags. No se documenta soporte de vLLM, llama.cpp u Ollama en la información disponible.
- Throughput: unas 32 decisiones por segundo por instancia de GPU según el autor.
- Latencia: ~31 ms por paso hacia delante; ~28 ms en el ejemplo de agente Snake.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| QJev-1.5B | 1.543 M | no disponible | Cabeza MLP de decisión sobre Qwen2.5 | Apache 2.0 |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens (modelo base) | Generación autorregresiva | Apache 2.0 |
| SmolLM2-1.7B-Instruct | 1.700 M | 8.192 tokens | Generación autorregresiva | Apache 2.0 |

La comparación directa con modelos de decisión especializados no está disponible en la información proporcionada. Frente a los LLM generativos de tamaño similar, QJev sacrifica la generación libre a cambio de latencia mucho menor y salidas probabilísticas calibradas, por lo que no son intercambiables sin rediseñar el pipeline.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para selección entre opciones discretas; no genera texto libre ni mantiene conversaciones.
- Solo se declara soporte de inglés; el rendimiento en castellano no está verificado.
- La longitud de contexto no está documentada, lo que impide planificar su uso con entradas largas.
- Riesgo de alucinación estructural: si las opciones candidatas no cubren la acción correcta, el modelo repartirá probabilidad entre alternativas inadecuadas sin señal explícita de abstención.
- Los benchmarks reportados (JevBench) proceden de un arnés propio del autor y de reproducción local; no hay validación independiente publicada.
- El corpus de entrenamiento (SargeDev/jev-distill-corpus-v3) es un dataset de destilación; pueden heredarse sesgos y errores del modelo profesor.
- La licencia Apache 2.0 permite uso comercial, pero la model card no ofrece garantías ni evaluación de robustez en dominios sensibles.
- Las cifras de latencia dependen de la GPU y de la configuración; en producción conviene medirlas en el hardware objetivo.
- El ejemplo de agente Snake requiere ajustes manuales del juego (modo Peace y velocidad Turtle) para funcionar de forma estable.

## Enlaces

- Hugging Face: https://huggingface.co/AnkitNayak-dev/QJev-1.5B
- GitHub: https://github.com/AnkitNayak-dev/QJev-1.5B
- JevBench: https://jevbench.github.io/
- Leaderboard JevBench: https://benchmarkheaven.com/jev-models
- Dataset: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
