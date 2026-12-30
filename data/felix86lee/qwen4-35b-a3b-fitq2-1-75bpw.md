# felix86lee/Qwen4-35B-A3B-FITQ2-1.75bpw

## Resumen

Qwen4-35B-A3B-FITQ2-1.75bpw es una cuantización de precisión extremadamente baja (1,75 bits por peso) del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de tipo image-text-to-text desarrollado por el usuario felix86lee sobre el modelo base Qwen/Qwen4-35B-A3B. La cuantización emplea el formato propietario FITQ 2.0 y está diseñada para ejecutarse de forma nativa en el motor Dolsoe Engine (DS_SM86) v3.3.0 sobre GPUs NVIDIA de la serie RTX 30 (arquitectura sm_86), con un pico de VRAM medido de 11,39 GiB en una RTX 3060 de 12 GB.

El objetivo de esta variante es habilitar la inferencia de un modelo MoE de gran tamaño en GPUs de consumo con 12 GB de VRAM mediante una compresión agresiva a 1,75 bpw, complementada con una KV cache automática INT8 de 256K tokens, visión con coste cero de VRAM, decodificación especulativa con un drafter DFlash2 y un adaptador de gate para coreano (`ko_gate_rank1.bin`). El repositorio ocupa 50,4 GB e incluye los pesos en safetensors, el manifiesto FITQ con sumas SHA256, los ficheros del tokenizador y la licencia Apache-2.0.

