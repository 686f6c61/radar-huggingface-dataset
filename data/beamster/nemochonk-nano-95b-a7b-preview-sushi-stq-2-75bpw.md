# beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-2.75bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-2.75bpw es una cuantizacion del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un transformer MoE de Mistral AI con vision integrada (torre Pixtral), publicado por el usuario beamster en formato Sushi STQ. Emplea una asignacion de tasas mixtas entre 2,25 y 3,5 bits por peso (media de 2,75 bpw) sobre los expertos enrutados y precisiones mas altas (FAST6-G1 a 6,125 bpw, FAST8 a 8,125 bpw) en el tronco, embeddings, cabeza de salida y torre de vision, con un total de 34,73 GiB (37,29 GB) en disco.

Su relevancia radica en que comprime un modelo MoE de 95B parametros totales y 7B activos hasta un tamano que cabe en Macs de 48 GB de RAM unificada, con inferencia 100% residente en memoria, manteniendo una divergencia KL media de 0,030175 frente al modelo sin cuantizar. Incluye ademas una cabeza MTP de decodificacion especulativa y soporte de contexto de hasta 1.048.576 tokens con cache KV en FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (torre Pixtral de 30 capas) y cabeza MTP especulativa |
| Parametros totales | 95B (segun el nombre del modelo base) |
| Parametros activos | 7B (top-10 de 512 expertos en 28 capas MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (cache KV DSA en FP8 + indexador FP8; 5.280 B/token, 6.436 B/token con MTP) |
| Tipos de cuantizacion | Sushi STQ 2,75 bpw mixto (PAIR1 full grid: 2,25 / 2,5 / 3,0 / 3,5 bpw en expertos; FAST6-G1 6,125 bpw en tronco, lm_head y embeddings; FAST8 8,125 bpw en torre de vision; routers, indexadores DSA, normas y convoluciones en BF16/F32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Sushi STQ (motor de inferencia nativo para Apple Silicon); tamano total en disco 34,73 GiB (37,29 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Mistral AI con 28 capas MoE de 512 expertos cada una, activando los 10 mejores por token (top-10), lo que da 95B parametros totales y 7B activos. Incorpora atencion dispersa DSA con indexadores, proyecciones compartidas y latentes, activacion SquaredReLU (propia de Mistral 5) y una torre de vision Pixtral de 30 capas con 213 capas lineales. Ademas cuenta con una cabeza MTP para decodificacion especulativa.

La cuantizacion se realizo con el motor sushi (de beamivalice) mediante un plan de asignacion de tasas mixtas MCKP basado en Fisher robusto, con bonus de 0,5 en w1 por la sensibilidad de SquaredReLU, y Hessianos de rango completo calculados en GPU Metal. Se aplico un ajuste end-to-end de divergencia KL con `bento tune --eigen-swa` durante una epoca sobre 1M tokens de calibracion (lr 5e-5, spectral tail-EMA en el 25% final de pasos), lo que redujo el `worst_kld` de 1,216 a 0,986 y mejoro el KLD de 8 categorias respecto a la version previa al ajuste (0,03031) y a AdamW estandar (0,03052). La asignacion de tasas reparte el 18,0% de los expertos a 2,25 bpw, el 38,4% a 2,50 bpw, el 23,4% a 3,00 bpw, el 16,7% a 3,50 bpw y el 3,4% son expertos muertos o a cero.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think en el modelo base).
- Capacidad multimodal image-text-to-text mediante la torre de vision Pixtral de 30 capas.
- Generacion de codigo, matematicas y tareas STEM.
- Soporte multilingue (categorias de evaluacion multilingual y wikitext).
- Cabeza MTP de decodificacion especulativa para acelerar la generacion.
- Ventana de contexto de hasta 1.048.576 tokens con cache KV e indexador en FP8.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac de 48 GB: el modelo cabe 100% residente en memoria unificada (34,9 GiB RSS con vision y MTP activos, o ~33,7 GB con `--no-vision`), lo que permite ejecutar un MoE de 95B en hardware de escritorio Apple Silicon sin GPU dedicada.
- Analisis de documentos largos: con contexto de hasta 1M tokens y un coste de 5.280 B/token en cache KV, es adecuado para resumir o consultar libros completos, expedientes o bases de codigo extensas en una sola pasada.
- Razonamiento y matematicas asistidas: la categoria `math` obtiene el mejor KLD (0,01794) y 97,46% de acuerdo top-1 frente al modelo sin cuantizar, por lo que es apta para resolucion de problemas numericos y tutorizacion tecnica.
- Generacion de codigo: la categoria `code` mantiene 0,02668 de KLD y 94,92% de top-1, util para autocompletado, refactorizacion y explicacion de fragmentos en entornos de desarrollo locales.
- Procesamiento de imagenes con texto: la torre Pixtral permite describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en flujos de documentacion tecnica.
- Traduccion y tareas multilingues: la categoria `multilingual` presenta 0,02003 de KLD y 94,53% de top-1, adecuada para traduccion y clasificacion de contenido en varios idiomas.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP incluida acelera la generacion en tareas iterativas de razonamiento y llamadas a herramientas, aunque el soporte de tool calling no esta documentado en la ficha.

## Benchmarks y rendimiento

Evaluacion de calidad (`8cat 16×256`) frente al modelo sin cuantizar mistralai/NemoChonk-Nano-95B-A7B-Preview, sobre 16 prompts y 4.096 posiciones:

| Metrica | Valor |
|---|---|
| KLD medio (4.096 posiciones) | 0,030175 |
| Top-1 agreement | 93,60% |
| NLL | 0,298639 |
| Cosine | 0,991526 |
| Worst KLD | 0,985794 |
| KLD en posiciones confiadas (3.969/4.096) | 0,027152 (top-1 94,18%, NLL 0,272241) |
| KLD frente a STQ-2bpw (0,07986) | 2,65× menor |

| Categoria | KLD medio | Top-1 agreement |
|---|---:|---:|
| math | 0,01794 | 97,46% |
| multilingual | 0,02003 | 94,53% |
| code | 0,02668 | 94,92% |
| wikitext | 0,02860 | 92,77% |
| design | 0,03096 | 92,38% |
| stem | 0,03885 | 94,34% |
| reasoning | 0,03912 | 93,75% |
| story | 0,03921 | 88,67% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 34,73 GiB (37,29 GB) en disco; huella residente medida de 34,9 GiB RSS con vision y MTP activos y contexto de 16k (35.497 MB wired; factura estatica de 35,4 GB: 6,2 GB de pesos estaticos + 28,7 GB de cache de expertos + 0,5 GB de warmup/contexto). Con `--no-vision`: ~33,7 GB estaticos.
- Coste de contexto: 128k anade 805 MiB con MTP (660 MiB sin MTP); 256k anade 1,57 GiB (1,29 GiB sin MTP).
- Mac de 64 GB o mas: 100% residente sin ajustes (o variante `nemochonk-nano:lossless` a 49,05 GiB).
- Mac de 48 GB: 100% residente recomendado con `sudo sysctl iogpu.wired_limit_mb=40960` (~13 GiB de margen para el SO), o con macOS estandar usando `--no-vision` o streaming automatico desde SSD.
- Mac de 36 GB: streaming automatico de expertos desde SSD, o variante `nemochonk-nano:2bpw` residente.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas; el modelo requiere Apple Silicon con macOS 26.2 o posterior y el motor sushi v1.11.1+.
- Despliegue: motor sushi (`sushi pull nemochonk-nano:2.75bpw`); no disponible para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / KLD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-2.75bpw | 95B totales / 7B activos | 1.048.576 | KLD 0,030175 | Apache 2.0 | Sushi (Apple Silicon) |
| NemoChonk-Nano-95B-A7B-Preview (sin cuantizar) | 95B totales / 7B activos | No disponible | Referencia | Apache 2.0 | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-2bpw | 95B totales / 7B activos | No disponible | KLD 0,07986 | Apache 2.0 | Sushi (Apple Silicon) |
| NemoChonk-Nano-95B-A7B-Preview `lossless` | 95B totales / 7B activos | No disponible | No disponible (49,05 GiB) | Apache 2.0 | Sushi (Apple Silicon) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base de Mistral AI.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; la cuantizacion a 2,75 bpw introduce divergencia adicional (KLD 0,030175, top-1 93,60%), especialmente en las categorias `story` (88,67% top-1) y `reasoning` (0,03912 KLD).
- La cuantizacion mixta con expertos a 2,25 bpw puede degradar tareas sensibles a precision; el 3,4% de expertos esta muerto o a cero.
- Restriccion de plataforma: solo funciona en Apple Silicon con macOS 26.2 o posterior y el motor sushi v1.11.1+; no hay soporte para CUDA, vLLM, llama.cpp ni Ollama.
- En Macs de 48 GB con macOS estandar el modelo no cabe 100% residente con vision activa; requiere ajuste de `iogpu.wired_limit_mb` o desactivar vision.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base y de las dependencias (sushi, mlx-serve).
- El modelo tiene 0 descargas y 0 likes en Hugging Face y fue creado el 2026-12-21; es una publicacion reciente sin validacion comunitaria.
- Idiomas soportados no documentados; el rendimiento fuera de los idiomas del modelo base no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-2.75bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor sushi: https://github.com/beamivalice/sushi
- Documentacion de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve: https://github.com/ddalcu/mlx-serve
