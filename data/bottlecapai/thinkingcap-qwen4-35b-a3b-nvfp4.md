# bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4

## Resumen

ThinkingCap-Qwen4-35B-A3B-NVFP4 es la cuantizacion en formato NVFP4 (4 bits, W4A16) del modelo ThinkingCap-Qwen4-35B-A3B de BottleCap AI, un finetune de Qwen4-35B-A3B (Qwen Team, 2026) disenado para reducir el numero de tokens de salida un 29 % de media manteniendo una precision media del 76,7 % frente al 77,9 % del modelo base (ambas medidas sobre la version bf16). El modelo es multimodal (image-text-to-text) y usa una arquitectura MoE con atencion hibrida y un modulo de prediccion multi-token (MTP).

La relevancia de esta variante concreta es practica: reduce el peso de los pesos de 113,7 GB en bf16 a 45,7 GB en NVFP4, lo que permite desplegar un modelo de 35B parametros totales con solo 3B activos en hardware Blackwell (B300, RTX PRO 6000) mediante vLLM. La cuantizacion es weight-only, manteniendo activaciones en bf16, y se apoya en el formato `nvfp4-pack-quantized` de compressed-tensors.

El modelo se publica bajo licencia Apache 2.0 y esta pensado para cargas de trabajo donde el coste por token de salida y la latencia importan, especialmente en razonamiento con modo thinking y en tareas que requieren eficiencia en la generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion hibrida (atencion completa y linear attention), hyper-connections y MTP head |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16) para expertos enrutados; FP8 E4M3 para tabla de embeddings n-gram; bf16 para el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, `nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parametros totales y 3B activos por token, que combina capas de atencion completa con capas de linear attention, ademas de hyper-connections y una cabeza de prediccion multi-token (MTP). El fine-tune ThinkingCap anade un objetivo de eficiencia en el numero de tokens de salida (etiquetas think), logrando reducir un 29 % los tokens generados de media con una perdida de precision media de 1,2 puntos porcentuales (76,7 % frente a 77,9 % en bf16).

En esta variante NVFP4, la cuantizacion es weight-only (W4A16): los expertos enrutados de las 40 capas principales y de la MTP head se almacenan en NVFP4 (valores E2M1 de 4 bits con una escala FP8 por cada 16 pesos y una escala FP32 por proyeccion de experto). En las 40 capas principales los valores de 4 bits estan calibrados, no redondeados al mas cercano; en la MTP head se redondean al mas cercano. Las proyecciones gate y up de cada experto comparten una escala FP32 porque vLLM las ejecuta como una unica multiplicacion de matrices. La tabla de embeddings n-gram se cuantiza a FP8 E4M3 con una escala por tensor (y una escala por shard). El resto de componentes (atencion, linear attention, expertos compartidos, router, hyper-connections, vision tower, embeddings y `lm_head`) permanecen en bf16. Las activaciones se mantienen en bf16. El texto de calibracion es distinto del texto de evaluacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo thinking eficiente en tokens (etiquetas think).
- Comprension de imagen y texto (pipeline image-text-to-text) mediante vision tower en bf16.
- Generacion de codigo y matematicas (capacidades heredadas de Qwen4-35B-A3B; sin datos de benchmarks en la informacion disponible).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Prediccion multi-token (MTP head) para decodificacion especulativa.
- Eficiencia en tokens de salida: reduccion media del 29 % respecto al modelo base.

## Casos de uso

- Razonamiento con presupuesto de tokens ajustado: el modelo reduce un 29 % los tokens de salida con una perdida media de 1,2 puntos de precision, lo que lo hace adecuado para pipelines donde el coste por token generado es el cuello de botella.
- Despliegue en GPU Blackwell con memoria limitada: los pesos completos ocupan 45,7 GB en NVFP4 (frente a 113,7 GB en bf16), lo que permite servirlo en una RTX PRO 6000 o B300 con vLLM.
- Asistentes multimodales: el pipeline image-text-to-text permite procesar imagenes junto con texto en tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre documentos visuales.
- Servicio de inferencia en produccion con vLLM: el formato `nvfp4-pack-quantized` de compressed-tensors esta soportado por vLLM, lo que facilita el despliegue con batching continuo y decodificacion especulativa via MTP.
- Generacion de codigo asistida: el modelo hereda las capacidades de Qwen4-35B-A3B y el modo thinking eficiente permite razonar sobre problemas de programacion sin disparar el numero de tokens.
- Evaluacion comparativa de tecnicas de eficiencia: util como referencia para medir el impacto de la cuantizacion NVFP4 frente a bf16, FP8, GGUF y Basalt en la misma familia de modelos.

## Benchmarks y rendimiento

| Metrica | ThinkingCap (bf16) | Modelo base (bf16) | Diferencia |
|---|---|---|---|
| Precision media | 76,7 % | 77,9 % | -1,2 pp |
| Tokens de salida | -29 % (media) | referencia | -29 % |

No se han publicado resultados de benchmarks por tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores corresponden al modelo bf16, no a esta cuantizacion NVFP4.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos completos en NVFP4 45,7 GB; solo el language model 23,8 GB; tabla n-gram 20,5 GB; vision tower 0,9 GB. Hay que anadir la memoria de activaciones en bf16 y la cache KV.
- GPU recomendadas: NVIDIA B300 y RTX PRO 6000 (Blackwell), unico hardware probado segun la model card.
- Cabe en consumer GPU: no disponible; el formato NVFP4 requiere soporte de hardware Blackwell para ejecutarse de forma nativa.
- Opciones de despliegue: vLLM (probado); el formato compressed-tensors `nvfp4-pack-quantized` no es compatible con llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Peso total | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | NVFP4 (W4A16) | 45,7 GB | Apache 2.0 | Hugging Face |
| ThinkingCap-Qwen4-35B-A3B (bf16) | 35B totales / 3B activos | bf16 | 113,7 GB | Apache 2.0 | Hugging Face |
| ThinkingCap-Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | FP8 | no disponible | Apache 2.0 | Hugging Face |
| ThinkingCap-Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | GGUF (varias) | no disponible | Apache 2.0 | Hugging Face |
| ThinkingCap-Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | Basalt | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de contexto, rendimiento ni requisitos de hardware de las variantes alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 solo se ha probado con vLLM sobre GPU Blackwell (B300 y RTX PRO 6000); no hay garantia de funcionamiento en hardware anterior.
- Los expertos enrutados de la MTP head se redondean al mas cercano en lugar de calibrarse, lo que puede introducir mayor error en la decodificacion especulativa.
- El texto de calibracion es distinto del texto de evaluacion; el comportamiento en dominios alejados de la calibracion no esta caracterizado.
- La precision media cae 1,2 puntos porcentuales respecto al modelo base en bf16; no hay datos de precision especificos para la version NVFP4.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El recuento de parametros (35B totales, 3B activos) proviene del nombre del modelo y no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Qwen4-35B-A3B.
- El tamano del repositorio (81,5 GB) es mayor que el peso total declarado (45,7 GB), probablemente por incluir ficheros adicionales; conviene verificar el contenido antes de descargar.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Modelo base bf16: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante FP8: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Variante GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Variante Basalt: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-Basalt
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de BottleCap AI: https://www.bottlecapai.com/
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Blog de NVIDIA sobre NVFP4: https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/
