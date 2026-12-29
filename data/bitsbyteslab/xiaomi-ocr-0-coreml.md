# bitsbyteslab/Xiaomi-OCR-0-CoreML

## Resumen

Xiaomi-OCR-0-CoreML es una conversión a Core ML del modelo multimodal xiaomi-research/Xiaomi-OCR-0, orientada a OCR y análisis de documentos en dispositivos Apple con iOS 18 o superior. Lo publica el usuario bitsbyteslab y está pensado para ejecutarse en el Apple Neural Engine (ANE) y la GPU de chips Apple Silicon, no en servidores con GPUs NVIDIA.

El modelo base tiene 873 millones de parámetros y sigue la arquitectura Qwen3_5ForConditionalGeneration: un codificador de visión ViT de 12 capas con un fusionador espacial 2×2, acoplado a un decodificador de lenguaje de 24 capas híbridas (18 capas Gated DeltaNet y 6 capas de atención completa con GQA), con MRoPE 3D intercalado y un vocabulario de 248.320 tokens. La conversión empaqueta el modelo en varios submodelos Core ML (`mlprogram`) cuantizados en LUT6 y LUT8, con un paquete total de aproximadamente 933 MiB.

Es relevante porque demuestra que un VLM de OCR con arquitectura híbrida (atención lineal DeltaNet más atención completa) puede ejecutarse íntegramente en NPU de consumo, con un 98,9 % de residencia en ANE durante el prefill y del orden de 27-29 tok/s de decodificación, abriendo la puerta a aplicaciones de lectura de documentos sin conexión en iPhone, iPad y Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration: ViT de 12 capas con fusionador espacial 2×2 + decodificador híbrido de 24 capas (18 Gated DeltaNet + 6 atención completa GQA), MRoPE 3D intercalado |
| Parametros totales | 873M (pesos `mtp.*` de 20,45M eliminados en la conversión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (`max_seq=2048` en los tres chunks del LM) |
| Tipos de cuantizacion | LUT6 (`g=32`) y LUT8 (`g=32`) en los `.mlmodelc`; embeddings en INT8 simétrico (`block=32`, escala FP16); algunas capas concretas retenidas en FP16 (`v11.fc2`, `L0.in_proj_qkv`, `L12.in_proj_z`, `L23.{q,v,down}`) |
| Idiomas soportados | chino (`zh`) e inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`mlprogram`, directorios `.mlmodelc`) + `embed_tokens_q8_b32.safetensors` para los embeddings en el host |

## Arquitectura y entrenamiento

La conversión reproduce el grafo de Qwen3_5ForConditionalGeneration en cuatro piezas Core ML: un ViT con MultiFunction para dos resoluciones (`512×512` y `1024×896`) y fusión espacial 2×2; tres chunks del LM que cubren las capas L00-L07, L08-L15 y L16-L23, cada uno con dos funciones (`prefill(32)` y `decode(1)`); y una cabeza de salida dividida en 16 particiones de 15.520 entradas hasta completar el vocabulario de 248.320. El estado de cada chunk se gestiona con un único `MLState` (`kv_cache`), y el estado convolucional de DeltaNet (`conv_state [1, 1, 3, 6144]`) se alinea a 64 bytes para eliminar transposiciones y evitar fallbacks a CPU en RMSNorm, `in_proj_qkv` y la convolución depthwise de 4 taps. En prefill se usa inversión de matrices Block-Schur exacta en 4 niveles para las capas DeltaNet, y en decode se agrupa la consulta GQA con `M=8`.

El autor no documenta el entrenamiento del modelo base (datos, número de tokens, composición del dataset ni etapas de RLHF o DPO); esa información corresponde a la model card de xiaomi-research/Xiaomi-OCR-0, no incluida aquí. Las innovaciones descritas son de despliegue: numerics FP16 seguros frente a desbordamiento (silu, softplus y gelu compatibles con ANE, RMSNorm centrado vía `F.layer_norm` espejado, prescalado L2 ×8 en la `q` de DeltaNet), enrutamiento heterogéneo de cómputo (visión en `.cpuAndGPU`, LM y cabeza en `.cpuAndNeuralEngine`), deduplicación de pesos del 94,2 % en visión y del 99,8 % en los chunks del LM, y reducción a 45 operaciones en CPU en las 24 capas.

