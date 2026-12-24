# mordor-forge/DeepSeek-V4.1-Flash-1214-2xSpark-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-2xSpark-FP8 es un paquete de pesos cuantizados publicado por mordor-forge para servir el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 552.000 millones de parámetros totales y un diseño asimétrico de codificador-decodificador causal (8B activos en prefill, 16B activos en decode). La cuantización está optimizada específicamente para un clúster de dos NVIDIA DGX Spark (GB10, `sm_121`, 128 GiB de memoria unificada por nodo) con comunicación Dual-Rail 200 GbE RoCEv2 y paralelismo de tensores TP2.

El paquete combina capas MoE en cuantización Direct-FP8 de clase 3 bits (aproximadamente 2.56 bits por peso) con capas densas, atención, cabezal de salida y capas L20-L22 en EXL3, y se distribuye con cachés de rango preconstruidas para evitar el paso de compilación offline. Su relevancia radica en que permite ejecutar un modelo de 552B con contexto nativo de 1.048.576 tokens y visión activada sobre hardware de escritorio de gama alta (dos DGX Spark), un escenario que con pesos densos en 8 bits requeriría más de 514 GiB.

El repositorio ocupa 191,4 GB en disco y declara licencia `mit-and-apache-2.0` (etiquetada como `other` en Hugging Face), sin datos publicados sobre idiomas soportados ni benchmarks verificados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con codificador-decodificador causal asimétrico; 40 capas base (L00-L39) con profundidades de bucle D = 1/2/3 correspondientes a 40/52/64 visitas de capa; 384 expertos enrutados más 1 experto compartido fusionado (5 bits) |
| Parametros totales | 552.000 millones (552B) en el clúster; aproximadamente 276B residentes por Spark |
| Parametros activos | 8B en prefill / 16B en decode |
| Longitud de contexto | 1.048.576 tokens (1M) nativa |
| Tipos de cuantizacion | Direct-FP8 (E4M3) `TFQ3` ~2.56 bpw en capas MoE (28 capas base en (2,3), L15 y L30 en (3,3), L18-L19 y L35-L38 en (3,4) con centroides E-Means de Meta FAIR, L39 en (3,4) con LDLQ); EXL3 en capas densas, atención, indexer, `engram.wkv`, `lm_head`, L20-L22 y MTP; efectivo global ~2.63 bpw |
| Idiomas soportados | No disponible (el campo `language` de la model card no está poblado) |
| Licencia | `mit-and-apache-2.0` (etiqueta HF: `other`, con enlace a NOTICE) |
| Formato de pesos | Safetensors (overlay denso), `.fp8.tffpw` (capas MoE Direct-FP8), cachés binarias EXL3 de rango (`.bin`), tablas RoPE `.f32`, cubins `sm_121`; librería `tensorfold` |

Otros datos del paquete: 338 archivos y 178,28 GiB totales distribuidos en `tfpw/` (74 archivos, 150,59 GiB), `rank-cache/` (2 archivos, 25,96 GiB), `dense-overlay/` (21 archivos, ~994 MiB), `kit/` (225 archivos, ~636 MiB), `adapters/` opcional (9 archivos, ~136 MiB con `sushi-dsv41-loop-v1` FP32 y `LiteTree-DSpark` BF16) y `tables/`. El modelo base declara tablas Engram N-gram de 189,12 GiB por nodo, que no se incluyen y deben transmitirse desde NVMe local.

## Arquitectura y entrenamiento

La arquitectura es un MoE asimétrico de codificador-decodificador causal con 40 capas base y profundidades de recurrencia configurable (D = 1, 2 o 3, mapeadas a 40, 52 o 64 visitas de capa). El enrutamiento MoE mantiene `router top_p = 1.0`, es decir, sin poda de expertos: el paquete conserva las 37 capas MoE completas (L00-L19 y L23-L39) con 384 expertos enrutados y un experto compartido fusionado de 5 bits. Las capas L20-L22 se sirven en EXL3 junto al resto de componentes densos (atención, indexer, `engram.wkv`, `lm_head` y Multi-Token Prediction). La cuantización es una innovación propia: TensorFold combina un códec de 3 bits (`TFQ3`) ejecutado como Direct-FP8 (E4M3) sobre Tensor Cores de Blackwell (`sm_121`), centroides E-Means de 4 bits en las `W_down` de seis capas críticas (L18-L19, L35-L38) y LDLQ uniforme de 4 bits en L39. Las cachés de rango preconstruidas eliminan el requisito de compilación offline (`tf-dsv41-rank-cache`) y reducen el peso residente activo en GPU a ~9,2 GiB por rango, con el resto de expertos EXL3 no usados eliminados (~173,4 GiB ahorrados).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo RLHF, DPO u otras etapas de alineación. Tampoco se detallan innovaciones de decodificación especulativa más allá de la presencia de un módulo Multi-Token Prediction (MTP) en las cachés de rango y del adaptador opcional `LiteTree-DSpark` (rescorer BF16 en árbol) junto al adaptador de recurrencia de 3 profundidades.

