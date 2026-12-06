# Lucasgitguy-co/LvW-Dictate-1.5B-MLX-8bit

## Resumen

LvW-Dictate-1.5B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo base LvW-Dictate-1.5B, publicada por el usuario Lucasgitguy-co. El modelo está pensado para ejecutarse sobre el framework MLX de Apple, lo que lo orienta a inferencia local en equipos con silicio de Apple (chips de la serie M). La conversión se realizó con `mlx_lm.convert` y las herramientas del proyecto lvw-calibrate del mismo autor.

El modelo base se enmarca en la familia Llama, según las etiquetas del repositorio, y cuenta con 1.078.285.824 parámetros reales según los pesos en safetensors, aunque el nombre comercial lo redondea a 1.5B. El repositorio ocupa 1.1 GB, coherente con una cuantización de 8 bits de un modelo de ese tamaño.

La relevancia de esta ficha es limitada pero concreta: se trata de una publicación con cero descargas y cero likes, sin pipeline declarado, sin idiomas especificados y sin resultados de benchmarks publicados. Su interés práctico reside en servir como ejemplo de cuantización MLX de 8 bits y en su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según etiquetas del repo) |
| Parametros totales | 1.078.285.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el repo base menciona cuantizaciones dinámicas GGUF en su carpeta de calibración |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base pertenece a la familia Llama, lo que implica una arquitectura transformer decoder-only con atención estándar. No se detallan el número de capas, la dimensión oculta, el número de cabezas de atención ni la longitud de contexto en la información proporcionada. La cuantización a 8 bits se realizó con `mlx_lm.convert`, herramienta del ecosistema MLX que permite convertir pesos a precisiones reducidas manteniendo el grafo de cómputo original.

Respecto al entrenamiento, la model card menciona una carpeta `training/` que explica cómo se entrenó el modelo base y cómo reentrenarlo, pero no se incluyen en la información disponible los detalles sobre el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La carpeta `calibration/` del repositorio contiene el conjunto de calibración y los resultados para las cuantizaciones GGUF dinámicas, pero no afecta a esta versión MLX de 8 bits.

## Capacidades

- Generación de texto autoregresiva estándar, verificada en el smoke test con la completación de la frase "The capital of France is Paris".
- Inferencia local en Apple Silicon mediante MLX, con un consumo de memoria pico declarado de 1.304 GB en el test de humo.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Prototipado rápido en Mac: gracias al formato MLX y a su reducido tamaño (1.1 GB), el modelo se puede cargar en un Mac con Apple Silicon para probar completaciones de texto sin necesidad de GPU dedicada, usando `mlx_lm.generate` como en el ejemplo de la model card.
- Generación de texto asistida en local: el modelo puede emplearse para autocompletar frases o párrafos cortos en aplicaciones de escritorio, con la ventaja de que los datos no salen del equipo.
- Pruebas de integración de pipelines MLX: sirve como modelo de referencia para validar flujos de conversión, cuantización y despliegue con `mlx_lm.convert` y las herramientas de lvw-calibrate.
- Experimentación académica con cuantizaciones de 8 bits: permite comparar el comportamiento de un modelo de 1.078 millones de parámetros en 8 bits frente a su versión completa, siempre que se disponga del modelo base.
- Evaluación de latencia en hardware Apple: el smoke test reporta 52,6 tokens por segundo en prompt y 26,2 tokens por segundo en generación, cifras útiles para dimensionar aplicaciones interactivas en Mac.
- Base para fine-tuning ligero: la carpeta `training/` del repositorio base documenta cómo reentrenar el modelo, por lo que esta versión cuantizada puede servir como punto de partida para experimentos de ajuste con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es el smoke test de la model card:

| Metrica | Valor |
|---|---|
| Prompt | 18 tokens a 52,626 tokens/s |
| Generación | 7 tokens a 26,240 tokens/s |
| Memoria pico | 1,304 GB |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB de memoria pico según el smoke test, aunque el peso del repositorio es de 1,1 GB.
- GPU recomendadas: no se especifican; el formato MLX está orientado a chips de Apple (M1, M2, M3, M4 y variantes Pro, Max y Ultra).
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no está pensado para GPUs NVIDIA o AMD, ya que MLX es específico de Apple.
- Opciones de despliegue: `mlx_lm.generate` y el ecosistema MLX (mlx-lm); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta versión.
- Latencia y throughput: 26,2 tokens por segundo en generación y 52,6 tokens por segundo en procesamiento de prompt, según el smoke test en hardware no especificado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo base LvW-Dictate-1.5B es la alternativa directa en precisión completa, pero no se han publicado datos comparativos de rendimiento entre ambas versiones.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| LvW-Dictate-1.5B-MLX-8bit | 1.078.285.824 | no disponible | Apache 2.0 | safetensors MLX 8-bit |
| LvW-Dictate-1.5B (base) | no disponible | no disponible | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- El repositorio no declara pipeline, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad para producción sin pruebas adicionales.
- No hay resultados de benchmarks publicados, por lo que no se puede verificar su calidad frente a alternativas.
- La cuantización a 8 bits puede introducir degradación en tareas sensibles a la precisión numérica, como matemáticas o generación de código, aunque no se han publicado mediciones al respecto.
- El modelo tiene cero descargas y cero likes, y fue creado en diciembre de 2026, lo que sugiere una adopción nula y ausencia de validación por parte de la comunidad.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no se documentan medidas de mitigación.
- La licencia Apache 2.0 permite uso comercial, pero al ser una cuantización de un modelo base del mismo autor, conviene verificar la licencia y las condiciones del modelo original antes de redistribuirlo.
- El formato MLX limita el despliegue a hardware Apple; no es portable a GPUs NVIDIA sin reconversión.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-MLX-8bit)
- [Modelo base LvW-Dictate-1.5B](https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B)
- [Repositorio lvw-calibrate](https://github.com/Gitguy268/lvw-calibrate)
