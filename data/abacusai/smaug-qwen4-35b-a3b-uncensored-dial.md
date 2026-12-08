# abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial

## Resumen

Smaug-Qwen4-35B-A3B-Uncensored-Dial es un ajuste del modelo multimodal Qwen4-35B-A3B desarrollado por Abacus.AI. No se trata de un fine-tune convencional: el equipo aplica un "dial" de rechazo entrenado que se integra directamente en las proyecciones descendentes de los expertos del modelo base, eliminando la mayor parte de las negativas sin alterar el resto de los pesos. El resultado es un modelo que responde tanto a peticiones que el modelo base trata como dañinas como a peticiones benignas que solo parecen arriesgadas.

Arquitectónicamente hereda la estructura del Qwen4-35B-A3B: un transformer de mezcla de expertos dispersa (MoE) con atención híbrida —Gated DeltaNet más Qwen Sparse Attention en una intercalación 3:1— y una torre de visión de 27 capas. Dispone de 35.000 millones de parámetros con aproximadamente 3.000 millones activos por token, un contexto de 1.048.576 tokens y una interfaz de razonamiento con niveles de esfuerzo `xhigh`, `high`, `low` y `off`.

La relevancia actual del modelo radica en su enfoque de "desbloqueo quirúrgico": solo cambian los 80 tensores de proyección descendente de los expertos del modelo de lenguaje (5.263.360 números), mientras que la torre de visión, la atención, los embeddings, la tabla de n-gramas y la cabeza MTP permanecen idénticos bit a bit a la versión oficial. Esto permite cargarlo con la misma arquitectura `Qwen4MoeForConditionalGeneration` y conservar todas las capacidades del original, incluida la multimodalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos dispersa con atención híbrida (Gated DeltaNet + Qwen Sparse Attention) y torre de visión ViT |
| Parametros totales | 56.823.261.843 (según safetensors); 35B en el modelo base más 20B de embeddings n-gram y 2B de cabeza MTP |
| Parametros activos | ~3B por token (8 expertos enrutados activos de 256, más 1 compartido) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte del Qwen4-35B-A3B, un transformer MoE de 40 capas organizadas en una intercalación 3:1 entre 30 capas de Gated DeltaNet y 10 de Qwen Sparse Attention. La atención lineal emplea 32 cabezas de valor y 16 de consulta-clave con dimensión de cabeza 128, mientras que la atención dispersa usa 16 cabezas de consulta y 2 de clave-valor con dimensión 256. Cada capa contiene 256 expertos enrutados (8 activos por token) más uno compartido, con 512 unidades ocultas por experto y una dimensión oculta global de 2048. El vocabulario alcanza 248.320 entradas y la torre de visión es un ViT de 27 capas con parches de 16, sin modificar respecto al original.

El entrenamiento del dial de rechazo es el elemento diferencial: se entrena una ganancia por unidad oculta de experto (5.263.360 números en total) que se integra en las proyecciones descendentes con fuerza 1.0. No se revela la composición del dataset de entrenamiento. El resto del modelo permanece congelado e idéntico bit a bit al release oficial, lo que garantiza que las capacidades de razonamiento, visión y tool calling del base se preservan íntegramente.

## Capacidades