## Capacidades

- Generación de texto multimodal a partir de imagen: pipeline `image-text-to-text` con entrada de imagen RGB en `(512, 512)` o `(1024, 896)`.
- OCR y análisis de documentos: reconocimiento de texto, recibos, ecuaciones densas y documentos estructurados, según los casos verificados por el autor.
- Razonamiento multimodal de un solo paso y conversacional dentro de una ventana de 2048 tokens.
- Soporte multilingüe limitado a chino e inglés.
- Inferencia on-device con residencia mayoritaria en Apple Neural Engine (98,90 % en prefill y 98,56 % en decode).
- Cabeza de salida dividida en 16 particiones con logits en FP16 y argmax en FP32.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito con etiquetas think en la información disponible.

## Casos de uso

- Digitalización de recibos y facturas en iPhone o iPad: el modelo procesa una imagen de `512×512` con un TTFT de unos 1,01 s y 26,8 tok/s, suficiente para extraer campos clave en una app nativa sin conexión a servidores.
- Lectura de documentos densos con ecuaciones: a resolución `1024×896` codifica la página en 341 ms y mantiene un Top-1 del 100 % frente a PyTorch FP32 en el caso `dense-equations`, lo que lo hace apto para apuntes técnicos y PDFs escaneados.
- Escaneo de documentos largos por páginas: el contexto de 2048 tokens permite incluir instrucciones de formato más la salida estructurada de una página completa en una sola pasada.
- Asistente de accesibilidad con lectura en voz alta: la inferencia local en ANE evita enviar imágenes de documentos a la nube, cumpliendo requisitos de privacidad en apps de lectura para personas con discapacidad visual.
- Extracción de datos para formularios: integrado en una app Swift mediante `MLModel.load(contentsOf:configuration:)` y `MLPredictionOptions.outputBackings` con buffers ping-pong para handoff sin copia entre chunks.
- Procesamiento por lotes en Mac Apple Silicon: los scripts de Python con Core ML permiten procesar carpetas de imágenes a 26,8-28,8 tok/s por secuencia, útil para pipelines de archivado documental en local.
- Clasificación y verificación de recibos: el caso `receipt` con 64 tokens de salida obtiene un Top-1 del 98,4 % y un Top-3 del 100 %, adecuado para validación automática con revisión humana de los casos dudosos.

## Benchmarks y rendimiento

Datos verificados por el autor en macOS con Core ML (Python), comparados con PyTorch FP32:

