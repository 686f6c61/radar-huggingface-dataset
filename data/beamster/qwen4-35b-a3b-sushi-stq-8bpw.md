# beamster/Qwen4-35B-A3B-Sushi-STQ-8bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-8bpw es una cuantizacion de 8 bits por peso (8 bpw) del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La cuantizacion la publica el usuario beamster y esta especificamente disenada para el runtime Sushi sobre Apple Silicon (chips de la serie M de Apple), empleando el formato propietario STQ (Sushi Trellis Quantization) con trellis de 8.0 bpw y escalas de salida basadas en informacion de Fisher.

El modelo base cuenta con 39.231.860.115 parametros totales segun los pesos en safetensors, de los cuales solo una fraccion se activa por token al tratarse de una arquitectura MoE (la nomenclatura A3B sugiere aproximadamente 3.000 millones de parametros activos). La cuantizacion preserva la torre de vision y los routers en BF16/F32 sin cuantizar, y mantiene una tabla N-gram PLE de 38,15 GiB exclusivamente en SSD mediante mapeo de memoria, lo que permite ejecutar el modelo en Macs de 128 GB con contexto completo de 1.048.576 tokens.

Su relevancia radica en que demuestra que es posible ejecutar un modelo MoE de casi 40.000 millones de parametros con contexto de un millon de tokens en hardware de consumo Apple Silicon, manteniendo una fidelidad cercana a BF16 (KLD medio de 0,019-0,027 frente a la referencia BF16, con un suelo de ruido de aproximadamente 0,024 KLD).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion GDN, capa MTP y torre de vision |
| Parametros totales | 39.231.860.115 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3.000 millones, sin confirmacion oficial) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | STQ 8.0 bpw (trellis `SPEC1-w16`), 8-bit affine (group_size 64/128), BF16/F32 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 94 shards |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa. Incorpora atencion GDN (Gated Delta Network, un mecanismo de atencion lineal), una capa MTP (Multi-Token Prediction) para decodificacion especulativa y una torre de vision para entrada multimodal. La cuantizacion STQ emplea trellis de 8.0 bpw con escalas de salida Fisher (`svh`) y LDLQ rotado sobre los expertos enrutados y el tronco denso, mientras que la capa MTP usa `PAIR1` `K4.0` y los embeddings, puertas GDN, proyecciones PLE y MTP denso se cuantizan en 8-bit affine. La torre de vision y los routers/normas se mantienen en BF16/F32.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, fases de RLHF/DPO) en la informacion proporcionada. La innovacion tecnica destacable de esta publicacion es el esquema de cuantizacion STQ con trellis de 8 bpw, que segun el autor alcanza una fidelidad cercana a BF16 (en el suelo de ruido de 1 ULP) y la gestion de la tabla N-gram PLE de 38,15 GiB en SSD mediante mmap y pread fragmentado, sin ocupar RAM de GPU.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal: incluye torre de vision preservada en BF16, lo que permite entrada de imagenes.
- Decodificacion especulativa: la capa MTP cuantizada (`mtp_quant`) acelera la inferencia mediante prediccion multi-token.
- Contexto largo: soporta hasta 1.048.576 tokens con `kv-quant=8`.
- Capacidades de codigo y matematicas: presumibles del modelo base, sin datos especificos en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en local: con 1M tokens de contexto y 53,68 GiB de factura total en GPU, permite procesar libros completos, expedientes o bases de codigo en una Mac de 128 GB sin servicios en la nube.
- Asistente de codigo en Apple Silicon: el modelo puede integrarse en editores o terminales mediante el runtime Sushi/MLX, aprovechando la capa MTP para reducir latencia en generacion de codigo.
- Procesamiento de imagenes y documentos escaneados: la torre de vision en BF16 permite tareas de OCR, descripcion de imagenes y extraccion de informacion de capturas o PDF renderizados.
- Investigacion y prototipado sin GPU dedicada: sirve para experimentar con un MoE de ~39B en hardware de consumo, evaluando tecnicas de cuantizacion y decodificacion especulativa.
- Resumen y extraccion de informacion en corpus largos: el contexto de 1M tokens y la tabla N-gram PLE en SSD permiten resumir o consultar grandes volumenes de texto manteniendo coherencia entre secciones.
- Despliegue de agentes locales con privacidad: al ejecutarse integramente en el dispositivo, es adecuado para flujos de trabajo con datos sensibles que no pueden salir del equipo.
- Evaluacion comparativa de cuantizaciones: los fixtures KLD incluidos (`8cat`, `code8-prose8`) permiten reproducir mediciones de calidad frente a BF16 para validar la cuantizacion en distintos dominios.

