# expedient-ai/CTRL-35B-A3B-XeBit3.6m

## Resumen

CTRL-35B-A3B-XeBit3.6m es una cuantización en formato XeBit del modelo CTRL-35B-A3B, un mixture of experts (MoE) de 35B parámetros totales y 3B activos por token con una ventana de contexto de 1M tokens. CTRL-35B-A3B deriva de Qwen4-35B-A3B, al que se ha aplicado un post-entrenamiento para responder preguntas sobre historia documentada a partir del registro fechado. Lo desarrolla expedient-ai y se distribuye con licencia Apache-2.0.

Este build concreto está pensado para GPUs Intel Arc Pro B50, B60, B65 y B70 (arquitectura Xe2) mediante el motor xe-serve de Sergio Barrientos. El formato XeBit emplea pesos rotados con Hadamard y escalas de grupo 16, empaquetados para los motores matriciales de Xe2 y desempaquetados en registros. La variante XeBit3.6m es mixta: los módulos más sensibles en 4 bits y el resto en 3 bits, con una media de aproximadamente 3,6 bits por peso.

Es relevante porque demuestra la viabilidad de ejecutar un MoE de 35B con contexto de 1M en hardware consumer de Intel, aunque el propio autor advierte de que esta build se generó a partir del checkpoint epoch-1 y todavía no se ha ejecutado en hardware Intel por parte de Expedient, por lo que velocidad y calidad en Arc están pendientes de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) transformer con atención lineal y atención completa, hyper-connections y MTP head (Qwen4-35B-A3B) |
| Parametros totales | 35B (5.678.572.707 en el fichero safetensors del repo) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | XeBit3.6m mixto (4 bits en módulos sensibles, 3 bits en el resto; ~3,6 bits por peso), grupo 16, Hadamard block 128, sign seed 101 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (XeBit empaquetado para Xe2), n-gram table INT8 en `ngram_int8_row128.bin` |

## Arquitectura y entrenamiento

El modelo base es un MoE con 35B parámetros totales y 3B activos por token, que combina capas de atención lineal y de atención completa, hyper-connections, una MTP head (multi-token prediction) para decodificación especulativa nativa y una tabla n-gram PLE (probablemente "positional language encoding" o similar) para el draft head. El contexto alcanza 1M tokens. El post-entrenamiento de CTRL se centra en preguntas sobre historia documentada a partir del registro fechado; los datos y el método completos están en la model card del modelo base.

