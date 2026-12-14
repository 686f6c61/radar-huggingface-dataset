# big-ed/SkazkaLLM

## Resumen

SkazkaLLM es un experimento de investigación independiente de Eduard Golfeld (publicado bajo el identificador big-ed) centrado en adaptación de dominio y destilación con datos sintéticos para generación de cuentos populares rusos. No es un modelo único, sino un estudio comparativo sobre dos tamaños de Qwen3 Base (0,6B y 4B) evaluados en tres etapas: base original, preentrenamiento continuo (CPT) y CPT seguido de ajuste supervisado (SFT).

El trabajo examina cómo el CPT, el SFT y la capacidad del modelo afectan a una tarea creativa estrecha. El corpus original constaba de 575 variantes de cuentos populares rusos atribuidas a la colección de Afanasyev, a partir de las cuales se generaron 9.797 cuentos sintéticos mediante DeepSeek vía OpenRouter, con filtrado de calidad asistido por Qwen y DeepSeek. Tras filtrar y comprobar longitudes quedaron 8.860 ejemplos de entrenamiento, 382 de validación y 429 de test.

Es relevante ahora como caso documentado de adaptación de dominio con presupuesto muy reducido (dos GPU A40, coste de generación sintética de 30,05 dólares y costes de entrenamiento SFT de aproximadamente 1,69 y 7,03 dólares) y como ejemplo de evaluación honesta de limitaciones. El autor advierte explícitamente de que es una publicación experimental, no un generador de historias listo para producción ni un artículo revisado por pares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3 Base) |
| Parametros totales | 0,6B y 4B (dos variantes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento y evaluación en BF16) |
| Idiomas soportados | Ruso (dominio principal); multilingüe heredado de Qwen3, no documentado |
| Licencia | no disponible (modelos base Qwen3 bajo Apache-2.0; licencia del modelo ajustado pendiente de revisión de procedencia) |
| Formato de pesos | safetensors (según tags del repositorio); pesos no distribuidos en esta instantánea |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base y Qwen3-4B-Base, ambos transformers decoder-only con licencia Apache-2.0 upstream. Sobre ellos se aplica un CPT de tres épocas y posteriormente un SFT de dos épocas con batch efectivo de 16 y 1.108 pasos de optimizador, usando pérdida solo sobre tokens del asistente. El entrenamiento se realizó en dos NVIDIA A40 con precisión mixta BF16, AdamW y paralelismo DDP para el 0,6B y FSDP con sharding completo para el 4B. La selección de checkpoints se hizo por pérdida de validación.

Los datos sintéticos se generaron con DeepSeek a través de OpenRouter y se filtraron por calidad con Qwen y DeepSeek; el profesor también juzgó un subconjunto de sus propias salidas, lo que introduce sesgo potencial. El conjunto SFT contiene 15.018.840 tokens de entrada, de los cuales 13.621.749 son tokens supervisados. Los splits sintéticos están agrupados por URL de origen, pero sus fuentes proceden del corpus de entrenamiento del CPT. No se entrenaron controles solo-SFT, por lo que no está establecida la contribución causal aislada del CPT a la calidad final tras SFT.

## Capacidades

- Generación de texto creativo en ruso, orientada a cuentos populares y folclore.
- Generación condicionada por instrucciones (chat format) tras la etapa SFT.
- Estilo narrativo de cuento popular reforzado cualitativamente tras el SFT.
- Capacidades generales heredadas de Qwen3 Base (razonamiento, código, matemáticas), no evaluadas en este estudio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el estudio se centra en ruso.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.
- Visión o audio: no disponible.

## Casos de uso

- Generación de cuentos populares rusos para editoriales o proyectos culturales: el modelo ajustado produce estilo folclórico tras SFT, con cumplimiento de longitud razonable (8 de 10 prompts en rango 400-700 tokens para el 0,6B cpt-sft y 5 de 10 para el 4B cpt-sft).
- Investigación sobre adaptación de dominio con presupuesto reducido: sirve como referencia reproducible para comparar CPT frente a SFT en tareas creativas estrechas, con scripts y configuraciones incluidos.
- Estudio de destilación con datos sintéticos: documenta un pipeline completo de generación con profesor (DeepSeek), filtrado y ajuste, útil para diseñar experimentos similares.
- Prototipado educativo de fine-tuning: el coste de entrenamiento SFT registrado (1,69 y 7,03 dólares en dos A40) lo hace accesible para laboratorios con recursos limitados.
- Evaluación de olvido de dominio: el estudio muestra que el 4B cpt-sft empeora la perplejidad en texto original (de 5,49 a 5,89) mientras mejora en sintético (de 5,79 a 3,03), útil como caso de análisis de compromisos.
- Generación de variantes temáticas: el benchmark incluye cinco prompts de temática tecnológica, aunque el autor advierte de que la consistencia argumental y el seguimiento de instrucciones siguen siendo poco fiables en esas peticiones inusuales.
- Base para futuros controles solo-SFT: el autor identifica explícitamente esta línea de trabajo como pendiente, por lo que el modelo puede servir de punto de partida para completar el diseño experimental.

## Benchmarks y rendimiento

Evaluación de pérdida de siguiente token ponderada por tokens sobre 42.097 tokens de texto original y 658.644 tokens supervisados de test sintético. La perplejidad es exp(loss); comparar dentro de un mismo conjunto, no entre conjuntos.

