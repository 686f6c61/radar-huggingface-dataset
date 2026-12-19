# ahrazzle/siligptoss-20b-v2

## Resumen

SiliGPT-OSS 20B v2 es una versión comprimida y cuantizada del modelo `openai/gpt-oss-20b`, desarrollada por el usuario ahrazzle y publicada bajo el identificador `ahrazzle/siligptoss-20b-v2`. Se trata de un modelo de generación de texto de arquitectura Mixture of Experts (MoE) con 32 expertos y top-4 de enrutamiento, empaquetado en un único archivo binario propietario `.slqw v5` de 5,8714 GiB que aspira a ejecutarse dentro de un presupuesto de 8 GiB de VRAM y 31 GiB de RAM del sistema.

El objetivo del proyecto es permitir la ejecución de un modelo de clase 20B en GPU de gama de consumo con 8 GiB de memoria, mediante un esquema de cuantización mixto por bloques que combina codecs de retícula (E8 y D4), punto flotante de 8 bits con escala compartida (MXFP8) y tensores sensibles mantenidos en FP32 sin comprimir. El modelo hereda la licencia Apache 2.0 del checkpoint original y su contexto objetivo declarado es de 32768 tokens, si bien el propio autor indica que este dato no está verificado en ejecución.

La relevancia actual radica en la creciente demanda de desplegar modelos de razonamiento de gran tamaño en hardware limitado, y en la propuesta técnica de este repositorio: un formato de compresión propio con verificación criptográfica de integridad y métricas de calidad de dequantización (SQNR) documentadas. No obstante, el proyecto se encuentra en una fase temprana de evaluación: el rendimiento real, la velocidad de decodificación, el comportamiento de la caché KV y la precisión de extremo a extremo en GPU de 8 GiB permanecen sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con 32 expertos, top-4; 24 capas, dimensión oculta 2880, vocabulario 201088 |
| Parametros totales | Clase 20B (heredados de `openai/gpt-oss-20b`); número exacto no disponible en la información proporcionada |
| Parametros activos | No disponible (el modelo base es MoE top-4 sobre 32 expertos, pero no se detalla el recuento de parámetros activos) |
| Longitud de contexto | 32768 tokens (objetivo declarado, no verificado) |
| Tipos de cuantizacion | `.slqw v5` con codecs mixtos: `D4_SHIFT256_H64` (2,125 bpw), `E8_H64` (4,125 bpw), `MXFP8_G32` (8,25 bpw), `FP32_RAW` (sin comprimir), `D4_4D4STAR_H64` (1,5625 bpw, definido pero no usado en el histograma activo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de `openai/gpt-oss-20b`) |
| Formato de pesos | Archivo binario propietario `.slqw v5` (5.8714 GiB, 6.304.412.608 bytes); no es safetensors ni GGUF |
| Libreria | `custom-cuda` |
| Tamano del repositorio | 6,3 GB |
| SHA-256 del archivo | `84fb35ec4fb46713753d17d647dd3bfdaf6839bc99843d910f0661dd58b89497` |
| Tensores empaquetados | 1899 empaquetados, 0 eliminados (solo texto) |
| Histograma de codecs activos | `D4_SHIFT256_H64`: 1608, `E8_H64`: 97, `FP32_RAW`: 193, `MXFP8_G32`: 1 |
| Modo KV objetivo | `nvfp4` (no verificado) |
| Commit upstream fijado | `6cee5e81ee83917806bbde320786a8fb61efebee` |

## Arquitectura y entrenamiento

El modelo parte de los pesos de `openai/gpt-oss-20b`, un transformer MoE de 24 capas, dimensión oculta 2880 y vocabulario de 201088 tokens, con 32 expertos y enrutamiento top-4. No se ha realizado entrenamiento adicional ni ajuste fino: se trata exclusivamente de un proceso de reempaquetado y compresión de los pesos upstream. No se dispone de información sobre la composición del dataset de entrenamiento original, el número de tokens vistos ni si hubo fases de RLHF o DPO, ya que la model card de este repositorio no los detalla.

