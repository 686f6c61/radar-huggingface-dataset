# cipherxsnier/ocean-blue-blue4

## Resumen

Ocean Blue: Blue-4 es un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) desarrollado por el usuario independiente cipherxsnier, construido sobre la arquitectura Qwen2 y derivado por ajuste fino del modelo Blue-3, que a su vez procede de la estirpe Qwen2.5-7B-Instruct. El modelo se presenta como el resultado de un bucle de auto-destilación iterativa (denominado "Ocean Blue RSI loop") en el que un profesor de mayor tamaño, Qwen2.5-72B-Instruct, genera respuestas que se filtran por verificación de código y se usan para entrenar al alumno.

El problema que aborda es el de mejorar el razonamiento y la resolución de problemas en un modelo de 7B mediante datos sintéticos verificados, sin aumentar el número de parámetros. Según la model card, Blue-4 supera a su ancestro Blue-3 en el benchmark propietario OCEAN BLUE BENCH v1 (300 tareas con doble verificación), pasando del 50,7 % al 54,0 %, y también supera al profesor Qwen2.5-72B-Instruct en esa misma prueba (40,3 %).

Es relevante ahora porque ejemplifica una tendencia creciente: la destilación de modelos grandes hacia modelos pequeños mediante verificación automática y bucles de auto-mejora, publicada con licencia Apache-2.0. No obstante, la información pública es escasa (122 descargas, 1 like) y los datos de rendimiento proceden exclusivamente de un benchmark propio no auditado de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parámetros totales | 7.615.616.512 (~7,6 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; se asume compatibilidad con GGUF/AWQ vía herramientas externas, no confirmado por el autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento parcialmente generados por Qwen2.5-72B-Instruct bajo Qwen License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2, un transformer decoder-only con atención causal estándar, heredada de la estirpe Qwen2.5-7B-Instruct. El modelo se distribuye como un ajuste fino (fine-tune) del modelo Blue-3, que a su vez es un adaptador LoRA sobre la base Qwen2.5-7B-Instruct según los tags del repositorio (`lora`, `base_model:adapter:cipherxsnier/ocean-blue-blue3`). El tamaño del repositorio es de 15,2 GB, coherente con pesos en precisión completa o bf16.

El entrenamiento sigue el denominado "Ocean Blue loop": se seleccionó una banda de dificultad en la que el profesor Qwen2.5-72B-Instruct resuelve entre el 30 % y el 70 % de los problemas; se conservaron únicamente 1178 respuestas del profesor verificadas por código; para los problemas que el profesor falló se redactaron soluciones paso a paso verificadas por código (477, más 480 para lectura de código); finalmente Blue-4 se entrenó sobre sus propias victorias verificadas. No se especifican el número total de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación declarada es el uso de un "RSI gate" (recursive self-improvement) que compara el candidato contra el campeón anterior en un benchmark congelado antes de promoverlo.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline text-generation, compatible con text-generation-inference).
- Razonamiento multi-paso y resolución de problemas, reforzado mediante datos de destilación verificados por código.
- Generación y lectura de código: la model card menciona explícitamente 480 ejemplos adicionales para "code reading".
- Razonamiento matemático y de tipo competitivo, derivado de la banda de dificultad del profesor.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y multi-step reasoning: orientado a agentes según el ecosistema del autor (AgentProof), aunque sin detalles técnicos publicados.
- Capacidades multilingües: no disponibles; no se declaran idiomas en la model card.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente de razonamiento técnico: el modelo puede emplearse para resolver problemas de lógica y matemáticas paso a paso, aprovechando los datos de destilación verificados que priorizan cadenas de razonamiento correctas.
- Generación y revisión de código en pipelines de CI/CD: su entrenamiento incluye lectura de código verificada, lo que lo hace adecuado para tareas de revisión automática de parches y explicación de errores en entornos de integración continua.
- Tutoría educativa automatizada: puede descomponer problemas en pasos intermedios y explicar soluciones, útil en plataformas de aprendizaje de matemáticas y programación.
- Prototipado rápido de agentes conversacionales: al ser un modelo de 7B con licencia Apache-2.0, se puede desplegar en infraestructura propia para experimentar con flujos de agente sin coste de API.
- Evaluación comparativa interna: sirve como referencia de línea base en experimentos de destilación y auto-mejora, dado que el autor publica un benchmark congelado y reproducible.
- Investigación en auto-destilación: el modelo y su linaje (Blue-1 a Blue-4) permiten estudiar la evolución de un bucle RSI con datos verificados por código.
- Despliegue en entornos con requisitos de soberanía de datos: al poder ejecutarse localmente con pesos abiertos, encaja en escenarios donde no se permite enviar datos a APIs externas.

