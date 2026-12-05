# expedient-ai/CTRL-35B-A3B-XeBit3-Preview

## Resumen

CTRL-35B-A3B-XeBit3-Preview es una cuantización de 3 bits (aproximadamente 3,3 bits por peso) del modelo CTRL-35B-A3B, un mixture of experts derivado de Qwen4-35B-A3B mediante post-entrenamiento orientado a responder preguntas sobre historia documentada a partir de registros fechados. Lo publica el usuario expedient-ai y está empaquetado específicamente para GPUs Intel Arc Pro de arquitectura Xe2 (modelos B50, B60, B65 y B70) mediante el motor xe-serve de Sergio Barrientos y su formato XeBit, que aplica rotación de Hadamard con escalas de grupo 16 y des-empaquetado en registros.

El modelo base declara 35B de parámetros totales con 3B activos por token y una ventana de contexto de 1M de tokens, además de capacidades de visión y lenguaje. Esta revisión concreta es un preview de la época 1 (epoch 1) del checkpoint CTRL, conservado como referencia; la versión final se publicará por separado. Es relevante para quienes despliegan modelos grandes en hardware Intel Arc y necesitan una huella de memoria reducida sin salir del ecosistema de pesos safetensors.

La build incluye el decodificador XeBit, la cabeza MTP (multi-token prediction) para decodificación especulativa nativa y una cabeza draft, junto con una tabla n-gram PLE en INT8 de 20,8 GB. El repositorio ocupa 38,2 GB en total, aunque los pesos safetensors del modelo suman 5.343.028.387 parámetros almacenados según los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) tipo transformer con atención lineal y atención completa, hyper-connections y cabeza MTP; derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base); 5.343.028.387 parámetros almacenados en safetensors de esta build |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | XeBit3 (3 bits, ~3,3 bits por peso), rotación de Hadamard con escalas de grupo 16; variantes hermanas XeBit4 y XeBit3.6m; también existen GGUF, MLX 4-bit, MLX 8-bit y NPU Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (decodificador XeBit, cabeza MTP y cabeza draft) más tabla n-gram `ngram_int8_row128.bin` en INT8 |

## Arquitectura y entrenamiento

El modelo base es un mixture of experts con 35B de parámetros totales y 3B activos por token, construido sobre Qwen4-35B-A3B. Combina capas de atención lineal (30 capas con `in_proj_qkv`, `in_proj_z` y `out_proj`) con capas de atención completa (10 capas con `q/k/v/o_proj`), emplea hyper-connections y un experto compartido con proyecciones `gate/up/down_proj` en 40 capas. Incluye una cabeza MTP para decodificación especulativa y una cabeza draft, además de una tabla n-gram PLE que en el modelo base ocupa 20,8 GB en INT8.

El post-entrenamiento CTRL convierte el modelo en un asistente para preguntas sobre historia documentada a partir de registros fechados; los datos, método y resultados se detallan en la model card del modelo base. Esta build concreta no reentrena: parte del checkpoint XeBit3 publicado por Sergio Barrientos para Qwen4-35B-A3B y re-cuantiza 250 proyecciones densas (las de atención lineal, atención completa y experto compartido) a partir de los pesos CTRL, manteniendo el mismo ancho de bits, bloque Hadamard de 128 y semilla de signo 101. El resto de tensores (expertos enrutados, router, hyper-connections, cabeza MTP, cabeza draft y tabla n-gram) se copia byte a byte. Las 250 proyecciones re-cuantizadas usan la búsqueda de escalas propia del formato sin calibración, a diferencia de las originales de Sergio que se resolvieron con GPTQ sobre texto de calibración; el coste de esa diferencia no está medido.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1M tokens.
- Razonamiento y respuesta sobre historia documentada a partir de registros fechados (objetivo principal del post-entrenamiento CTRL).
- Capacidades de visión y lenguaje, según la model card del modelo base.
- Decodificación especulativa nativa mediante cabeza MTP (`--mtp-k`), que acelera la generación.
- Soporte de servidor compatible con la API de OpenAI a través de xe-serve (`serve --port 8000`).
- Ejecución multi-GPU con tensor parallelism (`--tp 2`).
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente histórico documental: responder preguntas sobre eventos fechados apoyándose en la ventana de 1M tokens para incorporar cronologías y fuentes extensas en el contexto y reducir respuestas sin respaldo.
- Despliegue en estaciones con GPU Intel Arc Pro: ejecutar un MoE de 35B en hardware Xe2 con la cuantización XeBit3, usando xe-serve como servidor compatible con OpenAI para integrarlo en aplicaciones existentes.
- Servicio conversacional multi-turno: atender conversaciones largas con contexto amplio y decodificación especulativa MTP para mejorar el throughput en dos Arc Pro B70 (referencia de 182,8 tok/s con MTP-1 en el modelo base).
- Investigación sobre cuantización extrema: evaluar el impacto de 3 bits por peso con rotación de Hadamard y escalas de grupo 16 comparando esta build con las variantes XeBit4, XeBit3.6m, GGUF y MLX del mismo modelo.
- Procesamiento de documentos largos con imagen: combinar las capacidades de visión y la ventana de 1M tokens para analizar archivos históricos escaneados y texto asociado en una sola pasada.
- Entornos con RAM limitada: desplegar en hosts de 8-16 GB de RAM usando `--ngram-residency auto` para transmitir la tabla n-gram desde NVMe, o sustituirla por la tabla de 4 bits de 9,5 GB de SergiioB.
- Base para ajuste fino o evaluación comparativa: partir de pesos safetensors con manifiesto SHA-256 por tensor para reproducibilidad en pipelines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta build. La model card cita, para el modelo base en el mismo motor y configuración, una divergencia KL en WikiText-2 de 0,1525 frente a BF16 y un throughput de 182,8 tok/s en dos Arc Pro B70 con MTP-1 (xe-serve v0.1.0). No se ha medido aún la velocidad ni la calidad en hardware Intel Arc para esta revisión concreta.

