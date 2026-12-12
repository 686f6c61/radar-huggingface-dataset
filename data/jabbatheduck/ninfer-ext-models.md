# jabbatheduck/ninfer-ext-models

## Resumen

NInfer models es un repositorio de artefactos cuantizados para NInfer Ext, un motor de inferencia escrito desde cero en C++/CUDA y orientado a maximizar el rendimiento en una única GPU. No se trata de un modelo con pesos propios en el sentido habitual: es una colección de conversiones de modelos Qwen y Gemma a un formato propietario (`.ninfer`) que solo puede cargarse con el motor `giveen/ninfer-ext`. El repositorio lo mantiene el usuario jabbatheduck y se publica bajo licencia Apache 2.0.

La pieza principal es Qwen3.8-27B, un transformer de 64 capas (48 de atención lineal GDN y 16 de atención completa) con hidden de 5120, intermedio de 17408 y vocabulario de 248.320 tokens, acompañado de una capa MTP y una torre de visión. Sobre él se ofrecen varias builds: una NVFP4 con cuantización consciente al entrenamiento (QUASAR QAT, W4A4) y decodificación especulativa DFlash2, dos variantes EXL3 trellis de 4,0 y 3,5 bpw, y conversiones de Qwen3.8-Flash-Next, Nemotron-H 74B y Gemma 4.

Su relevancia es práctica: documenta velocidades medidas en una RTX 5090 (510,7 tok/s en prompt de razonamiento y 348,7 tok/s en prompt de código para la build QUASAR NVFP4) y explora técnicas de offload de expertos y decodificación especulativa sobre Blackwell. El repositorio ocupa 465,7 GB y no es compatible con `transformers`, `vLLM`, `llama.cpp` ni exllamav3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 64 capas (48 GDN de atención lineal, 16 de atención completa), capa MTP y torre de visión; variantes MoE en Flash-Next y Gemma 4 |
| Parametros totales | 27B (Qwen3.8-27B); 74B (Nemotron-H); 31B (Gemma 4 31B); 26B-A4B (Gemma 4 MoE) |
| Parametros activos | 4B en Gemma 4 26B-A4B (top-8 de 128 expertos por capa); no disponible para el resto |
| Longitud de contexto | 32.768 tokens en el ejemplo de servicio (`--max-context 32768`, `--kv-capacity 32768`) |
| Tipos de cuantizacion | NVFP4 W4A4 (QUASAR QAT), EXL3 trellis 4,0 bpw y 3,5 bpw, QAT int4 con Q8 en el resto (Gemma 4 26B-A4B), Q6/Q5 g64 (Gemma 4 31B), FP8 en embedding/head y tabla n-gram |
| Idiomas soportados | Inglés, chino y código |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propio de NInfer Ext); no es safetensors, ni GGUF, ni checkpoint de Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B (`Qwen3_5ForCausalLM`) combina 48 capas de atención lineal GDN con 16 capas de atención completa, hidden de 5120, intermedio de 17408 y vocabulario de 248.320 tokens, más una capa MTP separada y una torre de visión. Las builds NVFP4 parten del checkpoint con cuantización consciente al entrenamiento de QUASAR (`QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4`) y añaden el drafter oficial DFlash2 de `z-lab/Qwen3.8-27B-DFlash2`; todas las capas lineales de texto van en NVFP4 (W4A4) y el embedding y la cabeza en FP8. La build EXL3 usa el formato nativo de NInfer (`exl3_mul1` más `trellis_t16_v1`), un codebook trellis de tres instrucciones sobre teselas de 16x16 con rotaciones de Hadamard de entrada y salida plegadas en los kernels; los pesos se generan con el cuantizador propio `ninfer-quantize` a partir de tensores de precisión completa, sin importar checkpoints de exllamav3.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es la decodificación especulativa DFlash2 con `--draft-tokens 9` y `--lm-head-draft`, junto con el offload de expertos en las variantes MoE: en Nemotron-H 74B la ronda especulativa está implementada y verificada, pero no supera al decode en una tarjeta de 32 GB porque los expertos enrutados no caben residentes y la verificación paga el staging por PCIe.

## Capacidades

- Generación de texto y razonamiento en las builds Qwen3.8-27B, con modo de razonamiento y etiquetas think.
- Generación de código, con rendimiento medido específicamente en prompts de código.
- Visión: pipeline `image-text-to-text` con torre de visión en las builds Qwen3.8-27B, Flash-Next, Gemma 4 26B-A4B y Gemma 4 31B.
- Decodificación especulativa mediante DFlash2 y drafter MTP.
- Soporte multilingüe limitado a inglés, chino y código.
- Capacidades MoE con enrutado top-8 sobre 128 expertos por capa en Gemma 4 26B-A4B.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Servicio de inferencia de baja latencia en una sola GPU: la build QUASAR NVFP4 alcanza 510,7 tok/s en razonamiento y 348,7 tok/s en código en una RTX 5090, adecuada para endpoints interactivos con un único acelerador.
- Asistentes con contexto largo: la ventana de 32.768 tokens permite conversaciones multi-turno y análisis de documentos extensos sin truncar.
- Análisis de imágenes y documentos: la torre de visión integrada permite tareas image-text-to-text como descripción de capturas o extracción de información de figuras.
- Generación de código en pipelines internos: el rendimiento medido en prompts de código y el soporte de drafter especulativo lo hacen viable para autocompletado y generación de tests en CI/CD.
- Investigación en cuantización: los artefactos EXL3 a 4,0 y 3,5 bpw, con sus ficheros de procedencia y tasas por tensor, sirven para estudiar la curva tamaño-calidad (PPL y divergencia KL).
- Evaluación de offload de expertos: Nemotron-H 74B NVFP4 permite medir prefill (1128 t/s) y decode (65 t/s) en una tarjeta de 32 GB con expertos enrutados fuera de memoria.
- Despliegue de modelos Gemma 4 cuantizados: las builds QAT int4 y Q6/Q5 ofrecen alternativas de 16 y 24,4 GiB para entornos con VRAM limitada.

