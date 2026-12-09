# Atlas3D/Qwen4-35B-A3B-GGUF

## Resumen

Atlas3D/Qwen4-35B-A3B-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Atlas3D. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.896.231.808 parametros totales, 40 capas, 256 expertos enrutados por capa y 8 activos por token. Incluye ademas una tabla de embeddings por capa (PLE, per-layer embedding) de 20.5B parametros que el autor distribuye como archivos independientes para cargar en RAM de CPU.

La relevancia de esta publicacion es que ofrece cuantizaciones "zero-cleaved" calibradas por activacion, con un minimo estricto de 3 bits para el suelo MoE (evitando el cliff de fase INT2), protegiendo en alta precision la atencion, las gated delta-net (GDN), los expertos compartidos, los routers y las proyecciones de salida. El autor afirma haber verificado cada archivo en GPU real para perplejidad, recall factual, codigo Python ejecutable, cumplimiento de JSON y recuperacion needle en contexto largo.

El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales. La licencia es Apache-2.0 y el repositorio ocupa 116.8 GB. La fecha de creacion es el 4 de diciembre de 2026 y la ultima actualizacion el 8 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con gated delta-net (GDN) y tabla PLE por capa |
| Parametros totales | 35.896.231.808 (35.9B) |
| Parametros activos | 8 expertos de 256 por token; tamano activo no disponible con exactitud |
| Longitud de contexto | 32.768 tokens (ejemplo de llama-server); 49.152 tokens en ejemplo atlas-ingine; maximo no confirmado |
| Tipos de cuantizacion | Atlas-Q4_K_M, Atlas-IQ4_XS, Atlas-Q3_K_M, Atlas-IQ3_M; PLE en IQ4_NL y Q8_0; FP8 nativo en atlas-ingine |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base; el repo es GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de 40 capas con 256 expertos enrutados por capa y 8 activos por token, lo que da un ratio de activacion bajo (3.125% de expertos por token). Incorpora gated delta-net (GDN), un mecanismo de atencion lineal con estado recurrente, y una tabla de embeddings por capa (PLE) de 20.5B parametros que en esta publicacion se separa en archivos independientes para cargar en RAM de CPU (0 B de VRAM en GPU). El pipeline declarado es image-text-to-text, por lo que el modelo base tiene capacidad multimodal.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada. El autor de la cuantizacion indica que la conversion se hizo directamente desde el checkpoint BF16 sin perdidas usando llama.cpp fijado en el commit c3e91d61a2, con calibracion por activacion (imatrix) y verificacion en GPU de cada archivo. La innovacion tecnica destacable de esta publicacion es la separacion de la tabla PLE en archivos intercambiables (swap-in) que se cargan en RAM de CPU, permitiendo que el trunk del modelo quepa en VRAM de GPU de consumo.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Generacion de codigo: el autor verifica "executable Python coding" en cada cuantizacion.
- Cumplimiento estricto de JSON (raw JSON compliance), util para tool calling y salidas estructuradas.
- Recuperacion en contexto largo (long-context needle retrieval) verificado por el autor.
- Capacidades multimodales imagen-texto (pipeline image-text-to-text).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion, aunque el cumplimiento JSON lo sugiere.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Despliegue en GPU de consumo de 24 GB (RTX 3090, RTX 4090): usar Atlas-Q4_K_M como trunk residente en VRAM y PLE-Q8_0 o PLE-IQ4_NL en RAM de CPU, con contexto de 32K. Adecuado para asistentes locales de codigo y conversacion.
- Despliegue en GPU de 16 GB (RTX 4060 Ti 16G, RTX 5070 Ti): usar Atlas-IQ4_XS o Atlas-Q3_K_M con PLE-IQ4_NL para residencia casi total en VRAM.
- Despliegue en GPU de 12 GB (RTX 3060 12G, RTX 4070): usar Atlas-IQ3_M con offload de expertos MoE superiores a CPU (`-ot`), manteniendo los 256 expertos vivos y un pico de VRAM inferior a 12 GiB.
- Despliegue en GPU de 8 GB (RTX 4060 Laptop): usar Atlas-IQ3_M con offload mas agresivo o FP8 nativo con atlas-ingine y mmap sobre NVMe; el autor lo marca como estimado, no medido en vivo.
- Generacion de codigo en pipelines locales: el modelo soporta salida JSON estricta y codigo Python ejecutable verificado, lo que permite integrarlo en flujos de validacion automatizada sin depender de la nube.
- Recuperacion aumentada (RAG) con contexto largo: la ventana de 32K y la recuperacion needle verificada permiten ingerir documentos extensos en local.
- Procesamiento multimodal imagen-texto en local: util para descripcion de imagenes, OCR asistido o QA sobre capturas, en entornos con requisitos de privacidad.
- Inferencia con atlas-ingine en FP8 completo (56.03 GiB) con 1.80 GiB de RSS de host y atencion query-sparse (QSA) en GPU de 8, 12 o 24 GB, con recibos criptograficos Verified Ledger.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor menciona verificacion en GPU de perplejidad, recall factual, codigo Python ejecutable, cumplimiento JSON y recuperacion needle, pero no proporciona cifras.