## Benchmarks y rendimiento

| Metrica | Fixture | Valor |
|---|---|---|
| KLD medio (hasta EOS) | `8cat` (16x512) | 0,026849 |
| Top-1 (hasta EOS) | `8cat` (16x512) | 95,49% |
| KLD medio (8.192 tokens) | `8cat` (16x512) | 0,029793 |
| Similitud coseno | `8cat` (16x512) | 0,9926 |
| KLD medio (hasta EOS) | `code8-prose8` (16x512) | 0,019357 |
| Top-1 (hasta EOS) | `code8-prose8` (16x512) | 95,98% |
| KLD medio (8.192 tokens) | `code8-prose8` (16x512) | 0,019733 |
| Similitud coseno | `code8-prose8` (16x512) | 0,9926 |

Referencia: el suelo de ruido caotico de 1 ULP en BF16 para Qwen4-35B-A3B es de aproximadamente 0,024 KLD (~93,9% top-1). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM (GPU unificada en Apple Silicon): 33,86 GiB de pesos residentes en GPU; 36,75 GiB incluyendo arenas y margenes; 53,68 GiB con contexto completo de 1M tokens, `kv-quant=8`, MTP y vision activados.
- Disco: 72,27 GiB en 94 shards safetensors (34,12 GiB de pesos del modelo + 38,15 GiB de shards N-gram PLE solo en SSD).
- GPU recomendadas: Macs con 128 GB de memoria unificada (deja 65,94 GiB de margen). No esta pensado para GPUs NVIDIA ni para Apple Silicon con menos memoria.
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta con 128 GB; no en GPUs dedicadas convencionales por el formato MLX y el requisito de memoria unificada.
- Opciones de despliegue: runtime Sushi (herramientas `sushi memory-bill` y `sushi kld compare`) sobre MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-8bpw | 39,23B totales (MoE) | 1.048.576 | STQ 8 bpw + 8-bit affine | Apache 2.0 | Hugging Face (MLX/Sushi) |
| Qwen4-35B-A3B (BF16) | 39,23B totales (MoE) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de ~35B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva del runtime Sushi y del formato MLX: no es compatible con ecosistemas como vLLM, llama.cpp u Ollama, lo que limita su despliegue a Apple Silicon.
- Requiere Macs con 128 GB de memoria unificada para contexto completo; con menos memoria habria que reducir contexto o desactivar componentes.
- La tabla N-gram PLE de 38,15 GiB reside en SSD y se accede por mmap/pread: el rendimiento dependera de la velocidad del almacenamiento y podria degradarse en discos lentos.
- La cuantizacion introduce una perdida de fidelidad medible (KLD de 0,019-0,027 frente a BF16), aunque el autor la situa en el suelo de ruido de 1 ULP.
- Las capacidades reales (idiomas, tool calling, sesgos, alucinacion) dependen del modelo base Qwen4-35B-A3B, del que no se aportan datos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes de terceros.
- El repositorio no registra descargas ni likes y fue creado en diciembre de 2026, por lo que carece de validacion comunitaria.
- No se han publicado resultados de benchmarks estandar ni evaluaciones de sesgo; para produccion se recomienda validar con los fixtures KLD incluidos y con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime Sushi: https://github.com/beamivalice/sushi
