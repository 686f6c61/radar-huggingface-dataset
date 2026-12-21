# listeningpost/gemma-4-31B-it-LookAtMyQuant

## Resumen

Gemma-4-31B-it-LookAtMyQuant es una cuantización agresiva del modelo multimodal google/gemma-4-31B-it, publicada por el usuario listeningpost en Hugging Face. Reduce el checkpoint original de 62,55 GB en BF16 a 14,80 GB en disco (4,23 veces menos) manteniendo intacta en BF16 la torre de visión y el proyector multimodal, y comprimiendo los pesos de texto a 3,55 bits efectivos por peso mediante el formato propietario `gemma4-packed-1`.

El modelo base es un transformer denso de 60 capas con 30,70B parámetros de texto, ventana de contexto de 262.144 tokens y arquitectura híbrida de atención (50 capas de atención deslizante y 10 de atención completa). La cuantización emplea rotaciones Hadamard Kronecker Sylvester x Paley-84, cuantización en trellis con Viterbi de 4096 estados y recuperación de error mediante adaptadores LoRA de rango 4. El resultado declarado es una pérdida de calidad casi nula (+1,64% de perplejidad en held-out, 82,08% frente a 81,67% de precisión macro en 6 benchmarks).

Su relevancia radica en que permite ejecutar un modelo multimodal de 31B parámetros en GPUs de consumo con 24 GB de VRAM, algo inviable con el BF16 original. La contrapartida principal es que requiere un runtime propio (PyTorch/Triton) incluido en el repositorio: ni `transformers`, ni `vLLM`, ni `llama.cpp` pueden cargarlo directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (60 capas, 50 de atención deslizante + 10 de atención completa, `attention_k_eq_v=True`, RoPE proporcional, embeddings atados de 262.144 tokens) |
| Parametros totales | 30,70B en texto + 356 tensores BF16 de visión/proyector |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Formato propietario `gemma4-packed-1`: 3,55 bpw efectivos (rotaciones Hadamard Kronecker Sylvester x Paley-84, trellis EMA Viterbi de 4096 estados, LoRA de rango 4); visión y proyector en BF16 sin tocar |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `mitnc-1.0` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Checkpoints PyTorch/safetensors empaquetados (`gemma4-packed-1`) + `vision.safetensors` en BF16 |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-31B-it es un transformer denso de 60 capas con dimensión oculta H=5376 (64x84) y dimensión intermedia I=21504 (256x84), con dimensiones no potencia de dos que se rotan mediante transformadas Hadamard antes de cuantizar. La atención combina 50 capas de ventana deslizante con 10 capas de atención completa, usa `attention_k_eq_v=True` y RoPE proporcional, y comparte pesos entre embeddings y cabeza LM (262.144 tokens de vocabulario).

La cuantización de listeningpost aplica tres técnicas combinadas: rotaciones Hadamard Kronecker Sylvester x Paley-84 para las dimensiones no potencia de dos; cuantización en trellis con codificadores Viterbi fusionados en Triton de 4096 estados sobre codebooks gaussianos convergidos por EMA (con `rtr4` para `o_proj` y `rtr3` para `gate/up/down` del MLP); y adaptadores LoRA de rango 4 obtenidos por SVD para recuperar el error residual en 410 capas lineales. Las normas RMSNorm y `layer_scalar` permanecen en BF16, y los embeddings usan buckets de frecuencia (8K a `lm6`, 57K a `lm5`, 197K a `lm4`). La torre de visión y el proyector (`vision.safetensors`, 356 tensores) se conservan bit a bit en BF16, con buffers RoPE de visión en FP32 y el enmascaramiento bidireccional deslizante / causal completo original.

