# karwin7664/BX-Qwen3-32B-NVFP4-VTQ

## Resumen

BX-Qwen3-32B-NVFP4-VTQ es una cuantización en formato GGUF nativo del modelo denso Qwen3-32B de Alibaba, publicada por el usuario karwin7664 dentro de su ecosistema de motores de inferencia CUDAXceed y BlackwellXceed-Dense. El modelo resuelve el problema de desplegar un transformer denso de 32 000 millones de parámetros en GPUs de consumo con memoria limitada mediante cuantización de peso a NVFP4 (FP4 E2M1) nativo para arquitecturas Blackwell y una variante híbrida que combina atención y cabeza en NVFP4 con capas feed-forward cuantizadas con VTQ 1.0.

La ficha incluye además artefactos auxiliares para decodificación especulativa: un drafter DFlash de cinco capas cuantizado en NVFP4 y el modelo Qwen3-0.6B como drafter de acompañamiento. El repositorio ocupa 34,3 GB y contiene cuatro ficheros GGUF con diferentes configuraciones de memoria dirigidas a GPUs RTX 50, RTX PRO 6000, B200 y DGX Spark. Es relevante ahora porque demuestra emparejamiento de cuantización FP4 nativa con speculative decoding sobre silicio Blackwell, con verificación de integridad por SHA256.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B) convertido a GGUF |
| Parámetros totales | 32 000 millones (modelo base Qwen/Qwen3-32B); tamaño del recuento sin verificar por el autor |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens en el ejemplo de arranque de la model card |
| Tipos de cuantización | NVFP4 (FP4 E2M1); híbrida NVFP4 + VTQ_T3; VTQ 1.0 vector/lattice |
| Idiomas soportados | No disponible en la model card; se mencionan generación en inglés y coreano en las verificaciones |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal y drafter DFlash también en GGUF NVFP4) |

Tamaños de los artefactos incluidos según la model card:

| Fichero | Formato | Tamaño | GPU recomendada |
|---|---|---|---|
| `qwen3_32b_nvfp4.gguf` | NVFP4 nativo | 17,17 GiB | RTX 5090 32 GB a VRAM completa + DFlash |
| `qwen3_32b_win16g_nvfp4_vtq.gguf` | Híbrido NVFP4 + VTQ_T3 FFN | 13,14 GiB | RTX 5070 Ti 16 GB / RTX 5080 16 GB a VRAM completa + DFlash |
| `qwen3_32b_dflash_nvfp4.gguf` | DFlash 5 capas, B=16, NVFP4 | 1,35 GiB | Drafter incluido |
| `qwen3_0.6b_nvfp4.gguf` | Qwen3-0.6B autoregresivo en NVFP4 | 326 MiB | Drafter de acompañamiento |

## Arquitectura y entrenamiento

El modelo deriva directamente de Qwen/Qwen3-32B, un transformer denso de 32 000 millones de parámetros. La conversión se ha realizado con el cuantizador VTQ 1.0 (calibration-free, GGUF v3, cuantización vectorial y de red) y se ha empaquetado en formato GGUF compatible con el motor BlackwellXceed-Dense (`bxd`). Los pesos están cuantizados a FP4 E2M1 (NVFP4) nativo para unidades tensor de Blackwell; en la variante Win16G, la atención y la cabeza de salida permanecen en NVFP4 mientras que las capas feed-forward se cuantizan con el esquema VTQ_T3 para reducir la huella a 13,14 GiB.

Para acelerar la generación, el repositorio empaqueta dos drafter de decodificación especulativa: un modelo DFlash de cinco capas en NVFP4 (AICP-Labs/qwen3-32b-dflash-en-zh) y Qwen3-0.6B en NVFP4 como drafter de acompañamiento. La model card indica que la verificación especulativa es sin pérdida y que se ha validado en hardware físico con generación coherente en inglés y coreano. Los datos de entrenamiento del modelo base Qwen3-32B (número de tokens, composición del dataset, RLHF/DPO) no se detallan en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-32B.
- Generación de código y matemáticas según las capacidades de Qwen3-32B (no detalladas en la model card).
- Decodificación especulativa sin pérdida con drafter DFlash y Qwen3-0.6B incluidos.
- Compatibilidad nativa con motores CUDAXceed, BlackwellXceed-Dense y sus forks para Ada y Hopper.
- Ejecución en GPUs de consumo Blackwell (RTX 50, RTX PRO 6000, DGX Spark).
- Multilingüe: se verifican generaciones en inglés y coreano; no se documenta la lista completa de idiomas.
- Etiquetas think: no se menciona su soporte en la model card.

## Casos de uso