## Capacidades

- Generación de texto autoregresiva con ventana de contexto nativa de 1.048.576 tokens.
- Razonamiento y matemáticas: no hay benchmarks publicados en la información disponible que cuantifiquen estas capacidades.
- Generación y comprensión de código: no se aportan métricas concretas en la información proporcionada.
- Capacidad de visión activada mediante el codificador visual incluido en `dense-overlay/model-vision.safetensors` (925,6 MiB, 266 tensores) y `kit/vision/gate_bias_vl.safetensors` (43 tensores).
- Eficiencia MoE con enrutamiento sin poda (`router top_p = 1.0`), conservando todos los expertos enrutados.
- Recurrencia de profundidad configurable (D = 1/2/3) mediante el adaptador opcional `sushi-dsv41-loop-v1`.
- Multi-Token Prediction (MTP) presente en las cachés EXL3 de rango.
- Rescorer en árbol opcional (`LiteTree-DSpark`, BF16) para reordenación de candidatos.
- Soporte de tool calling, function calling y flujos agénticos multi-paso: no documentado de forma explícita en la información disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Procesamiento de documentos largos y análisis de repositorios completos: la ventana de 1M tokens permite ingerir novelas, expedientes o árboles de código enteros en una sola pasada, útil para resumen, extracción estructurada y preguntas sobre el corpus sin troceado.
- Asistentes conversacionales de investigación con memoria extensa: mantener hilos de trabajo de decenas de miles de tokens de forma continua gracias al contexto nativo de 1.048.576 tokens, con el horizonte de 8B activos en prefill para peticiones largas y 16B en decode para respuestas.
- Análisis de imágenes técnicas: el codificador visual incluido permite describir diagramas, capturas de interfaz o documentación escaneada y combinar esa entrada con texto en la misma conversación.
- Despliegue on-premise en clúster de dos DGX Spark: el paquete está preconstruido para TP2 sobre GB10 con cachés listas, lo que evita la compilación offline y permite servir el modelo en una instalación cerrada con DoE limitada a NVMe local para las tablas Engram.
- Exploración de arquitecturas MoE recurrentes: el adaptador de recurrencia de 3 profundidades permite comparar el efecto de D = 1 frente a D = 2 y D = 3 sobre la misma base, útil para investigación sobre profundidad efectiva en MoE.
- Rescoring y reordenación de candidatos: con el rescorer `LiteTree-DSpark` BF16 se puede reordenar un conjunto de generaciones candidatas de un modelo menor y usar DeepSeek-V4.1-Flash solo como verificador, reduciendo cómputo frente a generar todas las respuestas con el modelo grande.
- Evaluación de cuantización de código abierto: el paquete sirve como banco de pruebas reproducible para medir pérdida de calidad de Direct-FP8 con `TFQ3` más E-Means frente a pesos originales en un entorno de dos nodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones verificadas en vivo sobre dos DGX Spark con TensorFold `v1214-spark-rc2.9`, relojes GPU bloqueados a 2200 MHz y `router top_p = 1.0`, pero no incluye cifras de MMLU, HumanEval, GSM8K u otros benchmarks en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 169,0 GiB de peso residente activo en el clúster, repartidos en ~84,5 GiB por Spark; el paquete en disco ocupa 178,28 GiB en 338 archivos, con 191,4 GB de tamaño total de repositorio.
- Por rango, el footprint activo declarado de las cachés EXL3 es de ~9,2 GiB por Spark, más ~75,29 GiB por rango procedentes de `tfpw/` en las capas MoE Direct-FP8.
- GPU recomendadas: NVIDIA DGX Spark con GB10 (`sm_121`) y 128,00 GiB de memoria unificada por nodo. No hay datos de compatibilidad con H100, A100 o GPUs de consumo.
- ¿Cabe en GPU de consumo? No disponible; la memoria unificada de 128 GiB por nodo y el requisito de dos nodos apuntan a un formato de clúster, no de tarjeta individual.
- Red: Dual-Rail 200 GbE RoCEv2 entre los dos Sparks para el paralelismo de tensores TP2.
- Almacenamiento: las tablas Engram N-gram de 189,12 GiB por nodo se transmiten desde NVMe local y no forman parte del paquete.
- Opciones de despliegue: motor de inferencia TensorFold (fork `Gdetrane/TensorFold`, etiqueta `v1214-spark-rc2.9`, Apache-2.0) mediante la receta `mordor-forge/DeepSeek-v4.1-Flash-1214-2x-DGX-Sparks` (Apache-2.0), con CLI que incluye `doctor`, `plan`, `wizard`, `fetch` y `build-engine`; `dense-overlay/` se monta en solo lectura como `/model:ro` en ambos nodos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; solo consta que las mediciones se tomaron con relojes GPU bloqueados a 2200 MHz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mordor-forge/DeepSeek-V4.1-Flash-1214-2xSpark-FP8 | 552B totales, 8B/16B activos | 1.048.576 tokens | Direct-FP8 `TFQ3` ~2.56 bpw + EXL3 (~2.63 bpw efectivo) | `mit-and-apache-2.0` | Hugging Face, con receta y motor Apache-2.0 en GitHub |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | 552B totales, 8B/16B activos | 1.048.576 tokens | No se especifica en la información disponible | No disponible en la información proporcionada | Hugging Face (`deepseek-ai`) |
| Otros paquetes cuantizados comparables de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

