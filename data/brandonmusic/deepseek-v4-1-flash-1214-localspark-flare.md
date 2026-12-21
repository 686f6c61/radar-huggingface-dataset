# brandonmusic/DeepSeek-V4.1-Flash-1214-LocalSpark-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-LocalSpark-FLARE es un paquete de inferencia preparado y firmado para el modelo base DeepSeek-V4.1-Flash-1214, publicado por el usuario brandonmusic. No es un modelo entrenado desde cero, sino un adaptador y runtime que equipa el modelo base con LocalSpark v4, un decodificador especulativo sin pérdida (lossless) que acelera la generación manteniendo exactamente la distribución de salida del modelo objetivo. El paquete está construido para servir en paralelo de tensores (TP4) sobre cuatro GPU NVIDIA RTX PRO 6000 Blackwell (gb202, SM120).

El runtime subyacente es Hyperflare (Flare) v0.7.7, un motor de inferencia nativo en Rust (NVIDIA/hyperflare-inference). El paquete incluye pesos preparados, kernels CUDA compilados para SM120, grafos de ejecución capturados (137 grafos por rango, 548 en total) y metadatos firmados. La carga se realiza directamente en GPU en aproximadamente 54,8 segundos desde NVMe, sin Python y sin compilación en tiempo de ejecución. Es relevante porque demuestra una ruta de despliegue de muy baja latencia para un modelo MoE grande con visión, contexto de 1.048.576 tokens y hasta 64 peticiones concurrentes, aunque con fuertes restricciones de hardware y formato.

