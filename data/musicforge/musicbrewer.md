# MusicForge/MusicBrewer

## Resumen

MusicBrewer es un repositorio espejo de pesos de modelos publicado por MusicForge para dar servicio a las aplicaciones Android e iOS de generacion musical de la marca. No se trata de un modelo unico entrenado por MusicForge, sino de un paquete heterogeneo de artefactos que la app descarga en tiempo de ejecucion, con un total de 662.884.352 parametros declarados en los metadatos del Hub y un repo de 64,3 GB.

El repositorio concentra varias familias: los checkpoints ACE-Step 1.5 en formato GGUF para generacion de audio (un DiT en tres variantes y un LM auxiliar), los paquetes Geode de YuE2 para NPU de telefono, los modelos de letras basados en Qwen3.5-4B y Gemma 4 E2B, un modelo Stable Diffusion 1.5 precompilado en QNN para portadas, el runtime NPU de Qualcomm y los activos MLX de YuE2 para iOS. Todo ello orquestado por logica de fallback hacia repositorios upstream como Serveurperso/ACE-Step-1.5-GGUF, Maximilian228/Geode-YuE2 y Qualcomm AI Hub.

Su relevancia es practica: es la fuente que garantiza la disponibilidad de artefactos para aplicaciones moviles en produccion, incluido un pack de letras Gemma 4 E2B servido exclusivamente desde este espejo y un zip SD 1.5 QNN `w8a16` para Snapdragon 8 Elite Gen 5 en Galaxy. El pipeline, los idiomas y la licencia no estan declarados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiple: DiT de audio (ACE-Step 1.5), LM de texto (0.6B y 1.7B), text encoder Qwen3-Embedding-0.6B, VAE de audio, YuE2 AR/NAR en packs Geode, Stable Diffusion 1.5 QNN ONNX |
| Parametros totales | 662.884.352 segun metadatos del Hub; componentes individuales de hasta 1.7B (LM ACE-Step) y 4B (Qwen3.5-4B, pack de letras) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (DiT, LM y text encoder), BF16 (VAE), Geode Q4I, Q4 y Q8 binarios (YuE2/letras), F16 (YuE2), MLX int4-mixed-head, int4-head y qint8-all-head (iOS), QNN ONNX w8a16 (SD 1.5) |
| Idiomas soportados | No disponible |
| Licencia | No disponible a nivel de repo; el autor indica que los pesos mantienen las licencias de sus repositorios fuente |
| Formato de pesos | GGUF, safetensors, ONNX, binarios Geode, MLX, ZIP con runtime QNN |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio. Se compone de checkpoints de terceros empaquetados para inferencia en movil. Por un lado, ACE-Step 1.5 en GGUF Q8_0 con tres variantes del DiT: turbo en 8 pasos (2.549.528.000 bytes), XL turbo en 8 pasos (5.305.828.736 bytes) y SFT en 50 pasos (2.549.527.936 bytes), acompanados de un LM de 1.7B y otro de 0.6B; el text encoder es Qwen3-Embedding-0.6B y el VAE de audio se distribuye en BF16.

Por otro, el pack Geode-YuE2 para NPU de telefono consta de siete ficheros (configuracion `geode.json` de 165.421 bytes, tokenizador de 3.099.653 bytes, embeddings de 756.547.584 bytes, AR q8 de 1.899.778.048 bytes, AR f16 de 2.819.145.728 bytes, NAR f16 de 2.929.803.520 bytes y VAE de 265.424.384 bytes). Los modelos de letras se reparten en packs Geode Q4I: Qwen3.5-4B (5 ficheros base, 3.123.705.923 bytes) y Gemma 4 E2B (2.663.807.027 bytes, repackeado del GGUF Q8_K_P de la comunidad), ambos con add-on opcional de rechazos (`refusal.gguf`/`refusal.json`). No se detallan datos de entrenamiento, composicion del dataset ni metodos de alineacion.

## Capacidades

- Generacion de audio musical mediante ACE-Step 1.5, con modos de 8 pasos (turbo) y 50 pasos (SFT).
- Soporte de generacion de letras asociado a los packs Qwen3.5-4B y Gemma 4 E2B.
- Inferencia en NPU de telefono via runtime Geode (libgeode_npu.so y skeletons Hexagon v79/v81).
- Generacion de portadas con Stable Diffusion 1.5 compilado en QNN ONNX (`w8a16`) para Snapdragon 8 Elite Gen 5.
- Inferencia en iOS con activos MLX de YuE2 en tres cuantizaciones y VAE propio; incluye SheetSage2 en MLX FP16.
- Restriccion opcional de rechazos en los modelos de letras mediante ficheros `refusal`.
- Integracion mediante endpoints compatibles (tag `endpoints_compatible`).
- Soporte de audio y texto como modalidades; vision y tool calling no estan documentados.

## Casos de uso

