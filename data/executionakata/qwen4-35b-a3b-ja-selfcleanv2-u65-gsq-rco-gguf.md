# executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF

## Resumen
Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF es un conjunto de cuantizaciones GGUF en precisión mixta de un modelo MoE base, Qwen/Qwen4-35B-A3B, publicado por el usuario executionakata. El modelo no es un entrenamiento nuevo: se construye sobre las cuantizaciones no uniformes GSQ-RCO de ISTA-DASLab y aplica un LoRA japonés propio (Self Clean v2, r=16, alpha=32, 1 epoch, 100 % Apache-2.0) a una escala de 0,65, integrando además una matriz de salida condicionada (`output.weight` en Q6_K) construida con un sondeo Paired Loop-Invariant de AUROC 0,999982.

El objetivo es resolver un problema muy concreto: obtener un modelo de 35B totales con aproximadamente 3B activos (A3B) que sea competente en japonés y en código, sin derivas hacia contenido en chino y sin bucles de razonamiento en contextos largos. Con ese fin se ofrecen dos perfiles (`Coding` y `Novel`) por cada una de las ocho cuantizaciones, con 53.510 filas anuladas estrictamente en el perfil `Coding` y 134.316 filas con cierre de salidas permisivas en `Novel`.

Es relevante ahora porque demuestra una combinación poco frecuente de técnicas de cuantización de precisión mixta (GSQ-RCO con protección `Q8Dense` en las proyecciones de atención y Gated DeltaNet), ajuste LoRA por subida de escala y una recalibración condicional de la cabeza de salida para suprimir una fuga de idioma determinada. La licencia Apache-2.0 del repositorio lo hace directamente reutilizable en producción, con la salvedad de que requiere la tabla N-gram (PLE) del modelo base para funcionar.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes Gated DeltaNet (según la model card: capas de atención y Gated DeltaNet); número de capas no disponible |
| Parámetros totales | Unos 35B (según la denominación del modelo) |
| Parámetros activos | Unos 3B (denominación A3B); no disponible el detalle de expertos ni de top-k |
| Longitud de contexto | No disponible en la model card; se mencionan pruebas con más de 26K tokens en auditoría de código largo |
| Tipos de cuantización | Q4_K_S, Q3_K_XL, Q3_K, IQ3_S, IQ3_XXS, Q3_K_XXS, Q2_K_XL, IQ2_S (8 variantes, con 2 perfiles cada una: Coding y Novel) |
| Idiomas soportados | Japonés y inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivos auxiliares opcionales: tabla N-gram PLE en GGUF y `mmproj` en BF16) |

Otros datos: el repositorio ocupa 266,3 GB en total y solo contiene el primer fragmento de cada cuantización; la contraseña de precisión mixta protege las 130 proyecciones de atención y Gated DeltaNet (100 tensores combinados) como BF16 (20) + Q8_0 (80). Tamaño del primer fragmento por cuantización: de 14,06 GB (IQ2_S) a 20,92 GB (Q4_K_S). Tabla N-gram PLE requerida: 40,96 GB en BF16 (recomendada) o 21,76 GB en Q8_0. `mmproj` para visión: 0,90 GB.

## Arquitectura y entrenamiento
La arquitectura sigue el diseño Qwen4-35B-A3B, un modelo MoE disperso con unos 35B parámetros totales y unos 3B activos, que integra bloques de atención junto con módulos Gated DeltaNet y mantiene la disposición de 911 tensores del modelo original. En esta versión, las cuantizaciones no uniformes GSQ-RCO de ISTA-DASLab se han elevado a `Q8Dense` en las proyecciones críticas de atención y Gated DeltaNet, y la cabeza de salida se ha pasado de Q5_K a Q6_K en las variantes más agresivas. La tabla N-gram (PLE) no se embebe en estos GGUF y se carga aparte, lo que permite cambiarla sin recuantizar el modelo.

Sobre el entrenamiento, la información disponible indica únicamente que se ha aplicado un LoRA en japonés denominado `Self Clean v2` (r=16, alpha=32, 1 epoch, 100 % Apache-2.0) mediante el kit Qwen4-35B-A3B-ja-kit v0.6.0, con un factor de escala de 0,65. El número de tokens de entrenamiento, la composición del dataset, los datos del preentrenamiento original y el uso de RLHF o DPO no están disponibles. La innovación técnica principal es la recalibración condicional de la matriz de salida: se anulan estrictamente 53.510 filas (frente a la política de sufijos de `Novel`, con 134.316 filas) y se atenúan 92.205 filas de prosa inglesa en `Coding`, o se mantienen 60.494 filas de japonés, abreviaturas y tokens especiales en `Novel`. La model card cita un AUROC de 0,999982 en el sondeo Paired Loop-Invariant empleado para identificar las filas a modificar.

