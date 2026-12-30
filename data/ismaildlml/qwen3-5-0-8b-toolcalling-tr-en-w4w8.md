# ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-W4W8

## Resumen

Qwen3.5-0.8B-ToolCalling-TR-EN-W4W8 es un ajuste fino experimental del modelo Qwen/Qwen3.5-0.8B orientado a tool calling y function calling bilingüe turco-inglés, publicado por el usuario ismaildlml. Sobre el modelo base se aplicó un LoRA de rango 16 y, posteriormente, una compresión mixta de pesos a 4 y 8 bits con un cargador CUDA propio, seguida de cuatro épocas de entrenamiento de recuperación para mitigar la pérdida de calidad.

El objetivo declarado es reducir la memoria GPU residente manteniendo la capacidad de invocar herramientas en dos idiomas. Según la model card, el formato W4W8 consume un 63 % menos de memoria GPU residente que BF16 en una NVIDIA L4, a cambio de una caída de 6,4 puntos porcentuales en exactitud BFCL en turco y una degradación mucho mayor en GSM8K, que lo desaconseja para tareas aritméticas.

Es relevante ahora por su enfoque poco habitual: cuantización mixta por capas con kernels personalizados en lugar de una cuantización estándar de 4 bits, y evaluación comparativa explícita frente al modelo original, a BF16 y a INT8. El repositorio ocupa 0,6 GB y está pensado para investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.5 (tag qwen3_5_text), con adaptador LoRA de rango 16 fundido/adjunto y pesos cuantizados en mezcla 4 y 8 bits |
| Parametros totales | 0,8B (según el nombre del modelo base Qwen/Qwen3.5-0.8B; recuento exacto no disponible) |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4W8: mezcla de pesos de 4 bits y 8 bits con cargador CUDA propio (oz_loader.py); se evalúa también la variante INT8 y BF16 en la model card |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | No disponible en los metadatos; la model card indica que los pesos originales de Qwen son Apache-2.0 y pide revisar los términos de los datos fuente y las licencias de los kernels propios |
| Formato de pesos | Safetensors con cargador personalizado (requiere CUDA, Triton y Transformers 5.21.0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 0,8B parámetros. Sobre él se entrenó un LoRA de rango 16 con 2.080 ejemplos de entrenamiento (1.633 únicos), de los que un 70 % son en turco, combinando datos sintéticos bilingües con tres fuentes públicas: bilalabic/turkish-tool-calling (CC BY 4.0), Dbmaxwell/turkish-function-calling (MIT) y el subconjunto de function calling de NousResearch/hermes-function-calling-v1 (Apache-2.0). No se indica el número total de tokens vistos ni si hubo etapas de RLHF o DPO.

Tras el ajuste, los pesos se comprimieron a una mezcla W4W8 (4 y 8 bits por capa) y se sometieron a cuatro épocas de entrenamiento de recuperación después de la compresión. La inferencia se realiza con un cargador CUDA personalizado (`oz_loader.py`) y kernels propios, no con una ruta estándar de llama.cpp o vLLM. En una comprobación separada de 64 casos, el cargador empaquetado W4W8 modificó tres salidas sin alterar ningún juicio de corrección. La model card advierte de que algunas pruebas sirvieron para seleccionar checkpoint, por lo que las comparativas locales pueden estar sesgadas.

## Capacidades

- Generación de llamadas a herramientas (tool calling) con esquema JSON y selección de herramienta y argumentos, con evaluación local en BFCL.
- Function calling en escenarios mixtos de uso de herramientas, dominios nuevos y pares de comandos en turco.
- Manejo de prohibiciones en turco (por ejemplo, distinguir `iptal et` frente a `iptal etme`), con una tasa de llamadas no deseadas de 43,0 sobre 200 prohibiciones en la variante W4W8.
- Conversación multilingüe en turco e inglés con plantilla de chat (`apply_chat_template`) y soporte de modo sin etiquetas think (`enable_thinking=False`).
- Comprensión lectora y respuesta a preguntas evaluadas en Belebele y XQuAD en ambos idiomas.
- Seguimiento de instrucciones evaluado con IFEval.
- Razonamiento aritmético muy limitado en esta cuantización (GSM8K cae a 30,33).
- No se documentan capacidades de visión, audio ni agentes multi-paso autónomos.

## Casos de uso

- Asistentes de atención al cliente en turco e inglés: el modelo puede decidir entre un conjunto de funciones (cancelar pedido, consultar estado) y emitir argumentos estructurados, con validación posterior de intención y parámetros antes de ejecutar.
- Integración en backends de baja memoria: en una L4 con batch 8 × 512 tokens el checkpoint ocupa 535,76 MiB residentes, lo que permite desplegar varios asistentes en una GPU de gama media con 24 GB.
- Enrutamiento de comandos de voz transcritos a acciones: la evaluación de pares de comandos en turco (`iptal et` frente a `iptal etme`) indica que el modelo distingue órdenes afirmativas y negativas, útil en sistemas de control por voz con confirmación.
- Documentación y consulta de APIs internas: el function calling permite mapear preguntas de usuario a llamadas a servicios REST con parámetros tipados, usando los esquemas de herramientas como contrato.
- Prototipado de agentes conversacionales en investigación: al liberarse checkpoints BF16, INT8 y W4W8 del mismo experimento, sirve para estudiar el impacto de la cuantización mixta en la precisión de tool calling sin reentrenar.
- Sistemas de soporte con requisitos de huella mínima en edge o servidores sin GPU de gran memoria: el cargador personalizado reduce la memoria residente un 63 % respecto a BF16, a costa de 6,4 puntos de BFCL en turco.
- Evaluación de calidad bilingüe en pipelines de NLP: con métricas publicadas de TurBLiMP, Belebele y XQuAD, puede usarse como línea base para medir regresiones de cuantización en modelos turco-inglés.

## Benchmarks y rendimiento

Resultados de tool calling (%, porción de la model card; BFCL y las pruebas mixtas usan 250 ejemplos por idioma):

| Tarea (%) | Qwen original | BF16 | INT8 | W4W8 |
|---|---:|---:|---:|---:|
| BFCL · TR | 25,60 | 66,80 | 66,80 | 60,40 |
| BFCL · EN | 64,40 | 82,80 | 83,20 | 74,00 |
| Uso mixto de herramientas · TR | 62,00 | 80,00 | 72,00 | 60,40 |
| Uso mixto de herramientas · EN | 93,60 | 94,80 | 90,00 | 80,40 |
| Dominios nuevos · TR | 47,78 | 77,22 | 73,89 | 62,78 |
| Dominios nuevos · EN | 81,11 | 98,33 | 93,33 | 100,00 |
| Pares de comandos · TR | 5,00 | 53,00 | 47,00 | 37,50 |
| Llamadas no deseadas · TR (menor es mejor) | 83,50 | 43,50 | 49,00 | 43,00 |

Lenguaje y razonamiento (%):

| Tarea (%) | Qwen original | BF16 | INT8 | W4W8 |
|---|---:|---:|---:|---:|
| TurBLiMP · gramática | 76,31 | 75,12 | 74,67 | 72,11 |
| TurkishMMLU · conocimiento | 24,22 | 23,56 | 23,22 | 24,56 |
| Belebele · TR | 37,56 | 39,11 | 37,44 | 35,33 |
| Belebele · EN | 63,11 | 64,11 | 64,00 | 59,22 |
| XQuAD · TR F1 | 33,91 | 35,57 | 34,47 | 31,97 |
| XQuAD · EN F1 | 67,76 | 70,22 | 69,90 | 61,52 |
| IFEval · seguimiento de instrucciones | 52,50 | 57,86 | 56,19 | 47,50 |
| GSM8K · matemáticas | 51,10 | 53,30 | 51,55 | 30,33 |

Inferencia en NVIDIA L4 (checkpoint W4W8 y runtime del autor):

| Batch × tokens de entrada | Memoria residente (MiB) | Pico (MiB) | Primer token (ms) | Decodificación (tokens/s) |
|---|---:|---:|---:|---:|
| 1 × 128 | 535,73 | 609,74 | 105,03 | 19,41 |
| 8 × 512 | 535,76 | 1.192,89 | 416,23 | 160,55 |

La decodificación de 160,55 tokens/s del segundo caso es el total agregado del batch.

## Requisitos de hardware

- Memoria: el checkpoint W4W8 requiere 535,73 MiB residentes en el runtime del autor en una L4; en BF16 se afirma un consumo un 63 % superior. El tamaño del repositorio es de 0,6 GB.
- GPU recomendadas: el autor ha probado en NVIDIA L4. No hay cifras publicadas para A100, H100 o RTX 4090.
- GPU de consumo: no se especifica compatibilidad con tarjetas consumer; el único requisito declarado es disponer de CUDA y Triton, por lo que cabría en tarjetas RTX con soporte CUDA, sin datos medidos.
- Despliegue: no se ofrece ruta estándar de vLLM, llama.cpp, Ollama o TGI. El autor publica un cargador CUDA que requiere CUDA, Triton, safetensors y Transformers 5.21.0, y estancias dentro del directorio del snapshot.
- Latencia y throughput: primer token de 105,03 ms con batch 1 × 128 y 416,23 ms con batch 8 × 512; 19,41 tokens/s con 1 × 128 frente a 160,55 tokens/s agregados con 8 × 512.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-ToolCalling-TR-EN-W4W8 (este) | ~0,8B | no disponible | no disponible (base Apache-2.0) | Hugging Face | BFCL TR 60,40; BFCL EN 74,00; GSM8K 30,33 |
| Qwen3.5-0.8B-ToolCalling-TR-EN INT8 (mismo autor) | ~0,8B | no disponible | no disponible | Hugging Face (colección del autor) | BFCL TR 66,80; BFCL EN 83,20; GSM8K 51,55 |
| Qwen3.5-0.8B-ToolCalling-TR-EN BF16 (mismo autor) | ~0,8B | no disponible | no disponible | Hugging Face (colección del autor) | BFCL TR 66,80; BFCL EN 82,80; GSM8K 53,30 |
| Qwen/Qwen3.5-0.8B original | ~0,8B | no disponible | Apache-2.0 | Hugging Face | BFCL TR 25,60; BFCL EN 64,40; GSM8K 51,10 |

## Limitaciones y advertencias

- Revisión de la model card: la cifra de BFCL en turco cae 6,4 puntos porcentuales frente a BF16 e INT8, y GSM8K se desploma a 30,33, por lo que el autor lo califica como una mala elección para tareas aritméticas.
- Riesgo de llamadas incorrectas: la tasa de llamadas no deseadas en turco es de 43,0 sobre 200 prohibiciones, casiigual a la de BF16, lo que exige validación de intención y parámetros antes de ejecutar herramientas.
- Evaluación sesgada: la model card reconoce que algunas pruebas locales informaron la selección del checkpoint.
- Carga no estándar: requiere revisar `oz_loader.py` y los kernels personalizados, y usar CUDA, Triton y Transformers 5.21.0; no basta con `AutoModelForCausalLM` ni con formatos GGUF.
- Licencia: no está declarada en los metadatos del repositorio; se recomienda conservar avisos de Apache-2.0 del modelo base y comprobar los términos de los datos fuente (CC BY 4.0, MIT, Apache-2.0) y las licencias de los kernels antes de redistribuir.
- Idiomas: solo turco e inglés; no se documenta cobertura multilingüe adicional.
- Contexto: la longitud de ventana no aparece en la model card, lo que impide planificar usos con entradas largas.
- Sesgos y alucinaciones: no hay documentación sobre sesgos conocidos ni tasas de alucinación; la model card pide validar las salidas antes de ejecutar llamadas.
- Uso experimental: el propio modelo se etiqueta como research y cuenta con 72 descargas y 0 likes, sin pruebas de producción publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-W4W8
- Snapshot de inferencia: https://huggingface.co/ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-W4W8/tree/c3dbc6f660dd2f07c3cab32052cca76d1cfd86fa
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Revisión concreta del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Colección con los tres checkpoints: https://huggingface.co/collections/ismaildlml/qwen35-08b-toolcalling-tr-en-6b23fea220354b8287381e81
- Página del proyecto (turco): https://ismail-konak.com/projects/qwen-tool-calling-tr-en/
- Página del proyecto (inglés): https://ismail-konak.com/en/projects/qwen-tool-calling-tr-en/
- Dataset bilalabic/turkish-tool-calling: https://huggingface.co/datasets/bilalabic/turkish-tool-calling/tree/bc5c18c7da15811c740682844cdf7a801c7a65f5
- Dataset Dbmaxwell/turkish-function-calling: https://huggingface.co/datasets/Dbmaxwell/turkish-function-calling/tree/46428fa0727ca9b3cf8a64bbe46aba00f0491d78
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1/tree/dae3e1d28cfbcf4b915c04ea1e072030529b4bda
