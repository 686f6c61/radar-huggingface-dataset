# expedient-ai/CTRL-35B-A3B-XeBit3.6m-Preview

## Resumen

CTRL-35B-A3B-XeBit3.6m-Preview es una cuantizacion en formato XeBit del modelo CTRL-35B-A3B, un mixture of experts de 35.000 millones de parametros con 3.000 millones activos por token y una ventana de contexto de 1 millon de tokens. El modelo base parte de Qwen4-35B-A3B, al que el autor (expedient-ai) ha aplicado un post-entrenamiento orientado a responder preguntas sobre historia documentada a partir de registros fechados. Esta build concreta es una revision de preview correspondiente a la epoca 1 del entrenamiento, conservada como referencia hasta la publicacion del checkpoint final.

La particularidad de esta variante es el formato de pesos XeBit3.6m, disenado por Sergio Barrientos para ejecutar el modelo en GPUs Intel Arc Pro de arquitectura Xe2 (B50, B60, B65 y B70) mediante su motor xe-serve. Se trata de una cuantizacion mixta de aproximadamente 3,6 bits por peso: los modulos mas sensibles se mantienen en 4 bits y el resto en 3 bits, con rotacion de Hadamard y escalas de grupo 16 empaquetadas para las unidades matriciales de Xe2.

Es relevante ahora porque ejemplifica una tendencia doble: la especializacion de modelos abiertos en dominios concretos (en este caso, historia documentada) y la aparicion de ecosistemas de inferencia alternativos al binomio NVIDIA/CUDA, con formatos de cuantizacion propios para hardware Intel. La licencia Apache-2.0 facilita su adopcion comercial, aunque el estado de preview y la falta de validacion en hardware Intel por parte del autor exigen cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal y atencion completa, hyper-connections y cabezas MTP y draft |
| Parametros totales | 35.000 millones (aproximado segun model card); 5.678.572.707 tensores reportados en safetensors para esta build cuantizada |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | XeBit3.6m (mixta: modulos sensibles en 4 bits, resto en 3 bits, ~3,6 bits por peso); tabla n-gram PLE en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato XeBit empaquetado para Xe2) mas tabla n-gram `ngram_int8_row128.bin` |

## Arquitectura y entrenamiento