El único punto de comparación documentado es el modelo base sin cuantizar; no se aportan métricas comparativas de rendimiento ni otros repositorios equivalentes.

## Limitaciones y advertencias

- El sufijo `-FP8` del nombre es engañoso: el almacenamiento no es FP8 denso de 8 bits, sino códecs de cuantización de clase 3 bits que se ejecutan como Direct-FP8 (E4M3) en Tensor Cores de `sm_121`. Un FP8 denso de los 552B MoE/densos requeriría ~514,1 GiB (o ~703,2 GiB con las tablas Engram de 189,12 GiB), por encima de los 256 GiB de memoria unificada del clúster.
- Las tablas Engram N-gram de 189,12 GiB por nodo no se incluyen en el paquete y deben obtenerse del repositorio base y servirse desde NVMe local; sin ellas el comportamiento de contexto largo y de la familia de variantes no es completo.
- La cuantización agresiva (~2.56 bpw en capas MoE) introduce un riesgo de degradación de calidad frente a los pesos originales; la model card no publica benchmarks que lo cuantifiquen, por lo que cualquier validación en producción debe hacerse con evaluación propia.
- El repositorio declara 0 descargas y la etiqueta de licencia `other` con nombre `mit-and-apache-2.0`; las condiciones exactas están en el archivo NOTICE y deben revisarse para uso comercial.
- No hay datos publicados sobre idiomas soportados, sesgos ni tasas de alucinación.
- El despliegue está acoplado a la arquitectura DGX Spark/GB10 (`sm_121`) y al motor TensorFold `v1214-spark-rc2.9`; no se documentan alternativas de ejecución.
- El adaptador de recurrencia `sushi-dsv41-loop-v1` y el rescorer `LiteTree-DSpark` son opcionales y aparecen solo en el directorio `adapters/`; no se indica si el comportamiento por defecto corresponde a D = 1.
- El repositorio es muy reciente (creado el 18 de diciembre de 2026) y su reproducibilidad depende de los binarios y cubins `sm_121` incluidos en `kit/`.

## Enlaces

- Hugging Face: https://huggingface.co/mordor-forge/DeepSeek-V4.1-Flash-1214-2xSpark-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Nota de licencia: https://huggingface.co/mordor-forge/DeepSeek-V4.1-Flash-1214-2xSpark-FP8/blob/main/NOTICE
- Receta de servicio y CLI (Apache-2.0): https://github.com/mordor-forge/DeepSeek-v4.1-Flash-1214-2x-DGX-Sparks
- Fork del motor de inferencia TensorFold `v1214-spark-rc2.9` (Apache-2.0): https://github.com/Gdetrane/TensorFold/releases/tag/v1214-spark-rc2.9
