# Levier-IA/DeepSeek-V4.1-Flash-1214-DERISKED-One-Spark-XENO

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-One-Spark-XENO es un empaquetado sin pérdida (bit-exact) del modelo Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-One-DGX-Spark, publicado por Levier-IA. No se trata de un entrenamiento nuevo, sino de una recodificación de los pesos originales mediante los formatos propietarios XNT1 (modo 3, v7e4) para pesos BF16 y XNF8 v1.1 para las tablas Engram en FP8 E4M3 con escalas UE8M0. El objetivo es reducir el espacio en disco manteniendo una reconstrucción bit a bit idéntica de los tensores originales, con cero discrepancias verificadas.

El modelo está optimizado para ejecutarse en una única NVIDIA DGX Spark (GB10, sm_121, 121,69 GiB de LPDDR5X unificada), con cuantización EXL3 a 1,55 bits por peso (bpw) y soporte nativo de visión CUDA. La reducción total asciende a 37,66 GB: 847,58 MB en pesos BF16 y 36,81 GB en tablas Engram. El paquete incluye recetas y parches Apache-2.0 en GitHub para reproducir el despliegue.

Su relevancia radica en demostrar que es posible servir un modelo multimodal de contexto largo (hasta 512K tokens en una sola Spark, y 1M en configuración de dos Spark) con un presupuesto de memoria muy ajustado, sin pérdida de calidad respecto al modelo base y con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), con tablas Engram y modulo MTP; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 512K tokens en 1x DGX Spark (CONTEXT=524288); 1M en configuracion 2x DGX Spark (TP=2) |
| Tipos de cuantizacion | EXL3 1,55 bpw (modelo base); XNT1 mode 3 v7e4 (pesos BF16); XNF8 v1.1 (tablas Engram FP8 E4M3 + UE8M0); version 2,92 bpw en el flagship de 2x Spark |
| Idiomas soportados | en, fr |
| Licencia | MIT |
| Formato de pesos | safetensors (originales) y formatos propietarios .xnt / .xnf8 (XENO); repo de 281,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a DeepSeek-V4.1-Flash-1214, un modelo multimodal de tipo image-text-to-text con tablas Engram (memoria de asociacion por capas, con 384 millones de filas por tabla en las capas 1 y 14) y un modulo MTP (multi-token prediction) que habilita decodificacion especulativa. El empaquetado XENO no modifica la arquitectura: recodifica los tensores BF16 con XNT1 mode 3 (v7e4, ratio 69,30 %) y las tablas Engram FP8 con XNF8 v1.1 (ratio 81,85 %), con alineacion O_DIRECT de 512 B y CRC32C para integridad.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base. La model card indica que el modelo base ha sido "abliterated" y "derisked", etiquetas que sugieren una modificacion para eliminar rechazos y reducir riesgos, pero no se detalla la metodologia. El empaquetado se certifico en vivo sobre una GB10 con 121,69 GiB de memoria unificada, con 0 errores y 0 reinicios.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 512K tokens en una sola Spark.
- Procesamiento de imagen y texto (pipeline image-text-to-text); la prueba de vision CUDA con una PNG roja de 64x64 devolvio "Red" en 9,084 s.
- Razonamiento con modo thinking desactivable (las pruebas certificadas se hicieron con thinking OFF; la model card menciona etiquetas think).
- Soporte de tool calling / function calling: la prueba de Tool JSON paso (PASS).
- Decodificacion especulativa con drafts (DRAFTS=1, tasa de aceptacion del 53,8 %).
- Capacidades multilingues limitadas a ingles y frances segun la model card.
- Modo A Dual-Spark: carga simultanea con un modelo companion (Qwen4-35B-A3B-XENO-v7e4) en una segunda Spark, con rendimiento combinado de 274,62 tok/s.
- Capacidad de gestion de memoria con O_TMPFILE sin Shmem (maximo 182,1 MiB).

## Casos de uso

- Servicio de inferencia multimodal en una unica DGX Spark: el modelo cabe en 121,69 GiB de memoria unificada con contexto de 512K y vision nativa, lo que permite desplegar un asistente que responde sobre imagenes y documentos largos sin infraestructura adicional.
- Atencion al cliente automatizada con conversaciones multi-turno: el contexto de 512K tokens permite mantener historiales extensos y documentos de referencia en la misma ventana, con tool calling para consultar sistemas internos.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, formularios o graficos y combinarla con texto en una sola pasada.
- Generacion de codigo asistida por herramientas: el soporte de tool calling y la decodificacion especulativa (53,8 % de aceptacion) permiten integrarlo en pipelines de CI/CD o asistentes de IDE con latencia de primer token de 0,33 s en decodificacion.
- Despliegue en entornos con presupuesto de memoria ajustado: la compresion sin perdida de 37,66 GB reduce el almacenamiento necesario sin degradar la calidad, util para nodos edge o laboratorios con una sola GPU.
- Evaluacion e investigacion de tecnicas de compresion: el paquete incluye recetas y parches Apache-2.0 en GitHub para reproducir el empaquetado XNT1/XNF8 y verificar la reconstruccion bit-exacta.
- Servicio de alto rendimiento en configuracion de dos Spark: con TP=2 y 1M de contexto se obtienen 274,62 tok/s combinados en modo Dual-Spark, adecuado para cargas concurrentes (C=4 y C=8).

