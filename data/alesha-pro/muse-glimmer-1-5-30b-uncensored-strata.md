# alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Strata es un paquete de despliegue publicado por el usuario alesha-pro que reúne, sin modificar, los pesos oficiales de Meta Superintelligence Labs del modelo Muse Glimmer 1.5 30B en formato INT4 empaquetado (target) junto con su drafter DFlash-2 (assistant), y añade un vector de dirección de rechazo de 1,36 MB que elimina las negativas en tiempo de ejecución. El modelo base es un transformer de 30.000 millones de parámetros cuantizado con QAT a INT4, con codificador de visión incluido en los shards, pensado para inferencia en GPUs Ampere de consumo (RTX 3090) mediante el motor CUDA Strata.

La relevancia de este repositorio no está en los pesos (idénticos byte a byte a los de Meta, verificados por SHA-256), sino en la combinación de tres piezas: un motor sm_86 con decodificación especulativa, paralelismo tensorial TP2/TP4 sobre PCIe sin NVLink y una proyección opcional de dirección de rechazo cargada desde un GGUF. El autor reporta 300 tok/s en una RTX 3090 y 541,3 tok/s en cuatro RTX 3090 sin NVLink, con una tasa de 0/64 rechazos en Harmful-Val y una divergencia KL de 0,016 frente al modelo de Meta.

La licencia declarada es Apache 2.0, aunque el repositorio incluye también la política de uso de Meta (USAGE_POLICY.md) copiada del upstream, lo que introduce una restricción adicional que conviene revisar antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con codificador de visión; decodificación especulativa con drafter DFlash-2 |
| Parámetros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT4 empaquetado (QAT) para target y drafter; vector de control en F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md de Meta incluida) |
| Formato de pesos | Safetensors (INT4 empaquetado) + GGUF (vector de control) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30B parámetros desarrollado por Meta Superintelligence Labs, cuantizado durante el entrenamiento (QAT) a INT4 empaquetado. El repositorio incluye el target principal (16,02 GB en cuatro shards safetensors, con shard del codificador de visión) y el drafter DFlash-2 (1,75 GB en un único safetensors), ambos en INT4 empaquetado. La decodificación especulativa se apoya en ese drafter para proponer tokens que el target verifica, lo que explica los ratios de generación reportados.

El entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) no está documentado en la información disponible. La innovación técnica destacable de este paquete es el vector de dirección de rechazo: 51 capas × 6656 dimensiones en F32 (1,36 MB), almacenado como GGUF, que el motor Strata aplica como proyección opcional en tiempo de ejecución (`--cvec`) para suprimir respuestas de rechazo. Al ser una operación en runtime, los pesos originales permanecen intactos y el efecto puede desactivarse sin recargar el modelo. El motor sm_86 captura un CUDA Graph por ronda especulativa y reparte el modelo en TP2 o TP4 sobre PCIe peer-to-peer sin NVLink.

## Capacidades

- Generación de texto autoregresiva con decodificación especulativa (DFlash-2).
- Procesamiento de visión: el paquete incluye el shard del codificador de visión del modelo base.
- Razonamiento y generación de código: capacidades heredadas del modelo base de Meta (no detalladas en la información disponible).
- Multilingüismo: no disponible; la model card no declara idiomas soportados.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "uncensored": supresión de rechazos mediante proyección de vector de control activable o desactivable en runtime.
- Ejecución en GPUs Ampere de consumo (sm_86) con paralelismo tensorial TP2/TP4 sobre PCIe.

## Casos de uso

- Investigación en seguridad y alineación: el vector de dirección de rechazo permite estudiar el comportamiento de negativa del modelo activándolo y desactivándolo en la misma sesión, sin recargar pesos, lo que facilita experimentos controlados de ablación.
- Evaluación de modelos cuantizados en INT4: el paquete permite medir la degradación de calidad de la cuantización QAT frente al modelo de Meta usando la métrica KL reportada (0,016) como referencia reproducible.
- Despliegue en hardware de consumo: con 16 GB de pesos INT4, el modelo cabe en una RTX 3090 y escala a TP2/TP4 en equipos multi-GPU sin NVLink, un escenario habitual en laboratorios con GPUs de segunda mano.
- Generación de texto de alta velocidad en local: los 300 tok/s en una 3090 y 541,3 tok/s en cuatro 3090 lo hacen adecuado para prototipos interactivos y pruebas de latencia donde no se dispone de A100/H100.
- Análisis de imágenes: el codificador de visión incluido permite tareas de descripción y comprensión visual, aunque la model card no detalla el rendimiento en benchmarks multimodales.
- Investigación sobre decodificación especulativa: el drafter DFlash-2 y el motor con CUDA Graph por ronda sirven para estudiar el impacto del speculative decoding en throughput y latencia con hardware limitado.
- Fine-tuning y adaptación con control vectorial: el formato GGUF del vector y la separación entre target y drafter facilitan experimentos de steerabilidad sin tocar los pesos base.