## Benchmarks y rendimiento

| Modelo y build | Prompt | Tokens/s (RTX 5090) |
|---|---|---|
| Qwen3.8-27B QUASAR NVFP4 + DFlash2 | Razonamiento | 510,7 |
| Qwen3.8-27B QUASAR NVFP4 + DFlash2 | Código | 348,7 |
| Qwen3.8-27B NVFP4 oficial | Razonamiento | 334,4 |
| Qwen3.8-27B NVFP4 oficial | Código | 211,8 |
| Nemotron-H 74B NVFP4 (prefill) | — | 1128 |
| Nemotron-H 74B NVFP4 (decode) | — | 65 |

Mediciones con una petición, decodificación greedy, 512 tokens de salida y mediana de 5 ejecuciones. Perplejidad en el corpus rápido: 4,375 para la build QUASAR NVFP4 frente a 4,321 para la build NVFP4 oficial. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 18,28 GiB para Qwen3.8-27B QUASAR NVFP4; 15,68 GiB para EXL3 4,0 bpw; 14,24 GiB para EXL3 3,5 bpw; 15,99 GiB para Gemma 4 26B-A4B QAT; 24,4 GiB para Gemma 4 31B M1; 119 GB para Qwen3.8-Flash-Next NVFP4; 32.000.000.000 B para Nemotron-H 74B NVFP4.
- GPU recomendadas: RTX 5090 (Blackwell) para las builds NVFP4, con resultados medidos; no se documentan pruebas en A100 ni H100.
- Cabe en GPU de consumo: sí, las builds Qwen3.8-27B y Gemma 4 26B-A4B caben en una RTX 5090 de 32 GB; Gemma 4 31B M1 (24,4 GiB) también, con margen ajustado.
- Opciones de despliegue: exclusivamente `build/apps/ninfer-serve` del repositorio `giveen/ninfer-ext`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: 510,7 y 348,7 tok/s en Qwen3.8-27B QUASAR NVFP4; 1128 t/s de prefill y 65 t/s de decode en Nemotron-H 74B NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B QUASAR NVFP4 (NInfer) | 27B | 32.768 | 510,7 / 348,7 tok/s | Apache 2.0 | Solo motor NInfer Ext |
| Qwen3.8-27B NVFP4 oficial | 27B | no disponible | 334,4 / 211,8 tok/s | Apache 2.0 | Checkpoint NVFP4 estándar |
| Qwen3.8-27B EXL3 4,0 bpw (NInfer) | 27B | 32.768 | mejor PPL y KL que las otras builds, tamaño 15,68 GiB | Apache 2.0 | Solo motor NInfer Ext |
| Nemotron-H 74B NVFP4 (NInfer) | 74B | no disponible | 1128 t/s prefill, 65 t/s decode | Apache 2.0 | Solo motor NInfer Ext |

## Limitaciones y advertencias

- Los artefactos solo funcionan con `giveen/ninfer-ext`; cargarlos en `transformers`, `vLLM`, `llama.cpp` o exllamav3 falla.
- El formato `.ninfer` no es interoperable y depende de kernels propios para decodificar EXL3 trellis y NVFP4.
- Idiomas limitados a inglés, chino y código; el rendimiento en castellano no está documentado.
- No se documentan sesgos conocidos ni tasas de alucinación; deben evaluarse por caso de uso.
- La licencia Apache 2.0 cubre los artefactos, pero conviene verificar las licencias de los modelos base (Qwen, Gemma, Nemotron) para uso comercial.
- La build EXL3 3,5 bpw optimiza tamaño por byte pero no mantiene la ventaja en divergencia KL frente a 4,0 bpw.
- En Nemotron-H 74B la decodificación especulativa no mejora el decode en tarjetas de 32 GB por el staging de expertos por PCIe.
- El repositorio ocupa 465,7 GB, lo que exige planificación de almacenamiento.
- Los resultados de velocidad se midieron únicamente en RTX 5090; no hay datos para otras GPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jabbatheduck/ninfer-ext-models
- Motor de inferencia: https://github.com/giveen/ninfer-ext
- Checkpoint base QUASAR NVFP4: https://huggingface.co/QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Checkpoint NVFP4 oficial de Qwen3.8-Flash-Next: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Modelo base Gemma 4 26B-A4B: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo base Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it