Esta build XeBit3.6m parte del checkpoint publicado por Sergio Barrientos (Qwen4-35B-A3B-XeBit3.6m) y modifica 250 proyecciones densas: `in_proj_qkv`, `in_proj_z` y `out_proj` de la atención lineal (30 capas), `q/k/v/o_proj` de la atención completa (10 capas) y `gate/up/down_proj` del experto compartido (40 capas). Esas 250 se recuantizaron desde los pesos de CTRL-35B-A3B con el mismo ancho de bits, bloque Hadamard (128) y semilla de signo (101) que el fichero original. El resto de tensores (expertos enrutados, router, hyper-connections, MTP head, draft head y tabla n-gram) son idénticos byte a byte al fichero de Sergio. Una diferencia relevante: las proyecciones densas originales se resolvieron con GPTQ sobre texto de calibración, mientras que las 250 recuantizadas usan la búsqueda de escalas propia del formato sin calibración; el coste de esa diferencia no está medido.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1M tokens.
- Razonamiento sobre historia documentada y respuesta a preguntas sobre el registro fechado (objetivo principal del post-entrenamiento CTRL).
- Decodificación especulativa nativa mediante MTP head (`--mtp-k 1`), que acelera la generación.
- Capacidades de visión y lenguaje (el modelo base se describe como vision-language mixture of experts).
- Soporte de servidor compatible con OpenAI en xe-serve (`serve --port 8000`), con concurrencia configurable (`--max-concurrent`).
- Despliegue multi-GPU con tensor parallelism (`--tp 2`).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Consulta histórica asistida: el modelo responde preguntas sobre eventos documentados y fechados, aprovechando el post-entrenamiento CTRL sobre el registro histórico; adecuado para herramientas de divulgación o investigación que requieran respuestas ancladas en fechas.
- Procesamiento de documentos largos: con 1M tokens de contexto puede ingerir libros, archivos o transcripciones completas y responder preguntas sobre ellos sin trocear el material.
- Servidor de inferencia local en estaciones Intel Arc: mediante `xe-serve serve` con API compatible con OpenAI, se puede desplegar como backend de una aplicación interna en GPUs Arc Pro B50/B60/B65/B70.
- Análisis de imágenes con contexto textual largo: al ser vision-language, permite combinar descripción de imágenes con documentación extensa en una misma ventana de contexto.
- Investigación sobre cuantización en hardware Intel: sirve como banco de pruebas para medir el impacto de XeBit3.6m frente a BF16 (KL de 0,1225 en WikiText-2 medido en el modelo base) y para validar el motor xe-serve.
- Despliegue con memoria limitada: la tabla n-gram puede transmitirse desde NVMe con `--ngram-residency auto`, lo que permite ejecutar en hosts con 8-16 GB de RAM usando la tabla de 4 bits de 9,5 GB en lugar de la de 20,8 GB.
- Generación especulativa de alto rendimiento: con MTP-1 se midieron 163,5 tok/s en una Arc Pro B70 (xe-serve v0.1.0, modelo base), útil para aplicaciones interactivas que necesiten baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una métrica de fidelidad de cuantización del modelo base: divergencia KL de 0,1225 en WikiText-2 frente a BF16, y un throughput de 163,5 tok/s en una Arc Pro B70 con MTP-1 (xe-serve v0.1.0). No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: el decoder XeBit ocupa 18,8 GB en safetensors; la tabla n-gram INT8 añade 20,8 GB (o 9,5 GB con la tabla de 4 bits de Sergio, `--ngram-path`). En total, entre ~28 y ~40 GB según la tabla elegida.
- GPU recomendadas: Intel Arc Pro B50, B60, B65 y B70 (Xe2). El motor xe-serve está diseñado para estas GPUs.
- Configuración multi-GPU: soporta tensor parallelism (`--tp 2`), útil para repartir el modelo entre dos Arc Pro.
- RAM del host: 8-16 GB son suficientes si se transmite la tabla n-gram desde NVMe (`--ngram-residency auto`, por defecto).
- Opciones de despliegue: xe-serve v0.3.1 o superior (servidor compatible con OpenAI); existen también formatos GGUF, MLX 4-bit y 8-bit, y NPU Q4_0 del mismo modelo base para otras plataformas.
- Latencia y throughput: 163,5 tok/s en una Arc Pro B70 con MTP-1 medido en el modelo base; no hay mediciones propias de esta build en hardware Intel.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTRL-35B-A3B-XeBit3.6m | 35B totales / 3B activos | 1M | XeBit3.6m (~3,6 bits) | Apache-2.0 | Hugging Face (este repo) |
| CTRL-35B-A3B (BF16) | 35B totales / 3B activos | 1M | BF16 | Apache-2.0 | Hugging Face |
| CTRL-35B-A3B-XeBit4 | 35B totales / 3B activos | 1M | XeBit 4 bits | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | BF16 y varias | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Build generada a partir del checkpoint epoch-1 de CTRL-35B-A3B; el checkpoint final la reemplazará y esta quedará como revisión etiquetada.
- No ejecutada todavía en hardware Intel por Expedient: velocidad y calidad en Arc están pendientes de validación.
- Las 250 proyecciones densas recuantizadas usan la búsqueda de escalas del formato sin calibración, a diferencia del GPTQ con calibración del fichero original; el impacto en calidad no está medido.
- Riesgo de alucinación inherente al modelo base, especialmente en dominios históricos donde el registro documentado puede ser incompleto o ambiguo.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe.
- Sin datos publicados de benchmarks de calidad (MMLU, HumanEval, etc.), lo que dificulta evaluar su rendimiento frente a alternativas.
- Dependencia del motor xe-serve y del hardware Intel Arc Xe2; no es directamente utilizable en CUDA, ROCm u otras plataformas sin convertir a otro formato (GGUF, MLX, NPU Q4_0).
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen4-35B-A3B y de los checkpoints de Sergio Barrientos.
- La tabla n-gram INT8 de 20,8 GB puede requerir streaming desde NVMe en hosts con poca RAM, lo que afecta a la latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3.6m
- Modelo base CTRL-35B-A3B: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint XeBit3.6m de Sergio Barrientos: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3.6m
- Tabla n-gram 4-bit: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE-Table
- Motor xe-serve: https://github.com/SergiioB/xe-serve
- Código de empaquetado vllm-hf-int4-g16-xpu: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
- Variante GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF
- Variante MLX 4-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX
- Variante MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit
- Variante NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU
- Variante XeBit4: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit4
- Variante XeBit3: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3
