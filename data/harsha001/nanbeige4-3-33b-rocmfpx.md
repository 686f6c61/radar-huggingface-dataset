# Harsha001/Nanbeige4.3-33B-ROCmFPX

## Resumen

Nanbeige4.3-33B-ROCmFPX es una cuantización en formato GGUF del modelo Nanbeige4.3-33B, un modelo denso de 33.100 millones de parámetros desarrollado por Nanbeige y orientado a tareas de agente, programación y razonamiento. La cuantización la publica el usuario Harsha001 y utiliza los tipos de peso de baja precisión ROCmFPX (ROCmFP4 y ROCmFPX), un fork de llama.cpp diseñado para GPUs AMD mediante Vulkan y HIP/ROCm.

El interés de esta ficha radica en que permite ejecutar un modelo de 33B en hardware AMD de gama alta para consumidores, como el Strix Halo, con archivos de entre 18,6 GB y 34,2 GB según la precisión. El modelo base es denso (no MoE), con 33.118.977.024 parámetros, soporte de 512K tokens de contexto en su versión original y licencia Apache-2.0.

No obstante, conviene señalar que estos archivos requieren el fork HV3002/ROCmFPX, no han sido probados en hardware AMD por el autor de la cuantización y que el propio autor advierte de que el modelo pierde más calidad a 4 bits que la mayoría, recomendando el archivo de 8 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE) |
| Parámetros totales | 33.118.977.024 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 512K tokens en el modelo original |
| Tipos de cuantización | Q8_0_ROCMFPX (8 bits), Q4_0_ROCMFP4_STRIX_O8 (4 bits con capa de salida a 8 bits), Q6_0_ROCMFPX (6 bits, retirado), Q4_0_ROCMFP4_FAST (4 bits, retirado), Q3_0_ROCMFPX (medido, no publicado) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipos ROCmFPX y ROCmFP4) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-33B es un transformer denso de 33.100 millones de parámetros, ajustado para conversación y orientado a agentes, programación y razonamiento. El modelo card de la cuantización no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se emplearon técnicas de RLHF o DPO; esa información corresponde al modelo base y no está disponible en la información proporcionada.

La cuantización se generó en cuatro pasos documentados por el autor: conversión de BF16 a GGUF con el script `convert_hf_to_gguf.py` del fork; cálculo de una importance matrix sobre el texto de calibración `calibration_datav3` en fragmentos de 512 tokens; cuantización con `llama-quantize --imatrix` ejecutando una pasada por tipo, con la opción `--output-tensor-type q8_0_rocmfpx` para los archivos `_O8`; y evaluación de calidad decodificando cada cuantización a F16 con el código CPU del fork y puntuando en la misma GPU NVIDIA que la referencia BF16. El autor indica que no fueron necesarias escalas por tensor porque los pesos del modelo son lo bastante grandes para las escalas de bloque de ROCmFPX.

La innovación técnica destacable es el uso de los tipos de peso ROCmFPX/ROCmFP4, que permiten precisiones de 4 y 8 bits con escalas de bloque adaptadas a GPUs AMD. El modelo base incluye además un modo de razonamiento activado por defecto mediante etiquetas think, que puede desactivarse con `enable_thinking=false` en la plantilla de chat.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento explícito mediante etiquetas think activadas por defecto, desactivables desde la plantilla de chat.
- Programación y tareas de agente, según la orientación declarada del modelo base.
- Soporte de tool calling y uso de agentes, con parámetros de muestreo recomendados distintos (temperatura 1.0, top-p 0.95) frente a los de razonamiento y chat (temperatura 0.6, top-p 0.95).
- Contexto largo de hasta 512K tokens en el modelo original.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se declaran capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Asistente de programación en local sobre GPU AMD: el modelo puede servir código y explicaciones en un entorno sin conexión a la nube, ejecutado con `llama-server` del fork ROCmFPX y el archivo Q8_0 de 34,2 GB en un Strix Halo.
- Agente autónomo con tool calling: con temperatura 1.0 y top-p 0.95, el modelo puede encadenar llamadas a herramientas en flujos multi-paso, aprovechando su orientación a agentes y su contexto de hasta 512K tokens.
- Análisis de documentos largos en inglés o chino: la ventana de contexto extendida permite resumir o extraer información de repositorios completos o informes extensos en una sola pasada.
- Razonamiento paso a paso con modo think: útil para depuración de código, demostraciones matemáticas o análisis de causas raíz, activando el bloque de razonamiento antes de la respuesta final.
- Despliegue en estaciones de trabajo con GPU AMD de consumo: la variante Q4_0_ROCMFP4_STRIX_O8 de 18,6 GB permite ejecutar el modelo en equipos con 24 GB de VRAM o en un Strix Halo con memoria unificada.
- Servidor de chat multiusuario en intranet: mediante `llama-server` con `--jinja` y contexto de 32.768 tokens, se puede exponer una API compatible con OpenAI para aplicaciones internas.
- Evaluación comparativa de cuantizaciones: los datos de KLD y coincidencia de top-1 publicados permiten reproducir experimentos de calidad de cuantización sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de calidad de cuantización medidas sobre WikiText-2 (40 fragmentos de 512 tokens), con la referencia BF16 en perplejidad 21,52:

