# Beer-Gut-Boomer/Qwen3-1.7B-Pascal-sm61-GGUF

## Resumen

Qwen3-1.7B-Pascal-sm61-GGUF es una recuantización del modelo Qwen/Qwen3-1.7B publicada por el usuario Beer-Gut-Boomer bajo el sello de su pipeline "Pascal Factory". El modelo no añade capacidades nuevas al original: su propósito es ofrecer pesos GGUF compatibles con los núcleos CUDA específicos de las GPU NVIDIA Pascal de arquitectura `sm_61` (serie GTX 10, por ejemplo la GTX 1080 Ti), utilizando el conjunto de instrucciones DP4A y evitando formatos que dichas tarjetas no pueden ejecutar de forma eficiente, como `BF16`, `F16`, `IQ*`, `Q3_K`, `Q5_K` o tensores en `F64`.

El modelo base tiene 2.031.739.904 parámetros (aproximadamente 1,7 mil millones) y pertenece a la familia Qwen3, con capacidades conversacionales y modo de razonamiento con etiquetas think. Esta recuantización se distribuye en tres ficheros GGUF v3 (Q4_K_M, Q6_K y Q8_0) con un tamaño total de repositorio de 5,1 GB. Es relevante ahora porque amplía el acceso a modelos de la familia Qwen3 a hardware Pascal que ha quedado fuera del soporte de cuantizaciones recientes, aunque se trata de una versión de pruebas sin necesidades de datos de usuario, creada en diciembre de 2026 y con cero descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (identificador `qwen3` en GGUF), recuantizada para CUDA `sm_61` |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no consta que sea MoE en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (Q4_K/Q4_1 con matrices `imatrix`), Q6_K, Q8_0; normas y routers en F32; sin BF16, F16, IQ*, Q3_K, Q5_K ni F64 en disco |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3, con ficheros separados Q4_K_M, Q6_K y Q8_0 e informe `.audit.json` |

## Arquitectura y entrenamiento

El modelo es una recuantización del Qwen/Qwen3-1.7B original, un transformer de la familia Qwen3 con 2.031.739.904 parámetros. La model card no documenta el entrenamiento original del modelo base (tokens, composición del dataset, RLHF o DPO) ni la arquitectura detallada del backbone. En GGUF se identifica con la arquitectura `qwen3` y contiene 311 tensores por fichero (`n=311`).

El aporte técnico específico de este repositorio es el pipeline "Pascal Factory" de recuantización. Todos los ficheros corresponden al "Tier-2 · FP64 I-Matrix -> Pascal Requant": se calibra una matriz de importancia (`imatrix`) acumulada en FP64 sobre los pesos de alta precisión y después se realiza una recuantización en una sola pasada a formatos compatibles con `sm_61` (DP4A), sin uso de LoRA ni DoRA. No se han ejecutado adaptadores de ajuste, ni poda REAP (tier 4), ni ninguna otra optimización de tiers superiores. La nomenclatura `Q4_K_M` se mantiene para que Hugging Face Hub, Ollama y llama.cpp detecten automáticamente la variante de 4 bits, aunque los tensores en disco son Q4_K/Q4_1/Q6_K/Q8_0 y normas en F32, sin Q5_K.

## Capacidades

- Generación de texto conversacional, herencia directa de Qwen3-1.7B.
- Modo de razonamiento con etiquetas think (según la descripción de la familia Qwen3 citada en la model card como "conversational").
- Razonamiento y matemáticas: la model card menciona la intención de evaluar GSM8K, aunque no aporta resultados.
- Capacidad multilingüe: no disponible en la información proporcionada (los idiomas del repositorio figuran como no disponibles).
- Function calling y uso de agentes: no confirmado explícitamente en la model card de este repositorio; procede de las capacidades del modelo base Qwen3-1.7B.
- Ejecución optimizada en GPU NVIDIA Pascal `sm_61` con instrucciones DP4A sobre CUDA.
- Compatibilidad con endpoints y herramientas que consumen GGUF (llama.cpp, Ollama, entre otras).

## Casos de uso