La innovación técnica reside en el esquema de compresión `.slqw v5`. Cada bloque de pesos se almacena como un código corto más un byte de escala, y distintos tensores reciben codecs distintos según su sensibilidad: las capas lineales MLP y MoE usan `D4_SHIFT256_H64` (2,125 bits por peso), las capas lineales sensibles usan `E8_H64` (4,125 bpw), la tabla de embeddings usa `MXFP8_G32` (8,25 bpw) y las layer norms y otros tensores delicados se mantienen en `FP32_RAW` sin comprimir. Los codecs `E8_H64` y `D4_SHIFT256_H64` redondean grupos de números a retículas E8 y D4, que empaquetan puntos de forma densa, y almacenan el índice del punto de retícula elegido. Además, se aplican dos optimizaciones: el término de sesgo `k_proj.bias` se calcula analíticamente en el lado de la consulta en lugar de almacenarse, y cada cabeza de atención mantiene un "attention sink" por cabeza que le permite atender a un slot vacío en lugar de repartir peso sobre tokens reales del prompt.

## Capacidades

- Generación de texto autoregresiva a partir de prompts, heredada del modelo base `openai/gpt-oss-20b`.
- Razonamiento y matemáticas: al derivar de un modelo de la familia gpt-oss, se espera capacidad de razonamiento multi-paso, aunque no se han publicado evaluaciones específicas para esta versión comprimida.
- Generación de código: capacidad heredada del modelo base, no verificada tras la cuantización.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para esta versión.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas soportados.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Entrada multimodal: no soportada; el checkpoint upstream es solo de texto y el repositorio indica explícitamente que no admite imágenes ni audio.
- Contexto largo: objetivo de 32768 tokens, no verificado en ejecución.

## Casos de uso

- Despliegue de un modelo de clase 20B en GPU de consumo con 8 GiB de VRAM: el formato `.slqw v5` está diseñado específicamente para caber en ese presupuesto de memoria, lo que permite ejecutar localmente un modelo MoE de 20B en tarjetas como la RTX 3060 Ti, RTX 4060 o RTX 3070, algo inviable con los pesos originales en precisión completa.
- Experimentación e investigación sobre cuantización extrema: el repositorio documenta métricas de SQNR por codec (mínimo 9,9880 dB, media de solo cuantizados 17,3730 dB), lo que lo convierte en un caso de estudio para investigadores que analizan el impacto de retículas E8/D4 y MXFP8 en la calidad de modelos MoE.
- Prototipado de asistentes de texto en entornos con RAM de sistema limitada: el objetivo de 31 GiB de RAM del host permite ejecutar el modelo en estaciones de trabajo modestas, útil para pruebas de concepto de generación de texto sin acceso a clústeres GPU.
- Evaluación comparativa de formatos de compresión: al mantener `FP32_RAW` para tensores sensibles y aplicar distintos codecs por tipo de tensor, el modelo sirve como banco de pruebas para medir el equilibrio entre tamaño de archivo y fidelidad numérica en capas concretas.
- Integración en pipelines de generación de texto offline: para aplicaciones que no requieren latencia baja ni disponibilidad de API en la nube, el modelo puede ejecutarse localmente con un runtime CUDA personalizado que entienda el formato `.slqw`.
- Verificación de integridad de artefactos en cadena de suministro de modelos: el repositorio incluye `SHA256SUMS`, CRC-32 de payload y recibos de verificación (`stage2_sqnr_receipt.json`), lo que lo hace adecuado como ejemplo de buenas prácticas de trazabilidad en la distribución de pesos comprimidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la perplejidad del modelo completo, la precisión, la velocidad y el comportamiento real en GPU de 8 GiB no se han ejecutado todavía. Las únicas métricas disponibles son de calidad de dequantización:

| Metrica | Valor | Umbral calibrado |
|---|---|---|
| SQNR mínimo (5 tensores no escalares, todos los codecs activos) | 9,9880 dB | >= 8,0 dB |
| SQNR medio de solo cuantizados (sin `FP32_RAW`) | 17,3730 dB | >= 12,50 dB |
| SQNR mínimo de exactitud de `FP32_RAW` | 99,0000 dB | >= 60,0 dB |