| Archivo | Tamaño | PPL | KLD | Coincidencia top-1 | Estado |
|---|---:|---:|---:|---:|---|
| Q8_0_ROCMFPX | 34,2 GB | 21,711 | 0,0192 | 94,91% | Recomendado |
| Q6_K_ROCMFPX | 27,3 GB | 21,848 | 0,0220 | 93,83% | Retirado |
| Q4_0_ROCMFP4_STRIX_O8 | 18,6 GB | 21,397 | 0,1114 | 86,56% | Disponible |
| Q4_0_ROCMFP4_FAST | 17,6 GB | 22,247 | 0,1822 | 79,61% | Retirado |
| Q4_0_ROCMFP4_STRIX (sin O8) | No disponible | No disponible | 0,1744 | No disponible | Medido, no publicado |
| Q4_K_M de llama.cpp estándar | ~20 GB | No disponible | 0,0716 | 89,97% | Referencia comparativa |
| Q3_0_ROCMFPX | No disponible | No disponible | 0,2193 | No disponible | Medido, no publicado |

El autor advierte de que la perplejidad sobre texto crudo de Wikipedia es alta para este modelo ajustado para chat y varía menos que su margen de error (aproximadamente ±0,8), por lo que la métrica relevante es el KLD. Los archivos ROCmFP4 de 4 bits quedan claramente más lejos del BF16 que un Q4_K_M estándar de llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: 34,2 GB para Q8_0_ROCMFPX; 18,6 GB para Q4_0_ROCMFP4_STRIX_O8; aproximadamente 27,3 GB para el Q6_K retirado.
- GPU recomendadas: Strix Halo (gfx1151) con memoria unificada para el archivo de 8 bits; RX 7900 (gfx1100) como objetivo de compilación alternativo.
- Compatibilidad con GPU de consumo: el archivo de 4 bits de 18,6 GB cabe en GPUs con 24 GB de VRAM; el de 8 bits requiere 34,2 GB y no cabe en GPUs de consumo habituales.
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX de llama.cpp, compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151` (gfx1100 para RX 7900). El llama.cpp estándar, LM Studio, Ollama y otras compilaciones de ROCmFPX pueden no cargar estos archivos.
- Latencia y throughput: no disponibles para este modelo. El autor menciona como referencia que DeepSeek-V4.1-Flash-1214 corre a unos 21 tokens por segundo en un Strix Halo de 128 GB, dato de la comunidad y no de este modelo.
- Advertencia: los archivos no han sido probados en hardware AMD por el autor de la cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-33B (BF16) | 33,1B denso | 512K | Apache-2.0 | Hugging Face (Nanbeige) | Referencia de calidad, PPL 21,52 |
| Nanbeige4.3-33B Q4_K_M (llama.cpp estándar) | 33,1B denso | 512K | Apache-2.0 | GGUF estándar | KLD 0,0716, top-1 89,97%, ~20 GB |
| Nanbeige4.3-33B-ROCmFPX Q8_0 | 33,1B denso | 512K | Apache-2.0 | Este repositorio | KLD 0,0192, top-1 94,91%, 34,2 GB |
| Nanbeige4.3-33B-ROCmFPX Q4_0 STRIX_O8 | 33,1B denso | 512K | Apache-2.0 | Este repositorio | KLD 0,1114, top-1 86,56%, 18,6 GB |

La comparación directa más relevante es contra el Q4_K_M estándar del mismo modelo: ocupa aproximadamente 20 GB y obtiene un KLD de 0,0716, mejor que los dos archivos ROCmFP4 de 4 bits de este repositorio, aunque peor que el Q8_0_ROCMFPX. No se dispone de comparativas con otros modelos de 33B en la información proporcionada.

## Limitaciones y advertencias

- Los archivos requieren el fork HV3002/ROCmFPX; llama.cpp estándar, LM Studio, Ollama y otras compilaciones pueden no cargarlos.
- No han sido probados en hardware AMD por el autor; las métricas de calidad se obtuvieron decodificando en CPU a F16 y puntuando en GPU NVIDIA, por lo que los resultados en AMD pueden diferir ligeramente.
- El modelo pierde más calidad a 4 bits que la mayoría: los archivos ROCmFP4 quedan más lejos del BF16 que un Q4_K_M estándar. Para menos de 20 GB sin necesidad de tipos ROCmFPX, el autor recomienda un Q4_K_M estándar.
- El aviso del 13 de diciembre de 2026 indica que los archivos del repositorio se eliminarán en una o dos semanas para dejar espacio a modelos más nuevos; el repositorio y el README permanecerán como documentación.
- El modelo base está ajustado para chat, con perplejidad alta sobre texto crudo de Wikipedia; no es adecuado para evaluaciones de modelado de lenguaje sin ajuste.
- Idiomas limitados a inglés y chino; no se declara soporte de español.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; deben asumirse los habituales de un modelo de 33B ajustado para conversación.
- Licencia Apache-2.0, permisiva para uso comercial, pero la cuantización no es una versión oficial de Nanbeige y el crédito del modelo corresponde a sus autores.
- El modo de razonamiento está activado por defecto; para aplicaciones sensibles a latencia conviene desactivarlo con `enable_thinking=false`.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Harsha001/Nanbeige4.3-33B-ROCmFPX
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Fork ROCmFPX (HV3002): https://github.com/HV3002/ROCmFPX
- ROCmFPX (charlie12345): https://github.com/charlie12345/ROCmFPX
- DeepSeek-V4.1-Flash-1214 para Strix Halo mencionado en el README: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
