# Beer-Gut-Boomer/Cascade-3-30B-A3B-Pascal-sm61-GGUF

## Resumen

Cascade-3-30B-A3B-Pascal-sm61-GGUF es una cuantización comunitaria en formato GGUF v3 del modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, publicada por el usuario Beer-Gut-Boomer bajo el paraguas del proyecto "Pascal Factory". Su objetivo no es proponer una arquitectura nueva, sino adaptar los pesos de un modelo híbrido Mamba-2/MoE a GPUs NVIDIA Pascal (`sm_61`, como la GTX 1080 Ti o la Tesla P40), eliminando formatos que ese hardware no ejecuta de forma nativa (`BF16`, `F16`, `IQ*`, `Q3_K`, `Q5_K`) y priorizando tensores `Q4_1`, `Q8_0` y `F32`.

El modelo base tiene 31,58 mil millones de parámetros totales con aproximadamente 3,0 mil millones activos por token, distribuidos en 52 capas que combinan 23 capas Mamba-2 SSM, 6 capas de atención GQA y 23 capas de MoE disperso con 128 expertos enrutados (6 activos) y 1 experto compartido. El contexto nativo híbrido declarado es de 1 millón de tokens, aunque la propia ficha del repositorio recomienda un presupuesto operativo de 32.768 tokens para razonamiento y contexto en hardware Pascal.

La relevancia de esta publicación es práctica: permite ejecutar un modelo de razonamiento de ~30B en GPUs de 11 a 48 GB de VRAM que de otro modo quedarían fuera del ecosistema de cuantizaciones modernas. Se trata de una release de pruebas comunitarias (pre-`N=200`) publicada el 28 de diciembre de 2026, sin benchmarks completos todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida `nemotron_h_moe`: 52 capas (23 Mamba-2 SSM + 6 GQA + 23 MoE disperso), activación ReLU² |
| Parametros totales | 31.577.940.288 (~31,58B) |
| Parametros activos | ~3,0B por token |
| Longitud de contexto | 1M nativo (híbrido Mamba-2); presupuesto operativo recomendado en el repo: 32.768 tokens de think / 32.768 de contexto |
| Tipos de cuantizacion | `Q4_1` (19,31 GiB) y `Q8_0` (31,28 GiB), con normas/routers/gates en `F32`; sin `Q3_K`, `Q5_K`, `IQ*`, `BF16`, `F16` ni `F64` en disco |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | `other` (no se detalla el texto de la licencia en la información disponible) |
| Formato de pesos | GGUF v3 |

Metadatos adicionales del repositorio: tamaño total 54,4 GB, 401 tensores auditados (`issues=0`) por la herramienta `pf-foundry`, arquitectura declarada en el GGUF como `nemotron_h_moe`.

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que alterna capas de espacio de estados (Mamba-2 SSM) con capas de atención de grupos de consultas (GQA) y capas de mezcla de expertos (MoE) de tipo disperso con 128 expertos enrutados, 6 activos por token y 1 experto compartido. La combinación SSM + atención reduce el coste cuadrático del contexto y permite ventanas nativas de hasta 1 millón de tokens, mientras que la dispersión MoE mantiene el coste de inferencia cerca de un modelo de ~3B activos pese a almacenar 31,58B de pesos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del corpus, ni si se aplicaron fases de RLHF o DPO sobre el modelo base.

El trabajo de cuantización sí está documentado con detalle. La variante publicada aquí corresponde al nivel "Tier-2 · FP64 I-Matrix -> Pascal Requant": se calibra una matriz de importancia (`imatrix`) en precisión FP64 (105,5 MiB, con el fichero `imatrix_pascal_coding.txt`) sobre los pesos de alta precisión y a continuación se realiza una requantización de una sola pasada a formatos lineales compatibles con `sm_61`. No se ha aplicado DoRA/LoRA en esta variante concreta: es un control A/B sin ajuste fino, con los pesos upstream sin modificar salvo la conversión de formato. El repositorio menciona otras variantes con 250 pasos de QDoRA (`r=16`, `alpha=32`, `lr=1.3e-5`, `moe_trunk_only`), fusión FP64 de 93 pares DoRA y 168 gates `F32`, y pruebas anti-bucle (`think_loop_hits=0`, `ngram_uniq=1.0`), pero esas variantes no forman parte de los dos ficheros descritos en la tabla de ficheros de esta release.