## Requisitos de hardware

- VRAM estimada para inferencia (segun el autor):
  - 24 GB: Atlas-Q4_K_M (flagship) o Atlas-IQ4_XS; PLE en RAM de CPU.
  - 16 GB: Atlas-IQ4_XS o Atlas-Q3_K_M; PLE en RAM de CPU.
  - 12 GB: Atlas-IQ3_M o Atlas-Q3_K_M con offload de expertos superiores a CPU; verificado <= 12 GB.
  - 8 GB: Atlas-IQ3_M con offload ampliado (estimado <= 7.5 GiB, no medido en vivo) o FP8 nativo con atlas-ingine.
- GPU recomendadas: RTX 3090, RTX 4090 (24 GB); RTX 4060 Ti 16G, RTX 5070 Ti (16 GB); RTX 3060 12G, RTX 4070 (12 GB); RTX 4060 Laptop 8G (8 GB). Arquitecturas verificadas: sm_86 y sm_89 en Linux y WSL2.
- Cabe en GPU de consumo: si, con la combinacion de trunk cuantizado y PLE en RAM de CPU.
- RAM de host: 16-32 GB para PLE-IQ4_NL (10.73 GiB); 32-64+ GB para PLE-Q8_0 (20.27 GiB).
- Opciones de despliegue:
  - llama.cpp (rama master con soporte nativo qwen4exp y `--ple`).
  - Strata (builds de Niko1221 compatibles con Qwen4-35B-A3B).
  - atlas-ingine (Stage-2A, FP8 completo con QSA y Verified Ledger).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Atlas3D/Qwen4-35B-A3B-GGUF | 35.9B totales (MoE, 8/256 activos) | 32K-49K (segun config) | Apache-2.0 | GGUF en HF, 116.8 GB |
| Qwen/Qwen4-35B-A3B (base) | 35.9B totales | no disponible | Apache-2.0 | safetensors en HF |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3-4 bits puede degradar la calidad respecto al checkpoint BF16 original, especialmente en tareas de razonamiento complejo o matematicas.
- El autor mantiene un suelo estricto de 3 bits para evitar el cliff INT2, pero no publica cifras de perplejidad que permitan cuantificar la perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- Idiomas soportados no disponibles; no se puede garantizar calidad en castellano.
- El soporte de tool calling y agentes no esta confirmado explicitamente en la model card.
- La compatibilidad con llama.cpp requiere builds recientes con soporte `qwen4exp` y `--ple`; versiones antiguas no cargaran el modelo.
- En WSL2, el autor advierte de no almacenar los modelos en el montaje 9P de Windows (`C:`), sino en `~/models/...` sobre ext4.
- El despliegue en 8 GB esta marcado como estimado y no medido en vivo por el autor.
- Los builds nativos de Windows MSVC CUDA de atlas-ingine no fueron probados; solo Linux y WSL2 estan verificados.
- La fecha de creacion (diciembre de 2026) y la existencia de Qwen4-35B-A3B deben verificarse contra el repositorio oficial de Qwen antes de usarlo en produccion.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (upstream): https://github.com/ggml-org/llama.cpp
- Strata (Niko1221): https://github.com/Niko1221/Strata (referencia citada en la model card; no verificada)
- atlas-ingine: no disponible como enlace directo en la informacion proporcionada
