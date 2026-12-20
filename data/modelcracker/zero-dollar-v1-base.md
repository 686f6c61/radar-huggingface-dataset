# modelcracker/Zero-Dollar-V1-Base

## Resumen

Zero-Dollar-V1-Base es un modelo de lenguaje de tipo mixture-of-experts (MoE) publicado por modelcracker en diciembre de 2026, derivado de zai-org/GLM-4.5-Air-Base mediante un proceso de expansión de pesos sin entrenamiento adicional. Cuenta con 211.080.244.768 parámetros en el checkpoint y una arquitectura híbrida de atención local y global con expertos de dimensiones 4.096 x 1.408. Su contexto, su tokenizador y su código de carga presentan coincidencias estructurales con otros modelos públicos (DeepSeek-V4, Step-3.5-Flash, Xiaomi MiMo-V2.5-Base y GLM-4.5-Air-Base), según el informe técnico del propio autor.

Su relevancia no es tanto de rendimiento como de metodología: la ficha acompaña un informe de 18 páginas que analiza el origen de los componentes de InfiX-V1-Base y compara los resultados de Zero-Dollar-V1-Base frente a ese modelo en benchmarks de código. El autor declara 0 dólares de coste adicional de entrenamiento y ventajas de 7,93 puntos en HumanEval+ y 6,35 en MBPP+ en pruebas locales. Está publicado con licencia MIT, en inglés y chino, y con soporte de SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención local y global (familia glm4_moe, código personalizado) |
| Parametros totales | 211.080.244.768 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 643,1 GB) |
| Modelo base | zai-org/GLM-4.5-Air-Base |
| Descargas / likes | 45 / 0 |

## Arquitectura y entrenamiento

El modelo es un MoE derivado de GLM-4.5-Air-Base. Según la información del autor, cada experto contiene tres matrices con dimensiones 4.096 y 1.408, lo que da exactamente 17.301.504 parámetros por experto. La atención alterna capas locales y globales: las capas locales usan ocho cabezas key/value y las globales cuatro, con 192 dimensiones por cabeza en queries y keys y 128 en values. El informe indica que estas dimensiones coinciden con las de Xiaomi MiMo-V2.5-Base y que la lógica de selección entre atención local y global coincide con Step-3.5-Flash en las capas 0 a 40.

El proceso de creación descrito consiste en expandir el checkpoint base de GLM-4.5-Air-Base hasta 211B de parámetros sin entrenamiento adicional (0 dólares declarados). No se detalla la composición del dataset de entrenamiento original de GLM-4.5-Air-Base ni si hubo fases de RLHF o DPO. El informe del autor señala que el checkpoint no incluye plantilla de chat, pero que los pesos muestran patrones atípicos en los marcadores de tool calling y en las etiquetas think de razonamiento, lo que plantea la duda de si el modelo fue realmente entrenado solo como base.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y trazas de razonamiento: los pesos muestran filas del lm_head con longitudes anómalas para las etiquetas think, lo que sugiere capacidad para generar trazas de razonamiento.
- Tool calling y function calling: el tokenizador incluye marcadores de herramientas (por ejemplo, `|DSML|`) y el contenedor oficial registra parsers de herramientas inspirados en DeepSeek-V4.
- Razonamiento multi-paso y uso en agentes: inferido de los parsers de herramientas y razonamiento registrados en el código del modelo.
- Generación de código y matemáticas: el autor reporta resultados en HumanEval+ y MBPP+, aunque sin cifras absolutas publicadas.
- Capacidades multilingües limitadas a inglés y chino.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Evaluación de procedencia de checkpoints: el modelo y su informe sirven como caso de estudio para investigadores que quieren detectar reutilización de código y tokenizadores entre modelos públicos.
- Generación de código en pipelines de desarrollo: con soporte de tool calling y marcadores de herramientas, puede integrarse en flujos de autocompletado o revisión de código en inglés y chino.
- Asistentes conversacionales bilingües inglés-chino: adecuado para despliegues en SGLang con conversaciones en esos dos idiomas.
- Agentes con razonamiento multi-paso: los parsers de razonamiento y herramientas permiten construir agentes que alternan trazas de pensamiento y llamadas a funciones.
- Investigación sobre ataques de atribución y licencias: útil para estudiar cómo se detectan copias de tokenizadores y código de carga entre familias de modelos.
- Experimentación académica con MoE de gran escala: 211B de parámetros con licencia MIT permiten estudiar el comportamiento de expertos y atención híbrida sin restricciones comerciales.
- Benchmarking de métodos de expansión de pesos: sirve como referencia para comparar técnicas de expansión sin entrenamiento frente a modelos entrenados desde cero.