- Asistente conversacional de contexto largo: con 32 768 tokens de ventana, el modelo puede gestionar hilos multi-turno con documentos adjuntos en GPUs de 16 GB si se usa la variante Win16G.
- Generación de código en local: Qwen3-32B conserva su capacidad de síntesis de código al cuantizarse a FP4, lo que permite llevarlo a un portátil con RTX 5080 o a un nodo con RTX 5090.
- Prototipado de pipelines de decodificación especulativa: al incluir drafter DFlash y Qwen3-0.6B, el repositorio permite medir tasas de aceptación (E[τ] de 7,08 en código y 11,59 en estructurados según la model card) sin entrenar drafter propios.
- Evaluación de cuantización NVFP4 en producción: útil para comparar la calidad de salida en FP4 frente a FP8 o BF16 antes de decidir un despliegue a gran escala.
- Servicio de inferencia con `bxd serve`: la model card documenta un arranque con contexto de 32 768 tokens y puerto 8080, apto para levantar una API OpenAI-compatible en un solo nodo.
- Investigación en cuantización vectorial: el esquema VTQ 1.0 permite replicar la conversión desde Qwen/Qwen3-32B sin calibrar.
- Aplicaciones donde la privacidad exige inferencia local: al ejecutarse en GPUs de consumo sin servicios externos, encaja en entornos con datos sensibles.

## Benchmarks y rendimiento

La model card no publica tablas de benchmarks académicos (MMLU, HumanEval, GSM8K). Los únicos datos cuantitativos son métricas del motor de decodificación especulativa:

| Configuración | Suite | Temp | Rendimiento |
|---|---|---|---|
| Blackwell sm_120a (NVFP4 + Win16G NVFP4-VTQ + DFlash) | sparkDash EN + sparkDash-KO | 0,0 / 0,7 | Full-VRAM nativo FP4 + VTQ; E[τ] objetivo de 7,08 (código) y 11,59 (estructurado) verificado en V100 |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 17,17 GiB para el fichero `qwen3_32b_nvfp4.gguf` y 13,14 GiB para `qwen3_32b_win16g_nvfp4_vtq.gguf`, más 1,35 GiB del drafter DFlash y 326 MiB del companion.
- GPUs equivalentes mencionadas en la model card: RTX 5090 32 GB (variante NVFP4 completa), RTX 5070 Ti 16 GB y RTX 5080 16 GB (variante Win16G), B200, B300 Ultra, RTX PRO 6000 y DGX Spark.
- Compatibilidad con Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) y Hopper (H100, H200, GH200) usando los forks AdaXceed y HopperXceed (con puente NVFP4 → FP8 QMMA para Ada).
- Despliegue: motor propio `bxd` (comando `bxd serve`), ecosistema CUDAXceed; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles como cifras en tok/s; solo se documentan los valores E[τ] citados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Qwen3-32B-NVFP4-VTQ (este) | 32 000 M | 32 768 | E[τ] 7,08 / 11,59 (speculative) | Apache 2.0 | Hugging Face, ecosistema CUDAXceed |
| Qwen/Qwen3-32B original | 32 000 M | No disponible en la ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face oficial |
| AICP-Labs/qwen3-32b-dflash-en-zh | No disponible | No disponible | Usado aquí como drafter de 5 capas | No disponible | Hugging Face |

Dado que Qwen3-32B es la referencia directa, cualquier comparación con otros modelos de 30-32B (Llama 3.3 70B, Gemma 2 27B, DeepSeek-R1-Distill-Qwen-32B) requeriría datos de benchmarks que no aparecen en la información proporcionada.

## Limitaciones y advertencias

- El modelo requiere el motor `bxd` o sus forks (CUDAXceed, BlackwellXceed-Dense, AdaXceed, HopperXceed); no se garantiza funcionamiento con llama.cpp, Ollama o vLLM estándar.
- La cuantización NVFP4 puede introducir pérdida de precisión en tareas sensibles (razonamiento largo, matemáticas de varias etapas) frente a BF16.
- En GPUs Ada (RTX 40) la ejecución NVFP4 se hace mediante puente a FP8 QMMA, con un posible impacto adicional en latencia.
- El autor indica que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos o VRAM a partir de él.
- Licencia Apache 2.0 del modelo base, pero las herramientas y motores dependen de los términos de los repositorios externos referenciados en la model card.
- Riesgo de alucinación habitual en modelos generativos de 32 000 millones de parámetros, no evaluado en la ficha.
- No se documentan sesgos conocidos ni la lista completa de idiomas soportados por el modelo cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/BX-Qwen3-32B-NVFP4-VTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Companion Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Motor unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Motor BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Foro de discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Simulador interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Cuenta de X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
