# HumanjavaEnterprises/Ergo-upstream-GGUF

## Resumen
Ergo-upstream-GGUF es una cuantización en formato GGUF del modelo Ergo de Amazon (checkpoint BF16 `Amazon-FMR/Ergo-bf16`), publicada por HumanjavaEnterprises. Se trata de un modelo de mezcla de expertos (MoE) de 1,1 billones de parámetros totales con 55.000 millones de parámetros activos por token, pensado para ejecutarse en una sola tarjeta de 96 GB junto con RAM del sistema, usando llama.cpp upstream sin modificaciones.

El interés de esta publicación es permitir ejecutar un modelo de escala de billón de parámetros en estaciones de trabajo con una o dos RTX PRO 6000 Blackwell Max-Q (96 GB) más 256 GB de DDR5, algo imposible con el checkpoint BF16 original (2,2 TB) o con el MXFP4 (583 GiB). Los expertos enrutados se cuantizan a aproximadamente 1,9 bits por peso mediante una matriz de importancia (imatrix) calculada específicamente sobre este modelo, cubriendo los 256 expertos de cada capa MoE; el resto de tensiones se mantiene en Q8_0.

Con 24.690 descargas y actualización el 25 de diciembre de 2026, el paquete incluye recetas reproducibles, sumas de comprobación SHA-256 y resultados de evaluación medidos en hardware real, lo que lo convierte en una opción interesante para quien quiera evaluar un modelo MoE masivo en local antes de comprometer infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer; 256 expertos por capa MoE |
| Parametros totales | 1.105.550.933.760 (~1,1 T) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | Hasta 32.768 tokens según el comando de ejemplo (`-c 32768`); evaluado a 8k; contextos más largos no verificados |
| Tipos de cuantizacion | GGUF: expertos enrutados en IQ2_XXS (~1,9 bits/peso) con imatrix, resto de pesos en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | amazon-ergo-open-weights-license (licencia de pesos abiertos de Amazon) |
| Formato de pesos | GGUF, repartido en 7 archivos (`Ergo-IQ2_XXS-onecard-00001-of-00007.gguf`) |
| Tamano del repo | 286,6 GB |
| Modelo base | Amazon-FMR/Ergo-bf16 |

## Arquitectura y entrenamiento
El modelo subyacente es Ergo de Amazon, un MoE de 1,1 T de parámetros con 55B activos y 256 expertos por capa MoE. Esta publicación no modifica el modelo: es una cuantización pura del checkpoint BF16 oficial, sin ajuste fino, fusiones ni cambios de comportamiento. La cuantización aplica IQ2_XXS a los expertos enrutados (los tensores `ffn_up_exps` y `ffn_down_exps`) y Q8_0 al resto.

El elemento técnico diferencial es la matriz de importancia (imatrix) de llama.cpp, calculada sobre el propio modelo y que abarca los 256 expertos de todas las capas MoE, lo que reduce la degradación típica de las cuantizaciones de 2 bits. La receta, las herramientas y las evaluaciones son públicos en el repositorio `HumanjavaEnterprises/ergo-upstream`, por lo que el proceso es reproducible para cualquier checkpoint de Ergo. Los datos de entrenamiento (número de tokens, composición, técnicas de alineación como RLHF o DPO) no están disponibles en la información proporcionada. El nombre del repositorio indica que la cuantización está pensada para llama.cpp upstream desde el commit `ee467158` en adelante, e incluye soporte de caché de expertos (`--moe-cache-mib`).