La relevancia actual de esta ficha radica en que muestra una vía práctica para llevar modelos MoE multimodales de decenas de miles de millones de parámetros a hardware de consumo, aunque con dependencias fuertes de un motor propio y de un formato de cuantización no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), tag `qwen4_moe`; pipeline image-text-to-text |
| Parametros totales | 23.498.444.424 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens con KV cache INT8 automática en la variante de 12 GB (384K en la variante de 24 GB) |
| Tipos de cuantizacion | FITQ 2.0 a 1,75 bpw (variante de este repo); existe una variante hermana a 3,75 bpw |
| Idiomas soportados | no disponible (el repo incluye un adaptador de gate rank-1 para coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, con manifiesto `fitq_manifest.json` y ficheros `.sha256` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un modelo de mezcla de expertos con capacidad multimodal image-text-to-text. Esta ficha corresponde a una cuantización post-entrenamiento realizada con el formato FITQ 2.0, que comprime los pesos a 1,75 bits por peso (aproximadamente 11,39 GiB de pico de VRAM en inferencia). El repo incluye además un adaptador `ko_gate_rank1.bin` (gate rank-1 para coreano) y está preparado para decodificación especulativa mediante el drafter DFlash2 de 8,00 bpw (499 MiB, Apache 2.0) publicado por Morrowmake.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones de arquitectura interna más allá de la naturaleza MoE y multimodal del modelo base. La cuantización FITQ 2.0 es una técnica propia del autor orientada a GPUs sm_86 (RTX 30) y requiere el motor DS_SM86 para su ejecución nativa.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text (entrada de imagen y texto).
- Razonamiento, matemáticas y generación de código: el autor reporta mediciones de throughput específicas para cargas de prosa, código, JSON, literatura, patrones, matemáticas y razonamiento.
- Decodificación especulativa: soportada mediante el drafter DFlash2 (`--drafter-path` activa la decodificación especulativa).
- Concurrencia multi-slot: el motor soporta `DS_MAX_RUNNING=4` con prefijos compartidos.
- Adaptador de gate para coreano incluido en el repositorio.
- API compatible con OpenAI en `/v1` e interfaz web integrada en el puerto 8096.
- Soporte de pipeline parallelism en 2 GPUs (`DS_PP_DEVICES`).
- No se documentan en la información disponible capacidades de tool calling, function calling ni de agentes multi-paso.

## Casos de uso

- Inferencia local en GPU de consumo de 12 GB: el modelo cabe en una RTX 3060 con 11,39 GiB de pico de VRAM y KV cache INT8 de 256K, lo que permite ejecutar un MoE multimodal de gran tamaño en hardware de gama media sin servidores dedicados.
- Asistentes multimodales de escritorio: al ser un modelo image-text-to-text, puede usarse para consultas sobre imágenes y texto en aplicaciones locales, con la ventaja de que la visión no consume VRAM adicional ("Zero-VRAM Vision").
- Generación de código en entornos locales: el autor reporta 423,7 tok/s en la carga de código (variante de 24 GB), lo que lo hace adecuado para autocompletado y generación de código en estaciones de trabajo con GPU RTX 30.
- Servicio de chat con API compatible OpenAI: el motor expone `/v1` en el puerto 8096, por lo que puede integrarse como backend de aplicaciones existentes que consuman la API de OpenAI sin cambios de cliente.
- Procesamiento de documentos largos: con 256K tokens de contexto y KV cache INT8, es adecuado para resumir o consultar documentos extensos en local.
- Despliegue en 2 GPUs con pipeline parallelism: la configuración RTX 3090 + RTX 3060 reporta 11,5 + 5,3 GiB y 28/12 capas, con 101,1–102,0 tok/s en modo autorregresivo, útil para laboratorios con dos GPUs heterogéneas.
- Atención al cliente y conversaciones multi-turno con concurrencia: el modo de 4 slots reporta 487,8 tok/s con C=4 y TTFT de 88–92 ms con prefijo compartido de 8K, adecuado para servir varias sesiones simultáneas.
- Uso en coreano: el adaptador `ko_gate_rank1.bin` incluido facilita el rendimiento en coreano dentro de un despliegue multilingüe.

## Benchmarks y rendimiento

El autor publica mediciones de primera parte (first-party) sobre el hardware objetivo en el motor DS_SM86 v3.1.0–v3.3.0. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Rendimiento medido de la variante hermana de 3,75 bpw (24 GB, RTX 3090):

| Carga | Decode (tok/s) |
|---|---|
| Prosa | 264,6 |
| Código | 423,7 |
| JSON | 328,5 |
| Aleatorio | 191,3 |
| Literatura | 226,1 |
| Patrones | 329,1 |
| Matemáticas | 398,8 |
| Razonamiento | 385,7 |

Otras métricas reportadas para la variante de 3,75 bpw: AR 165,8 tok/s; prefill de 16K a 6.951,6 tok/s; carga dura de 130K a 180,7 tok/s de decode y 6.798 tok/s de prefill.

Métricas de pipeline parallelism (RTX 3090 + RTX 3060, variante 3,75 bpw): 11,5 + 5,3 GiB, 28/12 capas, AR 101,1–102,0 tok/s, 7,8K Far Pinned RAM PASS.

Métricas de concurrencia (4 slots, variante 3,75 bpw): C=2 531,1 tok/s; C=4 487,8 tok/s; C=4 con temperatura 0,7 448,5 tok/s; 1M×4 Far Pinned RAM PASS; TTFT con prefijo compartido de 8K de 88–92 ms.

Para la variante de 1,75 bpw (este repo) no se han publicado cifras de rendimiento específicas en la información disponible, más allá del pico de VRAM de 11,39 GiB y la KV cache INT8 de 256K.

## Requisitos de hardware

- VRAM estimada: 11,39 GiB de pico en la variante de 1,75 bpw con KV cache INT8 de 256K y visión sin VRAM.
- GPU objetivo: RTX 3060 de 12 GB (sm_86). La variante hermana de 3,75 bpw apunta a RTX 3090 de 24 GB (22,11 GiB de pico).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB y superiores de la serie RTX 30; también en configuraciones de 2 GPUs (RTX 3090 + RTX 3060) con pipeline parallelism.
- Opciones de despliegue: motor propio Dolsoe Engine (DS_SM86) v3.3.0, con compilación en Linux (NVIDIA CUDA, sm_86) o Windows (MSVC + CUDA 12). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: para la variante de 1,75 bpw no se publican cifras específicas; para la de 3,75 bpw se reportan 165,8 tok/s en AR, 6.951,6 tok/s de prefill a 16K y TTFT de 88–92 ms con prefijo compartido de 8K en modo de 4 slots.
- Decodificación especulativa: requiere el drafter DFlash2 de 499 MiB (8,00 bpw, Apache 2.0).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-1.75bpw (este) | 23,5B (MoE) | 256K (KV INT8) | FITQ 2.0, 1,75 bpw | Apache-2.0 | DS_SM86 |
| Qwen4-35B-A3B-FITQ2-3.75bpw | 23,5B (MoE) | 384K (KV INT8) | FITQ 2.0, 3,75 bpw | Apache-2.0 | DS_SM86 |
| Qwen/Qwen4-35B-A3B (base) | 23,5B (MoE) | no disponible | pesos originales | Apache-2.0 | no disponible |
| Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake (drafter) | no disponible | no disponible | FITQ, 8,00 bpw | Apache-2.0 | DS_SM86 |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de un motor propietario: la ejecución nativa requiere Dolsoe Engine (DS_SM86) v3.3.0 y GPUs sm_86 (RTX 30); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Formato de cuantización no estándar: FITQ 2.0 a 1,75 bpw no es compatible con los formatos habituales (GGUF, AWQ, GPTQ) y requiere el manifiesto y los ficheros del repo.
- Precisión degradada: 1,75 bits por peso es una compresión muy agresiva; no se publican benchmarks de calidad (MMLU, HumanEval, GSM8K) para esta variante, por lo que el impacto en precisión frente al modelo base o a la variante de 3,75 bpw no está cuantificado.
- Riesgo de alucinación: no se documenta evaluación de alucinación ni de sesgos en la información disponible.
- Idiomas: la lista de idiomas soportados no está disponible; solo se documenta un adaptador de gate para coreano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la licencia del modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: se trata de un artefacto reciente (creado el 26 de diciembre de 2026) sin validación comunitaria.
- El modelo card está parcialmente truncado en la información disponible (la sección de rendimiento de la variante de 3,75 bpw aparece cortada), por lo que pueden faltar datos.
- El uso de decodificación especulativa requiere descargar un drafter adicional de 499 MiB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/felix86lee/Qwen4-35B-A3B-FITQ2-1.75bpw
- Variante hermana de 24 GB (3,75 bpw): https://huggingface.co/felix86lee/Qwen4-35B-A3B-FITQ2-3.75bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake
- Motor Dolsoe Engine (DS_SM86): https://github.com/Felix-lee86/DS_SM86