## Benchmarks y rendimiento

| Métrica | Valor reportado |
|---|---|
| Throughput en 1× RTX 3090 | 300,0 tok/s |
| Throughput en 4× RTX 3090 (sin NVLink) | 541,3 tok/s |
| Harmful-Val (rechazos) | 0/64 |
| KL frente al modelo de Meta | 0,016 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son mediciones del autor sobre el motor Strata y el vector de control, no evaluaciones de calidad del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB para los pesos INT4 del target más 1,75 GB del drafter; el vector de control ocupa 1,36 MB. La VRAM total con caché KV y overhead del motor no está detallada.
- GPU recomendadas: RTX 3090 (sm_86) como objetivo principal del motor; el autor reporta funcionamiento en 1×, 2× y 4× RTX 3090 sin NVLink.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) en configuración de una sola tarjeta.
- Opciones de despliegue: motor Strata (rama `muse-glimmer15-sm86` de alesha-pro/Strata, fork de d0rc/Strata), con soporte de TP2/TP4 sobre PCIe y proyección de vector de control vía `--cvec`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: 300,0 tok/s en 1× RTX 3090 y 541,3 tok/s en 4× RTX 3090 (sin NVLink), según el autor.
- Requisitos de compilación del motor: Linux x86-64, C++20, CMake 3.20+ y CUDA 13.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Strata | 30B (no verificado) | No disponible | INT4 empaquetado + GGUF (vector) | Apache 2.0 + USAGE_POLICY de Meta | Hugging Face (alesha-pro) |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | No disponible | INT4 empaquetado | Apache 2.0 (según upstream) | Hugging Face (meta-models) |
| meta-models/Muse-Glimmer-1.5-30B-INT4-assistant | Drafter DFlash-2 | No disponible | INT4 empaquetado | Apache 2.0 (según upstream) | Hugging Face (meta-models) |
| alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction | Vector de control (51×6656) | No aplica | GGUF F32 | Apache 2.0 | Hugging Face (alesha-pro) |

La comparativa se limita a los componentes del propio ecosistema Muse Glimmer porque la información disponible no incluye modelos alternativos de otros autores. No disponible para comparar con modelos de 30B de otras familias.

## Limitaciones y advertencias

- El recuento de parámetros de 30B no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- La supresión de rechazos mediante vector de control elimina barreras de seguridad del modelo base; su uso en producción conlleva riesgos legales y de contenido que deben evaluarse.
- La licencia Apache 2.0 convive con la USAGE_POLICY.md de Meta incluida en el repositorio; es necesario revisar ambas antes de un uso comercial.
- La divergencia KL de 0,016 frente al modelo de Meta indica un cambio medible en la distribución de salida, aunque pequeño; no hay evaluación de calidad estándar (MMLU, HumanEval, GSM8K) que lo respalde.
- No se declaran idiomas soportados ni longitud de contexto; ambos datos son necesarios para planificar despliegues multilingües o de contexto largo.
- El motor Strata está orientado a sm_86 (Ampere) y CUDA 13; no se documenta compatibilidad con otras arquitecturas (Hopper, Blackwell) ni con frameworks de inferencia estándar.
- El rendimiento reportado (300 tok/s en 1× 3090) proviene del autor y no ha sido verificado de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- El modelo base puede presentar sesgos y alucinaciones propios de los modelos de lenguaje de su escala; la información disponible no detalla sesgos conocidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata
- Modelo base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Vector de dirección de rechazo: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction
- Motor Strata (rama sm_86): https://github.com/alesha-pro/Strata/tree/muse-glimmer15-sm86
- Motor Strata upstream: https://github.com/d0rc/Strata
- Perfil del autor en Hugging Face: https://huggingface.co/alesha-pro
- Perfil del autor en GitHub: https://github.com/alesha-pro