La procedencia del hardware objetivo es explícita: la inferencia se ha pensado para `sm_61` (GP102), con driver 580 LTS y pila CUDA 12.6–12.9 (siempre inferior a 13.0), y con detección automática de la variante de 4 bits mediante la convención de nombres (`Q4_K_M` en el nombre de fichero aunque las capas en disco sean `Q4_K`/`Q4_1`/`Q6_K`/`Q8_0`).

## Capacidades

- Generación de texto conversacional multirroudas: la pipeline declarada es `text-generation` con etiqueta `conversational`.
- Razonamiento extendido con presupuesto de tokens separado (modo think de 32.768 tokens según la recomendación del repositorio).
- Procesamiento de contexto largo gracias a la ventana nativa híbrida Mamba-2 (hasta 1M tokens teóricos, 32.768 recomendados en Pascal).
- Mezcla de expertos con 128 expertos enrutados, lo que aporta capacidad de almacenamiento de conocimiento con coste de cómputo de ~3B activos.
- Compatibilidad con endpoints de Hugging Face (etiqueta `endpoints_compatible`) y con el ecosistema llama.cpp/Ollama mediante GGUF v3.
- Capacidad multilingüe: no disponible (no se declara ninguna).
- Tool calling, uso de agentes, visión, audio o decodificación especulativa: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en GTX 1080 Ti o Tesla P40: el objetivo declarado del repositorio es ejecutar un modelo de ~30B en GPUs `sm_61` de 11 a 48 GB de VRAM; la variante `Q4_1` de 19,31 GiB cabe en tarjetas de 24 GB y la `Q8_0` de 31,28 GiB en soluciones de 32–48 GB.
- Procesamiento de documentos largos en entornos sin hardware moderno: el contexto híbrido Mamba-2 permite resumir o consultar corpus de decenas de miles de tokens, siempre respetando el presupuesto recomendado de 32.768 tokens en Pascal.
- Razonamiento paso a paso en local para prototipado de agentes: el modo think de 32.768 tokens permite cadenas de razonamiento exploratorias sin salir del marco de privacidad de una máquina única.
- Servidores de tasting/benchmarking comunitario: el repositorio se publica explícitamente como release de pruebas para que la comunidad ejecute GSM8K, ARC-C, MMLU-Pro y HumanEval sobre estos pesos.
- Evaluación comparativa de técnicas de cuantización: la variante `-PF-imatrix-only` sirve como línea base A/B frente a las variantes con QDoRA/FP64 documentadas en el repositorio.
- Despliegue en infraestructura heredada con CUDA 12.6–12.9: permite incorporar un modelo de razonamiento de última generación en granjas con driver 580 LTS sin actualizar a hardware Ampere/Ada/Hopper.
- Chat conversacional de propósito general con presupuesto de contexto controlado, aprovechando la etiqueta `conversational` y la compatibilidad con Ollama y llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card lo indica: es una release pre-`N=200` en la que el conjunto completo de benchmarks aún no se ha ejecutado sobre estos pesos, y se invita a la comunidad a correr GSM8K, ARC-C, MMLU-Pro y HumanEval y compartir resultados.

## Requisitos de hardware

