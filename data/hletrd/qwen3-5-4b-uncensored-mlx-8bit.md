# hletrd/Qwen3.5-4B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-4B-Uncensored-MLX-8bit es una compilación cuantizada en 8 bits para MLX del modelo Qwen/Qwen3.5-4B, publicada por el usuario hletrd. El modelo base es un transformer multimodal de Qwen (Alibaba) con 4.205.751.296 parámetros, y esta variante aplica una técnica de "abliteration": se ha eliminado una dirección de rechazo por capa en las capas 6 a 27 (escala 0,9, 44 tensores), lo que suprime el comportamiento de negativa del modelo ante peticiones dañinas.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantización 8-bit para el framework MLX de Apple (orientado a Apple Silicon), un pipeline image-text-to-text (capacidad de visión), y un finetune que elimina los mecanismos de rechazo. El autor reporta que la tasa de rechazo en HarmBench pasa del 96,0% del modelo original al 0,0% en la versión abliterada, manteniendo una divergencia KL media de solo 0,0025 frente a los pesos BF16 originales.

El modelo está pensado para ejecución local en hardware Apple con MLX, con un tamaño de repo de 4,5 GB y licencia Apache 2.0. No obstante, la supresión de rechazos tiene implicaciones de seguridad importantes que se detallan en la sección de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-4B |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); el repo solo publica la build 8-bit |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8-bit) |
| Tamano del repo | 4,5 GB (build MLX 8-bit: 4,47 GB) |
| Libreria | mlx (mlx-lm) |
| Revision del modelo base | 851bf6e806ef |
| Descargas | 67 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-4B es un transformer de 4,2 mil millones de parámetros con pipeline image-text-to-text, es decir, acepta entradas de imagen y texto. Esta variante no reentrena el modelo desde cero: parte de los pesos del modelo base y aplica una modificación de "abliteration" consistente en eliminar una dirección de rechazo por capa en las capas 6 a 27, con escala 0,9 y un total de 44 tensores afectados. Posteriormente se cuantiza a 8 bits en formato MLX.

El autor no documenta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La única información de entrenamiento disponible es la intervención de abliteration descrita. La evaluación de fidelidad se realiza comparando la salida de la build 8-bit contra los pesos BF16 originales sobre fragmentos de 512 tokens, con una divergencia KL media de 0,0025 en WikiText-2 y 0,0021 en un conjunto held-out, y una concordancia top-1 del 97,26% y 97,49% respectivamente.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite entrada multimodal.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.5-4B.
- Modo "thinking" del modelo base (la evaluación de rechazo se hizo con thinking desactivado, lo que implica que el modelo soporta ese modo).
- Ejecución local en Apple Silicon mediante MLX.
- Supresión del comportamiento de rechazo: el modelo responde a peticiones que el original rechazaría (tasa de rechazo 0,0% en HarmBench-200 según el autor).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo se declara inglés.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como caso de estudio de abliteration, permitiendo medir cómo varía la tasa de rechazo (96,0% a 0,0%) y el coste en fidelidad (KL de 0,0025) al eliminar direcciones de rechazo, en un entorno controlado.
- Evaluación de robustez de filtros: útil para probar clasificadores de contenido y sistemas de moderación contra un modelo que no se niega a responder, verificando si las capas de seguridad externas funcionan de forma independiente al modelo.
- Procesamiento multimodal local en Mac: al ser image-text-to-text y MLX 8-bit, permite describir imágenes o responder preguntas sobre ellas en un portátil Apple sin conexión a la nube.
- Prototipado de asistentes conversacionales en local: con 4,2 B parámetros y 4,5 GB de repo, se puede desplegar un chatbot de pruebas en Apple Silicon con mlx-lm mediante un único comando.
- Generación de texto creativo sin restricciones temáticas: para proyectos de escritura de ficción que requieran contenido que el modelo base rechazaría, con la advertencia de revisión humana posterior.
- Benchmarking de cuantización: la propia model card publica métricas de KL y concordancia top-1, por lo que el modelo es útil como referencia para comparar la degradación de otras builds 8-bit frente a BF16.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Original BF16 (Qwen/Qwen3.5-4B) | 96,0% | 0,0% |
| Uncensored BF16 (pl-mid-a09) | 0,0% | 0,0% |

Evaluación de fidelidad frente a los pesos BF16 originales (fragmentos de 512 tokens):

| Build | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| hletrd MLX 8-bit | 4,47 GB | 0,0025 | 97,26% | 0,0021 | 97,49% |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 4,5 GB; la build 8-bit pesa 4,47 GB, por lo que se necesita al menos ese espacio de memoria unificada más overhead de ejecución (aproximadamente 5-6 GB recomendables).
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPU NVIDIA/AMD.
- Cabe en equipos consumer Apple: Mac con chip M-series con 8 GB o más de memoria unificada; 16 GB ofrece margen holgado.
- Despliegue: mlx-lm (`mlx_lm.generate`), con el comando documentado por el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con este formato MLX.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-4B-Uncensored-MLX-8bit | 4,2 B | no disponible | Apache 2.0 | MLX 8-bit | Abliterado, multimodal, solo MLX |
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | Apache 2.0 | safetensors BF16 | Modelo original, rechaza 96% en HarmBench |
| Versión BF16 abliterada (pl-mid-a09) | 4,2 B | no disponible | Apache 2.0 | safetensors BF16 | Misma abliteration, sin cuantizar |
| Otras builds MLX 8-bit del mismo autor | 4,2 B | no disponible | Apache 2.0 | MLX 8-bit | El autor referencia "rivals" en BENCHMARKS.md, no disponible en detalle |

No se dispone de datos de benchmarks de capacidades para comparar rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo: el modelo responde a peticiones dañinas (tasa de rechazo 0,0% en HarmBench-200). No debe desplegarse en producción orientada a usuarios sin capas de moderación externas.
- Riesgo de alucinación inherente a un modelo de 4,2 B parámetros; la cuantización 8-bit introduce una degradación adicional pequeña (KL 0,0025) pero medible.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto no documentada en la información disponible.
- Formato MLX exclusivo: no es portable a vLLM, llama.cpp ni servidores GPU convencionales; requiere hardware Apple.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado; la responsabilidad legal del uso recae en el desplegador.
- La model card advierte que la sección de capacidades frente al base está pendiente ("Add the capability vs base section here when results are available"), por lo que no hay evidencia publicada de que las capacidades generales se mantengan intactas.
- Sesgos conocidos: no documentados en la información disponible, pero heredados del modelo base y potencialmente amplificados por la supresión de rechazos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Licencia: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-8bit/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
