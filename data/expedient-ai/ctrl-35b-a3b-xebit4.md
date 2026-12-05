# expedient-ai/CTRL-35B-A3B-XeBit4

## Resumen

CTRL-35B-A3B-XeBit4 es una cuantizacion de 4 bits del modelo CTRL-35B-A3B, un mixture of experts (MoE) de 35B parametros totales y 3B activos por token con una ventana de contexto de 1M tokens, post-entrenado a partir de Qwen4-35B-A3B para responder preguntas sobre historia documentada a partir del registro fechado. Lo publica expedient-ai y deriva del checkpoint XeBit4 de Sergio Barrientos para Qwen4-35B-A3B. El modelo es vision-language, segun la model card del autor.

La particularidad de esta build es el formato XeBit4, disenado especificamente para GPUs Intel Arc Pro (arquitectura Xe2: B50, B60, B65, B70) a traves del motor de inferencia xe-serve. Emplea pesos rotados con Hadamard, escalas de grupo 16 y empaquetado para los motores matriciales Xe2, con un coste efectivo de aproximadamente 4,3 bits por peso. Incluye ademas una cabeza MTP (multi-token prediction) para decodificacion especulativa nativa y una tabla n-gram PLE en INT8 de 20,8 GB.

Es relevante porque demuestra un pipeline completo de cuantizacion y despliegue para hardware Intel Arc en un modelo MoE de contexto millon, un nicho poco cubierto frente al ecosistema CUDA/ROCm. No obstante, el propio autor advierte que la build aun no se ha ejecutado en hardware Intel: velocidad y calidad en Arc estan pendientes de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal hibrida y atencion completa, hiper-conexiones y cabeza MTP |
| Parametros totales | 35B (segun model card); 6.374.827.171 tensores reportados en safetensors (discrepancia con el nombre del modelo) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | XeBit4 (4 bits, grupo 16, ~4,3 bits por peso); tabla n-gram PLE en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato XeBit empaquetado para Xe2) + binario n-gram INT8 |

## Arquitectura y entrenamiento

