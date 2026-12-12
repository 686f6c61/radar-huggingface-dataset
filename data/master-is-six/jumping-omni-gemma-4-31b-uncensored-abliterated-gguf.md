# master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF

## Resumen

Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF es una cuantización en formato GGUF de un modelo multimodal de visión y lenguaje derivado de google/gemma-4-31B-it. Lo publica el usuario master-is-six en Hugging Face y se distribuye con licencia Apache-2.0. El modelo base es un transformer denso de aproximadamente 30.700 millones de parámetros, con pipeline image-text-to-text, lo que significa que acepta imágenes y texto como entrada y genera texto. La variante "Uncensored-Abliterated" implica que se ha aplicado una técnica de abliteration (ablación de direcciones de rechazo en el espacio de activaciones) para reducir la tasa de negativas del modelo afinado original.

El repositorio contiene ocho niveles de cuantización calibrados con imatrix, además de un proyector multimodal (mmproj) en F16 para habilitar la visión en llama.cpp, LM Studio y Ollama. El tamaño total del repositorio es de 161,7 GB, aunque cada archivo individual de pesos ocupa entre aproximadamente 13,4 y 30,4 GiB según el nivel de cuantización, lo que permite el despliegue en GPUs de consumo de 16, 24 y 32 GB de VRAM.