## Benchmarks y rendimiento

Los únicos datos publicados proceden del benchmark propietario del autor, OCEAN BLUE BENCH v1 (300 tareas con doble verificación):

| Modelo | OCEAN BLUE BENCH v1 |
|---|---|
| Blue-4 final | 54,0 % |
| Blue-3 (ancestro) | 50,7 % |
| Blue-2 | 50,3 % |
| Blue-1 | 41,7 % |
| Profesor Qwen2.5-72B-Instruct | 40,3 % |

El autor reporta además que en el "RSI gate" Blue-4 resolvió 21 tareas que solo él acertó frente a 11 exclusivas de Blue-3 (margen 10, mínimo requerido 3), con test de signos unilateral p = 0,0551, y una suite de confirmación fresca con 52,9 % frente a 51,1 %. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB en bf16/fp16 (7,6 B parámetros); en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones basadas en el tamaño, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en bf16 con lotes grandes; L40S o RTX A6000 (48 GB) para servir con margen.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado, y en RTX 3090/4080 (16 GB) en cuantización de 8 bits; en GPUs de 8-12 GB requiere cuantización de 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); vLLM, llama.cpp u Ollama no están confirmados explícitamente, aunque la arquitectura Qwen2 suele ser compatible con dichas herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ocean Blue: Blue-4 | ~7,6 B | No disponible | Apache-2.0 | Hugging Face (122 descargas) | Benchmark propio 54,0 %; sin benchmarks estándar |
| Qwen2.5-7B-Instruct | ~7,6 B | 32 768 tokens (según documentación pública de Qwen) | Apache-2.0 | Hugging Face, ampliamente adoptado | Base de la estirpe; benchmarks estándar públicos |
| Qwen2.5-72B-Instruct (profesor) | ~72 B | 32 768 tokens (según documentación pública de Qwen) | Qwen License | Hugging Face | Usado como profesor; 40,3 % en el bench del autor |
| Mistral-7B-Instruct | ~7,2 B | 32 768 tokens | Apache-2.0 | Hugging Face | Alternativa de 7B con benchmarks públicos |

La comparación directa con Qwen2.5-7B-Instruct o Mistral-7B-Instruct no es posible en igualdad de condiciones porque Blue-4 no publica resultados en MMLU, HumanEval o GSM8K; los datos de contexto de los modelos comparables provienen de su documentación pública, no de la información proporcionada para Blue-4.

## Limitaciones y advertencias

- Los únicos resultados de rendimiento proceden de un benchmark propietario del autor (OCEAN BLUE BENCH v1) sin auditoría independiente; no hay datos en benchmarks estándar.
- El margen de mejora sobre Blue-3 es modesto (54,0 % frente a 50,7 %) y el p-valor del test de signos (0,0551) no alcanza el umbral convencional de 0,05.
- No se declaran idiomas soportados; el rendimiento multilingüe es desconocido y podría degradarse fuera del inglés.
- No se especifica la longitud de contexto; asumir la de Qwen2.5 (32 768 tokens) es una inferencia no confirmada.
- Riesgo de alucinación inherente a los modelos de 7B, potencialmente agravado por el entrenamiento sobre datos sintéticos generados por un profesor.
- Sesgos conocidos: no documentados por el autor; al derivar de Qwen2.5, puede heredar sesgos de su corpus de preentrenamiento.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento incluyen salidas de Qwen2.5-72B-Instruct bajo Qwen License, lo que puede imponer condiciones adicionales al uso comercial; conviene revisar los términos de dicha licencia.
- La model card incluye enlaces promocionales a servicios de pago (AgentProof, piloto de 998 USD) que no constituyen documentación técnica verificable.
- El modelo tiene muy poca tracción pública (122 descargas, 1 like) y no hay evidencia de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue4
- Modelo base (Blue-3): https://huggingface.co/cipherxsnier/ocean-blue-blue3
- Servicio AgentProof del autor: https://aioceanblue.com/agentproof/prove/
- Página de piloto de pago: https://buy.stripe.com/fZu6oG7UH9Nr0cPdosa7E3j
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada.