El modelo base es un MoE derivado de Qwen4-35B-A3B con 35B parametros totales y 3B activos por token. La arquitectura combina capas de atencion lineal (con proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` en 30 capas) y capas de atencion completa (`q/k/v/o_proj` en 10 capas), ademas de un experto compartido con `gate/up/down_proj` en 40 capas. Incorpora hiper-conexiones, una cabeza MTP para decodificacion especulativa y una tabla n-gram PLE (probablemente para prediccion de siguiente token asistida por n-gramas). El post-entrenamiento de CTRL se orienta a preguntas sobre historia documentada; los detalles de datos (numero de tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada.

Esta build concreta parte del checkpoint XeBit4 de Sergio Barrientos para Qwen4-35B-A3B (Apache-2.0) y re-cuantiza 250 proyecciones densas afectadas por el merge de CTRL: las de atencion lineal (30 capas), atencion completa (10 capas) y el experto compartido (40 capas). El resto de tensores (expertos enrutados, router, hiper-conexiones, cabezas MTP y draft, tabla n-gram) se copian byte a byte del checkpoint original porque el merge de CTRL no los modifica. La re-cuantizacion usa el codigo publico de empaquetado de Sergio (vllm-hf-int4-g16-xpu, `format.py`) con el mismo ancho de bits, bloque Hadamard de 128 y semilla de signo 101. Una diferencia clave: las 250 proyecciones re-cuantizadas usan la busqueda de escalas propia del formato sin calibracion, mientras que el original empleo GPTQ sobre texto de calibracion; el coste de esta diferencia no se ha medido.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento sobre historia documentada y respuesta a preguntas basadas en el registro fechado.
- Capacidades vision-language (segun la model card del autor; no detalladas en la informacion disponible).
- Contexto de 1M tokens para documentos y conversaciones muy largas.
- Decodificacion especulativa nativa mediante cabeza MTP (`--mtp-k`).
- Inferencia multi-GPU con tensor parallelism (`--tp`).
- Servidor compatible con la API de OpenAI en xe-serve.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de codigo, matematicas o agentes multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion historica asistida: el modelo puede responder preguntas sobre eventos fechados citando el registro documentado, aprovechando su post-entrenamiento especifico en historia. Adecuado para prototipos de asistentes de archivo y divulgacion.
- Analisis de corpus documentales extensos: con 1M tokens de contexto puede procesar libros, actas o expedientes completos en una sola pasada sin troceado, util en humanidades digitales.
- Despliegue en estaciones de trabajo con GPUs Intel Arc Pro: el formato XeBit4 y xe-serve permiten ejecutar un MoE de 35B en hardware Xe2 (B50/B60/B65/B70), una alternativa a CUDA para entornos con Arc.
- Servicio de chat con API compatible OpenAI: mediante `xe-serve serve` con tensor parallelism en dos GPUs y `--max-concurrent 8`, se puede integrar en aplicaciones existentes que consuman la API de OpenAI.
- Generacion asistida con decodificacion especulativa: la cabeza MTP permite acelerar la generacion en produccion (el autor reporta 186,1 tok/s en una Arc Pro B70 con MTP-1 para el modelo base).
- Hosts con RAM limitada: la tabla n-gram puede transmitirse desde NVMe (`--ngram-residency auto`), lo que permite ejecutar en maquinas con 8-16 GB de RAM.
- Cuantizacion y evaluacion comparativa de formatos: util como referencia para estudiar el impacto de la re-cuantizacion sin calibracion frente a GPTQ en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento reportados corresponden al modelo base en xe-serve v0.3.1:

| Metrica | Valor | Contexto |
|---|---|---|
| Divergencia KL en WikiText-2 vs BF16 | 0,0708 | Modelo base XeBit4 (Sergio Barrientos) |
| Throughput | 186,1 tok/s | Una Arc Pro B70, MTP-1, xe-serve v0.3.1 |
| Similitud coseno de reconstruccion | 0,996 | Tensores empaquetados vs pesos Qwen4 base |

El autor indica que los ajustes del motor son los mismos para esta build, pero no se ha ejecutado en hardware Intel, por lo que estos numeros no estan confirmados para CTRL-35B-A3B-XeBit4.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 42,4 GB (21,6 GB de decoder XeBit4 + 20,8 GB de tabla n-gram INT8). Con la tabla de mitad de tamano de Sergio (9,5 GB) el total baja a unos 31 GB.
- GPU objetivo: Intel Arc Pro B50, B60, B65 y B70 (arquitectura Xe2). No hay soporte indicado para GPUs NVIDIA o AMD en este formato.
- Multi-GPU: soportado con tensor parallelism (`--tp 2`) en dos GPUs Arc.
- RAM del host: 8-16 GB pueden bastar si se hace streaming de la tabla n-gram desde NVMe (`--ngram-residency auto`, por defecto).
- Motor de despliegue: xe-serve v0.3.1 o superior (requerido). Otros motores (vLLM, llama.cpp, Ollama, TGI) no estan soportados para este formato XeBit.
- Throughput estimado: 186,1 tok/s en una Arc Pro B70 con MTP-1 para el modelo base; no medido para esta build.
- Estado de validacion: no ejecutado aun en hardware Intel por Expedient; velocidad y calidad pendientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| CTRL-35B-A3B-XeBit4 | 35B totales / 3B activos | 1M | XeBit4 (safetensors) | Intel Arc Pro Xe2 | Apache-2.0 |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | BF16 | Multiples | Apache-2.0 |
| Qwen4-35B-A3B-XeBit4 (Sergio) | 35B totales / 3B activos | 1M | XeBit4 | Intel Arc Pro Xe2 | Apache-2.0 |
| CTRL-35B-A3B (BF16) | 35B totales / 3B activos | 1M | safetensors | Multiples | Apache-2.0 |

Las alternativas directas son el modelo base Qwen4-35B-A3B y el checkpoint XeBit4 original de Sergio Barrientos, del que esta build deriva. Tambien existen variantes del mismo modelo en GGUF, MLX 4-bit, MLX 8-bit y NPU Q4_0 (ver enlaces). No hay datos de rendimiento comparativo publicados en la informacion disponible.

## Limitaciones y advertencias

- Estado de release: construido desde el checkpoint epoch-1 de CTRL-35B-A3B; el checkpoint final lo reemplazara y este quedara como revision etiquetada.
- Sin validacion en hardware Intel: el autor no ha ejecutado esta build en Arc; velocidad y calidad estan pendientes de medir.
- Calidad de cuantizacion incierta: las 250 proyecciones re-cuantizadas usan busqueda de escalas sin calibracion en lugar de GPTQ, y el coste de esta diferencia no se ha medido.
- Discrepancia de parametros: el nombre indica 35B pero el recuento de safetensors reporta 6.374.827.171 tensores; conviene verificar el conteo real antes de dimensionar el despliegue.
- Dependencia de hardware: solo funciona con GPUs Intel Arc Pro (Xe2) y el motor xe-serve; no es portable a CUDA/ROCm sin reconversion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el dominio historico exige verificacion de fuentes.
- Sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; el post-entrenamiento parece orientado a ingles (las preguntas de ejemplo y la documentacion estan en ingles).
- Contexto largo: aunque soporta 1M tokens, el rendimiento real en ventanas extremas no se ha medido para esta build.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base y de los checkpoints de Sergio Barrientos.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit4
- Modelo base CTRL-35B-A3B: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint XeBit4 original de Sergio Barrientos: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4
- Tabla n-gram PLE de mitad de tamano: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE-Table
- Motor xe-serve: https://github.com/SergiioB/xe-serve
- Codigo de empaquetado vllm-hf-int4-g16-xpu: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
- Variante GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF
- Variante MLX 4-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX
- Variante MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit
- Variante NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU
- Variante XeBit3.6m: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3.6m
- Variante XeBit3: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3