## Capacidades
- Generación de texto en japonés e inglés, con énfasis declarado en código, documentación técnica, charla multi-turno y escritura creativa o novela en japonés.
- Razonamiento y modo de pensamiento (etiquetas think), compatible con las recomendaciones oficiales de muestreo de Qwen4-35B-A3B Thinking.
- Programación y auditoría de código: la model card describe pruebas de auditoría de código largo de más de 26K tokens, con menciones a código Rust y tokens especiales preservados.
- Perfiles de comportamiento diferenciados: `Coding` orientado a agentes y diálogo técnico, y `Novel` orientado a prosa creativa y chat largo.
- Capacidad multimodal de visión si se carga el archivo `mmproj` BF16 del modelo base.
- Control de divulgación de parámetros de cuantización: la anulación estricta (`logit = 0.0`) exige activar top_k o min_p para evitar muestreos degenerados.

## Casos de uso
- Auditoría de código de gran longitud: con contextos superiores a 26K tokens y la tabla PLE en BF16, el modelo se usa para revisar repositorios o ficheros completos y señalar bloques problemáticos; la model card documenta esta franja y cómo evitar bucles de pensamiento con `reasoning_budget_tokens`.
- Atención al cliente en japonés: el perfil `Coding` prioriza diálogo técnico y evita derivas al chino, por lo que encaja en soporte posventa o heredado con interlocutores nipones.
- Generación de documentación técnica en japonés: combinación de prosa y fragmentos de código, con la matriz de salida condicionada a conservar código, japonés y abreviaturas cotidianas.
- Asistencia a la escritura creativa en japonés: el perfil `Novel` mantiene vocabulario cotidiano y tokens especiales; permite continuar novelas y guiones largos en capítulos sucesivos.
- Agentes con razonamiento de varios pasos: el modelo puede encadenar pensamiento y acción con un presupuesto de tokens de razonamiento para evitar optimizaciones excesivas.
- Despliegue en tarjetas de 16 GB: variantes `IQ3_XXS`, `Q2_K_XL` o `IQ2_S`, con `Q8Dense` activado, permiten ejecución local en tarjetas de gama alta de consumo o estaciones de trabajo.
- Traducción y resumen informativo japonés-inglés: la atenuación de filas de prosa inglesa en `Coding` reduce derivas, mientras que el perfil `Novel` conserva naturalidad en textos literarios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Lo único que se aporta son métricas de distorsión de cuantización (KL) y de calidad de la anulación condicional:

| Cuantización | bpw | Tamaño 1er fragmento | KL (referencia declarada) |
|---|---|---|---|
| Q4_K_S | 4,50 | 20,92 GB | 0,0520 |
| Q3_K_XL | 4,00 | 18,77 GB | 0,0800 |
| Q3_K | 3,50 | 16,61 GB | 0,1068 |
| IQ3_S | 3,50+ | 17,10 GB | 0,0869 |
| IQ3_XXS | 3,25+ | 16,09 GB | 0,1122 |
| Q3_K_XXS | 3,00 | 14,53 GB | 0,1562 |
| Q2_K_XL | 3,00+ | 15,06 GB | 0,1422 |
| IQ2_S | 2,75+ | 14,06 GB | 0,1886 |

Además, se reporta una prueba AUROC de 0,999982 para el sondeo Paired Loop-Invariant usado en la construcción de la matriz de salida, y un resultado de estabilidad en la auditoría de más de 26K tokens: con PLE en BF16, cero bucles en tres semillas (42, 101 y 202); con PLE Q8_0, un bucle detectado en la semilla 42.

