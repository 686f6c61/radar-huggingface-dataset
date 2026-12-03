# InfiX-ai/InfiX-V1-base

## Resumen

InfiX-V1-base es el modelo base preentrenado de InfiX-V1, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por InfiX-ai. Cuenta con 209B parámetros totales y 14B parámetros activados por token, y ha sido preentrenado sobre 13,36T tokens. Esta versión "base" está pensada para preentrenamiento continuado, adaptación de dominio e investigación en post-entrenamiento, no como modelo de chat listo para usar.

El modelo se entrena bajo PACE (Progressive Adaptive Cognitive Expansion), un paradigma que combina crecimiento progresivo del modelo (InfiGrow), co-escalado de datos y modelo (InfiCoScale) y un balanceador de carga consciente de la comunicación (InfiEPFlow). La propuesta central es reducir el coste de cómputo, memoria y comunicación frente a entrenar directamente al tamaño final, manteniendo o superando el rendimiento de modelos varias veces mayores.

La relevancia de InfiX-V1-base radica en su enfoque de eficiencia: el autor afirma que, con cómputo comparable, ofrece aproximadamente 8 veces la "inteligencia por cómputo" del siguiente modelo más eficiente de su comparativa, y que iguala o supera a modelos base de mayor tamaño. Es un modelo de pesos abiertos bajo licencia MIT, lo que facilita su uso en investigación y desarrollo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención de ventana deslizante y atención completa, sinks de atención aprendibles |
| Parámetros totales | 210.619.581.312 (~210,6B) |
| Parámetros activos | 14B por token |
| Longitud de contexto | no disponible (ventana de atención deslizante de 512 tokens por capa SWA; contexto máximo no especificado) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | chino e inglés (según datos de entrenamiento); lista oficial de idiomas no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, código custom `infix_v1`) |

## Arquitectura y entrenamiento

InfiX-V1-base es un transformer MoE de 42 capas organizadas en 10 bloques híbridos, cada uno con tres capas de atención de ventana deslizante (SWA) seguidas de una capa de atención completa (FA), con ventana de 512 tokens. Cada capa incorpora un sink de atención aprendible que mantiene accesibles los primeros tokens cuando salen de la ventana y estabiliza el entrenamiento. Las capas SWA reciben más cabezas y mayor dimensión de cabeza que las FA para cerrar la brecha con una línea base de atención completa. El MoE es de grano fino: 288 expertos enrutados, 13 activados por token más 1 experto compartido, con la primera capa densa. El balanceo de carga usa la estrategia de sesgo sin pérdida auxiliar junto con una pequeña pérdida de balance por secuencia.

El preentrenamiento sigue PACE. InfiGrow parte de un modelo menor y crece cuatro veces (más expertos activados, apilado de capas, expansión de expertos enrutados duplicando expertos "calientes" con ruido y un nuevo aumento de expertos activados); un solo crecimiento en profundidad alcanza la misma pérdida con cerca de un 20% menos de cómputo que entrenar a tamaño fijo. InfiCoScale cambia los datos en cada crecimiento: los crecimientos en anchura añaden datos de cola larga ricos en conocimiento y los de profundidad añaden matemáticas y código más complejos. El corpus total es de 13,36T tokens filtrados y deduplicados en chino e inglés (web, código, matemáticas, libros y artículos académicos), con mid-training que añade datos reescritos densos en conocimiento, datos agénticos de ingeniería de software y datos de contexto largo. InfiEPFlow es un balanceador de carga online en paralelo de expertos que reduce el tráfico de comunicación un 30-50% y mejora la eficiencia de entrenamiento más de un 8% frente al balanceo forzado. Además, incorpora decodificación especulativa DFlash2: un drafter de 5 capas genera un bloque de 7 tokens borrador en una sola pasada que el modelo principal verifica en paralelo.

## Capacidades

