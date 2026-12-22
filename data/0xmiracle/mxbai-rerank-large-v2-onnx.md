# 0xmiracle/mxbai-rerank-large-v2-ONNX

## Resumen

`0xmiracle/mxbai-rerank-large-v2-ONNX` es una conversion a formato ONNX del modelo de reranking `mixedbread-ai/mxbai-rerank-large-v2`, orientada a inferencia en CPU y entornos sin GPU. El modelo original es un cross-encoder basado en Qwen2 que puntua pares consulta-documento para reordenar resultados de busqueda, y esta version mantiene los pesos sin cambios salvo la conversion de formato y una cuantizacion weight-only de 8 bits.

La relevancia practica de esta ficha radica en que permite desplegar un reranker de calidad en pipelines de recuperacion (RAG, busqueda semantica) usando `onnxruntime`, con un consumo de memoria de aproximadamente 4,1 GB de RAM y alrededor de 1 segundo por documento de unos 130 tokens en una CPU Apple M4. El repositorio ocupa 2,7 GB y se distribuye bajo licencia Apache-2.0, la misma que el modelo base.

El modelo base usa una arquitectura Qwen2 con 28 capas (deducible de las entradas `past_key_values.{0..27}`), aunque el numero exacto de parametros totales no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, cross-encoder para reranking) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Weight-only 8-bit (`MatMulNBits`, bits=8, block_size=32, simetrica; activaciones en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_q8.onnx` + `onnx/model_q8.onnx.data`) |

## Arquitectura y entrenamiento

El modelo es una conversion a ONNX del checkpoint `mixedbread-ai/mxbai-rerank-large-v2` (revision `ca7e1ee484c37c0ddd8d178a9a5c33cec575c5e6`). La arquitectura subyacente es Qwen2 con 28 capas, tal como se refleja en las entradas `past_key_values.{0..27}.{key,value}` de forma `[1, 2, 0, 128]` en float32. El proceso de conversion se realizo con `optimum-cli export onnx` (tarea `text-generation-with-past`, opset 18, sin post-procesado) usando optimum-onnx 0.1.0, transformers 4.57.6 y torch 2.16.0; la diferencia maxima de logits frente a PyTorch en la validacion de optimum fue de 0.0053.

Posteriormente se aplico cuantizacion weight-only con `MatMulNBitsQuantizer` de `onnxruntime.quantization.matmul_nbits_quantizer` (onnxruntime 1.32.0, onnx 1.24.0) usando `DefaultWeightOnlyQuantConfig(bits=8, block_size=32, is_symmetric=True)`. En una comprobacion rapida con una consulta y dos documentos, el modelo de 8 bits puntuo 0.9992 / 0.1537 frente a 0.9992 / 0.1506 del export fp32. No se dispone de informacion sobre el entrenamiento del modelo base (datos, tokens, RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Reranking de pares consulta-documento mediante puntuacion de relevancia: la salida es `score = sigmoid(logit("1") - logit("0"))`, con token id 16 para "1" y token id 15 para "0".
- Reordenacion de resultados de recuperacion (busqueda semantica, RAG).
- Inferencia en CPU mediante `onnxruntime`, sin necesidad de GPU.
- Entrada compatible con plantilla de chat Qwen con instruccion, campos `query: ...` y `document: ...`, y descripcion de tarea de relevancia terminada en turno de asistente.
- Tokenizacion sin anadir tokens especiales.
- No se documentan capacidades de generacion de texto libre, tool calling, agentes, vision ni audio; el uso previsto es exclusivamente de ranking.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar los top-k candidatos con un retriever vectorial o BM25, el modelo reordena los documentos por relevancia antes de pasarlos al generador de respuestas, mejorando la precision del contexto.
- Busqueda semantica en produccion: integrar el modelo como etapa de reordenacion en un motor de busqueda para mejorar la posicion de los documentos mas relevantes en los primeros resultados.
- Despliegue en entornos sin GPU: gracias a la conversion ONNX y a la cuantizacion 8-bit, puede ejecutarse en servidores CPU con unos 4,1 GB de RAM, lo que facilita su uso en infraestructura convencional.
- Sistemas de preguntas y respuestas sobre documentacion interna: puntuar fragmentos de manuales o articulos frente a una consulta de usuario para seleccionar los mas pertinentes.
- Filtrado de resultados en motores de recomendacion de contenido textual: asignar una puntuacion de relevancia a cada candidato frente a la intencion del usuario.
- Evaluacion offline de calidad de recuperacion: usar el modelo como juez de relevancia para comparar configuraciones de retrievers o datasets de busqueda.
- Prototipado rapido en portatiles: la prueba del autor en un Apple M4 (aproximadamente 1 segundo por documento de 130 tokens) muestra que es viable para desarrollo local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion reportada es la comprobacion cualitativa del autor: puntuaciones 0.9992 / 0.1537 (8-bit) frente a 0.9992 / 0.1506 (fp32) para un par relevante y uno no relevante, y un tiempo de aproximadamente 1 segundo por documento de unos 130 tokens en CPU Apple M4 con unos 4,1 GB de RAM.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 4,1 GB de RAM en CPU para el modelo cuantizado a 8 bits (dato del autor en Apple M4).
- GPU recomendadas: no disponible; el formato ONNX con `MatMulNBits` esta orientado a inferencia en CPU, aunque `onnxruntime` puede ejecutar en GPU segun el proveedor de ejecucion disponible.
- Cabe en consumer GPU: no se especifica; al ser un modelo de reranking de tamanio "large" cuantizado a 8 bits, es probable que quepa en GPUs de consumo, pero no hay datos confirmados en la informacion proporcionada.
- Opciones de despliegue: `onnxruntime` (libreria declarada), con soporte de `MatMulNBits` para la cuantizacion weight-only.
- Latencia y throughput estimados: aproximadamente 1 segundo por documento de unos 130 tokens en CPU Apple M4; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| 0xmiracle/mxbai-rerank-large-v2-ONNX | no disponible | no disponible | ONNX (8-bit weight-only) | Apache-2.0 | Conversion CPU-friendly del modelo base |
| mixedbread-ai/mxbai-rerank-large-v2 | no disponible | no disponible | safetensors (formato original) | Apache-2.0 | Modelo base en PyTorch/transformers |
| Otros rerankers de la familia mxbai | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

No se dispone de datos suficientes para comparar con alternativas de otros autores (por ejemplo, rerankers de BGE o Cohere) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para reranking; no debe usarse como generador de texto.
- La puntuacion depende de seguir exactamente el formato de prompt del paquete `mxbai-rerank` y de tokenizar sin tokens especiales; desviaciones pueden degradar la calidad.
- La cuantizacion 8-bit introduce pequenas diferencias en las puntuaciones frente al modelo fp32 (por ejemplo, 0.1537 frente a 0.1506 en la prueba del autor).
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos en la informacion disponible.
- El modelo base no incluye informacion sobre datos de entrenamiento ni evaluaciones estandar, lo que dificulta auditar su comportamiento.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Al ser una conversion de terceros (autor `0xmiracle`), la reproducibilidad y el mantenimiento dependen de ese repositorio y no del autor original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xmiracle/mxbai-rerank-large-v2-ONNX
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-rerank-large-v2
- Paquete de reranking del autor original: https://github.com/mixedbread-ai/mxbai-rerank