## Requisitos de hardware
- VRAM aproximada de inferencia: unos 14-21 GB para el primer fragmento del modelo, más la memoria de contexto KV; la tabla N-gram PLE se lee desde SSD o RAM por token y no consume VRAM.
- GPU recomendadas: ninguna indicada por el autor. Por tamaño, tarjetas de 24 GB o superiores (RTX 4090, A6000, L40, A100) cubren los fragmentos sin descargar capas; las de 16 GB funcionan con `IQ3_XXS`, `Q2_K_XL` o `IQ2_S` siempre que la longitud de contexto se mantenga moderada.
- Compatibilidad consumer: sí, en tarjetas de 16-24 GB con las cuantizaciones más pequeñas; en tarjetas de menos de 16 GB se requiere descarga parcial de capas a RAM y la latencia se dispara por la lectura de PLE desde disco.
- Opciones de despliegue: llama.cpp y LM Studio (según las etiquetas del repositorio); además, el kit Strata del autor para los archivos auxiliares.
- Latencia y rendimiento: no disponibles. Solo se indica que la tabla PLE no añade una diferencia de velocidad significativa frente a la tabla Q8_0 y que el SSD debe tener capacidad y ancho de banda para alojar la tabla de 40,96 GB.

## Comparativa con modelos similares
| Modelo | Parámetros | Perfil de idioma | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF | ~35B totales / ~3B activos | Japonés e inglés | GGUF GSQ-RCO con LoRA JA, dos perfiles | Apache 2.0 | Pública en Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | ~35B / ~3B | Base, sin LoRA japonés | GGUF GSQ-RCO | no disponible | Pública en Hugging Face |
| executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF | ~35B / ~3B | Variante sin censura | GGUF GSQ-RCO (3 cuantizaciones) | no disponible en la información | Pública en Hugging Face |
| executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF | ~35B / ~3B | Japonés e inglés | UD-GGUF (9 cuantizaciones) | no disponible en la información | Pública en Hugging Face |

Los datos detallados de rendimiento, número de expertos y arquitectura interna de las alternativas no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- La anulación estricta de filas coloca `logit = 0.0` (no `-inf`), de modo que sin `top_k=20` o `min_p >= 0.01` la generación puede colapsar y muestrear filas prohibidas. La model card exigir también temperatura 1,0, top_p 0,95, top_k 20, presence_penalty 0,0 y repeat_penalty 1,0; valores como T=0,6 o min_p=0,06 inducen bucles de razonamiento largo.
- Los bucles de pensamiento en contextos extremos (más de 20-26K tokens) no están descartados: el autor recomienda tabla PLE BF16 y presupuesto de razonamiento (`reasoning_budget_tokens`, p. ej. 8192-16384).
- Sólo se publica el primer fragmento de cada cuantización; sin la tabla N-gram PLE del modelo base en ISTA-DASLab el modelo no arranca. Requerir un archivo externo de 21-41 GB añade un paso de descarga y una dependencia.
- El ajuste LoRA se ha aplicado a un factor 0,65 y con 1 epoch, por lo que puede quedar por debajo de un ajuste completo en tareas japonesas exigentes; el número de tokens y la composición del dataset LoRA no están disponibles, lo que dificulta estimar riesgos de sobregeneralización.
- Idiomas limitados: la model card solo declara japonés e inglés; no se garantiza el comportamiento en castellano u otros idiomas, de modo que se recomienda validar tareas fuera de esos dos idiomas.
- El ajuste condicional a la matriz de salida introduce un sesgo de filtración estilística y de vocabulario que conviene evaluar antes de usar el modelo en generación editorial; no se documentan evaluaciones humanas de calidad literaria.
- Licencia Apache 2.0 del repositorio, pero los modelos base (Qwen y el GGUF de ISTA-DASLab) tienen sus propias condiciones no reflejadas en esta model card; verificar antes de uso comercial.
- Riesgos habituales de cuantización en las variantes más agresivas: KL de hasta 0,1886 en IQ2_S frente a 0,0520 en Q4_K_S, con mayor probabilidad de alucinaciones y errores en código; conviene medir en la tarea concreta.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Modelo base GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Tabla N-gram PLE BF16: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/resolve/main/ngram/Qwen4-35B-A3B-ngram-BF16.gguf
- Tabla N-gram PLE Q8_0: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/resolve/main/ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf
- Proyector de visión (`mmproj` BF16): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/resolve/main/mmproj-Qwen4-35B-A3B-BF16.gguf
- Variante sin censura SC117 GSQ-RCO: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Variante en UD-GGUF de Unsloth: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- Variante SC117 en UD-GGUF: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- Kit Strata con sondas y scripts: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Repositorio de herramientas Qwen4-35B-A3B-ja-kit: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