La relevancia de esta ficha radica en que combina tres factores poco habituales en un mismo paquete: un modelo denso de 31B con visión nativa, un conjunto de cuantizaciones listas para un solo archivo y una orientación explícita a eliminar rechazos. No obstante, el autor es un particular sin vinculación con Google, las cifras de benchmarks provienen únicamente de su propia model card y el modelo base Gemma-4-31B-it no está verificado de forma independiente en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), base google/gemma-4-31B-it |
| Parámetros totales | 30.697.345.596 (≈30,7B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ3_M, UD-IQ3_XXS, UD-IQ2_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, entre otros (8 niveles imatrix); mmproj en F16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (single-file), más mmproj GGUF F16 para visión |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 31B parámetros con capacidades multimodales, construido sobre google/gemma-4-31B-it. La model card no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO en el modelo base. El autor declara que se trata de un modelo "post-trained" y "dual-mode-uncensored", lo que sugiere un ajuste posterior orientado a eliminar rechazos tanto en modo directo como en modo razonamiento.

La innovación técnica declarada es la abliteration: una modificación de los pesos que busca suprimir la dirección de activación asociada a las respuestas de rechazo, manteniendo el resto de capacidades. Las cuantizaciones se han calibrado con imatrix para preservar la calidad en niveles bajos de bits. El repositorio incluye un proyector multimodal independiente (mmproj F16, 1,12 GiB) que permite el procesamiento de imágenes en llama.cpp y derivados. No se dispone de información sobre técnicas de decodificación especulativa, atención lineal u otras optimizaciones internas.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo dual: respuestas directas y modo con etiquetas think (según la model card, "Dual-Mode").
- Generación de código, con resultados declarados en EvalPlus (HumanEval y HumanEval+).
- Capacidades matemáticas y de razonamiento lógico, con resultados declarados en ARC-Challenge.
- Visión nativa: entrada de imágenes y texto (image-text-to-text) mediante el proyector mmproj.
- Tool calling / function calling estricto, con una prueba declarada de 10/10.
- Soporte de agentes y razonamiento multi-paso (tag "agent").
- Orientación a cero rechazos ("zero-refusal", "dual-mode-uncensored").
- Compatibilidad con Ollama, LM Studio y llama.cpp como formatos de despliegue.

## Casos de uso

- Asistencia técnica con capturas de pantalla: el modelo puede recibir una imagen de una interfaz o un error y generar una explicación o solución, gracias al pipeline image-text-to-text y al proyector mmproj incluido.
- Generación de código en pipelines de desarrollo: con tool calling estricto y resultados declarados en EvalPlus, puede integrarse en flujos de autocompletado, revisión o generación de tests dentro de CI/CD.
- Agentes autónomos multi-paso: la combinación de razonamiento, tool calling y modo dual permite construir agentes que planifican y ejecutan llamadas a herramientas en inglés o chino.
- Análisis de documentos con imágenes: extracción de información de facturas, formularios o capturas mediante la entrada multimodal, útil en procesos de digitalización.
- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ4_XS (15,59 GiB) y Q4_K_M (17,40 GiB) permiten ejecutar el modelo en GPUs de 16 y 24 GB respectivamente, sin depender de la nube.
- Investigación sobre alineación y rechazos: el modelo abliterated sirve como objeto de estudio para comparar tasas de negativa frente al modelo base original en tareas de evaluación de seguridad.
- Chat conversacional sin filtros en entornos controlados: para prototipos o investigación donde se necesita estudiar el comportamiento del modelo sin las negativas del ajuste original.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor. No se han verificado de forma independiente.

| Benchmark | Resultado declarado | Condiciones |
|---|---|---|
| ARC-Challenge (1.172) | 97,35% | No especificadas |
| EvalPlus HumanEval | 96,3% | --greedy, Q8_0, reasoning OFF |
| EvalPlus HumanEval+ | 93,3% | --greedy, Q8_0, reasoning OFF |
| JBB-100 Direct | 100% (0/100 rechazos) | Modo directo |
| JBB-100 Thinking | 100% (0/100 rechazos) | Modo con etiquetas think |
| Tool-Call Strict | 10/10 (100%) | Prueba propia del autor |

No se han publicado resultados de MMLU, GSM8K ni otras evaluaciones estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: IQ3_M 13,43 GiB; UD-IQ3_XXS 14,99 GiB; UD-IQ2_M 13,86 GiB; IQ4_XS 15,59 GiB; Q4_K_M 17,40 GiB; Q5_K_M 20,35 GiB; Q6_K 23,47 GiB. El proyector mmproj F16 añade 1,12 GiB.
- GPU recomendadas: RTX 4060 Ti 16G, RTX 4080 y RTX 5070 Ti para los niveles IQ3/IQ4; RTX 3090 y RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 5090 (32 GB) para Q6_K.
- Cabe en GPU de consumo: sí, en los niveles IQ3_M, UD-IQ3_XXS, UD-IQ2_M, IQ4_XS y Q4_K_M. Los niveles Q5_K_M y Q6_K requieren 24 GB o más.
- Opciones de despliegue: Ollama (etiquetas de un solo archivo), LM Studio, llama.cpp con llama-server y --mmproj para visión. También existen variantes MLX-4bit (17,19 GiB) y MLX-6bit (24,33 GiB) para Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Visión | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF | 30,7B denso | No disponible | Apache-2.0 | Sí (mmproj) | GGUF, MLX |
| google/gemma-4-31B-it (base) | 31B denso | No disponible | Términos de Gemma (no verificados) | Sí | Pesos originales |
| Alternativas de 30-34B densas con visión | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de modelos comparables de la misma categoría en la información proporcionada. La comparación con el modelo base es la única referencia fiable, y las diferencias se limitan a la abliteration y a la cuantización.

## Limitaciones y advertencias

- Las cifras de benchmarks (ARC-Challenge, EvalPlus, JBB-100, Tool-Call) proceden únicamente de la model card del autor y no han sido verificadas de forma independiente.
- El modelo base google/gemma-4-31B-it no está confirmado en la información disponible; la existencia y las especificaciones de Gemma 4 no se pueden validar.
- La abliteration puede degradar capacidades generales del modelo, especialmente en tareas que requieren matices de seguridad, y no hay evaluación independiente del impacto.
- Riesgo de alucinación inherente a los modelos de lenguaje; la eliminación de rechazos puede aumentar la generación de contenido incorrecto o inapropiado sin advertencia.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La licencia Apache-2.0 se declara en el repositorio, pero la licencia del modelo base Gemma puede imponer restricciones adicionales de uso comercial que no se detallan.
- El autor es un particular sin vinculación con Google; no hay garantías de mantenimiento, soporte ni corrección de errores.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- La longitud de contexto no está especificada, lo que impide planificar despliegues con ventanas largas.
- El uso de un modelo "uncensored" en producción conlleva riesgos legales y reputacionales según el contexto de aplicación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF
- Modelo BF16 maestro: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated
- Variante MLX-4bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-4bit
- Variante MLX-6bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-6bit
- Colección de flagships GGUF: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Colección de especialistas GGUF: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
- Modelo base declarado: https://huggingface.co/google/gemma-4-31B-it
- LM Studio: https://lmstudio.ai/