No hay datos de MMLU, HumanEval, GSM8K ni de ningún otro benchmark de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: objetivo declarado de 8 GiB de VRAM; el archivo de pesos ocupa 5,8714 GiB, por lo que el margen restante para caché KV (modo `nvfp4` objetivo) y activaciones es de aproximadamente 2 GiB. Esta cifra no está verificada en ejecución.
- RAM del host: objetivo declarado de 31 GiB.
- GPU recomendadas: el autor menciona hardware Ampere de 8 GiB como objetivo de evaluación pendiente (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060). No se especifican GPU de datacenter como A100 o H100, aunque el formato podría ejecutarse en ellas con un runtime compatible.
- Cabe en GPU de consumo: sí, en teoría, en cualquier GPU con 8 GiB de VRAM o más, siempre que exista un runtime CUDA que entienda el formato `.slqw v5`.
- Opciones de despliegue: no se soportan vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es propietario y la librería declarada es `custom-cuda`. Es necesario un runtime CUDA específico para `.slqw`.
- Latencia y throughput estimados: no disponibles; la model card indica que la velocidad no se ha registrado.
- Perfil energético: no registrado (telemetría NVML ausente); el estado declarado es `UNCONTROLLED_LAPTOP_NOT_CLAIMED`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado de evaluacion |
|---|---|---|---|---|---|
| ahrazzle/siligptoss-20b-v2 | Clase 20B (MoE 32 expertos, top-4) | 32768 (no verificado) | `.slqw v5` (5,8714 GiB) | Apache 2.0 | SQNR de dequantización verificado; rendimiento y precisión sin evaluar |
| openai/gpt-oss-20b | Clase 20B (MoE 32 expertos, top-4) | No disponible en la información proporcionada | safetensors (upstream) | Apache 2.0 | Modelo upstream de referencia; benchmarks no disponibles en esta ficha |
| Alternativas cuantizadas en GGUF de modelos de clase 20B | Variable según modelo | Variable | GGUF | Variable | No disponible para comparación directa en la información proporcionada |

La comparación más directa es con el propio `openai/gpt-oss-20b`: esta versión reduce el tamaño del artefacto a 5,8714 GiB para caber en 8 GiB de VRAM, a costa de una pérdida de precisión documentada (SQNR mínimo de 9,9880 dB) y de la incompatibilidad con los runtimes estándar de inferencia. Frente a cuantizaciones GGUF convencionales de modelos de tamaño similar, la diferencia principal es el formato propietario y la ausencia de benchmarks de tarea que permitan comparar calidad real.

## Limitaciones y advertencias

- Calidad no verificada: la perplejidad, la precisión en tareas y el rendimiento de extremo a extremo no se han medido; solo existe verificación de dequantización (SQNR).
- Pérdida de precisión por compresión: el SQNR mínimo de 9,9880 dB en tensores no escalares indica degradación numérica apreciable en algunos tensores, con riesgo de impacto en la calidad de generación.
- Contexto no verificado: los 32768 tokens son un objetivo declarado, no un dato medido; el comportamiento real de la caché KV en modo `nvfp4` está pendiente de evaluación.
- Formato propietario: no es compatible con vLLM, llama.cpp, Ollama, TGI ni otras herramientas estándar; requiere un runtime CUDA personalizado que entienda `.slqw v5`.
- Dependencia de archivos auxiliares: el repositorio completo (config, licencia, recibos, `SHA256SUMS`) debe mantenerse junto al binario; no basta con descargar solo el archivo `.slqw`.
- Solo texto: no admite imágenes, audio ni otras modalidades de entrada.
- Idiomas no declarados: no se especifica qué idiomas soporta el modelo.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación; al derivar del modelo base sin ajuste, hereda los riesgos del mismo, que no se detallan en la información proporcionada.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE_UPSTREAM_LICENSE.txt` del repositorio para confirmar las condiciones heredadas del checkpoint upstream.
- Estado del proyecto: repositorio con 58 descargas y 0 likes, en fase temprana (Stage-3 de evaluación de runtime pendiente), lo que desaconseja su uso en producción sin validación previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ahrazzle/siligptoss-20b-v2
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Licencia upstream (commit fijado): https://huggingface.co/openai/gpt-oss-20b/blob/6cee5e81ee83917806bbde320786a8fb61efebee/LICENSE
- Recibo de verificación SQNR citado en la model card: `stage2_sqnr_receipt.json` (SHA-256 `82402b105b3b76078c7750862b7367b91313ec204bf5c711802f189b598be163`), incluido en el repositorio
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