- Generación de texto y modelado de lenguaje base (no es un modelo instruido ni de chat).
- Razonamiento matemático y de múltiples pasos, reforzado por los datos de profundidad de InfiCoScale.
- Generación y comprensión de código, incluyendo datos agénticos de ingeniería de software en mid-training.
- Capacidades multilingües limitadas a chino e inglés según el corpus de entrenamiento.
- Base para preentrenamiento continuado y adaptación de dominio.
- Punto de partida para post-entrenamiento (SFT, RLHF/DPO), aunque el modelo card no documenta un pipeline de alineación aplicado a esta versión base.
- Decodificación especulativa integrada (DFlash2) para acelerar la inferencia.
- Soporte de tool calling / function calling: no disponible en la versión base.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Preentrenamiento continuado de dominio: partir de los pesos base y continuar el entrenamiento con corpus especializado (legal, médico, financiero) aprovechando que el modelo está diseñado explícitamente para ello y su licencia MIT no restringe el uso comercial.
- Adaptación a un idioma adicional: realizar preentrenamiento continuado con datos del idioma objetivo, partiendo de un modelo con 13,36T tokens de conocimiento en chino e inglés como base de transferencia.
- Investigación en post-entrenamiento: usar el checkpoint base como punto de partida para experimentos de SFT, DPO o RLHF y comparar metodologías sobre un MoE de 209B con 14B activos.
- Generación de código en pipelines internos: tras un ajuste fino supervisado, emplear el modelo para autocompletado y generación de código, apoyándose en los datos de código y matemáticas del preentrenamiento.
- Estudio de eficiencia de arquitecturas MoE: reproducir o analizar las técnicas PACE (InfiGrow, InfiCoScale, InfiEPFlow) y la atención híbrida con sinks como línea de investigación.
- Servicio de inferencia de alto rendimiento: desplegar el modelo con decodificación especulativa DFlash2 y parallelism de expertos para cargas de generación de texto a gran escala donde el coste por token activo (14B) importa más que el tamaño total.
- Destilación: usar el modelo base como profesor para generar datos sintéticos o destilar capacidades en modelos más pequeños.

## Benchmarks y rendimiento

El model card incluye una sección de evaluación con una tabla comparativa, pero en la información proporcionada solo aparece el encabezado de la tabla (columna InfiX-V1) sin los valores numéricos de cada benchmark. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, los pesos en safetensors ocupan aproximadamente 421,3 GB (el tamaño del repositorio), lo que en precisión completa requiere un nodo multi-GPU; una cuantización a 8 bits rondaría los 210 GB y a 4 bits unos 105 GB, aunque el autor no documenta cuantizaciones soportadas.
- GPU recomendadas: para el modelo completo se necesitan múltiples aceleradores de clase数据中心 (A100 80 GB, H100 80 GB, H200) con parallelism de expertos y tensor parallelism; no cabe en una sola GPU consumer.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en configuraciones de una sola tarjeta; requeriría cuantización agresiva y offloading, no documentados.
- Opciones de despliegue: transformers con código custom (`infix_v1`); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles; el autor reporta una mejora de más del 8% en eficiencia de entrenamiento con InfiEPFlow, pero no cifras de inferencia.

## Comparativa con modelos similares

No se dispone de datos numéricos de benchmarks ni de la lista completa de modelos comparados en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InfiX-V1-base | ~210,6B | 14B | no disponible | MIT | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base, no instruido ni alineado: no está pensado para responder a instrucciones ni para uso directo en chat sin post-entrenamiento.
- Riesgo de alucinación y de generar contenido factualmente incorrecto, habitual en modelos base.
- Idiomas limitados a chino e inglés según el corpus; el rendimiento en castellano no está garantizado ni documentado.
- Longitud máxima de contexto no especificada; la ventana deslizante de 512 tokens en las capas SWA condiciona el comportamiento en secuencias largas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Tamaño muy elevado (más de 420 GB de pesos): el despliegue requiere infraestructura multi-GPU y experiencia en parallelism de expertos.
- Aunque la licencia MIT permite uso comercial, el autor no ofrece garantías ni soporte; conviene validar el comportamiento en el dominio de producción antes de desplegar.
- La información de benchmarks y cuantizaciones es incompleta, lo que dificulta una evaluación previa rigurosa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InfiX-ai/InfiX-V1-base
- Tech report (arXiv): https://arxiv.org/abs/2611.41324
