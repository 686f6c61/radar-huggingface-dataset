# kingjones777/Qwen3.8-27B-ROCmFPX-Q8_0-GGUF

## Resumen

Qwen3.8-27B-ROCmFPX-Q8_0-GGUF es una cuantización de 8 bits en formato GGUF del modelo Qwen/Qwen3.8-27B, publicada por el usuario kingjones777. Su particularidad es que emplea el tipo de cuantización propietario `Q8_0_ROCMFPX` (ftype 111), que no existe en llama.cpp upstream y requiere el fork ROCmFPX para cargarse. El modelo está orientado a hardware AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo), donde los 128 GB de memoria unificada hacen viable una cuantización de 8 bits que en otras plataformas sería poco práctica.

La arquitectura subyacente es de tipo MoE (según las etiquetas del repositorio), con 26.895.998.464 parámetros en los pesos completos. El fichero principal ocupa 25,9232 GiB con 8,28 bits por peso de media, y se acompaña de un proyector multimodal BF16 (`mmproj`) y dos cabezas draft MTP (Q4_0 y Q8_0) para decodificación especulativa, que multiplican el rendimiento de generación de 7,76 tok/s a 25,07 tok/s en la configuración medida.

Su relevancia actual radica en que demuestra el ecosistema incipiente de inferencia local en GPUs AMD de memoria unificada: cuantizaciones de 8 bits que caben en el presupuesto de memoria del chip, con soporte de tool calling, visión y modo de razonamiento (etiquetas think) gestionado mediante `chat_template_kwargs`. El repositorio acumula 986 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según etiquetas del repo); arquitectura interna del modelo base no detallada en la model card |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (contexto máximo cargado y verificado en la model card) |
| Tipos de cuantizacion | `Q8_0_ROCMFPX` (8-bit, ftype 111), Q8_0 para el head de salida y la embedding de entrada, FP32 para capas recurrentes, normas y escalas; archivos auxiliares BF16 (`mmproj`) y Q4_0/Q8_0 (cabezas MTP) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

**Desglose de precisión del fichero principal (25,9232 GiB, 8,28 bpw):**

| Parte del modelo | Almacenamiento | Bits por peso | Tamaño |
|---|---|---|---|
| Capas feed-forward, atención y recurrentes | ROCmFPX 8-bit | 8,25 | 25,11 GB |
| Head de salida y embedding de entrada | Q8_0 | 8,5 | 2,70 GB |
| Capas recurrentes, normas y escalas | FP32 | 32 | 11 MB |

**Ficheros adicionales:** `mmproj-Qwen3.8-27B-BF16.gguf` (BF16, 0,93 GB), `mtp-Qwen3.8-27B-Q4_0.gguf` (Q4_0, 1,67 GB), `mtp-Qwen3.8-27B-Q8_0.gguf` (Q8_0, 3,15 GB).

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, del que esta publicación es una cuantización (`base_model_relation: quantized`). Las etiquetas del repositorio lo describen como MoE y la tabla de precisión menciona explícitamente capas recurrentes, feed-forward, atención, normas y escalas, lo que apunta a una arquitectura híbrida con componentes recurrentes junto a capas de atención. La model card no especifica el número de capas, la dimensión de los expertos, el número de expertos activos ni la composición de la atención.

La cuantización se realizó a partir del GGUF BF16 original de 51,3 GiB, no por recuantización desde una versión de menor precisión, lo que evita la acumulación de errores de cuantizaciones intermedias. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable de esta publicación no está en el entrenamiento sino en el formato de cuantización y en el ecosistema de inferencia: el tipo `Q8_0_ROCMFPX` y el arnés Super Roc integrado con decodificación especulativa mediante cabezas MTP.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento en modo dual: modo thinking activable por petición mediante `chat_template_kwargs.enable_thinking`, con etiquetas think gestionadas interna y externamente.
- Tool calling y function calling: la model card reporta 7/8 en llamadas obligatorias y 7/8 en automáticas, tanto en modo thinking como sin thinking.
- Comprensión de imágenes: el proyector multimodal `mmproj-Qwen3.8-27B-BF16.gguf` está incluido y la evaluación de visión se marca como "pass" en la tabla de medidas.
- Decodificación especulativa con cabezas MTP (multi-token prediction) suministradas en formato Q4_0 y Q8_0.
- Caché de prompt reutilizable: la segunda vuelta de una conversación reutilizó 6962 de 6986 tokens de prompt.
- Capacidad multilingüe limitada: el repositorio declara únicamente inglés.
- Inferencia con ventana de 131.072 tokens cargada y verificada.

## Casos de uso

