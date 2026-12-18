# aidevgen/Yuzu-Qwen4-35B-A3B-GGUF

## Resumen

Yuzu es una cuantización GGUF en dos shards del modelo Qwen4-35B-A3B, publicada por aidevgen dentro de su línea de trabajo sobre motores de inferencia locales optimizados para CPU. Se trata de una variante de investigación que cuantiza uniformemente a Q4_K los seis grupos de tensores densos que se leen siempre (`dn_in`/DeltaNet, `ssm_out`, `hc`, `attn`, `shexp` y `head`), dejando intactos los expertos enrutados de la release original de Unsloth. El objetivo declarado era acercarse a los ~20 tok/s en CPU con decodificación especulativa MTP, sacrificando la mínima calidad posible.

La relevancia de esta ficha es sobre todo metodológica: el propio autor documenta que Yuzu **no superó la puerta de calidad pre-registrada** de aidevgen y no la recomienda para producción. Frente al baseline contemporáneo correcto (Mango, 19,51-19,97 tok/s, KL 0,099), la ventaja de velocidad se reduce a un +6,9% y el intervalo de confianza al 95% del delta de precisión cae a -2,67, por debajo del umbral de -2 exigido. Además, su divergencia KL media (0,1060) supera el presupuesto de ~0,10 fijado por el autor.