| Componente / caso | Unidad de cómputo | Residencia | Latencia / rendimiento | Fidelidad vs PyTorch FP32 |
|---|---|---|---|---|
| Visión `v512x512` (N_tok=256) | `.cpuAndGPU` | Capacidad ANE 100 % | 73,2-73,9 ms | SNR 32,77 dB, cos 0,99974 |
| Visión `v1024x896` (N_tok=896) | `.cpuAndGPU` | Capacidad ANE 100 % | 341,0 ms | SNR 31,02 dB, cos 0,99961 |
| LM chunks 0-2 (prefill / decode) | `.cpuAndNeuralEngine` | 98,90 % / 98,56 % ANE | Prefill 278-662 tok/s; decode 26,8-28,8 tok/s | Auditoría Dual-Path: blk32=25,98 dB, rec=33,63 dB |
| LM Head (16 particiones LUT6) | `.cpuAndNeuralEngine` | 100,00 % ANE (16/16) | Incluido en decode | Logits FP16 completos, argmax FP32 |
| OCR E2E `qianziwen` (`512×512`, 23 tok) | GPU Vis + ANE LM | — | TTFT 1,07 s / 28,8 tok/s | KL 0,00432; Top-1 100,0 % (0/23) |
| OCR E2E `receipt` (`512×512`, 64 tok) | GPU Vis + ANE LM | — | TTFT 1,01 s / 26,8 tok/s | KL 0,00110; Top-1 98,4 %; Top-3 100 % |
| OCR E2E `dense-equations` (`1024×896`, 64 tok) | GPU Vis + ANE LM | — | TTFT 1,80 s / 28,6 tok/s | KL 0,00077; ΔPPL -0,26 %; Top-1 100,0 % (0/64) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Plataforma objetivo: dispositivos Apple con iOS 18 o superior y Core ML `mlprogram`; el rendimiento medido proviene de macOS sobre Apple Silicon.
- Tamaño de despliegue: paquete de 933 MiB comprimido desde 1,75 GB en BF16, repartido en visión (106 MiB), tres chunks de LM (122, 121 y 123 MiB), cabeza (183 MiB) y embeddings en host (258 MiB).
- Memoria residente: el LM usa `MLState` con `max_seq=2048`; no se indica la VRAM o memoria unificada total necesaria, por lo que este dato no está disponible.
- GPUs recomendadas: Apple Neural Engine y GPU de Apple Silicon (no aplica a A100, H100 ni RTX 4090, que no son plataformas soportadas por Core ML).
- Cabe en hardware de consumo: sí, en chips Apple Silicon con ANE; no se especifican modelos concretos (M1, M2, A17, M4) ni requisitos mínimos de RAM.
- Opciones de despliegue: Core ML en Swift (`MLModel.load(contentsOf:configuration:)`, `MLPredictionOptions.outputBackings` para handoff sin copia entre chunks, warm-up inicial para la compilación JIT del ANE) y scripts de Python con Core ML en macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: codificación de visión de 73,2-73,9 ms (`512×512`) y 341,0 ms (`1024×896`); TTFT extremo a extremo de 1,01-1,80 s; throughput de decodificación de 26,8-28,8 tok/s; prefill de 278-662 tok/s.
- Enrutamiento recomendado: visión en `.cpuAndGPU` y LM más cabeza en `.cpuAndNeuralEngine`, lo que según el autor mejora 2,43 veces la codificación de documentos (341 ms frente a 827 ms en `1024×896`) y sube 4,25 dB la SNR de visión (31,02 dB frente a 26,77 dB).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única referencia directa es el modelo original:

| Modelo | Plataforma | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bitsbyteslab/Xiaomi-OCR-0-CoreML | Core ML / Apple Neural Engine | 873M | 2048 | Apache-2.0 | Hugging Face (repo de 1,0 GB) |
| xiaomi-research/Xiaomi-OCR-0 | PyTorch (modelo base) | 873M (más 20,45M de pesos `mtp.*` eliminados en la conversión) | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Idiomas restringidos a chino e inglés; no hay soporte documentado de español ni de otras lenguas.
- Contexto máximo de 2048 tokens, insuficiente para documentos de varias páginas en una sola pasada.
- Resoluciones de imagen fijas (`512×512` y `1024×896`); cualquier otra debe reescalarse con interpolación bicúbica a una de esas dos formas.
- Riesgo de alucinación propio de un VLM de OCR: no se han publicado tasas de error sobre conjuntos externos, solo las métricas Top-1 y KL frente a PyTorch del propio modelo base.
- Los benchmarks publicados comparan la conversión Core ML contra PyTorch FP32 del mismo modelo, no contra el ground truth de tareas OCR reales.
- Dependencia exclusiva de un despliegue Core ML en iOS 18+; no hay pesos GGUF ni safetensors completos para servidores con GPU NVIDIA.
- La cuantización LUT6 introduce pérdida de fidelidad medible (auditoría Dual-Path con 25,98 dB en bloque de 32); hay capas delicadas promovidas a LUT8 o FP16, pero no se documenta el impacto en casos fuera de los tres verificados.
- Compatibilidad del estado: iOS 18 restringe el uso de múltiples `StateType` en ANE, motivo por el que el LM usa un único `MLState`; cambiar de runtime o de sistema operativo puede afectar al contrato de entrada.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no existen resultados comunitarios independientes que refrenden las cifras del autor.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda verificar la licencia y las condiciones del modelo base xiaomi-research/Xiaomi-OCR-0 así como los términos de los datos de entrenamiento.

## Enlaces

- Hugging Face (conversión Core ML): https://huggingface.co/bitsbyteslab/Xiaomi-OCR-0-CoreML
- Modelo base: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