- **Asistente de código con tool calling en estación de trabajo AMD**: el modelo puede orquestar llamadas a funciones en flujos de agente multi-paso; la tasa reportada de 7/8 en llamadas especiales y 7/8 en selección automática indica que es fiable en esquemas de herramientas bien definidos, aunque no perfecto.
- **Análisis de documentos largos e imágenes técnicas**: con 131.072 tokens de contexto y el proyector multimodal BF16, permite ingerir manuales, planos o capturas y hacer preguntas sobre ellos sin trocear el material en fragmentos cortos.
- **Chatbot local para atención al cliente**: la arquitectura MoE y la ventana amplia permiten mantener conversaciones multi-turno con historial extenso, con la caché de prompt reutilizando casi todo el contexto previo (6962 de 6986 tokens) y reduciendo el coste por turno.
- **Generación de código en pipelines de CI/CD**: el soporte de tool calling permite integrarlo como paso de revisión o generación de tests dentro de un flujo automatizado; la tasa de generación de código medida en la model card es de 7,6 tok/s sin MTP y de aproximadamente 25 tok/s con MTP.
- **Servidor de inferencia local con Lemonade**: la model card describe el despliegue mediante `lemonade pull Qwen3.8-27B-ROCmFPX-Q8_0`, pensado para equipos con Ryzen AI MAX+ 395 y 128 GB de memoria unificada, donde el modelo cabe íntegro en GPU.
- **Investigación sobre cuantización de 8 bits en memoria unificada**: como artefacto referencia para estudiar el equilibrio entre BPW (8,28), calidad y velocidad de decodificación con y sin decodificación especulativa en gfx1151.
- **Evaluación de tool calling en modo de razonamiento**: el par thinking/no-thinking con la misma tasa de acierto permite comparar el efecto del modo de razonamiento sin cambiar de modelo ni de cuantización.

## Benchmarks y rendimiento

Medidas publicadas en la model card, sobre Ryzen AI MAX+ 395 (gfx1151, 128 GB unificados, ROCm 7.2.4), Super Roc 0.20.2, una petición a la vez, fecha de medida 2026-11-24:

| Métrica | Valor |
|---|---|
| Tiempo de carga (s) | 6 |
| Prompt processing p1k (tok/s) | 497,4 |
| Prompt processing p8k (tok/s) | 505,6 |
| Generación p1k (tok/s) | 7,76 |
| Generación p8k (tok/s) | 7,46 |
| Generación de código (tok/s) | 7,6 (media de 2 prompts) |
| Tool calls (requeridas / auto) | 7/8 / 7/8 |
| Caché de prompt en turno 2 (caché / prompt) | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Visión | pass |
| Drafter | off |

Con la cabeza MTP activada (mediana de 3 ejecuciones, warm-up descartado, flags `--spec-type draft-mtp --model-draft mtp-Qwen3.8-27B-Q4_0.gguf --spec-draft-n-max 4 -ngl 999 -fa on -fit off`):

| Build | Tamaño | Decode con MTP | Rango | Aceptación de draft |
|---|---|---|---|---|
| Este (`Q8_0_ROCMFPX`) | 25,92 GiB | 25,07 tok/s | [25,07 – 25,51] | no disponible en el extracto |

La model card indica que la build de 4 bits sigue siendo más rápida (38,32 tok/s) y que sin la cabeza MTP el rendimiento cae a unos 7,9 tok/s, un tercio de la velocidad. En hardware distinto (build oficial del repo ROCmFPX) se reportan 24–31 tok/s con salida coherente y tool calling operativo.

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **Memoria**: el fichero principal ocupa 25,9232 GiB; con el proyector BF16 (0,93 GB) y la cabeza MTP Q4_0 (1,67 GB) el conjunto supera los 28 GB. Es necesaria memoria de GPU de al menos ~28 GB, o memoria unificada de un chip como el Ryzen AI MAX+ 395 con 128 GB.
- **GPU objetivo principal**: AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo). Es el chip para el que Super Roc está ajustado.
- **Otras GPU AMD (vista previa)**: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante la build AMD Preview 1. No hay velocidades publicadas para estos chips; si la memoria es menor que el modelo, algunas capas se descargan a memoria del sistema con la consiguiente pérdida de velocidad.
- **GPU de consumo NVIDIA**: llama.cpp upstream no carga este formato (`Q8_0_ROCMFPX` solo existe en ROCmFPX), por lo que no hay ruta publicada en esta información.
- **Despliegue**: Super Roc (`superroc serve`, con `--mmproj`, `--context 131072`, `-t 0`, `--presence-penalty 0`, `--think off`), integración con Lemonade (`lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`), y ROCmFPX (fork de llama.cpp/ggml). No es compatible con llama.cpp upstream ni, por extensión, con Ollama o TGI en su configuración estándar.
- **Latencia y throughput medidos**: prompt 497,4–505,6 tok/s; generación 7,46–7,76 tok/s sin MTP; 25,07 tok/s con MTP; tiempo de carga 6 s; caché de prompt con reutilización del 99,6 % en la segunda vuelta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Este (`Qwen3.8-27B-ROCmFPX-Q8_0`) | 26,9B | 131.072 | Apache 2.0 | GGUF GGUF especializado para ROCmFPX | 7,76 tok/s sin MTP; 25,07 tok/s con MTP en gfx1151 |
| Qwen/Qwen3.8-27B (base BF16) | 26,9B | no disponible en la información | no disponible en la información | Hugging Face, pesos BF16 (51,3 GiB GGUF) | no disponible |
| Build de 4 bits del mismo modelo (referenciada en la model card) | 26,9B | 131.072 | Apache 2.0 | GGUF | 38,32 tok/s en gfx1151 |
| llama.cpp upstream con cuantizaciones GGUF estándar | aplicable a Qwen3.8-27B | depende del modelo base | Apache 2.0 (si hereda) | llama.cpp, Ollama, etc. | no disponible |

