# HollowRose/Qwen4-35B-A3B-UD-Q4_K_XL-Basalt

## Resumen

Qwen4-35B-A3B UD-Q4_K_XL (Basalt) es un pack de un solo archivo del modelo Qwen4-35B-A3B, publicado por el usuario HollowRose, que empaqueta la cuantización dinámica UD-Q4_K_XL del GGUF de Unsloth junto con el drafter DFlash 2 y la torre de visión del pack NVFP4 oficial. El modelo base es un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, con capacidad de visión y una ventana de contexto de hasta 262.144 tokens.

El pack está pensado para entornos con menos memoria que los packs de 8 y 6 bits de la misma familia, reduciendo el peso a 35,68 GiB sin recuantizar los pesos: los expertos y proyecciones provienen directamente del GGUF original y solo se trasladan al formato Basalt. La novedad técnica principal es que incorpora el drafter DFlash 2 para decodificación especulativa sin pérdida y la torre de visión copiada byte a byte, todo en un único archivo que solo carga el runtime Basalt, no llama.cpp.

Su relevancia es doble: por un lado, ofrece una versión multimodal (image-text-to-text) y con decodificación especulativa integrada de una arquitectura MoE de gran contexto; por otro, advierte de que no es estándar GGUF y requiere un runtime específico, lo que condiciona su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); incluye torre de visión y drafter DFlash 2 |
| Parametros totales | 35B (según nombre del modelo; no desglosado en la ficha) |
| Parametros activos | 3B (según nombre del modelo; no desglosado en la ficha) |
| Longitud de contexto | Hasta 262.144 tokens (configurado en el ejemplo de servicio con `--max-context 262144`) |
| Tipos de cuantizacion | UD-Q4_K_XL (cuantización dinámica Unsloth, sin recuantizar); KV cache soportado en int8 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (archivo único `.basalt` de 35,68 GiB); compatible solo con el runtime Basalt |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, desarrollado por el equipo Qwen bajo licencia Apache-2.0. El pack añade dos componentes diferenciados: una torre de visión para entrada de imágenes (pipeline image-text-to-text) y un drafter DFlash 2 de RadixArk que habilita decodificación especulativa sin pérdida. El drafter se detecta automáticamente al servir el modelo.

El entrenamiento del modelo base no se detalla en la información disponible: no se indican número de tokens, composición del dataset ni fases de RLHF/DPO. Respecto al proceso de cuantización, el pack no recuantiza: los tensores del GGUF UD-Q4_K_XL de Unsloth se trasladan intactos al布局 de Basalt, y las secciones de drafter y visión se copian del pack NVFP4 oficial. La conversión tardó 63 segundos en una máquina de 16 vCPU, y la verificación posterior comprobó 1022 tensores con 0 diferencias. El tamaño final del archivo es de 38.314.792.671 bytes (35,68 GiB).

## Capacidades