- Generacion de canciones en la aplicacion movil: la app descarga los GGUF de ACE-Step 1.5 y ejecuta el DiT de 8 pasos para producir audio sin servidor, con fallback a repositorios upstream si la descarga falla.
- Sintetizacion musical de calidad en dispositivos de gama alta: la variante XL Turbo (5,3 GB en Q8_0) permite priorizar calidad cuando el almacenamiento lo permite.
- Canciones en 50 pasos para mayor fidelidad: el checkpoint SFT esta pensado para escenarios donde prima la calidad sobre la latencia.
- Inferencia acelerada en moviles Android: los packs Geode-YuE2 se ejecutan sobre la NPU via Hexagon (v79/v81) con skeletons FastRPC/CDSP.
- Generacion de letras en local: los packs Qwen3.5-4B y Gemma 4 E2B permiten redactar letras en el dispositivo, con add-on opcional para reducir rechazos.
- Portadas generadas en telefono: el zip SD 1.5 QNN `w8a16` precompilado para Snapdragon 8 Elite Gen 5 se usa para ilustrar canciones.
- Aplicaciones iOS con MLX: los packs YuE2 `int4-mixed-head`, `int4-head` y `qint8-all-head` permiten elegir el equilibrio memoria/calidad en iPhone.
- Verificacion de integridad en produccion: el fichero `SHA256SUMS` (49 entradas) permite validar cada artefacto antes de cargarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de calidad de audio; solo se documentan tamanos de ficheros y checksums.

## Requisitos de hardware

- ACE-Step DiT turbo Q8_0: unos 2,55 GB de pesos; XL Turbo unos 5,31 GB; SFT unos 2,55 GB.
- LM auxiliar ACE-Step: 1,98 GB (1.7B Q8_0) o 0,71 GB (0.6B Q8_0).
- Text encoder Qwen3-Embedding-0.6B Q8_0: 0,78 GB; VAE BF16: 0,34 GB.
- Pack Geode-YuE2 Android: alrededor de 8,77 GB de ficheros, pensado para NPU Hexagon de Qualcomm en lugar de GPU.
- Packs de letras: Qwen3.5-4B en Geode Q4I ~3,12 GB; Gemma 4 E2B ~2,66 GB; ambos aptos para movil.
- SD 1.5 QNN: 712.450.980 bytes (ZIP), precompilado para Snapdragon 8 Elite Gen 5 en Galaxy.
- Distribucion iOS: packs MLX YuE2 en int4 e int8, orientados a Apple Silicon.
- Despliegues: es inferencia ONNX/GGUF/MLX/QNN de terceros; el repo no documenta soporte de vLLM, llama.cpp, Ollama ni TGI aunque los GGUF son compatibles con runtimes GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MusicForge/MusicBrewer | 662.884.352 (metadatos Hub; componentes de hasta 4B) | No disponible | No disponible | Publico en Hugging Face, 2243 descargas |
| Serveurperso/ACE-Step-1.5-GGUF | No disponible | No disponible | Mantiene licencia upstream | Upstream de ACE-Step; el repo solo lo espeja |
| Maximilian228/Geode-YuE2 | No disponible | No disponible | Mantiene licencia upstream | Upstream de los packs YuE2 Android |
| Maximilian228/Geode-Qwen3.5-4B-Agentic-Coder | No disponible | No disponible | Mantiene licencia upstream | Upstream de los packs de letras Qwen3.5-4B |
| Qualcomm AI Hub Stable Diffusion 1.5 (v0.69.0) | No disponible | No disponible | Requiere revisar Qualcomm AI Hub | Publico en S3 de Qualcomm |

## Limitaciones y advertencias

- Es un espejo, no un modelo original: las licencias de uso comercial dependen de cada upstream (ACE-Step, YuE2, Qwen3.5, Gemma, SD 1.5, Qualcomm) y no estan resumidas en el Hub.
- La licencia, los idiomas, el pipeline y la longitud de contexto no estan declarados en el Hub; no se puede asumir uso comercial libre.
- Los 662.884.352 parametros de metadatos no representan el total del repo: los ficheros suman decenas de GB y algunos componentes superan los 4B.
- El numero de descargas (2243) y los likes (0) indican un uso inicial; no hay evaluaciones de calidad ni comparaciones publicadas.
- Algunos artefactos solo se sirven desde este espejo (Gemma 4 E2B de letras), por lo que la dependencia de este repositorio es critica si no hay fallback equivalente.
- El SD 1.5 QNN esta precompilado para Snapdragon 8 Elite Gen 5; otros chipsets pueden no ejecutarlo correctamente.
- Los ficheros opcionales `refusal.gguf`/`refusal.json` no se cargan para Gemma 4 E2B, segun la model card, lo que reduce la restriccion de rechazos en ese pack.
- Los packs Geode-YuE2 requieren el runtime NPU de Qualcomm (`libgeode_npu.so` y skeletons) para funcionar; sin NPU no hay inferencia movil equivalente.
- Las capacidades de agentes, tool calling, vision y multi-turno no estan documentadas y no deben asumirse.

## Enlaces

- Hugging Face: https://huggingface.co/MusicForge/MusicBrewer
- Upstream ACE-Step 1.5 GGUF: https://huggingface.co/Serveurperso/ACE-Step-1.5-GGUF
- Failsafe alternativo ACE-Step: https://huggingface.co/IVAdev/ace-step-1.5-gguf
- Failsafe packs YuE2: https://huggingface.co/Maximilian228/Geode-YuE2
- Failsafe packs de letras Qwen3.5-4B: https://huggingface.co/Maximilian228/Geode-Qwen3.5-4B-Agentic-Coder
- Qualcomm AI Hub (SD 1.5 PRECOMPILED_QNN_ONNX): no disponible (URL no incluida en la model card)