| Modelo | Loss test original | PPL original | Loss test sintético | PPL sintético |
|---|---:|---:|---:|---:|
| 0,6B base | 2,5082 | 12,28 | 2,5736 | 13,11 |
| 0,6B cpt | 2,1774 | 8,82 | 2,3520 | 10,51 |
| 0,6B cpt-sft | 2,1582 | 8,66 | 1,4557 | 4,29 |
| 4B base | 1,9304 | 6,89 | 1,8036 | 6,07 |
| 4B cpt | 1,7038 | 5,49 | 1,7559 | 5,79 |
| 4B cpt-sft | 1,7727 | 5,89 | 1,1094 | 3,03 |

Benchmark de generación con diez prompts idénticos por modelo, BF16, semilla 42, temperatura 0,7, top-p 0,9, top-k 20, penalización de repetición 1,1 y tope de 2.500 tokens.

| Modelo | Longitud 400-700 / 10 | EOS / 10 | Contiene CJK / 10 | Tokens/s medio |
|---|---:|---:|---:|---:|
| 0,6B base | 1 | 10 | 6 | 44,59 |
| 0,6B cpt | 1 | 9 | 5 | 43,53 |
| 0,6B cpt-sft | 8 | 9 | 0 | 45,52 |
| 4B base | 1 | 9 | 0 | 32,25 |
| 4B cpt | 2 | 7 | 0 | 32,56 |
| 4B cpt-sft | 5 | 9 | 0 | 32,93 |

El autor advierte de que la longitud basada en espacios no es fiable para texto chino, que la aparición de EOS no demuestra completitud narrativa y que el throughput es de una sola petición en una A40, no un benchmark de producción. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente en la model card; por tamaño, el 0,6B en BF16 requiere aproximadamente 1,2 GB de pesos y el 4B aproximadamente 8 GB, sin contar caché KV ni overhead del runtime.
- GPU utilizadas en entrenamiento: dos NVIDIA A40, BF16, DDP para 0,6B y FSDP completo para 4B.
- GPU recomendadas para inferencia: no especificadas por el autor; por tamaño, el 0,6B cabe en cualquier GPU consumer moderna y el 4B en GPUs consumer con 8-12 GB o más.
- Cabe en GPU consumer: sí, ambos tamaños, aunque el autor no publica requisitos de despliegue.
- Opciones de despliegue: no documentadas en la model card; los scripts de generación y evaluación esperan la estructura de directorios de sus configuraciones.
- Latencia y throughput: medidos en una A40 con una sola petición; 44,59-45,52 tokens/s para el 0,6B y 32,25-32,93 tokens/s para el 4B según la etapa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SkazkaLLM 0,6B cpt-sft | 0,6B | no disponible | PPL sintético 4,29; PPL original 8,66 | no disponible | pesos no distribuidos en esta instantánea |
| SkazkaLLM 4B cpt-sft | 4B | no disponible | PPL sintético 3,03; PPL original 5,89 | no disponible | pesos no distribuidos en esta instantánea |
| Qwen3-0.6B-Base | 0,6B | no disponible | PPL sintético 13,11; PPL original 12,28 | Apache-2.0 | público en Hugging Face |
| Qwen3-4B-Base | 4B | no disponible | PPL sintético 6,07; PPL original 6,89 | Apache-2.0 | público en Hugging Face |

La comparativa se limita a los modelos base de los que derivan las variantes ajustadas, porque no se han documentado otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una publicación experimental, no un generador de historias listo para producción ni un artículo revisado por pares.
- Los controles solo-SFT no se han entrenado, por lo que no está establecida la contribución causal aislada del CPT a la calidad final tras SFT.
- El profesor (DeepSeek) juzgó un subconjunto de sus propias salidas durante el filtrado, introduciendo sesgo potencial.
- Los splits sintéticos están agrupados por URL de origen, pero sus fuentes proceden del corpus de entrenamiento del CPT.
- En el 4B cpt-sft la perplejidad en texto original empeora respecto al CPT (de 5,49 a 5,89); el autor lo califica como evidencia limitada de dominio, no como evaluación general de olvido.
- La consistencia argumental y el seguimiento de instrucciones siguen siendo poco fiables, especialmente en peticiones inusuales de temática tecnológica.
- El benchmark de generación es exploratorio: diez prompts, una sola semilla y sin valoraciones literarias ciegas independientes ni auditoría de memorización.
- Una perplejidad menor no establece por sí sola mejor calidad creativa.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados explícitamente; el sesgo del profesor en el filtrado es el único indicado.
- Restricciones de licencia: la licencia del modelo ajustado no está disponible; el autor indica que la publicación pública de pesos está pendiente de revisión de procedencia y que no debe interpretarse la licencia upstream como autorización de todo el material derivado.
- Derechos de los textos originales: proceden de Wikisource en ruso, basados en una edición de 1984-1985, y los derechos sobre contribuciones editoriales no se han verificado por completo.
- Los términos de la API de DeepSeek permiten destilación sujeta a la legislación aplicable y a sus términos, pero deben comprobarse también los términos específicos del proveedor y de intermediarios.
- Reproducibilidad parcial: no se distribuyen textos fuente, datasets sintéticos, historias generadas en bruto ni pesos entrenados; el código de ingesta y filtrado de datos no está incluido en esta instantánea.
- El throughput medido corresponde a una sola petición en una A40 y no es un benchmark de producción.

## Enlaces

- Hugging Face: https://huggingface.co/big-ed/SkazkaLLM
- Modelo base 0,6B: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Modelo base 4B: https://huggingface.co/Qwen/Qwen3-4B-Base
- OpenRouter (proveedor de generación sintética): no disponible como enlace en la información proporcionada
- Repositorio de código, paper o demo adicionales: no disponible en la información proporcionada