- Generación de texto y razonamiento con arquitectura MoE de activación escasa (3B activos), que reduce el coste de inferencia frente a un modelo denso del mismo tamaño total.
- Capacidad multimodal de imagen a texto (pipeline image-text-to-text), con torre de visión integrada.
- Ventana de contexto extensa: hasta 262.144 tokens, adecuada para documentos largos y conversaciones multi-turno.
- Decodificación especulativa sin pérdida mediante el drafter DFlash 2, con ganancia de velocidad en generación autorregresiva.
- Soporte de cuantización KV cache a int8 (`--kv int8` en el ejemplo de servicio).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento o thinking mode: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede ingerir hasta 262.144 tokens de contexto, lo que permite procesar informes, contratos o manuales completos junto con figuras y capturas en una sola pasada.
- Atención al cliente multimodal: conversaciones multi-turno en las que el usuario adjunta imágenes (capturas de error, facturas, productos) y el modelo responde con contexto largo para mantener el historial completo.
- Asistentes de código y revisión técnica: la arquitectura MoE con 3B activos ofrece buen rendimiento de razonamiento a un coste de cómputo contenido, adecuado para entornos donde no se dispone de GPUs de gama alta.
- Extracción estructurada de información de documentos: combinando contexto largo y visión, se pueden procesar lotes de documentos con tablas y figuras para extraer datos estructurados.
- Resumen y Q&A sobre corpus técnicos: con 262K de contexto, el modelo puede mantener bibliográficas o documentación interna completas y responder preguntas de forma local.
- Despliegue en hardware con memoria limitada: el pack Q4_K_XL de 35,68 GiB es la variante más ligera de la familia Basalt, pensada para máquinas que no pueden cargar los packs Q6 o Q8.
- Prototipado con decodificación especulativa: el drafter DFlash 2 integrado permite evaluar el ahorro de latencia que aporta la decodificación especulativa sin pérdida en aplicaciones de generación larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la calidad no se ha medido para este pack; la verificación demuestra que los tensores son idénticos al GGUF origen, por lo que se espera la calidad del UD-Q4_K_XL de Unsloth, inferior a los packs Q6/Q8 de la misma familia. El autor sugiere ejecutar `basalt-bench --quality` contra la referencia BF16 para obtener cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 35,68 GiB, por lo que se necesita al menos esa cantidad de memoria más margen para KV cache. Con contexto de 262.144 tokens y KV cache int8, el margen adicional puede ser considerable.
- GPU recomendadas: no disponibles en la información proporcionada. El tamaño del pack sugiere GPU de 48 GB o más (A6000, L40S, A100 80GB, H100) para contexto largo, o 40 GB (A100 40GB) con contexto reducido.
- GPU de consumo: no disponible en la información proporcionada; el tamaño de 35,68 GiB supera la VRAM de una RTX 4090 (24 GB) y requiere descargar capas a RAM o usar una GPU de mayor capacidad.
- Opciones de despliegue: exclusivamente el runtime Basalt (`basalt serve Qwen4-35B-A3B-UD-Q4_K_XL.basalt --kv int8 --max-context 262144 --ple-io direct --vision dynamic`). El archivo no carga en llama.cpp ni en otros runtimes GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B UD-Q4_K_XL (Basalt) | 35B totales, 3B activos | 262.144 tokens | Apache-2.0 | Basalt (solo runtime Basalt) | Pack de 35,68 GiB con drafter DFlash 2 y visión |
| lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT | 35B totales, 3B activos | No disponible | Apache-2.0 | Basalt | Pack de 8 bits, mayor calidad y mayor tamaño |
| infboras/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt | 35B totales, 3B activos | No disponible | Apache-2.0 | Basalt | Pack de 6 bits, punto intermedio |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_XL) | 35B totales, 3B activos | No disponible | Apache-2.0 | GGUF (llama.cpp y compatibles) | Fuente de los pesos; sin drafter ni visión Basalt |

## Limitaciones y advertencias

- Compatibilidad de runtime: el archivo `.basalt` solo carga en Basalt; no funciona en llama.cpp, Ollama, vLLM ni otros runtimes GGUF, lo que limita las opciones de despliegue.
- Calidad no medida: el autor no ha publicado benchmarks de este pack; se espera calidad inferior a los packs Q6 y Q8 por la cuantización a 4 bits.
- Sin datos de idiomas: no se especifican los idiomas soportados, por lo que no se puede garantizar rendimiento en castellano u otros idiomas.
- Sin datos de sesgos ni alucinación: la información proporcionada no incluye evaluación de sesgos ni tasas de alucinación; deben asumirse los riesgos habituales de un modelo generativo.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, heredada del modelo base, pero el runtime Basalt y el drafter DFlash 2 tienen sus propios términos que deben revisarse por separado.
- Memoria: con 35,68 GiB de pesos y contexto de hasta 262.144 tokens, el requisito real de memoria puede superar ampliamente el tamaño del archivo; el ejemplo de servicio usa KV cache int8.
- Reproducibilidad: el pack se construyó con un commit concreto del conversor de Basalt; versiones futuras del conversor o del runtime podrían no ser compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/HollowRose/Qwen4-35B-A3B-UD-Q4_K_XL-Basalt
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Pack NVFP4 oficial (fuente del drafter y visión): https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Basalt: https://github.com/jesdga95/basalt
- Commit del conversor: https://github.com/jesdga95/basalt/tree/a4576accf2380caf8e54a893931156ee2662a4b1
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Pack Q8_K_XL Basalt: https://huggingface.co/lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT
- Pack Q8_K_XL abliterated: https://huggingface.co/lukyjay/Huihui-Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-abliterated-BASALT
- Pack Q6_K_XL Basalt: https://huggingface.co/infboras/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt
- Pack Q3_K_XL Basalt: https://huggingface.co/HollowRose/Qwen4-35B-A3B-UD-Q3_K_XL-Basalt
- Pack Huihui abliterated Q4_K_XL: https://huggingface.co/HollowRose/Huihui-Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-Basalt