## Capacidades
- Generación de texto conversacional (el modelo está etiquetado como `conversational` y `text-generation`).
- Razonamiento en modo "thinking" opcional, controlable mediante `--chat-template-kwargs '{"enable_thinking":false}'` (etiquetas think en la plantilla Jinja).
- Razonamiento matemático, evaluado con GSM8K (241/250 aciertos).
- Conocimiento general y razonamiento multitema, evaluado con MMLU (412-415 sobre 500 según la configuración).
- Gestión de conversaciones multiturno mediante plantilla de chat Jinja (`--jinja`).
- Comportamiento de rechazo conservador y consistente con el modelo base: 19 de 20 rechazos en la batería de evaluación.
- Compatibilidad con el ecosistema llama.cpp y herramientas construidas sobre él (llama-server, endpoints compatibles).
- No se han documentado capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso
- **Inferencia local de un modelo de billón de parámetros en estación de trabajo**: el paquete permite ejecutar el Ergo completo (sin podar) en una única RTX PRO 6000 Blackwell de 96 GB más 256 GB de RAM DDR5, a 6-7 tok/s en chat corto. Es adecuado para equipos que quieran evaluar modelos de frontera sin acceso a un clúster.
- **Servidor de chat con caché de expertos**: configure llama-server con `--moe-cache-mib 24000` y `--moe-cache-cpu-share 0.7` para subir el rendimiento a unos 17 tok/s con las mismas cantidades sin pérdida medible en las evaluaciones. Útil para prototipos de asistentes internos con latencia aceptable.
- **Procesamiento por lotes con contexto de 32k tokens**: la ventana configurable (`-c 32768`) permite tareas de resumen de documentos extensos o análisis de diálogos largos, aunque el rendimiento solo se ha medido a 8k.
- **Evaluación y caracterización de cuantizaciones**: el repositorio incluye recetas y baterías de prueba (GSM8K, MMLU, perplejidad) pensadas para medir la degradación de una cuantización de ~2 bits frente a precisión completa, útil para investigadores que estudian cuantización de MoE.
- **Inspección del comportamiento de seguridad del modelo base**: la batería de 20 pruebas de rechazo permite comparar si la cuantización altera las respuestas de rechazo del modelo original.
- **Base para estudios de cuantización reproducible**: al ser la receta genérica para cualquier checkpoint de Ergo, se puede aplicar a futuras versiones y comparar resultados con las líneas base ya publicadas.
- **Despliegue en configuración multi-GPU**: con dos tarjetas de 96 GB se alcanzan ~31 tok/s, adecuado para usos interactivos de baja concurrencia (`-np 1`).

## Benchmarks y rendimiento

| Metrica | Una tarjeta (7,4 tok/s) | Una tarjeta + caché (16,9 tok/s) | Dos tarjetas + caché (31,0 tok/s) |
|---|---|---|---|
| Perplejidad | 3,2526 | 3,2526 | 3,2526 |
| GSM8K | 241/250 | 241/250 | 239/250 |
| MMLU | 412/500 | 412/500 (413 vs 412, p exacto McNemar = 1,0) | 415/500 |
| Rechazos | 19/20 | 19/20 | 19/20 |
| Velocidad ponderada en evals | 7,4 tok/s | 16,4 tok/s | 30,4 tok/s |

