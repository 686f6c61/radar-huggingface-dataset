# karwin7664/BX-Qwen3-32B-NVFP4-VTQ

## Resumen

BX-Qwen3-32B-NVFP4-VTQ es una redistribución cuantizada de Qwen/Qwen3-32B, un transformer denso de 32.000 millones de parámetros desarrollado por Alibaba Qwen, publicada por el usuario karwin7664 bajo el formato propietario BlackwellXceed-Dense (`bxd`). El modelo no es un entrenamiento nuevo: se trata de una conversión directa de los pesos originales a cuantización nativa NVFP4 (FP4 E2M1) pensada para GPUs Blackwell (sm_120a), con una variante híbrida adicional que reduce el tamaño hasta 13,14 GiB combinando atención y cabezales en NVFP4 con capas FFN en VTQ_T3.

La relevancia de esta publicación radica en que permite ejecutar el modelo completo en VRAM en tarjetas de consumo de 16 GB (RTX 5070 Ti, RTX 5080) y de 32 GB (RTX 5090), algo imposible con los pesos en BF16. Además, el paquete incluye dos modelos drafter para decodificación especulativa: un DFlash NVFP4 de 5 capas y un Qwen3-0.6B en NVFP4 como compañero autorregresivo, lo que acelera la generación manteniendo verificación sin pérdida. El repositorio ocupa 34,3 GB e incluye sumas de comprobación SHA256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B), pesos convertidos a NVFP4/VTQ |
| Parametros totales | 32.000 millones (modelo base Qwen3-32B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de arranque usa `--ctx 32768`) |
| Tipos de cuantizacion | NVFP4 nativo (FP4 E2M1); variante híbrida Win16G NVFP4 + VTQ_T3 en FFN |
| Idiomas soportados | No disponibles oficialmente; la verificación del autor cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `blackwellxceed-dense`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-32B, un transformer denso de la familia Qwen3. Esta publicación no aporta información sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO), ya que se limita a redistribuir los pesos oficiales en un formato cuantizado. La innovación técnica está en la conversión: cuantización nativa NVFP4 con bloque de exponente compartido para aprovechar los tensor cores FP4 de las GPUs Blackwell, y una variante híbrida que mantiene atención y cabezales en NVFP4 mientras comprime las FFN con VTQ_T3 para reducir el peso a 13,14 GiB.

El paquete incorpora decodificación especulativa mediante dos drafters: `qwen3_32b_dflash_nvfp4.gguf` (DFlash de 5 capas, batch 16, NVFP4 nativo, 1,35 GiB) y `qwen3_0.6b_nvfp4.gguf` (Qwen3-0.6B en NVFP4, 326 MiB). El autor reporta verificación sin pérdida de la decodificación especulativa en hardware físico, con tasas de aceptación E[τ] de 7,08 en código y 11,59 en salidas estructuradas, medidas sobre una V100.

## Capacidades

- Generación de texto en inglés y coreano verificada por el autor; el resto de idiomas del modelo base no se detalla en la información disponible.
- Razonamiento y generación de código (la familia Qwen3 incluye modo de pensamiento con etiquetas think, aunque esta model card no lo documenta explícitamente).
- Decodificación especulativa con drafters incluidos (DFlash y Qwen3-0.6B), con verificación sin pérdida.
- Salidas estructuradas (el autor reporta E[τ] específico para "Struct").
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Inferencia en CUDA sobre GPUs Blackwell (sm_120a).
- No se documentan tool calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Inferencia local en estación de trabajo con RTX 5090 (32 GB): cargar `qwen3_32b_nvfp4.gguf` (17,17 GiB) junto al drafter DFlash permite ejecutar el modelo completo en VRAM con contexto de 32.768 tokens y aceleración especulativa.
- Despliegue en PC con RTX 5070 Ti o RTX 5080 de 16 GB: la variante `qwen3_32b_win16g_nvfp4_vtq.gguf` (13,14 GiB) deja margen para el drafter y la caché KV, habilitando un modelo de 32B en hardware de consumo.
- Generación de código asistida: el E[τ] de 7,08 en código indica que la decodificación especulativa acepta de media siete tokens por paso de verificación, lo que reduce la latencia en tareas de autocompletado y refactorización.
- Producción de salidas estructuradas (JSON, informes): el E[τ] de 11,59 en modo Struct sugiere un buen rendimiento en generación de formatos reglados, útil para extracción de datos y pipelines de integración.
- Servicio HTTP local mediante `bxd serve --ctx 32768 --port 8080`, apto para prototipos y entornos de desarrollo que requieran una API compatible con endpoints.
- Evaluación de cuantización FP4: el repositorio sirve como referencia reproducible (con SHA256SUMS) para medir el impacto de NVFP4 y VTQ frente a BF16 en tareas de razonamiento y código.
- Investigación en decodificación especulativa: los drafters incluidos permiten experimentar con distintas configuraciones de acceptance rate y verificación sin pérdida.