## Benchmarks y rendimiento

El autor reporta únicamente diferencias relativas frente a InfiX-V1-Base en pruebas locales:

| Benchmark | Diferencia de Zero-Dollar-V1-Base frente a InfiX-V1-Base |
|---|---|
| HumanEval+ | +7,93 puntos |
| MBPP+ | +6,35 puntos |

No se han publicado resultados absolutos de benchmarks (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 211B de parámetros, la inferencia en fp16 requeriría del orden de 420 GB de VRAM; en cuantizaciones de 4 bits, alrededor de 105-120 GB, aunque estos cálculos son estimaciones y no datos publicados.
- GPU recomendadas: no disponible. Por tamaño, el despliegue en precisión completa exigiría múltiples H100 o A100 de 80 GB.
- Cabe en GPU de consumo: no en configuraciones estándar de una sola GPU; requeriría cuantización agresiva y offloading, sin datos publicados que lo confirmen.
- Opciones de despliegue: SGLang (etiqueta oficial del modelo); no se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zero-Dollar-V1-Base | 211B (MoE) | no disponible | MIT | Derivado de GLM-4.5-Air-Base sin entrenamiento adicional |
| InfiX-V1-Base | no disponible | no disponible | no disponible | Modelo comparado en el informe; el autor reporta ~1 M USD de cómputo de entrenamiento |
| zai-org/GLM-4.5-Air-Base | no disponible | no disponible | no disponible | Modelo base del que deriva Zero-Dollar-V1-Base |
| Xiaomi MiMo-V2.5-Base | no disponible | no disponible | no disponible | Coincide en dimensiones de atención local según el informe |
| Step-3.5-Flash | no disponible | no disponible | no disponible | Coincide en lógica de atención local/global y código de carga |

## Limitaciones y advertencias

- El modelo se obtiene expandiendo pesos de GLM-4.5-Air-Base sin entrenamiento adicional; no hay evidencia publicada de que el rendimiento se mantenga tras la expansión más allá de las dos métricas relativas reportadas.
- El informe del autor cuestiona que InfiX-V1-Base sea realmente un modelo base sin ajuste de instrucciones; la misma duda podría aplicarse a la procedencia de los datos de entrenamiento del modelo base original.
- No hay plantilla de chat incluida en el checkpoint, lo que complica su uso directo en conversación sin configuración adicional.
- Soporte lingüístico limitado a inglés y chino.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos no documentados.
- La licencia MIT permite uso comercial, pero la procedencia de los pesos y del código reutilizado debe revisarse antes de un despliegue en producción.
- El repositorio ocupa 643,1 GB, lo que exige infraestructura de almacenamiento considerable.
- No se documentan cuantizaciones oficiales ni soporte de frameworks distintos de SGLang.

## Enlaces

- Hugging Face: https://huggingface.co/modelcracker/Zero-Dollar-V1-Base
- Informe técnico (PDF): https://huggingface.co/modelcracker/Zero-Dollar-V1-Base/blob/main/InfiX-V1-Base-Is-Not-a-Pretrained-Model.pdf
- Repositorio GitHub: https://github.com/modelcracker/Zero-Dollar-V1-Base
- README en chino: https://huggingface.co/modelcracker/Zero-Dollar-V1-Base/blob/main/README.zh-CN.md
- Paper de InfiX: https://arxiv.org/abs/2611.41324
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air-Base
- Model card de InfiX: https://huggingface.co/InfiX-ai/InfiX-V1-base