No hay datos publicados en la información proporcionada para comparar la calidad de tarea (perplejidad, benchmarks) frente a alternativas.

## Limitaciones y advertencias

- **Incompatibilidad con llama.cpp upstream**: el tipo `Q8_0_ROCMFPX` (ftype 111) solo existe en el fork ROCmFPX. Cualquier comando "Use this model" autogenerado por Hugging Face fallará en builds estándar de llama.cpp.
- **Rendimiento sin MTP**: usar el modelo sin la cabeza MTP baja el rendimiento a ~7,9 tok/s, un tercio de la velocidad publicada. El head es parte esencial del despliegue recomendado.
- **Bug conocido en la ruta `draft-mtp`**: la línea heredada `charlie12345/ROCmFPX` presenta cinco bugs encadenados en Windows 11 / gfx1151 / HIP SDK 7.2, terminando en un desajuste de anchura de fila en el buffer de embedding del draft. La solución documentada es compilar desde el repositorio oficial `ROCmFPX/ROCmFPX`; también existe el parche de la PR #109. Las builds Linux de la línea heredada no parecen afectadas según la model card.
- **Formato de pesos atípico**: Hugging Face no reconoce estos tipos de tensor y puede mostrar etiquetas de tamaño erróneas en el repositorio; los tamaños reales son los del desglose de precisión, no el total del repo (33,6 GB).
- **Idioma**: el repositorio declara únicamente inglés. El rendimiento en otros idiomas no está documentado.
- **Licencia y uso comercial**: Apache 2.0 permite uso comercial con las condiciones de atribución de esa licencia; no obstante, el despliegue en producción depende del fork ROCmFPX y de Super Roc, cuyas condiciones deben verificarse por separado.
- **Tasa de tool calling no perfecta**: 7/8 en llamadas requeridas y en automáticas implica un 12,5 % de fallos en la batería medida; conviene validar en el dominio de aplicación antes de ponerlo en producción.
- **Sesgos y alucinación**: la información disponible no incluye evaluación de sesgos ni de tasas de alucinación para esta cuantización. Los riesgos habituales de un modelo cuantizado a 8 bits son bajos frente a cuantizaciones de 4 bits, pero no cuantificados aquí.
- **Cobertura de hardware**: solo gfx1151 tiene velocidades publicadas; el resto de GPUs AMD son build de vista previa sin métricas de rendimiento.
- **Un solo request**: las medidas se tomaron con una petición a la vez; no hay datos de throughput agregado ni de latencia en cola.
- **Dependencia de contexto cargado**: los 131.072 tokens de contexto verificados implican un consumo de memoria de caché KV no detallado en la model card.

## Enlaces

- [Hugging Face — kingjones777/Qwen3.8-27B-ROCmFPX-Q8_0-GGUF](https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFPX-Q8_0-GGUF)
- [Modelo base — Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [ROCmFPX (repositorio oficial recomendado)](https://github.com/ROCmFPX/ROCmFPX)
- [ROCmFPX (línea heredada de charlie12345)](https://github.com/charlie12345/ROCmFPX)
- [PR #109 del ROCmFPX heredado](https://github.com/charlie12345/ROCmFPX/pull/109)
- [Super Roc (motor de inferencia para Strix Halo)](https://github.com/kingjones30/superroc)
- [Super Roc — AMD Preview 1](https://github.com/kingjones30/superroc/releases/tag/amd-preview-1)
- [Super Roc — guía de Lemonade](https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md)
- [Super Roc — issue #4 (reportes de compatibilidad en otras GPU AMD)](https://github.com/kingjones30/superroc/issues/4)