- Inferencia local en GPU Pascal: desplegar Qwen3-1.7B en tarjetas GTX 10 (sm_61) que no admiten cuantizaciones modernas con BF16 o formatos IQ, usando el fichero Q4_K_M de 1,19 GiB para caber en VRAM limitada.
- Prototipos de chat conversacional multilingüe en estaciones de trabajo con GPU antiguas: el modelo mantiene el comportamiento del Qwen3-1.7B original y sirve como asistente local sin depender de la nube.
- Chatbots integrados en herramientas de desarrollo para consultas de código y explicación técnica: al ser una recuantización es la familia Qwen3-1.7B la que determina las capacidades de programación, y el formato GGUF permite integrarse en IDE o CLI con llama.cpp.
- Experimentación e investigación sobre cuantización en hardware legado: este repositorio permite medir el impacto de la recuantización FP64 imatrix → Pascal requant frente a los cuantizados estándar del modelo base, ejecutando GSM8K, ARC-C, MMLU-Pro o HumanEval en las mismas tarjetas.
- Despliegue en entornos de laboratorio sin acceso a GPU modernas: el fichero Q8_0 (2,02 GiB) ofrece mayor fidelidad numérica cuando hay margen de VRAM; el Q6_K (1,56 GiB) equilibra tamaño y precisión.
- Comparativa de pipelines de recuantización: los ficheros Q4_K_M, Q6_K y Q8_0 con SHA-256 y auditoría `issues=0` permiten reproducir pruebas de calidad entre cuantizaciones y validar la promesa de compatibilidad `sm_61` del pipeline Pascal Factory.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se ha ejecutado la batería completa `N=200` sobre estos pesos y que el lanzamiento se adelanta para que la comunidad Pascal `sm_61` ejecute y comparta resultados de GSM8K, ARC-C, MMLU-Pro y HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3–1,6 GB para Q4_K_M (1,19 GiB en disco), 1,7–2,1 GB para Q6_K (1,56 GiB) y 2,2–2,5 GB para Q8_0 (2,02 GiB), añadiendo margen para la caché KV según contexto, que no está documentado.
- GPU soportadas: tarjetas NVIDIA Pascal `sm_61` (serie GeForce GTX 10 y equivalentes Tesla P4/P40/P100 no verificados) gracias a las instrucciones DP4A; el modelo también es susceptible de ejecutarse en GPU más modernas mediante llama.cpp, aunque la optimización está pensada para Pascal.
- Cabe en GPU de consumo: sí, en cualquier GTX 1060 6 GB o superior de la serie 10, y por tamaño en la mayoría de tarjetas con 3 GB o más.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier servidor compatible con GGUF que detecte los ficheros por nombre; la nomenclatura Q4_K_M se eligió para la detección automática en Hub, Ollama y llama.cpp.
- Latencia y throughput: no disponible.
- Verificación de integridad: `sha256sum -c SHA256SUMS.txt` sobre los tres ficheros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Pascal-sm61-GGUF (este) | 2.031.739.904 | no disponible | Sin benchmarks (`N=200` pendiente) | Apache-2.0 | GGUF Q4_K_M/Q6_K/Q8_0 para sm_61 |
| Qwen/Qwen3-1.7B (base) | 2.031.739.904 aproximadamente | no disponible en la información proporcionada | no disponible en la información proporcionada | Apache-2.0 | Pesos originales en el Hub de Qwen |
| Otras cuantizaciones estándar de Qwen3-1.7B | Mismo tamaño | no disponible | no disponible | Apache-2.0 | GGUF y otros formatos en el Hub; no verificadas para sm_61 |

## Limitaciones y advertencias

- Ausencia de benchmarks: la model card advierte de que no se ha ejecutado la batería `N=200` sobre estos pesos; no hay números de GSM8K, ARC-C, MMLU-Pro ni HumanEval que respalden la calidad de la recuantización.
- Lanzamiento comunitario prematuro: se describe como "Community Testing Release", con cero descargas y cero likes en el momento de la ficha; no existe un historial de validación por terceros.
- Riesgo de alucinación heredado del modelo base Qwen3-1.7B, del que no se documenta en esta ficha ninguna evaluación de fidelidad.
- Idiomas soportados no disponibles en el repositorio; la model card no confirma oficialmente la lista de lenguas dentro de este formato GGUF.
- Longitud de contexto no documentada: el pipeline no incluye ningún valor explícito y no se puede asumir que se preserve exactamente la del modelo original sin comprobarlo en `llama.cpp`.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-1.7B y de cualquier componente derivado.
- Compatibilidad limitada: el objetivo declarado es `sm_61`, por lo que el rendimiento en otras arquitecturas CUDA no está optimizado y se desconoce su comportamiento en ROCm, Apple Silicon o CPU.
- Integridad verificable: los ficheros incluyen prefijos SHA-256 y un `.audit.json` con `issues=0`; es recomendable comprobar `SHA256SUMS.txt` antes de usarlos en producción.
- El autor del pipeline no es el autor del modelo base; conviene revisar el repositorio de Pascal Factory y el informe de auditoría antes de un despliegue crítico.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3-1.7B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Colección Pascal Factory: https://huggingface.co/Beer-Gut-Boomer/pascal-sm-61-tuned-llm-and-engine-suite-6b201cb3437f5c528d392120
- Guía visual de arquitectura `sm_61`: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Informe de auditoría: `.audit.json` dentro del repositorio
- Checksums: `SHA256SUMS.txt` dentro del repositorio