El modelo base es un MoE de arquitectura `qwen4exp` con 56.376.690.560 parámetros totales según los metadatos del Hub (el nombre comercial indica 35B-A3B, es decir, ~35B totales y ~3B activos, aunque esos datos no aparecen desglosados en la información disponible). El repositorio ocupa 34,1 GB repartidos en dos ficheros (22,53 GB + 11,52 GB), con 1.796 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (MoE con componentes DeltaNet, SSM, hyper-connections y atención) |
| Parametros totales | 56.376.690.560 (metadatos Hub); nombre comercial 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin dato confirmado) |
| Longitud de contexto | no disponible en la model card; el comando de ejemplo usa `-c 8192` |
| Tipos de cuantizacion | Q4_K en los seis grupos densos siempre leídos; expertos enrutados sin recuantizar respecto a la release de Unsloth |
| Idiomas soportados | inglés (`en`) |
| Licencia | aidevgen-community-license-1.0 (campo `license: other`) |
| Formato de pesos | GGUF (dos shards: 22,53 GB + 11,52 GB; total ~34 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con arquitectura identificada en GGUF como `qwen4exp`. La model card de Yuzu detalla seis grupos de tensores densos que se leen en cada paso: la proyección de entrada de DeltaNet (`dn_in`), la salida del bloque SSM (`ssm_out`), los mezcladores de hyper-connection (`hc`), la atención (`attn`), el experto compartido (`shexp`) y la cabeza de salida (`head`). Los expertos enrutados no se tocan en esta cuantización y se heredan tal cual de la release original de Unsloth.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO, porque Yuzu es únicamente una recuantización y no un modelo entrenado desde cero. La innovación técnica relevante está en el pipeline de cuantización y en el stack de inferencia: cuantización con `imatrix`, decodificación especulativa mediante MTP (multi-token prediction) con un token de borrador por paso (`--spec-draft-n-max 1`) y un vocabulario de borrador de 65.536 entradas, más un conjunto de optimizaciones del motor de aidevgen (`AIDEV_RANGEKERN`, `AIDEV_HC_FAST`, `AIDEV_FUSED_GATE`, `AIDEV_GDN_STATE_DIRECT`, `AIDEV_SKIP_EMPTY`, `AIDEV_SMALLFOLDS`, `AIDEV_QSAHOIST`, `AIDEV_MASK_SKIP`, `AIDEV_AUTO_TOPOLOGY`, `AIDEV_SPEC_GATE`).

## Capacidades

- Generación de texto conversacional en inglés, con plantilla Jinja (`--jinja`) para el formato de chat.
- Razonamiento y respuesta multi-turno, limitado por la ventana de contexto configurada (8.192 tokens en el ejemplo del autor).
- Ejecución en CPU pura con `-dev none` y `-ngl 0`, sin necesidad de GPU.
- Decodificación especulativa MTP para acelerar la generación en CPU.
- Compatible con `llama.cpp` (build b12969 o superior), `ik_llama.cpp` y el motor propio de aidevgen.
- Soporte de endpoints compatible con la API de `llama-server` (`--port 8080 --cors-origins localhost`).
- No se documentan capacidades de visión, audio, tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- **Investigación sobre cuantización de MoE**: Yuzu sirve como punto de datos negativo reproducible para estudiar el compromiso velocidad-calidad al cuantizar uniformemente todos los grupos densos a Q4_K frente a proteger un grupo (como hace Mango con `hc` en Q5_K). Es adecuado porque el autor publica las métricas exactas (KLD 0,1060, same-top-token 87,45%, ratio de PPL 1,0065) y el criterio estadístico que falló.
- **Evaluación de motores de inferencia en CPU**: permite medir el efecto de las optimizaciones `AIDEV_*` y de MTP con un token de borrador sobre un Ryzen 9 5900X, donde se registraron 20,85 tok/s. Útil para comparar builds de `llama.cpp` e `ik_llama.cpp` en condiciones controladas.
- **Reproducción de puertas de calidad pre-registradas**: el caso ilustra cómo recalcular un intervalo de confianza al 95% contra el baseline contemporáneo correcto en lugar de una referencia obsoleta, y por qué un +6,9% de velocidad no compensa un IC inferior de -2,67.
- **Banco de pruebas de decodificación especulativa**: el uso de `draft_vocab_65536.txt` y `--spec-draft-n-max 1` lo convierte en un sujeto adecuado para estudiar la tasa de aceptación del borrador en modelos MoE con expertos compartidos.
- **Despliegue local de bajo coste en estaciones de trabajo sin GPU**: con 34 GB de descarga y ejecución íntegra en CPU, encaja en equipos con suficiente RAM y un Ryzen 9 o similar, siempre que se acepte la pérdida de calidad documentada.
- **Formación y auditoría de prácticas de publicación**: la model card documenta explícitamente una corrección de una lectura previa demasiado optimista, lo que la hace útil como ejemplo de transparencia en informes de cuantización.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas internas de aidevgen, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Yuzu | Baseline contemporaneo (Mango) |
|---|---|---|
| Velocidad CPU (Ryzen 9 5900X, ik_llama.cpp + MTP 1) | 20,85 tok/s | 19,51-19,97 tok/s |
| Ventaja de velocidad | +6,9% (20,85 vs 19,51) | referencia |
| KLD medio en held-out vs fichero original | 0,1060 | 0,099 |
| Same-top-token | 87,45% | no disponible |
| Ratio de PPL | 1,0065 | no disponible |
| IC 95% inferior del delta de precision | -2,67 (falla el umbral >= -2) | referencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM**: no aplica en el modo documentado, que fuerza CPU con `-dev none` y `-ngl 0`. En GPU, el tamaño de pesos es de ~34 GB en Q4_K, por lo que se necesitarían al menos 24 GB de VRAM solo para los pesos si se descarga parcialmente, y ~40 GB o más para carga completa con overhead de contexto.
- **RAM del sistema**: al ejecutarse en CPU, los 34 GB de pesos deben residir en memoria del sistema; se recomienda al menos 48 GB de RAM.
- **GPU recomendadas**: no hay datos específicos para esta variante. Por tamaño de pesos, encajaría en A100 40/80 GB, H100 o configuraciones multi-GPU; en consumer, una RTX 4090 de 24 GB solo permitiría descarga parcial.
- **CPU de referencia**: Ryzen 9 5900X, con 8 hilos configurados (`-t 8`).
- **Opciones de despliegue**: `llama.cpp` build b12969 o superior, `ik_llama.cpp`, el motor de aidevgen (con lanzador para Windows y Linux) y `llama-server` como servidor HTTP local.
- **Latencia y throughput**: 20,85 tok/s en CPU con el stack completo de optimizaciones y MTP; no hay datos de latencia ni de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yuzu-Qwen4-35B-A3B-GGUF | 56,38B totales (metadatos Hub) | no disponible (ejemplo con 8192) | 20,85 tok/s CPU; KLD 0,1060; falla puerta de calidad | aidevgen-community-license-1.0 | Hugging Face, 1.796 descargas |
| Mango-Qwen4-35B-A3B-GGUF | mismo base | no disponible | 19,51-19,97 tok/s CPU; KLD 0,099 | aidevgen-community-license-1.0 | Hugging Face; recomendado por el autor para CPU |
| Cherry-Qwen4-35B-A3B-GPU-GGUF | mismo base | no disponible | no disponible | aidevgen-community-license-1.0 | Hugging Face; orientado a GPU |
| Durian-Qwen4-35B-A3B-Uncensored-GGUF | mismo base | no disponible | no disponible | aidevgen-community-license-1.0 | Hugging Face; variante sin censura |

## Limitaciones y advertencias

- **Fallo de la puerta de calidad**: el autor declara explícitamente que Yuzu no superó su integración pre-registrada y no la recomienda para producción. El IC 95% inferior del delta de precisión es -2,67 frente al umbral de -2.
- **Presupuesto de divergencia superado**: la KLD media de 0,1060 excede el límite de ~0,10 que aidevgen se impuso como presupuesto de variantes con pérdida.
- **Comparación engañosa si se usa una referencia obsoleta**: el +36,7% aparente frente a los 15,25 tok/s previos se reduce a +6,9% frente al baseline real (Mango).
- **Solo inglés**: la model card declara únicamente `en`; no hay soporte multilingüe documentado.
- **Contexto limitado en la configuración de ejemplo**: el comando recomendado usa `-c 8192`; no se documenta la longitud máxima real del modelo base.
- **Licencia no estándar**: `aidevgen-community-license-1.0` con campo `license: other`; las condiciones exactas de uso comercial no están detalladas en la información disponible y deben revisarse en el fichero LICENSE del repositorio.
- **Riesgo de alucinación**: no hay evaluación de alucinación publicada; al tratarse de una cuantización agresiva con pérdida medida, cabe esperar degradación adicional en tareas sensibles a la precisión.
- **Dependencia de builds recientes**: requiere `llama.cpp` b12969 o superior para cargar la arquitectura `qwen4exp`.
- **Estado de investigación**: el lanzador de aidevgen no selecciona Yuzu automáticamente; debe lanzarse con el comando avanzado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidevgen/Yuzu-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante recomendada para CPU (Mango): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante para GPU (Cherry): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Variante sin censura (Durian): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Motor de aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine
- Releases del motor: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio del autor: https://aidevgen.org
