# expedient-ai/CTRL-35B-A3B-XeBit3

## Resumen

CTRL-35B-A3B-XeBit3 es una cuantización de 3 bits del modelo CTRL-35B-A3B de Expedient, un mixture of experts (MoE) derivado de Qwen4-35B-A3B y post-entrenado para responder preguntas sobre historia documentada a partir del registro fechado. El modelo base declara 35.000 millones de parámetros totales con 3.000 millones activos por token y una ventana de contexto de 1 millón de tokens. Esta variante concreta está empaquetada en el formato XeBit3 de Sergio Barrientos (aproximadamente 3,3 bits por peso) para ejecutarse en GPUs Intel Arc Pro B50/B60/B65/B70 (arquitectura Xe2) mediante el motor xe-serve.

La ficha técnica del repositorio declara 5.343.028.387 parámetros en los tensores safetensors, cifra que no coincide con los 35B nominales del nombre y del modelo base; conviene tratar ese dato con cautela y verificar la configuración real antes de dimensionar el despliegue. El repositorio ocupa 38,2 GB, de los cuales 20,8 GB corresponden a una tabla n-gram PLE en INT8 y 17,4 GB al decodificador XeBit junto con las cabeceras MTP y draft.

El interés de esta publicación es doble: por un lado, demuestra un pipeline de cuantización específico para hardware Intel Arc con rotación Hadamard y escalas de grupo 16; por otro, es una build temprana (epoch-1) que el propio autor reconoce no haber ejecutado todavía en hardware Intel, por lo que las cifras de velocidad y calidad en Arc están pendientes de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen4_moe) con atención lineal y atención completa, hyper-connections y cabecera MTP |
| Parametros totales | 35B nominales (modelo base); 5.343.028.387 en safetensors del repo (dato inconsistente, verificar) |
| Parametros activos | 3B por token (según model card del base) |
| Longitud de contexto | 1.000.000 tokens (según model card del base) |
| Tipos de cuantizacion | XeBit3 (3 bits, ~3,3 bits por peso), rotación Hadamard con bloque 128, escalas de grupo 16, semilla de signo 101; tabla n-gram PLE en INT8; existe variante XeBit4 y XeBit3.6m |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (XeBit empaquetado para Xe2) + binario n-gram INT8 |

## Arquitectura y entrenamiento

El modelo base es un MoE con 35B parámetros totales y 3B activos por token, con una combinación de capas de atención lineal y atención completa, hyper-connections y una cabecera MTP (multi-token prediction) que habilita decodificación especulativa nativa. El contexto declarado alcanza 1M de tokens. Sobre Qwen4-35B-A3B, Expedient aplicó un post-entrenamiento orientado a preguntas sobre historia documentada; los detalles de datos y método están en la model card del modelo base, no en esta build cuantizada.

Esta variante XeBit3 parte del checkpoint XeBit3 publicado por Sergio Barrientos para Qwen4-35B-A3B y sustituye 250 proyecciones densas re-cuantizadas desde los pesos de CTRL-35B-A3B: `in_proj_qkv`, `in_proj_z` y `out_proj` de la atención lineal (30 capas), `q/k/v/o_proj` de la atención completa (10 capas) y `gate/up/down_proj` del experto compartido (40 capas). El resto de tensores (expertos enrutados, router, hyper-connections, cabecera MTP, cabecera draft y tabla n-gram) se conservan byte a byte del archivo original. Las 250 proyecciones re-cuantizadas usan la búsqueda de escalas del propio formato sin calibración, a diferencia de las originales de Sergio que se resolvieron con GPTQ sobre texto de calibración; el coste de esa diferencia no está medido. Se incluyen comprobaciones de reconstrucción (coseno 0,996 en los tensores empaquetados originales) y un manifiesto SHA-256 por tensor.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas sobre historia documentada a partir de un registro fechado.
- Razonamiento multi-paso y soporte de decodificación especulativa nativa mediante la cabecera MTP (`--mtp-k`).
- Capacidades de visión y lenguaje declaradas en el modelo base (vision-language mixture of experts), aunque no se detallan en esta build.
- Contexto largo de hasta 1M de tokens según el modelo base, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados.
- Modo thinking: no disponible.

## Casos de uso