El modelo base es un mixture of experts derivado de Qwen4-35B-A3B, con 35.000 millones de parametros totales y 3.000 millones activos por token. Combina capas de atencion lineal (30 capas, con proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj`) y capas de atencion completa (10 capas, con `q/k/v/o_proj`), ademas de un experto compartido con proyecciones `gate/up/down_proj` en 40 capas. Incorpora hyper-connections, una cabeza MTP (multi-token prediction) para decodificacion especulativa nativa y una cabeza draft. El contexto alcanza 1.000.000 de tokens.

El post-entrenamiento de CTRL se orienta a preguntas sobre historia documentada a partir de registros fechados; la model card remite a la ficha del modelo base para el detalle de datos y metodo, sin cifras concretas de tokens de entrenamiento ni de composicion del dataset en la informacion disponible. La cuantizacion XeBit3.6m aplica rotacion de Hadamard con bloques de 128 y semilla de signo 101, escalas de grupo 16 y empaquetado especifico para las unidades matriciales Xe2. El proceso parte del checkpoint publicado por Sergio Barrientos (Qwen4-35B-A3B-XeBit3.6m) y recuantiza 250 proyecciones densas a partir de los pesos CTRL; el resto de tensores (expertos enrutados, router, hyper-connections, cabezas MTP y draft, tabla n-gram) se conserva byte a byte. Una diferencia relevante: las 250 proyecciones recuantizadas usan la busqueda de escalas propia del formato sin calibracion, mientras que las originales de Sergio se resolvieron con GPTQ sobre texto de calibracion; el coste de esa diferencia no esta medido.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas sobre historia documentada a partir de registros fechados.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think), segun la ficha del modelo base.
- Capacidades de vision-lenguaje: la model card describe CTRL-35B-A3B como un vision-language mixture of experts.
- Decodificacion especulativa nativa mediante cabeza MTP (`--mtp-k`), que acelera la generacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados.
- Servidor compatible con la API de OpenAI a traves de xe-serve (`serve --port 8000`).

## Casos de uso

- Consulta historica documentada: el modelo esta post-entrenado especificamente para responder preguntas sobre historia a partir de registros fechados, por lo que encaja en asistentes de archivo, hemeroteca o divulgacion historica con trazabilidad temporal.
- Despliegue en infraestructura Intel Arc: gracias al formato XeBit3.6m y a xe-serve, permite servir un MoE de 35.000 millones en GPUs Arc Pro B50/B60/B65/B70, una alternativa a las GPU NVIDIA en entornos con hardware Intel ya adquirido.
- Procesamiento de documentos largos: la ventana de 1.000.000 de tokens permite analizar corpus extensos, libros completos o expedientes de archivo en una sola pasada sin troceado.
- Servicio conversacional multi-turno: el servidor compatible con OpenAI (`--max-concurrent 8`) y la decodificacion especulativa MTP permiten atender varias conversaciones concurrentes con baja latencia en un solo nodo.
- Analisis de imagenes historicas: la naturaleza vision-lenguaje del modelo base abre la puerta a describir o contextualizar material grafico de archivo, siempre que esta build conserve dichas capacidades.
- Investigacion en formatos de cuantizacion: sirve como referencia para estudiar el impacto de la cuantizacion mixta 3,6 bits y de la recuantizacion sin calibracion sobre la calidad del modelo.
- Prototipado en hardware de gama media: con 8-16 GB de RAM se puede hacer streaming de la tabla n-gram desde NVMe (`--ngram-residency auto`), lo que reduce los requisitos de memoria del host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas del modelo base de Sergio Barrientos: divergencia KL de WikiText-2 de 0,1225 frente a BF16 y 163,5 tokens por segundo en una Arc Pro B70 con MTP-1 (xe-serve v0.1.0). No hay datos de MMLU, HumanEval, GSM8K ni de calidad especifica de esta build CTRL.

## Requisitos de hardware

- GPU objetivo: Intel Arc Pro B50, B60, B65 y B70 (arquitectura Xe2). No se contempla ejecucion en GPU NVIDIA o AMD con este formato.
- VRAM: el repo ocupa 39,6 GB en total; el decodificador XeBit, la cabeza MTP y la cabeza draft suman 18,8 GB y la tabla n-gram INT8 ocupa 20,8 GB. La tabla puede sustituirse por la version 4-bit de 9,5 GB (`SergiioB/Qwen4-35B-A3B-PLE-Table`) para reducir el total.
- Memoria del host: 8-16 GB de RAM son suficientes si se hace streaming de la tabla n-gram desde NVMe (`--ngram-residency auto`, valor por defecto).
- Multi-GPU: soporta tensor parallelism (`--tp 2`) para repartir el modelo entre dos GPUs.
- Motor de inferencia: xe-serve v0.3.1 o superior (exclusivo para este formato). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 163,5 tok/s en una Arc Pro B70 con MTP-1 segun la medicion del autor del formato sobre el modelo base; no verificado por Expedient en esta build.
- Estado de validacion: el autor indica explicitamente que esta build aun no se ha ejecutado en hardware Intel; velocidad y calidad en Arc estan pendientes de medir.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware / formato |
|---|---|---|---|---|---|
| CTRL-35B-A3B-XeBit3.6m-Preview | 35B (MoE) | 3B | 1M | Apache-2.0 | Intel Arc Xe2, XeBit3.6m |
| Qwen4-35B-A3B (base) | 35B (MoE) | 3B | 1M | Apache-2.0 | Multiples formatos (BF16, GGUF, etc.) |
| Qwen4-35B-A3B-XeBit3.6m (SergiioB) | 35B (MoE) | 3B | 1M | Apache-2.0 | Intel Arc Xe2, XeBit3.6m con GPTQ |
| CTRL-35B-A3B-Preview (BF16) | 35B (MoE) | 3B | 1M | Apache-2.0 | GPU genericas, BF16 |

La diferencia principal frente a las alternativas es el post-entrenamiento especializado en historia documentada y el formato XeBit3.6m para Intel. Frente a la version de Sergio Barrientos, esta build recuantiza 250 proyecciones sin calibracion GPTQ, con coste de calidad aun no medido. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- Estado de preview (epoca 1): sera sustituida por el checkpoint final; no recomendada para produccion sin validacion previa.
- Sin validacion en hardware Intel por parte del autor: velocidad y calidad en Arc estan pendientes de medir.
- La recuantizacion de 250 proyecciones densas sin calibracion GPTQ puede degradar la calidad respecto al checkpoint de Sergio Barrientos; el impacto no esta cuantificado.
- Dependencia exclusiva de xe-serve y del formato XeBit: no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita el despliegue fuera de Intel Arc.
- Riesgo de alucinacion en contenido historico: aunque el modelo esta orientado a registros fechados, no se documentan mecanismos de verificacion ni tasas de error.
- Idiomas soportados no declarados; el comportamiento multilingue es incierto.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse la atribucion a Qwen, Sergio Barrientos y Nous Research indicada en la model card.
- El rendimiento de 163,5 tok/s procede del modelo base con xe-serve v0.1.0, no de esta build ni de la version actual del motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3.6m-Preview
- Modelo base CTRL-35B-A3B-Preview: https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Version BF16: https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Version GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF-Preview
- Version MLX 4-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-Preview
- Version MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit-Preview
- Version NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU-Preview
- Version XeBit4: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit4-Preview
- Version XeBit3: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3-Preview
- Checkpoint XeBit de Sergio Barrientos: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3.6m
- Tabla n-gram 4-bit: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE-Table
- Motor xe-serve: https://github.com/SergiioB/xe-serve
- Codigo de empaquetado vllm-hf-int4-g16-xpu: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