El repositorio ocupa 866,5 GB y declara licencia Apache 2.0. Los idiomas soportados no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con 40 capas transformer objetivo, torre de visión y tablas de embeddings Engram; decodificación especulativa LocalSpark v4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens por petición (22.112.512 tokens de caché KV agrupados en 4 GPU de 96 GiB) |
| Tipos de cuantizacion | MXFP4, NVFP4, FP8, MXFP8, CSF (según etiquetas del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de Hyperflare (pesos preparados, kernels SM120 y grafos capturados); no compatible con Transformers, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con torre de visión y tablas de embeddings Engram. Todas las capas objetivo, los pesos de la torre de visión y las tablas Engram permanecen estrictamente congelados. LocalSpark v4 solo modifica la ruta de propuesta especulativa mediante tres mecanismos: un GlobalKVTap Pre-FFN (pre_mtp1_ffn dentro de mtp.1) de 16 cabezas y rango 256 que actúa como puente de atención cruzada de solo lectura hacia la caché KV global comprimida de la capa 20, elevando la atención de tramos copiados 12,0 veces (de 2,32 % a 27,91 %); un ensanchamiento a la derecha del índice disperso L36_widen8 que amplía los picos top-512 de la capa 36 con 22,8 µs por ronda en SM120 y mantiene un recuerdo exacto de tokens fuente distantes del 91,5 % al 95,5 % en profundidades d=1..7; y un Stage-0 con PCA de datos, decodificador de valores NoPE de 4M tokens, dpal_tv_kl al 98 % TV y QAT MXFP8 1x32 sobre los seis pesos compartidos de FFN de mtp.{1,2} (error relativo medio de forward de 0,00554).

El entrenamiento, la inicialización Stage-0, la ablación y la evaluación en línea se realizaron con 8 GPU NVIDIA H100 80GB SXM5 donadas por Lambda Inc. La verificación ejecuta muestreo por rechazo exacto con vocabulario paralelo entre rangos en Flare, preservando la distribución de salida del objetivo con temperature=1.0 y top_p=1.0 por defecto. El paquete incluye un head LiteTree Markov-fused de profundidad 7 recalibrado (+0,0975 AL en test retenido, n=5.711) y fusiones de kernels para SM120 Blackwell.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Comprensión de imágenes (pipeline image-text-to-text) mediante la torre de visión congelada del modelo base.
- Decodificación especulativa sin pérdida con hasta 7 tokens de borrador por ronda y verificación adaptativa.
- Servicio de hasta 64 peticiones concurrentes con ventanas de hasta 1.048.576 tokens por petición.
- API compatible con OpenAI.
- Soporte de cuantización mixta MXFP4, NVFP4, FP8 y MXFP8 en el paquete.
- No se documentan en la información disponible capacidades de tool calling, function calling ni agentes.

## Casos de uso

- Servicio de chat conversacional de largo contexto: el modelo puede mantener conversaciones multi-turno con ventanas de hasta 1.048.576 tokens, adecuado para asistentes que arrastran documentos extensos o historiales largos sin truncado.
- Análisis de imágenes con texto asociado: el pipeline image-text-to-text permite describir, clasificar o responder preguntas sobre imágenes en el mismo flujo conversacional.
- Inferencia de baja latencia en producción: el paquete precargado con grafos capturados y carga en 54,8 segundos desde NVMe reduce el arranque en frío y evita compilación en tiempo de ejecución, útil en despliegues con reinicios frecuentes.
- Evaluación de decodificación especulativa: investigadores pueden comparar LocalSpark v4 frente a v3.1 y Native DSpark sobre el mismo binario Hyperflare v0.7.7 con los benchmarks incluidos.
- Servicio multi-cliente con API compatible con OpenAI: hasta 64 peticiones concurrentes permiten atender cargas de trabajo de equipos o aplicaciones que ya consumen la interfaz OpenAI.
- Procesamiento por lotes de documentos largos: la ventana de 1M tokens y la caché KV agrupada de 22,1M tokens facilitan tareas de resumen, extracción o preguntas sobre corpus extensos.
- Investigación en decodificación especulativa con GlobalKVTap: el repositorio publica scripts de entrenamiento v4, datasets JSON verificados y una guía de ingeniería del GlobalKVTap para reutilizar el mecanismo en otros modelos.

## Benchmarks y rendimiento

Los benchmarks publicados comparan LocalSpark v4 (gb202-tp4-202612201558), LocalSpark v3.1 y Native DSpark sobre el mismo binario Hyperflare v0.7.7, con cuatro RTX PRO 6000 Blackwell (GPU 0 y 2 en Max-Q a 300 W; GPU 1 y 4 Workstation Edition a 450 W), PCIe RO=1, tablas Engram en RAM de host (188,8 GiB), --mtp-draft-tokens 7 --mtp-adaptive-verification (alpha=1.0) y muestreo por defecto (temperature=1.0, top_p=1.0).

| Comparación | Celdas válidas | Resultado |
|---|---|---|
| LocalSpark v4 vs Native DSpark (alpha=1.0) | 24 (19 decode + 5 held-out) | 20/24 más rápido (17/19 decode: 4/4 en 0K, 5/5 en 32K, 4/5 en 128K, 4/5 en 256K; 3/5 held-out); 23/24 mayor longitud de aceptación medida; 21/24 mayor supervivencia en profundidad 1 S_vr(1) |
| LocalSpark v4 vs LocalSpark v3.1 (alpha=1.0) | 24 | 17/24 celdas válidas más rápidas |

La celda 0K C=8 se excluyó por el guardia de bucle ignore_eos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 75,84 GiB por GPU cargado en configuración de 4 GPU de 96 GiB; caché KV agrupada de 22.112.512 tokens.
- GPU recomendadas: 4x NVIDIA RTX PRO 6000 Blackwell (gb202, SM120), con variantes Max-Q a 300 W y Workstation Edition a 450 W.
- No cabe en GPU de consumo estándar: el formato propietario y la configuración TP4 sobre SM120 impiden su uso en RTX 4090 u otras tarjetas no Blackwell.
- Despliegue: exclusivamente mediante el runtime Hyperflare (Flare) v0.7.7; no compatible con vLLM, llama.cpp, Ollama, TGI, SGLang ni Transformers.
- Latencia y throughput: carga en aproximadamente 54,8 segundos desde NVMe; no se publican cifras absolutas de tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-LocalSpark-FLARE | no disponible | 1.048.576 tokens | 20/24 celdas más rápido que Native DSpark; 17/24 más rápido que LocalSpark v3.1 | Apache 2.0 | Paquete Hyperflare v0.7.7, 866,5 GB, 51 descargas |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | Modelo base referenciado |
| LocalSpark v3.1 | no disponible | no disponible | Inferior a v4 en 17/24 celdas válidas | no disponible | Versión anterior del decodificador |
| Native DSpark | no disponible | no disponible | Inferior a v4 en 20/24 celdas válidas | no disponible | Decodificador nativo del runtime |

## Limitaciones y advertencias

- El formato es propietario de Hyperflare: no se puede cargar en Transformers, vLLM, SGLang ni llama.cpp, lo que bloquea integraciones estándar.
- Requiere hardware muy específico (4x RTX PRO 6000 Blackwell SM120) y una configuración TP4 concreta; no es portable a otras GPU.
- El repositorio ocupa 866,5 GB y exige almacenamiento NVMe rápido y 188,8 GiB de RAM de host para las tablas Engram.
- Los idiomas soportados no están documentados, por lo que no se puede garantizar cobertura multilingüe.
- No se documentan capacidades de tool calling, function calling ni uso como agente.
- El muestreo por defecto (temperature=1.0, top_p=1.0) preserva la distribución del objetivo, pero no se han publicado evaluaciones de sesgo ni de tasa de alucinación.
- La licencia Apache 2.0 cubre el paquete, pero el modelo base y los componentes de terceros (NVIDIA NVLabs, Nemotron, etc.) pueden tener condiciones adicionales no detalladas.
- El paquete está firmado y verificado contra un almacén de confianza vacío; su uso en producción exige revisar la cadena de confianza y los créditos.
- La celda 0K C=8 se excluyó de los benchmarks por un guardia de bucle ignore_eos, lo que indica un comportamiento conocido a documentar.

## Enlaces

- Hugging Face: https://huggingface.co/brandonmusic/DeepSeek-V4.1-Flash-1214-LocalSpark-FLARE
- Repositorio LocalSpark: https://github.com/brandonmmusic-max/LocalSpark
- Scripts de entrenamiento v4: https://github.com/brandonmmusic-max/LocalSpark/tree/main/training/v4
- Guía GlobalKVTap: https://github.com/brandonmmusic-max/LocalSpark/blob/main/docs/GLOBAL_KV_TAP_RECIPE.md
- Runtime Hyperflare: NVIDIA/hyperflare-inference (referenciado en la model card)
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en la model card)
