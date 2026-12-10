# justin266596/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantización en formato GGUF del modelo multimodal Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. La versión que nos ocupa ha sido publicada por el usuario justin266596 y cuantizada por AtomicChat, e incorpora una edición de tipo "abliteration" que elimina los mecanismos de rechazo del modelo original, dando lugar a una variante "uncensored" que responde a peticiones que el modelo base rechazaría.

El modelo base es un MoE con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token (de ahí el sufijo A3B), lo que lo sitúa en la gama de modelos eficientes en inferencia pese a su tamaño total. La pipeline declarada es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto. La cuantización se distribuye en múltiples niveles (IQ2_XS, IQ2_XXS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) con tamaños que van de 23 GB a 60 GB.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE multimodal de gran tamaño, una edición que elimina los rechazos y un formato GGUF optimizado para llama.cpp. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño total del repo es de 517,5 GB, lo que refleja la acumulación de todas las cuantizaciones y los safetensors asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) multimodal (image-text-to-text) |
| Parametros totales | 35 000 millones (según nombre del modelo); 26 817 024 en safetensors del repo (dato inconsistente, ver limitaciones) |
| Parametros activos | Aproximadamente 3 000 millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS, IQ2_XXS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; además safetensors BF16, FP8 y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16, FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35 000 millones de parámetros totales y unos 3 000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. La pipeline image-text-to-text indica que acepta tanto imágenes como texto como entrada, aunque la información disponible no detalla la arquitectura del codificador visual ni la composición exacta del dataset de entrenamiento. No se especifican el número de tokens de entrenamiento, la composición del corpus ni si hubo fases de RLHF o DPO en el modelo base.

La edición "uncensored" se ha aplicado mediante técnicas de abliteration, que modifican los pesos para eliminar la dirección de rechazo aprendida durante el ajuste. El proceso de cuantización incluye una tabla n-gram separada (tensor `per_layer_token_embd.weight`) que se distribuye en el segundo shard de cada cuantización, un detalle técnico relevante para quien despliegue el modelo en llama.cpp: es necesario descargar todos los shards de la cuantización elegida en la misma carpeta y abrir el shard 1. La model card menciona una build 1.5 en la carpeta `recompute-20261205` que alcanza 0/50 rechazos en OR-Bench dañinos y 0/50 en benignos, 1/128 rechazos en inglés a 512 tokens y en 00STest.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text: acepta imágenes junto con texto como entrada.
- Generación de código y matemáticas (capacidades típicas de la familia Qwen, aunque no se detallan en la información disponible).
- Modo "uncensored": responde a peticiones que el modelo base rechazaría, según las pruebas citadas en la model card (0/20 rechazos en prompts dañinos).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidad especial: edición de abliteration con adapter LoRA independiente y builds GGUF con tabla n-gram separada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE multimodal sin mecanismos de rechazo, comparando sus respuestas con las del Qwen4-35B-A3B original en conjuntos como OR-Bench.
- Generación de contenido creativo sin restricciones temáticas: escritura de ficción, guiones o narrativa que aborde temas sensibles que el modelo base rechazaría, con la ventaja de un contexto multimodal si se aportan imágenes de referencia.
- Análisis de imágenes en entornos de investigación: al ser image-text-to-text, puede describir o interpretar imágenes junto con instrucciones de texto, útil en proyectos de visión por computador que requieran un modelo de lenguaje visual sin filtros.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ3_S e IQ4_XS (en torno a 23-30 GB) permiten ejecutar el modelo en GPUs de consumo alto o en configuraciones multi-GPU con llama.cpp.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece ocho niveles de cuantización más safetensors en BF16, FP8 y NVFP4, lo que facilita estudios de degradación de calidad frente a tamaño.
- Pruebas de robustez y red teaming: útil para generar respuestas adversarias y evaluar sistemas de moderación o clasificadores de seguridad en pipelines propios.
- Experimentación con arquitecturas MoE multimodales: al tener solo 3 000 millones de parámetros activos, sirve para probar técnicas de decodificación especulativa o de enrutamiento de expertos en hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de rechazo: el Qwen original rechazó 19 de 20 prompts dañinos, mientras que la variante AD-IQ4_XS no rechazó ninguno de los 20 dañinos ni de los 20 seguros. La build 1.5 alcanza 0/50 rechazos en OR-Bench dañinos y benignos, y 1/128 rechazos en inglés a 512 tokens y en 00STest.

## Requisitos de hardware

- VRAM estimada: entre 23 GB (IQ2_XS) y 60 GB (Q8_0) según la cuantización; IQ3_S e IQ4_XS se sitúan en torno a 23-30 GB, Q4_K_M en torno a 25-30 GB y Q8_0 cerca de 60 GB.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones altas y los safetensors BF16; RTX 4090 (24 GB) para IQ2_XS e IQ3_S; configuraciones multi-GPU para Q5_K_M en adelante.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con cuantizaciones IQ2_XS, IQ3_S e IQ4_XS; las cuantizaciones Q6_K y Q8_0 requieren múltiples GPUs o CPU offloading.
- Opciones de despliegue: llama.cpp (soporte nativo del formato GGUF y de la tabla n-gram separada), Atomic Chat (aplicación recomendada por el autor), y API a través de aimlapi.com. No se confirma soporte de vLLM o TGI para estos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B | ~3B | no disponible | Apache 2.0 | GGUF, safetensors | Multimodal, sin rechazos, cuantizaciones de 23 a 60 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | safetensors | Multimodal, con rechazos; referencia de comparación |
| Otras variantes uncensored de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Inconsistencia en el recuento de parámetros: el nombre del modelo indica 35B, pero el dato de safetensors del repo refleja 26 817 024 parámetros, lo que probablemente corresponde a un tensor concreto y no al total; conviene verificar antes de dimensionar hardware.
- Modelo "uncensored": la eliminación de rechazos implica que puede generar contenido dañino, ofensivo o ilegal; no es apto para producción orientada al público sin capas de moderación externas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; al ser una edición de abliteration, la calibración puede verse afectada.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingüe sin pruebas propias.
- Longitud de contexto no disponible: limita la planificación de casos de uso con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado y el uso de una variante sin filtros pueden incumplir normativas locales (por ejemplo, la Ley de Servicios Digitales de la UE o la regulación de contenidos).
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; el tamaño de 517,5 GB y la cuota de almacenamiento agotada mencionada en la model card indican que algunas builds de mayor número de bits están pendientes.
- Dependencia de la tabla n-gram separada: el despliegue requiere descargar todos los shards y abrir el shard 1; un error en este paso impide la carga correcta en llama.cpp.
- Fecha de creación futura (2026-12-10): dato anómalo que sugiere que la información del repositorio puede no ser fiable o estar sujeta a cambios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/justin266596/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de AtomicChat con safetensors y GGUFs: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de pruebas de rechazo: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- API en aimlapi: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Build 1.5 en la carpeta recompute: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/recompute-20261205