## Benchmarks y rendimiento

| Configuracion | Suite | Temp | Throughput (tok/s) | E[tau] / Notas |
|---|---|---|---|---|
| Blackwell sm_120a (NVFP4 + Win16G NVFP4-VTQ + DFlash) | Full-VRAM RTX 5070 Ti 16G / 5080 16G / 5090 32G | 0,0 / 0,7 | No se publica cifra numérica | E[τ]=7,08 (Code) / 11,59 (Struct), verificado en V100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica numérica reportada es la tasa de aceptación de la decodificación especulativa.

## Requisitos de hardware

- VRAM para inferencia: 17,17 GiB con `qwen3_32b_nvfp4.gguf`; 13,14 GiB con `qwen3_32b_win16g_nvfp4_vtq.gguf`.
- Drafters adicionales: 1,35 GiB (DFlash NVFP4) y 326 MiB (Qwen3-0.6B NVFP4).
- GPUs recomendadas por el autor: RTX 5090 32 GB (Full-VRAM con NVFP4 + DFlash); RTX 5070 Ti 16 GB y RTX 5080 16 GB (Full-VRAM con la variante Win16G + DFlash).
- Requiere arquitectura Blackwell (sm_120a) para el formato NVFP4 nativo; el autor indica que la verificación de E[τ] se realizó en V100, pero no detalla si la ejecución NVFP4 es posible en esa GPU.
- Opciones de despliegue: servidor `bxd` (BlackwellXceed-Dense), con ejemplo `bxd serve --model ... --drafter ... --ctx 32768 --port 8080`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras numéricas de tok/s en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Qwen3-32B-NVFP4-VTQ | 32B (denso) | No disponible (ejemplo con 32768) | GGUF NVFP4 / VTQ | Apache 2.0 | Hugging Face, 1.854 descargas |
| Qwen/Qwen3-32B (base) | 32B (denso) | No disponible en la información | Safetensors BF16 | Apache 2.0 | Hugging Face oficial |
| AICP-Labs/qwen3-32b-dflash-en-zh | Drafter (no es modelo base) | No disponible | NVFP4 | No disponible | Hugging Face |
| Qwen/Qwen3-0.6B | 0,6B | No disponible | Safetensors | Apache 2.0 | Hugging Face oficial |

La comparativa con alternativas de otros fabricantes del mismo tamaño (por ejemplo, Llama 3.1 70B cuantizado o Mistral Large) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo base.
- Los idiomas soportados no están declarados oficialmente; la verificación del autor solo cubre inglés y coreano, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- La cuantización NVFP4 y VTQ puede degradar la precisión frente a BF16; el autor afirma verificación sin pérdida en decodificación especulativa, pero no publica comparativas de calidad (perplejidad, benchmarks) frente al modelo original.
- Dependencia de hardware Blackwell (sm_120a) para el formato NVFP4 nativo; el soporte en GPUs anteriores no está documentado.
- El repositorio no incluye pipeline declarado ni información sobre tool calling o agentes, lo que limita su uso directo en flujos que requieran esas capacidades sin validación previa.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-32B y del drafter AICP-Labs, cuya licencia no se detalla en la información disponible.
- El recuento de parámetros no está verificado por la plataforma; el tamaño del repo (34,3 GB) incluye todos los artefactos (pesos, drafters y sumas de comprobación).

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Qwen3-32B-NVFP4-VTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Compañero Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