## Requisitos de hardware

- GPU objetivo: Intel Arc Pro B50, B60, B65 y B70 (arquitectura Xe2). No está pensado para GPUs NVIDIA ni AMD en este formato.
- Pesos del decodificador, cabeza MTP y cabeza draft: 17,4 GB en safetensors.
- Tabla n-gram PLE INT8: 20,8 GB; alternativa de 4 bits de 9,5 GB (`SergiioB/Qwen4-35B-A3B-PLE-Table`) mediante `--ngram-path`.
- RAM del host: 8-16 GB permite transmitir la tabla n-gram desde NVMe con `--ngram-residency auto`.
- Despliegue: motor xe-serve v0.3.1 o superior; servidor compatible con OpenAI; tensor parallelism con `--tp 2`.
- Throughput de referencia (modelo base, dos Arc Pro B70, MTP-1): 182,8 tok/s.
- No cabe en GPUs de consumo convencionales por el formato XeBit y la dependencia de xe-serve; no disponible para CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Hardware |
|---|---|---|---|---|---|---|
| CTRL-35B-A3B-XeBit3-Preview | 35B | 3B | 1M | XeBit3 (~3,3 bits) | Apache-2.0 | Intel Arc Xe2 |
| CTRL-35B-A3B-XeBit4-Preview | 35B | 3B | 1M | XeBit4 | Apache-2.0 | Intel Arc Xe2 |
| CTRL-35B-A3B-GGUF-Preview | 35B | 3B | 1M | GGUF (varias) | Apache-2.0 | CPU/GPU genérica |
| CTRL-35B-A3B-MLX-Preview | 35B | 3B | 1M | MLX 4-bit mix | Apache-2.0 | Apple Silicon |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M | BF16 y otras | Apache-2.0 | Genérica |

Las alternativas de la misma familia comparten arquitectura y contexto; difieren en formato de cuantización y hardware objetivo. No se dispone de datos de rendimiento comparativo entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Es un preview de la época 1 del checkpoint CTRL; la versión final lo sustituirá y este quedará como revisión etiquetada.
- Expedient no ha ejecutado aún esta build en hardware Intel: velocidad y calidad en Arc están pendientes de verificación.
- Las 250 proyecciones re-cuantizadas usan búsqueda de escalas sin calibración, a diferencia de las originales con GPTQ; el impacto en calidad no está medido.
- Riesgo de alucinación inherente a modelos de lenguaje, especialmente en dominios históricos donde la precisión factual es crítica.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Dependencia del motor xe-serve y del formato XeBit: no es portable a vLLM, llama.cpp, Ollama o TGI en su forma actual.
- Requiere hardware Intel Arc Xe2; no funciona en GPUs NVIDIA o AMD con este formato.
- La tabla n-gram de 20,8 GB exige gestión de memoria o streaming desde NVMe en hosts con poca RAM.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los checkpoints XeBit de terceros.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3-Preview
- Modelo base CTRL-35B-A3B (BF16): https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Variante GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF-Preview
- Variante MLX 4-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-Preview
- Variante MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit-Preview
- Variante NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU-Preview
- Variante XeBit4: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit4-Preview
- Variante XeBit3.6m: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3.6m-Preview
- Colección CTRL: https://huggingface.co/expedient-ai
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint XeBit3 de Sergio Barrientos: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3
- Tabla PLE 4-bit: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE-Table
- Motor xe-serve: https://github.com/SergiioB/xe-serve
- Código de empaquetado XeBit: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
