# mlboydaisuke/edge-llm-bench-executorch

## Resumen

`mlboydaisuke/edge-llm-bench-executorch` es una coleccion de artefactos `.pte` de ExecuTorch, compilados para CPU con el backend XNNPACK, que empaquetan seis modelos de la familia Qwen (Qwen3-0.6B, Qwen3-1.7B, Qwen3-4B, Qwen3.5-0.8B, Qwen3.5-2B y Qwen3.5-4B) en tres niveles de cuantizacion cada uno. El autor, mlboydaisuke, los publica como material de referencia para el proyecto edge-llm-bench, de modo que puedan compararse contra ficheros de otros runtimes con el mismo numero de bits en cuerpo, embedding y cabeza de salida.

El interes practico no esta en un modelo nuevo, sino en el formato de despliegue: los `.pte` se ejecutan con `llama_main` compilado desde el tag v1.5.1 de ExecuTorch y estan pensados para inferencia en CPU x86-64, sin GPU. Cada carpeta incluye `tokenizer.json`, la licencia y un `HOW_MADE.md` con la revision de origen, los comandos de exportacion y el sha256 de cada fichero.

La relevancia actual es doble: por un lado, ofrece una via reproducible para llevar modelos de 0,6B a 4B a entornos sin acelerador; por otro, sirve como banco de pruebas para medir el coste real de la cuantizacion de 4 y 8 bits en el cuerpo, el embedding y la cabeza de salida de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelos base Qwen3 y Qwen3.5, convertidos a ExecuTorch) |
| Parametros totales | 0,6B / 1,7B / 4B (Qwen3) y 0,8B / 2B / 4B (Qwen3.5), segun la variante |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | 2.048 tokens (prompt y respuesta combinados) |
| Tipos de cuantizacion | 8da4w con grupos de 32 (4 bits en cuerpo y cabeza, embedding a 4 u 8 bits) y dyn8 (8 bits en cuerpo, embedding y cabeza) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pte` (ExecuTorch, backend XNNPACK para CPU) |

## Arquitectura y entrenamiento

Los pesos originales pertenecen a Qwen y no han sido reentrenados: el repositorio contiene conversiones y cuantizaciones de los checkpoints publicados. La arquitectura subyacente es la de los modelos Qwen3 y Qwen3.5, de tipo transformer decoder-only con atencion causal; el autor no documenta detalles adicionales de capas, cabezas o dimensiones en la model card.

El proceso de exportacion se realiza con ExecuTorch v1.5.1 y el backend XNNPACK, que genera kernels optimizados para CPU. Se ofrecen tres esquemas de cuantizacion por modelo para aislar el efecto de cada bloque: `8da4w-g32-emb4g32` (4 bits en cuerpo, embedding y cabeza), `8da4w-g32-emb8` (cuerpo y cabeza a 4 bits, embedding a 8 bits) y `dyn8-emb8` (8 bits en todo). No se documentan datos de entrenamiento, tokens vistos, composicion del dataset ni fases de RLHF o DPO, porque el autor no entrena los modelos base.

## Capacidades

- Generacion de texto en modo chat: la model card muestra el uso de la plantilla de chat de Qwen con etiquetas `im_start`/`im_end` y etiquetas think vacias para desactivar el razonamiento extendido.
- Modo de razonamiento: los modelos base Qwen3 soportan etiquetas think; en los ejemplos del autor se dejan vacias para obtener respuestas directas.
- Entrada solo de texto: los ficheros no aceptan imagenes ni audio.
- Ventana de contexto fija de 2.048 tokens, contando prompt y respuesta.
- Sin plantilla de chat integrada en el runtime: el prompt debe incluirla manualmente en el fichero de entrada.
- No se documenta soporte de tool calling, function calling ni flujos de agentes en esta conversion.

## Casos de uso

- Inferencia en CPU sin GPU: ejecutar un modelo de 0,6B a 4B en servidores x86-64 o portatiles mediante `llama_main` de ExecuTorch v1.5.1, util cuando no hay acelerador disponible o se quiere evitar la dependencia de CUDA.
- Comparativa de runtimes: el proposito declarado del repositorio es comparar el rendimiento de ExecuTorch/XNNPACK frente a otros runtimes usando ficheros con el mismo numero de bits en cuerpo, embedding y cabeza.
- Evaluacion del impacto de la cuantizacion: las tres variantes por modelo permiten medir cuanto degrada la calidad pasar el embedding de 8 a 4 bits o el cuerpo de 8 a 4 bits, manteniendo el resto constante.
- Prototipado de asistentes de texto corto: con 2.048 tokens de contexto combinado, encaja en tareas de respuesta unica o conversaciones breves, como resumen de un parrafo o clasificacion de texto.
- Despliegue en entornos embebidos o edge: los ficheros de menor tamano (0,44 GB para Qwen3-0.6B en 4 bits) caben en dispositivos con poca memoria, aunque el autor solo ha probado en CPU x86-64 Linux y no en telefono.
- Banco de pruebas de pipelines de exportacion: el `HOW_MADE.md` de cada carpeta documenta revision de origen, comandos y hashes, lo que permite reproducir la conversion y verificar integridad en un pipeline de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que los ficheros fueron probados en una CPU x86-64 Linux y que no se probaron en telefono; no incluye latencias, throughput ni metricas de calidad.

## Requisitos de hardware

- VRAM: no aplica; los ficheros estan compilados para CPU con XNNPACK y no requieren GPU.
- Memoria en disco y en RAM segun variante: de 0,44 GB (Qwen3-0.6B, 4 bits) a 4,85 GB (Qwen3.5-4B, 8 bits).
- GPU recomendadas: no disponible; el autor no documenta ejecucion en GPU.
- Cabe en hardware consumer: si, al ser inferencia en CPU; el limite practico es la RAM disponible y la velocidad del procesador.
- Opciones de despliegue: `llama_main` compilado desde el tag v1.5.1 de ExecuTorch, con backend XNNPACK. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| edge-llm-bench-executorch (Qwen3-0.6B a 4B, Qwen3.5-0.8B a 4B) | 0,6B a 4B | 2.048 tokens | `.pte` (ExecuTorch/XNNPACK) | Apache-2.0 | Conversion para CPU, tres cuantizaciones por modelo |
| Qwen3-0.6B original | 0,6B | no disponible en esta ficha | safetensors | Apache-2.0 | Pesos de origen sin convertir; requiere runtime compatible |
| Qwen3-1.7B / Qwen3-4B originales | 1,7B / 4B | no disponible en esta ficha | safetensors | Apache-2.0 | Mismos modelos base, sin cuantizar para ExecuTorch |
| Qwen3.5-0.8B / 2B / 4B originales | 0,8B / 2B / 4B | no disponible en esta ficha | safetensors | Apache-2.0 | Modelos base de la segunda generacion incluida en el repo |

La comparativa se limita a los propios modelos base, ya que la informacion disponible no incluye otros repositorios de conversiones ExecuTorch ni resultados de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Contexto muy reducido: 2.048 tokens sumando prompt y respuesta, insuficiente para documentos largos o conversaciones extensas.
- Solo texto: no hay soporte multimodal.
- Sin plantilla de chat en el runtime: si el prompt no incluye las etiquetas `im_start`/`im_end` y el bloque think, el modelo puede responder con formato incorrecto.
- Probado unicamente en CPU x86-64 Linux; el comportamiento en telefonos u otras arquitecturas no esta verificado.
- Riesgo de alucinacion propio de modelos de 0,6B a 4B, agravado por la cuantizacion a 4 bits en cuerpo, embedding y cabeza.
- Sesgos: no se documentan analisis de sesgo ni evaluaciones de seguridad en la informacion disponible.
- Licencia Apache-2.0 heredada de Qwen; el autor no anade restricciones adicionales, pero conviene revisar la licencia de cada modelo base en su carpeta.
- Repositorio de 34,1 GB con 18 ficheros `.pte`: descargar solo la variante necesaria mediante `hf download` con rutas concretas.
- Sin descargas ni likes registrados en el momento de la consulta; se trata de un artefacto de benchmark, no de un modelo con soporte comunitario consolidado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/edge-llm-bench-executorch
- Proyecto edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Ejemplo de llama_main en ExecuTorch v1.5.1: https://github.com/pytorch/executorch/tree/v1.5.1/examples/models/llama
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