No existe línea base local de precisión completa: los checkpoints BF16 (2,2 TB) y MXFP4 (583 GiB) no caben en la máquina de pruebas. Las diferencias entre las configuraciones no son estadísticamente significativas (p de McNemar exacto de 0,22 y 1,0 según el caso). No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware
- **VRAM y RAM para una tarjeta**: ~88 GB de VRAM y ~180 GiB de RAM con el comando base (`-ot` mantiene los expertos enrutados de las capas 1-15 en la GPU y el resto en RAM). Requiere tarjeta de 96 GB (por ejemplo, RTX PRO 6000 Blackwell Max-Q) y 256 GB de DDR5.
- **Con caché de expertos en una tarjeta**: ~85 GB de VRAM y ~215 GiB de RAM libre (≈212 GiB para expertos fijados en RAM, obligado `-lm none`).
- **Con dos tarjetas de 96 GB**: ~84 + ~86 GiB de VRAM y ~195 GiB de RAM libre (≈181 GiB para expertos), ~31 tok/s. La configuración previa sin caché requiere ~130 GiB de RAM.
- **GPU recomendadas**: RTX PRO 6000 Blackwell Max-Q (96 GB) en configuraciones de una o dos unidades, probadas sobre Xeon w5-3525 de 16 núcleos con 256 GB de DDR5.
- **GPU de consumo (RTX 4090, 24 GB)**: no es viable cargar el modelo completo; no se ha documentado ninguna configuración de ese tipo.
- **Software**: llama.cpp upstream desde el commit `ee467158`; el modelo requiere `-lm none` (el mapeo de memoria por mmap reduce la decodificación a ~1,5 tok/s) y `--cache-ram 0` cuando se usa caché de expertos.
- **Latencia y throughput medidos**: 6-7 tok/s en chat corto con una tarjeta; 7,41 tok/s medianos en decodificación con una tarjeta base; 16,87 tok/s medianos con caché de expertos; 26-31 tok/s con dos tarjetas (30,4 tok/s de media en evaluaciones).
- **Opciones de despliegue**: llama-server (comandos documentados), con compatibilidad con herramientas basadas en llama.cpp. No se documenta vLLM, TGI ni Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ergo-upstream-GGUF (esta publicacion) | 1,1 T totales / 55B activos | Hasta 32k configurado, 8k evaluado | GGUF IQ2_XXS + Q8_0 | amazon-ergo-open-weights-license | Reducción a ~286,6 GB; ejecutable en 1-2 tarjetas de 96 GB |
| Amazon-FMR/Ergo-bf16 (base) | 1,1 T / 55B activos | Contexto largo soportado por Ergo | BF16 (2,2 TB) | amazon-ergo-open-weights-license | No cabe en la máquina de pruebas; sin cuantizar |
| Ergo MXFP4 (original) | 1,1 T / 55B activos | No disponible | MXFP4 (583 GiB) | amazon-ergo-open-weights-license | Tampoco cabe en la máquina de pruebas |
| Otros MoE comparables | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos comparativos | 

No hay datos de rendimiento del modelo base BF16 o MXFP4 en el entorno local, por lo que no se puede comparar la pérdida de calidad de esta cuantización frente a la precisión completa.

## Limitaciones y advertencias
- **Pérdida de calidad no cuantificada**: a ~1,9 bits por peso de experto se espera degradación frente a BF16, pero no existe línea base local completa (2,2 TB y 583 GiB no caben en la máquina de pruebas).
- **Contexto largo sin verificar**: las evaluaciones se hicieron a 8k tokens; aunque Ergo soporta contextos mayores, no se han probado en esta configuración.
- **Requisitos de RAM elevados**: la caché de expertos exige ~215 GiB de RAM libre; sin suficiente RAM, la decodificación cae a valores entre 1,5 y 7 tok/s.
- **Concurrencia limitada**: los comandos documentados usan `-np 1`; no hay datos de throughput con múltiples peticiones simultáneas.
- **Riesgo de alucinación**: al ser un modelo cuantizado a baja precisión en los expertos, el riesgo de respuestas incorrectas o incoherentes puede aumentar respecto al modelo base; no se ha medido la tasa de alucinación.
- **Idiomas**: no se especifican los idiomas soportados; no hay garantía de rendimiento en castellano u otros idiomas fuera del inglés evaluado.
- **Licencia**: la `amazon-ergo-open-weights-license` no es una licencia permisiva estándar; hay que revisar `LICENSE.md` para restricciones de uso comercial antes de desplegar en producción.
- **Sin verificación por parte del autor original**: esta publicación es de terceros (HumanjavaEnterprises), no de Amazon; el comportamiento de rechazo y las decisiones de seguridad dependen del modelo base, pero la cuantización no ha sido validada oficialmente por Amazon.
- **Caché de expertos condicionada al contexto**: con contextos mayores que 8k se necesita reducir `--moe-cache-mib`, lo que reduce el rendimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/HumanjavaEnterprises/Ergo-upstream-GGUF
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Repositorio de la receta y herramientas: https://github.com/HumanjavaEnterprises/ergo-upstream
- Instrucciones de compilación: https://github.com/HumanjavaEnterprises/ergo-upstream/blob/main/build/README.md
- Resultados de evaluación y optimización: https://github.com/HumanjavaEnterprises/ergo-upstream/blob/main/EVALS.md