- Consulta histórica documental: el modelo está post-entrenado para responder preguntas sobre hechos fechados y su registro, por lo que encaja en asistentes de investigación histórica que necesitan citar cronologías y contextos.
- Procesamiento de corpus extensos: con 1M de tokens de contexto (según el base), permite ingerir libros, archivos o transcripciones completas en una sola ventana y hacer preguntas sobre ellos sin trocear.
- Despliegue en estaciones Intel Arc: esta build está pensada para ejecutarse en GPUs Arc Pro B50/B60/B65/B70 mediante xe-serve, lo que permite montar inferencia local en hardware Intel sin depender de CUDA.
- Servidor compatible con OpenAI: xe-serve ofrece un modo `serve` con API compatible, útil para integrar el modelo en aplicaciones existentes que ya consumen la interfaz de OpenAI.
- Decodificación especulativa de bajo coste: la cabecera MTP integrada permite acelerar la generación sin un modelo draft separado, útil en entornos con latencia ajustada.
- Investigación en cuantización: el pipeline XeBit3 (Hadamard, escalas de grupo 16, empaquetado para Xe2) sirve como referencia para estudiar el impacto de cuantizaciones de 3 bits en MoE sobre hardware Intel.
- Streaming desde NVMe: hosts con 8–16 GB de RAM pueden servir la tabla n-gram desde disco (`--ngram-residency auto`), lo que facilita despliegues en máquinas modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos aportados son de la build base de Sergio Barrientos sobre Qwen4-35B-A3B:

| Metrica | Valor | Contexto |
|---|---|---|
| Divergencia KL WikiText-2 vs BF16 | 0,1525 | Build base XeBit3 de Sergio, no esta build |
| Throughput | 182,8 tok/s | Dos Arc Pro B70 con MTP-1, xe-serve v0.1.0 |
| Coseno de reconstrucción | 0,996 | Tensores empaquetados originales vs pesos Qwen4 base |

No hay mediciones de velocidad ni de calidad de esta build en hardware Intel; el autor indica que están pendientes.

## Requisitos de hardware

- VRAM estimada: los pesos XeBit ocupan 17,4 GB y la tabla n-gram 20,8 GB; con residencia completa en VRAM se necesitan aproximadamente 38 GB, aunque la tabla puede residir en NVMe en hosts con 8–16 GB de RAM.
- GPU recomendadas: Intel Arc Pro B50, B60, B65 y B70 (Xe2). El motor xe-serve está diseñado específicamente para estas GPUs.
- GPU de consumo: no disponible; el formato XeBit3 está orientado a Arc Pro, no se documenta compatibilidad con GPUs de consumo Intel.
- Opciones de despliegue: xe-serve v0.3.1 o posterior (modo CLI y modo servidor compatible con OpenAI), con soporte de tensor paralelismo (`--tp 2`) y decodificación especulativa MTP (`--mtp-k 1`).
- Latencia y throughput: 182,8 tok/s en dos Arc Pro B70 con MTP-1 según la medición de la build base; no hay cifras para esta build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| CTRL-35B-A3B-XeBit3 (esta build) | 35B nominales / 3B activos | 1M (según base) | XeBit3 (~3,3 bits) | Apache-2.0 | Intel Arc Pro Xe2 |
| CTRL-35B-A3B-XeBit4 | 35B nominales / 3B activos | 1M (según base) | XeBit4 (4 bits) | Apache-2.0 | Intel Arc Pro Xe2 |
| CTRL-35B-A3B-GGUF | 35B nominales / 3B activos | 1M (según base) | GGUF (varias) | Apache-2.0 | CPU/GPU genérica |
| Qwen4-35B-A3B-XeBit3 (Sergio Barrientos) | 35B nominales / 3B activos | 1M | XeBit3 | Apache-2.0 | Intel Arc Pro Xe2 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Build temprana: procede del checkpoint epoch-1 de CTRL-35B-A3B; el autor prevé sustituirla por el checkpoint final y conservar esta como revisión etiquetada.
- Sin validación en hardware Intel: Expedient no ha ejecutado esta build en Arc, por lo que velocidad y calidad reales están pendientes.
- Inconsistencia en el recuento de parámetros: la model card declara 35B y 3B activos, pero los safetensors del repo suman 5.343.028.387 parámetros; hay que verificar la configuración antes de dimensionar recursos.
- Calibración ausente en 250 proyecciones: las re-cuantizadas usan la búsqueda de escalas del formato sin GPTQ, y el coste en calidad frente a las originales no está medido.
- Idiomas no declarados: no hay información sobre cobertura multilingüe.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni de tasas de alucinación; el dominio histórico exige verificación contra fuentes.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Dependencia de ecosistema: requiere xe-serve y GPUs Intel Arc Pro Xe2; no es portable a CUDA sin reconvertir el formato.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los componentes de terceros (XeBit, xe-serve, datos Arete y Propaganda_Eval de Nous Research).
- Descargas y likes a cero en el momento de la consulta: ecosistema y soporte comunitario aún incipientes.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3
- Modelo base CTRL-35B-A3B: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- XeBit3 original de Sergio Barrientos: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3
- Tabla n-gram PLE 4-bit reducida: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE-Table
- Motor xe-serve: https://github.com/SergiioB/xe-serve
- Código de empaquetado vllm-hf-int4-g16-xpu: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
- Variante GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF
- Variante MLX 4-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX
- Variante MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit
- Variante NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU
- Variante XeBit4: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit4
- Variante XeBit3.6m: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3.6m