No hay información sobre el entrenamiento del modelo base en la información proporcionada (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional en inglés con modo thinking opcional (etiquetas think).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`): descripción de imágenes, lectura de texto en imágenes (OCR), razonamiento visual.
- Razonamiento multi-turno con ventana de contexto de 262.144 tokens.
- Capacidades matemáticas y de razonamiento verificadas en benchmarks (preguntas aritméticas como "17 x 23").
- Chat interactivo multi-turno con adjuntado de imágenes sobre la marcha (`/image <path>` en el CLI incluido).
- Modo solo texto (`--no-vision`) que omite la torre de visión para reducir VRAM.
- Capacidades multilingües: solo inglés declarado.
- No se documenta soporte de tool calling ni function calling en la información proporcionada.

## Casos de uso

- **Asistente multimodal en GPU de consumo**: con 18,37 GB de VRAM pico (visión incluida) o 15,96 GB en modo texto, el modelo cabe en una RTX 4090 de 24 GB, permitiendo asistentes que describen imágenes, leen documentos escaneados y responden en inglés sin infraestructura de servidor.
- **Procesamiento de documentos con OCR y razonamiento**: la torre de visión en BF16 sin pérdida (0,000000 de diferencia máxima absoluta frente al original) permite extraer texto de imágenes y razonar sobre él en un único modelo, útil para digitalización de facturas o formularios.
- **Análisis de conversaciones largas**: la ventana de 262.144 tokens permite resumir o consultar corpus extensos (informes, transcripciones, código) en una sola pasada, aunque el KV-cache exige margen de VRAM adicional (se recomienda ≥24 GB para contexto largo).
- **Investigación en cuantización de bajo bit**: el repositorio incluye el runtime Triton y los detalles del esquema `gemma4-packed-1`, lo que lo convierte en una referencia reproducible para estudiar rotaciones Hadamard, trellis Viterbi y LoRA de recuperación de error en modelos de 31B.
- **Prototipado de aplicaciones visión-lenguaje en local**: el CLI `run.py` y la API Python permiten integrar el modelo en scripts de análisis de imágenes (por ejemplo, clasificación y descripción de fotos de producto) sin depender de APIs externas.
- **Evaluación comparativa de calidad bajo compresión**: los benchmarks declarados (82,08% frente a 81,67% de precisión macro) permiten usar el checkpoint como caso de estudio de cuánta calidad se pierde al pasar de BF16 a 3,55 bpw en un modelo multimodal.
- **Despliegue en entornos con memoria unificada**: probado en AMD Ryzen AI Max+ 395 / Radeon 8060S con 96 GiB ROCm, es adecuado para estaciones de trabajo con memoria unificada donde el BF16 (63,85 GB) no cabría con holgura.

## Benchmarks y rendimiento

| Metrica | LookAtMyQuant (3,55 bpw) | BF16 original |
|---|---|---|
| Perplejidad en held-out | +1,64% respecto a BF16 | Referencia |
| Precisión macro (6 benchmarks) | 82,08% | 81,67% |
| Diferencia máxima absoluta en visión (encoder + proyector) | 0,000000 | Referencia |
| Tamano en disco | 14,80 GB | 62,55 GB |
| VRAM pico multimodal | 18,37 GB | 63,85 GB |
| VRAM pico solo texto | 15,96 GB | 58,77 GB |

Las evaluaciones se realizaron en el mismo host (AMD Ryzen AI Max+ 395 / Radeon 8060S, 96 GiB, ROCm 7.2) con ajustes deterministas (`temp=0`, token BOS explícito, prompts idénticos). No se detallan los nombres individuales de los 6 benchmarks ni sus puntuaciones por tarea en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: 18,37 GB pico con visión cargada; 15,96 GB en modo solo texto (`--no-vision`). El autor recomienda ≥20 GB mínimo para visión con contexto corto, ≥18 GB para solo texto y ≥24 GB de VRAM o memoria unificada para margen cómodo de KV-cache.
- **GPU recomendadas**: RTX 4090 (24 GB) o superior para multimodal; GPUs con 16 GB solo para modo texto ajustado; probado en AMD Ryzen AI Max+ 395 / Radeon 8060S con ROCm 7.2.
- **Consumer GPU**: sí cabe en RTX 4090 y GPUs de 24 GB; en GPUs de 16 GB solo en modo texto con contexto corto.
- **Opciones de despliegue**: exclusivamente el runtime propio incluido (`runtime_cuda/` con PyTorch/Triton y CLI `run.py`). No compatible con `transformers.AutoModelForCausalLM`, `vLLM` ni `llama.cpp`.
- **Dependencias**: Python 3.10+, PyTorch con CUDA o ROCm y Triton (o fallback CPU), `transformers>=5.5.0`.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Despliegue |
|---|---|---|---|---|---|
| Gemma-4-31B-it-LookAtMyQuant | 30,70B texto + visión | 262.144 | 14,80 GB | mitnc-1.0 | Runtime propio (PyTorch/Triton) |
| google/gemma-4-31B-it (BF16) | 30,70B texto + visión | 262.144 | 62,55 GB | Licencia de Google (no detallada) | transformers, vLLM, llama.cpp |
| Gemma-4-31B-it cuantizado estándar (GGUF/AWQ) | 30,70B texto + visión | 262.144 | no disponible | según cuantizador | llama.cpp / vLLM |

No hay datos de benchmarks comparativos con cuantizaciones estándar (GGUF Q4, AWQ, GPTQ) en la información disponible. La ventaja diferencial del checkpoint es la preservación bit a bit de la visión en BF16 y el formato propietario que no requiere conversión, a costa de la incompatibilidad con los runners habituales.

## Limitaciones y advertencias

- **Incompatibilidad con el ecosistema estándar**: no carga en `transformers.AutoModelForCausalLM`, `vLLM` ni `llama.cpp`; obliga a usar el runtime propio del repositorio, lo que limita el despliegue en producción y el soporte de la comunidad.
- **Licencia**: `mitnc-1.0` (etiquetada como `other`), con restricciones no detalladas en la información proporcionada; conviene revisar el archivo `LICENSE` antes de uso comercial. El modelo base tiene su propia licencia de Google que también aplica.
- **Idioma**: solo inglés declarado; el rendimiento en castellano no está verificado.
- **Riesgo de alucinación**: no se documentan evaluaciones de factualidad ni de tasas de alucinación; como modelo generativo de 31B, el riesgo existe y no está mitigado por la cuantización.
- **Sesgos**: no se documentan análisis de sesgos del modelo base ni del cuantizado.
- **Pérdida de calidad**: aunque pequeña (+1,64% de perplejidad), la cuantización a 3,55 bpw introduce degradación medible; tareas sensibles a precisión numérica o de razonamiento largo pueden verse más afectadas que la media de los benchmarks.
- **Reproducibilidad**: el modelo tiene 28 descargas y 0 likes, sin verificación independiente de terceros; los benchmarks son autoinformados por el autor.
- **Memoria**: el margen de VRAM es ajustado en GPUs de 24 GB con contexto largo; el KV-cache de 262.144 tokens puede exceder la memoria disponible en configuraciones de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/listeningpost/gemma-4-31B-it-LookAtMyQuant
- Modelo base: google/gemma-4-31B-it (referenciado en la model card; sin URL directa en la información proporcionada)
- Licencia: archivo `LICENSE` dentro del repositorio de Hugging Face
- Runtime y CLI: incluidos en el repositorio (`runtime_cuda/`, `run.py`, `requirements.txt`)