- VRAM estimada para `Q4_1`: ~19,3 GiB de pesos en disco más overhead de KV cache (Mamba-2 y GQA) y búferes; requiere GPU de 24 GB para ejecución holgada.
- VRAM estimada para `Q8_0`: ~31,3 GiB de pesos en disco más overhead; requiere GPU de 32 GB o superior (o reparto en varias GPUs).
- GPUs objetivo declaradas: "GP102 Flagship tier 11–48 GB", es decir, GTX 1080 Ti (11 GB), Tesla P40 (24 GB) y Quadro P6000 (24 GB). La variante `Q8_0` excede los 24 GB de una sola tarjeta y necesita configuración multi-GPU.
- Entorno de ejecución obligatorio: driver NVIDIA 580 LTS (o `nvdriver` P2P), pila CUDA 12.6–12.9, siempre por debajo de CUDA 13.0.
- Formatos en disco: GGUF v3 estándar, con capas `Q4_K`/`Q4_1`/`Q6_K`/`Q8_0` y tensores `F32` para normas, routers y gates SSM.
- Opciones de despliegue: llama.cpp y Ollama detectan automáticamente la variante de 4 bits gracias al sufijo `Q4_K_M` en el nombre del fichero; el repositorio está marcado como `endpoints_compatible` en Hugging Face.
- Latencia y throughput: no disponibles. El repositorio no publica cifras de tokens por segundo para `sm_61`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Gráfico objetivo |
|---|---|---|---|---|
| Cascade-3-30B-A3B-Pascal-sm61-GGUF (este) | 31,58B totales / ~3B activos | 1M nativo; 32.768 recomendado | `other` | Pascal `sm_61` (GP102, 11–48 GB) |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (base) | 31,58B totales / ~3B activos | 1M nativo | No disponible | Ampere/Ada/Hopper típicamente |
| Variantes PF con QDoRA/FP64 del mismo autor | 31,58B totales / ~3B activos | 32.768 think / 32.768 ctx | `other` | Pascal `sm_61` (GP102) |

Los modelos comparables de la misma categoría (MoE con ~30B totales y ~3B activos, formato GGUF para Pascal) no están identificados en la información disponible, más allá de las propias variantes del mismo repositorio y del modelo base upstream.

## Limitaciones y advertencias

- Release pre-`N=200`: no hay benchmarks publicados sobre estos pesos; cualquier uso en producción debería ir precedido de una evaluación propia en la tarea objetivo.
- Licencia `other`: el texto exacto no está detallado en la información disponible. Es imprescindible leer la licencia del modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` y los términos asociados antes de cualquier uso comercial; no se puede asumir permisividad comercial.
- La variante descrita en esta ficha no incluye ajuste fino DoRA/LoRA (es el baseline `imatrix-only`), por lo que no se beneficia de las mejoras anti-bucle documentadas para las variantes Tier-3/Tier-4.
- La cuantización a `Q4_1` puede degradar de forma apreciable tareas sensibles a precisión numérica (matemáticas finas, copia exacta de cadenas, código con APIs poco frecuentes); conviene validar con `Q8_0` cuando el margen de memoria lo permita.
- Restricción de contexto operativo: aunque la arquitectura soporta 1M tokens nativos, el repositorio recomienda 32.768 tokens en hardware Pascal; superar ese límite puede degradar calidad o agotar la memoria disponible.
- Riesgo de alucinación: inherente a un modelo de tipo base/chat sin benchmarks publicados; no hay datos de calibración de incertidumbre para esta cuantización.
- Dependencia estricta de la pila CUDA 12.6–12.9 y del driver 580 LTS; con CUDA 13.0 o posterior la ejecución no está soportada según la model card.
- La detección automática del formato se basa en el nombre de fichero (`Q4_K_M`) aunque los tensores en disco son `Q4_K`/`Q4_1`/`Q6_K`/`Q8_0`; herramientas que inspeccionen el nombre y no el contenido pueden reportar el formato de forma imprecisa.
- Sesgos conocidos: no disponibles (el repositorio no publica evaluación de sesgos ni de idiomas).
- Idiomas soportados: no declarados; no se garantiza calidad fuera del inglés ni de los idiomas presentes en el entrenamiento upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Cascade-3-30B-A3B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Guía visual `sm_61` / GPU Finder: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64 del proyecto: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Colección Tier GP102 Flagship: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp102-flagship-tier-1148-gb-6b28a1b89c724b64abd44f31
- Colección completa `sm_61`: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