## Benchmarks y rendimiento

Resultados certificados en una DGX Spark (TP=1, ATTIC=0, CONTEXT=524288, VISION_NATIVE=1, T=0, thinking OFF), con la Spark hermana sirviendo simultaneamente Qwen4-35B-A3B-XENO-v7e4:

| Metrica | Valor | Notas |
|---|---:|---|
| Prefill 2K / 8K / 32K | 1.064,25 / 1.571,96 / 1.633,95 tok/s | TTFT 1,90 / 5,01 / 19,23 s |
| Decode single-stream (C=1) | 33,51 tok/s (34,47 multi) | TTFT 0,33 s, aceptacion de draft 53,8 % |
| Decode multi-stream (C=2 / C=4) | 52,12 / 75,17 tok/s | 0 errores |
| Mode A Dual-Spark combinado | 79,72 (C=1+1) / 274,62 tok/s (Q8+D4) | Qwen4 C=8 (199,45) + DSV41 C=4 (75,17) |
| Smoke / Tool JSON / Vision CUDA | PASS / PASS / PASS | PNG roja 64x64 → "Red" (9,084 s) |
| UMA Headroom (34 muestras) | 3,68 pre / 1,32 min / 4,82 GiB post | max Shmem 182,1 MiB, 0 OOM, 0 reinicios |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 121,69 GiB de memoria unificada LPDDR5X en una DGX Spark (GB10, sm_121); el repo ocupa 281,7 GB en disco.
- GPU recomendadas: NVIDIA DGX Spark (GB10, sm_121) en configuracion de una unidad; dos DGX Sparks en TP=2 para el flagship de 1M de contexto.
- No cabe en GPU de consumo convencional: el empaquetado esta disenado especificamente para la memoria unificada de GB10.
- Opciones de despliegue: recetas y parches en el repositorio GitHub Levier-IA/DeepSeek-V4.1-Flash-XENO-One-DGX-Spark (Apache-2.0); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 1,90 s (2K) a 19,23 s (32K) en prefill; 0,33 s en decode; 33,51 tok/s en single-stream y hasta 75,17 tok/s con C=4; 274,62 tok/s combinados en Dual-Spark.
- Nota de la model card: los archivos de pesos (117 archivos adicionales) estaban en cola de subida automatica tras los 4 shards Engram TP=2 en el momento de la publicacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-One-Spark-XENO (este) | no disponible | 512K (1M en 2x Spark) | 33,51 tok/s C=1; 75,17 tok/s C=4; 274,62 tok/s Dual-Spark | MIT | Hugging Face + GitHub |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-One-DGX-Spark (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Levier-IA/DeepSeek-V4.1-Flash-1214-DERISKED-XENO (flagship 2x Spark) | no disponible | 1M | no disponible | MIT (segun repo) | Hugging Face + GitHub |
| Levier-IA/Qwen4-35B-A3B-XENO-v7e4 (companion Mode A) | 35B totales (A3B) | no disponible | 199,45 tok/s con C=8 | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo base esta etiquetado como "abliterated" y "derisked": se ha modificado para eliminar rechazos, lo que puede aumentar el riesgo de generar contenido inapropiado o no filtrado. No se documenta la metodologia ni las salvaguardas resultantes.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad publicados en la informacion disponible.
- Soporte multilingue limitado a ingles y frances; no se garantiza un rendimiento adecuado en castellano.
- La licencia MIT se aplica al empaquetado, pero los pesos derivan de deepseek-ai/DeepSeek-V4.1-Flash-1214 y Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-One-DGX-Spark; conviene verificar las condiciones de los modelos originales antes de uso comercial.
- Dependencia de hardware especifico: los formatos XNT1/XNF8 y las recetas estan orientados a GB10 (sm_121) y aarch64 NEON; no hay soporte documentado para otras GPU.
- El repositorio estaba incompleto en el momento de la publicacion (117 archivos de pesos pendientes de subida), lo que puede impedir la carga completa.
- Las pruebas de rendimiento se realizaron con thinking desactivado (T=0) y con una Spark hermana compitiendo por recursos, por lo que los numeros pueden variar en otros escenarios.
- La cuantizacion EXL3 a 1,55 bpw es agresiva; aunque el empaquetado XENO es sin perdida respecto al modelo cuantizado, la perdida respecto al modelo original en BF16 no se documenta.

## Enlaces

- Hugging Face: https://huggingface.co/Levier-IA/DeepSeek-V4.1-Flash-1214-DERISKED-One-Spark-XENO
- Modelo base: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-One-DGX-Spark
- GitHub (receta y parches, Apache-2.0): https://github.com/Levier-IA/DeepSeek-V4.1-Flash-XENO-One-DGX-Spark
- Flagship 2x DGX Spark: https://huggingface.co/Levier-IA/DeepSeek-V4.1-Flash-1214-DERISKED-XENO
- GitHub flagship 2x Spark: https://github.com/Levier-IA/DeepSeek-V4.1-Flash-XENO-2x-DGX-Sparks
- Companion Mode A: https://huggingface.co/Levier-IA/Qwen4-35B-A3B-XENO-v7e4