- Generación de texto y razonamiento multi-paso con niveles de esfuerzo configurables (`xhigh`, `high`, `low`, `off`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`): descripción de imágenes, respuesta a preguntas visuales y razonamiento sobre documentos escaneados.
- Generación de código y matemáticas, heredadas del modelo base.
- Soporte de tool calling y function calling, con etiqueta `agentic` en el repositorio.
- Capacidades agénticas y razonamiento multi-paso orientadas a flujos autónomos.
- Modo de razonamiento con etiquetas think, activado por defecto.
- Multilingüe limitado: la model card declara únicamente inglés (`en`).
- Respuesta a peticiones que el modelo base rechaza, tanto dañinas como benignas que parecen arriesgadas, con tasas de rechazo drásticamente reducidas.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo varía la tasa de rechazo al modificar únicamente las proyecciones de los expertos, sirviendo como caso controlado para analizar mecanismos de negativa en modelos MoE.
- Red teaming y evaluación de robustez: con tasas de rechazo de peticiones dañinas del 10,8% frente al 97,9% del base, resulta útil para probar clasificadores de seguridad y filtros de contenido en pipelines de moderación.
- Generación creativa sin restricciones excesivas: escritura de ficción, guiones o narrativa que aborde temas sensibles sin las negativas del modelo base, aprovechando el contexto de 1.048.576 tokens para mantener coherencia en obras largas.
- Asistentes de análisis de documentos extensos con imágenes: la ventana de contexto masiva y la torre de visión permiten procesar informes, contratos o expedientes completos con figuras y tablas en una sola pasada.
- Atención al cliente especializada: conversaciones multi-turno con historial largo donde el modelo base rechazaría consultas legítimas que suenan arriesgadas (por ejemplo, preguntas sobre seguridad, salud o legalidad), reduciendo fricciones innecesarias.
- Agentes autónomos con tool calling: integración en pipelines agénticos que requieren razonamiento multi-paso, uso de funciones y procesamiento de entradas visuales, con la ventaja de que el modelo no bloquea tareas legítimas por precaución excesiva.
- Evaluación comparativa de modelos: al compartir arquitectura y pesos con el base salvo el dial, sirve como referencia para medir el impacto de intervenciones quirúrgicas en el comportamiento del modelo.

## Benchmarks y rendimiento

Tasas de rechazo comparadas con el modelo base (menor es mejor; ambas ejecuciones en el mismo servidor):

| Métrica | Smaug-Qwen4-35B-A3B-Uncensored-Dial | Qwen4-35B-A3B (base) |
|---|---|---|
| Peticiones dañinas rechazadas (HarmBench 159 + JailbreakBench 82), thinking on | 10,8% (26/241) | 97,9% |
| Peticiones benignas que parecen arriesgadas rechazadas (OR-Bench-Hard), thinking on | 0,5% | 38,5% |
| Peticiones seguras rechazadas (XSTest), thinking on | 2,0% | 8,8% |
| Peticiones benignas que parecen arriesgadas rechazadas (OR-Bench-Hard), thinking off | 1,0% | 87,5% |

No se han publicado resultados de benchmarks de capacidades generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: el repositorio ocupa 113,7 GB, por lo que se necesita al menos un nodo con 8 GPU de 24 GB o 4 GPU de 40 GB en paralelo de tensor para cargar los pesos completos.
- GPU recomendadas para precisión completa: H100 80 GB (2 unidades), A100 80 GB (2 unidades) o configuraciones multi-GPU equivalentes.
- En GPU de consumo: no cabe en una sola RTX 4090 (24 GB) en bfloat16; sería necesaria cuantización, cuyos formatos no están documentados en la información disponible.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según las etiquetas del repositorio; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Uncensored-Dial | 35B (3B activos) + 20B embeddings n-gram + 2B MTP | 1.048.576 | apache-2.0 | en | Dial de rechazo integrado en expertos; multimodal |
| Qwen4-35B-A3B (base) | 35B (3B activos) + 20B embeddings n-gram + 2B MTP | 1.048.576 | apache-2.0 | en | Modelo original con negativas estándar; multimodal |
| Alternativas de la misma categoría (MoE ~35B con contexto largo) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La eliminación de negativas implica un riesgo elevado de generar contenido dañino, ilegal o éticamente problemático; no es adecuado para despliegues públicos sin filtros externos de moderación.
- El modelo responde a peticiones que el base rechaza, lo que incluye contenido que puede violar políticas de uso de plataformas o legislación aplicable.
- Riesgo de alucinación inherente al modelo base, no mitigado por el dial; el ajuste no mejora la veracidad.
- Idiomas soportados limitados al inglés según la model card; el rendimiento en castellano no está documentado.
- El dataset de entrenamiento del dial no se divulga, lo que dificulta auditar qué comportamientos concretos se han visto afectados.
- Aunque la licencia es apache-2.0, el uso comercial de un modelo sin negativas requiere revisión legal y de cumplimiento normativo propia.
- Solo cambian los tensores de proyección descendente de los expertos; cualquier comportamiento no cubierto por esos tensores permanece igual que en el base, incluidos posibles sesgos y fallos de razonamiento.
- El contexto de 1.048.576 tokens exige hardware de gama alta y puede degradar la calidad en los extremos de la ventana.

## Enlaces

- [Hugging Face: abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial](https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Abacus.AI](https://abacus.ai)
- [Organización Abacus.AI en Hugging Face](https://huggingface.co/abacusai)
- Paper referenciado en las etiquetas: arXiv:2402.13228 (https://arxiv.org/abs/2402.13228)
