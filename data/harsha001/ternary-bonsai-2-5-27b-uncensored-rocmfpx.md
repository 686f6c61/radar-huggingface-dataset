# Harsha001/Ternary-Bonsai-2.5-27B-Uncensored-ROCmFPX

## Resumen

Ternary Bonsai 2.5 27B Uncensored ROCmFPX es un reempaquetado para AMD Strix Halo de un modelo de 27B con pesos ternarios (valores -1, 0 y +1 multiplicados por una escala), derivado de Qwen3.8-27B de Alibaba Cloud y convertido a ternario por Prism ML mediante su pipeline Bonsai. Sobre esa base, AtomicChat aplicó una edición de "uncensoring" que elimina los rechazos en prompts dañinos, y el autor de este repositorio (Harsha001) lo repackea al formato `Q1_0_ROCMFPT` del fork ROCmFPX de llama.cpp, con 1,75 bits por peso.

El interés práctico es que el modelo ocupa solo 5,99 GB en disco (frente a 7,67 GB de un `Q2_0` equivalente) manteniendo la misma velocidad de generación (20,2 tokens/s en Radeon 8060S con Vulkan) y una perplejidad virtualmente idéntica (10,050 frente a 10,052 del original). Incluye una torre de visión opcional en BF16 (0,93 GB) que habilita entrada de imágenes, y soporta hasta 262.144 tokens de contexto. Es un modelo de razonamiento con modo thinking activado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de espacio de estados (SSM, tensores gate en F32) y pesos ternarios; derivado de Qwen3.8-27B |
| Parametros totales | 26.895.998.865 (aprox. 26,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternario nativo empaquetado en `Q1_0_ROCMFPT` (1,75 bits/peso); escala de 8 bits cada 64 pesos; torre de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (requiere fork ROCmFPX de llama.cpp; upstream no lo carga) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B (Alibaba Cloud, Apache-2.0) y pasa por el pipeline Bonsai de Prism ML, que convierte los pesos a ternarios exactos (-1, 0, +1 por escala). La arquitectura conserva componentes de espacio de estados (SSM) cuyos tensores gate se mantienen en F32, y aplica rotaciones de Hadamard cuyos ajustes se conservan sin cambios en los metadatos del archivo. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre si hubo RLHF o DPO.

La edición de uncensoring de AtomicChat modificó los códigos ternarios de 36 matrices en las capas 27 a 44 (12,5 millones de códigos), manteniendo intactas todas las escalas y el resto de bytes respecto al archivo de Prism ML. El repack a `Q1_0_ROCMFPT` se realizó de forma sin pérdida desde el `PTQ1_0` de AtomicChat a `Q2_0` y después con `llama-quantize` del fork ROCmFPX, con escalas por tensor activadas (`LLAMA_ROCMFPX_TENSOR_SCALE=1`). La única alteración respecto al original es el almacenamiento de escalas en 8 bits cada 64 pesos en lugar de 16 bits cada 128.

## Capacidades

- Generación de texto y razonamiento en modo thinking (activado por defecto), con etiquetas think.
- Entrada de imágenes mediante la torre de visión `mmproj` en BF16 (pipeline `image-text-to-text`).
- Comprensión y generación de código y matemáticas (capacidades heredadas de Qwen3.8-27B).
- Conversación multi-turno con contexto de hasta 262.144 tokens.
- Modo no-thinking opcional con parámetros de muestreo recomendados por Prism ML.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito más allá del modo thinking.
- Multilingüismo no disponible en los metadatos.

## Casos de uso

- Asistente local en equipos Strix Halo (Radeon 8060S): el modelo cabe en 5,57 GiB de VRAM, dejando 1,6 GiB libres para contexto, y genera a 20,2 tokens/s con Vulkan, lo que permite un asistente conversacional offline con ventana de 32K o más.
- Procesamiento de documentos largos: con 262.144 tokens de contexto puede resumir, extraer y responder preguntas sobre contratos, informes o codebases completos en una sola pasada.
- Análisis de imágenes en local: con la torre `mmproj` en BF16 puede describir imágenes, identificar formas y colores (verificado en la model card) o extraer texto de capturas, sin enviar datos a la nube.
- Generación de código en pipelines de desarrollo: el modelo hereda capacidades de Qwen3.8-27B y puede integrarse en editores o scripts locales para autocompletado y revisión de código.
- Investigación sobre cuantización ternaria: sirve como referencia reproducible para medir el impacto de formatos de bajo bit (perplejidad 10,050, KL 0,0046, 96,5% de coincidencia en top token frente al original).
- Evaluación de modelos sin restricciones de rechazo: para estudios de seguridad o red-teaming donde se necesita un modelo que no se niegue a responder prompts dañinos (con la responsabilidad legal que ello implica).
- Inferencia en CPU como respaldo: funciona correctamente en CPU aunque lento, útil para entornos sin GPU o para validación de calidad.

## Benchmarks y rendimiento

| Build | Tamano | Perplejidad (wikitext-2) | KL al original | Coincidencia top token |
|---|---:|---:|---:|---:|
| AtomicChat `PTQ1_0` (referencia) | 5,99 GB | 10,052 | - | - |
| stock `Q2_0` (repack exacto) | 7,67 GB | 10,051 | 0,0003 | 99,2% |
| `Q1_0_ROCMFPT` (este repo) | 5,99 GB | 10,050 | 0,0046 | 96,5% |

Velocidad en Strix Halo (Radeon 8060S, Vulkan, flash attention, `llama-bench -p 512 -n 128`):

| Build | Tamano | Prompt (tokens/s) | Generacion (tokens/s) |
|---|---:|---:|---:|
| stock `Q2_0` | 7,14 GiB | 308 | 20,2 |
| `Q1_0_ROCMFPT` | 5,57 GiB | 273 | 20,2 |

Datos adicionales de la model card: MMLU del modelo sin censura 81,2% (frente a 80,2% del original); rechazos en prompts dañinos de 24/24 a 0/24. La perplejidad en Strix Halo con Vulkan es idéntica (10,050).

## Requisitos de hardware

- VRAM estimada: 5,57 GiB para el modelo de lenguaje en `Q1_0_ROCMFPT`; añadir 0,93 GB si se carga la torre de visión.
- GPU recomendada: AMD Radeon 8060S (Strix Halo), probada y funcional con Vulkan.
- No probado en ROCm/HIP ni en otras GPU según la model card.
- Compatibilidad con GPU de consumo: cabe en cualquier GPU con 8 GB o más de VRAM; en Strix Halo deja 1,6 GiB libres para contexto.
- Opciones de despliegue: `llama-server` y `llama-cli` del fork ROCmFPX de llama.cpp (build con `-DGGML_VULKAN=ON`); upstream llama.cpp no soporta el formato `Q1_0_ROCMFPT`.
- Throughput: 20,2 tokens/s de generación y 273 tokens/s de prompt en Radeon 8060S con Vulkan; en CPU funciona pero lento.
- Parámetros de muestreo recomendados: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0` en modo thinking; `--temp 0.7 --top-p 0.8 --top-k 20 --min-p 0 --presence-penalty 1.5` en modo no-thinking.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B Uncensored ROCmFPX | 26,9B | 262.144 | GGUF `Q1_0_ROCMFPT` | Apache-2.0 | 5,99 GB, optimizado para Strix Halo |
| Prism ML Ternary Bonsai 2.5 27B (original) | 26,9B | 262.144 | GGUF | Apache-2.0 | Base sin edición de uncensoring |
| AtomicChat Ternary Bonsai 2.5 27B Uncensored | 26,9B | 262.144 | GGUF `PTQ1_0` | Apache-2.0 | Requiere fork de llama.cpp de Prism ML |
| Qwen3.8-27B (modelo base) | ~27B | No disponible | Safetensors/GGUF | Apache-2.0 | Pesos en precisión completa, mucho mayor tamaño |

## Limitaciones y advertencias

- El modelo está explícitamente "uncensored": responderá a peticiones que el original rechaza. El usuario es responsable del uso que haga de él.
- Riesgo de alucinación no cuantificado en la información disponible; es un modelo de razonamiento con modo thinking activado por defecto, lo que consume tokens adicionales.
- El formato `Q1_0_ROCMFPT` solo lo carga el fork ROCmFPX de llama.cpp; no es compatible con upstream ni con herramientas estándar como Ollama o vLLM sin adaptación.
- Solo se ha probado en Strix Halo con Vulkan y en CPU; ROCm/HIP y otras GPU no están verificadas.
- El procesamiento de prompt es un 11% más lento que el `Q2_0` (273 frente a 308 tokens/s).
- Idiomas soportados no documentados.
- La edición de uncensoring se aplicó solo en las capas 27 a 44, por lo que el comportamiento en otras capas no se ha evaluado.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir políticas de plataformas o normativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Ternary-Bonsai-2.5-27B-Uncensored-ROCmFPX
- Modelo base (Prism ML): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Versión sin censura (AtomicChat): https://huggingface.co/AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
- Modelo relacionado mencionado (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
