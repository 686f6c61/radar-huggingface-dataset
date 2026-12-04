# Harsha001/Ternary-Bonsai-2.5-27B-Uncensored-ROCmFPX

## Resumen

Ternary Bonsai 2.5 27B Uncensored ROCmFPX es una compilación específica para AMD Strix Halo del modelo Ternary Bonsai 2.5 27B de Prism ML, en su variante sin censura publicada por AtomicChat. El modelo original deriva de Qwen3.8-27B de Alibaba Cloud y ha sido entrenado con pesos estrictamente ternarios (valores -1, 0 o +1 multiplicados por una escala), lo que elimina la necesidad de cuantización clásica: solo hace falta empaquetar los códigos en un formato que la GPU lea con eficiencia.

Este repositorio concreto aplica el formato `Q1_0_ROCMFPT` del fork ROCmFPX de llama.cpp, a 1,75 bits por peso, lo que reduce el archivo del modelo a 5,99 GB. Según el autor, en una Radeon 8060S con Vulkan la velocidad de generación es idéntica a la del archivo estándar de 2 bits (20,2 tokens/s) pero con 1,6 GiB más de memoria libre para contexto, a costa de un 11 % menos de velocidad en el procesamiento del prompt.

Es relevante porque demuestra una vía práctica para ejecutar un modelo de 27B con capacidades de razonamiento y visión en hardware de consumo integrado, con licencia Apache-2.0 y sin dependencia de GPUs de datacenter. La contrapartida es que requiere un fork no oficial de llama.cpp y que el modelo ha sido modificado para eliminar rechazos, lo que traslada toda la responsabilidad de uso al operador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con componentes de espacio de estados (state-space gates en F32); pesos ternarios; basado en Qwen3.8-27B |
| Parámetros totales | 26.895.998.865 (≈26,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262.144 tokens |
| Tipos de cuantización | Ternario nativo empaquetado en `Q1_0_ROCMFPT` (1,75 bits/peso); referencia `PTQ1_0`; repack `Q2_0` |
| Idiomas soportados | no disponible (el modelo base Qwen3.8-27B es multilingüe, pero la ficha no lo detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Q1_0_ROCMFPT` para el LM, BF16 para el mmproj de visión) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B de Alibaba Cloud y ha sido convertido por Prism ML a pesos ternarios exactos mediante su proceso Bonsai. La arquitectura conserva componentes de espacio de estados (los "state-space gate tensors" que en este repositorio se mantienen en F32) junto con atención transformer convencional, e incorpora una torre de visión separada (mmproj) para entrada de imágenes. Los pesos ternarios se acompañan de escalas: en el archivo original, una escala FP16 cada 128 pesos; en este `Q1_0_ROCMFPT`, una escala de 8 bits cada 64 pesos, lo que reduce el tamaño manteniendo los códigos ternarios idénticos.

El proceso de creación documentado es: repack sin pérdida del archivo `PTQ1_0` de AtomicChat a `Q2_0` estándar (mismos códigos ternarios y escalas FP16), y posterior requantización con `llama-quantize` del fork ROCmFPX activando `LLAMA_ROCMFPX_TENSOR_SCALE=1`. Los ajustes de rotación de Hadamard de Prism ML se conservan sin cambios en los metadatos. La edición de "uncensoring" de AtomicChat modificó 12,5 millones de códigos ternarios en 36 matrices de las capas 27 a 44, manteniendo intactas todas las escalas y el resto de bytes. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo original en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo "thinking" activado por defecto (etiquetas think).
- Modo no-thinking configurable mediante parámetros de muestreo específicos recomendados por Prism ML.
- Entrada de imágenes mediante la torre de visión opcional (`mmproj` en BF16), con pipeline `image-text-to-text`.
- Conversación multi-turno con contexto muy largo (hasta 262.144 tokens).
- Capacidades de código y matemáticas heredadas del modelo base Qwen3.8-27B (no se detallan métricas en la información disponible).
- Soporte de plantillas de chat vía `--jinja` en llama-server.
- Variante sin censura: responde a peticiones que el modelo original rechaza.

## Casos de uso

- Asistente local de razonamiento largo: con 262.144 tokens de contexto y modo thinking, puede analizar documentos extensos, contratos o bases de código completas en una sola sesión sobre una GPU integrada Strix Halo.
- Análisis de imágenes en el dispositivo: la torre de visión permite describir, clasificar o extraer información de capturas, diagramas o fotos sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Desarrollo sobre hardware de consumo: al ocupar 5,99 GB, deja espacio para contexto y otros procesos en un equipo con memoria unificada, lo que permite prototipar agentes y pipelines de razonamiento sin GPU dedicada.
- Investigación en cuantización de bajo bit: sirve como referencia reproducible para comparar formatos ternarios (`PTQ1_0`, `Q2_0`, `Q1_0_ROCMFPT`) midiendo perplejidad, KL y coincidencia de token superior.
- Procesamiento de documentación técnica con imágenes: combinación de visión y contexto largo para extraer datos de manuales escaneados y generar resúmenes estructurados.
- Evaluación de alineación y seguridad: la variante sin censura permite estudiar el comportamiento de modelos sin rechazos en entornos controlados de investigación, comparándola con la versión original de Prism ML.
- Generación de texto creativo sin filtros: para autores que necesitan ficción o guiones con temáticas que los modelos alineados rechazan, asumiendo la responsabilidad legal y ética del contenido.

## Benchmarks y rendimiento

Calidad medida sobre 40 fragmentos de 512 tokens de wikitext-2 en CPU (menor es mejor en perplejidad y KL):

| Build | Tamaño | Perplejidad | KL respecto al original | Mismo token superior |
|---|---:|---:|---:|---:|
| AtomicChat `PTQ1_0` (referencia) | 5,99 GB | 10,052 | — | — |
| stock `Q2_0` (repack exacto, no publicado) | 7,67 GB | 10,051 | 0,0003 | 99,2 % |
| `Q1_0_ROCMFPT` (este repositorio) | 5,99 GB | 10,050 | 0,0046 | 96,5 % |

Velocidad en Radeon 8060S, Vulkan, todas las capas en GPU, flash attention activado, `llama-bench -p 512 -n 128`:

| Build | Tamaño | Prompt (tokens/s) | Generación (tokens/s) |
|---|---:|---:|---:|
| stock `Q2_0` | 7,14 GiB | 308 | 20,2 |
| `Q1_0_ROCMFPT` | 5,57 GiB | 273 | 20,2 |

Datos adicionales citados por AtomicChat para su edición sin censura: rechazos en su conjunto de prompts dañinos de 24 de 24 a 0 de 24, sin rechazos en prompts ordinarios, y MMLU de 80,2 % a 81,2 %. No se han publicado en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks estándar del modelo base.

## Requisitos de hardware

- VRAM estimada: 5,99 GB para el modelo de lenguaje en `Q1_0_ROCMFPT`; 0,93 GB adicionales si se usa la torre de visión en BF16.
- Hardware validado: AMD Strix Halo con Radeon 8060S vía Vulkan (rendimiento rápido) y CPU (correcto pero lento). ROCm/HIP y otras GPUs no han sido probados según el autor.
- Cabe en GPUs de consumo con al menos 6-8 GB de memoria dedicada o unificada, siempre que se use el fork ROCmFPX; en GPUs NVIDIA no hay validación reportada.
- Despliegue: exclusivamente mediante el fork ROCmFPX de llama.cpp (rama `rocmfpx-sub2`) compilado con `-DGGML_VULKAN=ON`; `llama-server` y `llama-cli` del fork. Upstream llama.cpp no carga el formato.
- Throughput medido: 273 tokens/s de prompt y 20,2 tokens/s de generación en Strix Halo con Vulkan; latencia no reportada de forma explícita.
- Ajustes recomendados: `-ngl 99 -fa on -c 32768 -np 1 --jinja`, temperatura 1.0, top-p 0.95, top-k 20, min-p 0 en modo thinking; temperatura 0.7, top-p 0.8, top-k 20, min-p 0, presence-penalty 1.5 en modo no-thinking.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / bits | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B Uncensored ROCmFPX (este) | ≈26,9B | 262.144 | GGUF ternario 1,75 bits | Apache-2.0 | Hugging Face, requiere fork ROCmFPX |
| Ternary Bonsai 2.5 27B (Prism ML) | ≈26,9B | 262.144 | GGUF ternario `PTQ1_0` | Apache-2.0 | Hugging Face, fork de llama.cpp de Prism ML |
| Ternary Bonsai 2.5 27B Uncensored (AtomicChat) | ≈26,9B | 262.144 | GGUF ternario `PTQ1_0` | Apache-2.0 | Hugging Face, fork de Prism ML |
| Qwen3.8-27B (modelo base) | ≈27B | no disponible en esta ficha | safetensors / GGUF estándar | Apache-2.0 | Hugging Face |

Las tres variantes Bonsai comparten pesos ternarios y contexto; difieren en el empaquetado (1,75 frente a 2 bits efectivos), el tamaño en disco (5,99 frente a 7,67 GB) y la edición de alineación. El modelo base Qwen3.8-27B ocupa bastante más espacio al no ser ternario. No se dispone de comparación con otros modelos ternarios de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Requiere un fork no oficial de llama.cpp (ROCmFPX); upstream no carga el formato `Q1_0_ROCMFPT`, lo que limita la portabilidad y el soporte a largo plazo.
- Solo validado en Strix Halo con Vulkan y en CPU; ROCm/HIP y GPUs NVIDIA, AMD discretas o Apple Silicon no han sido probados.
- El procesamiento de prompt es un 11 % más lento que el archivo `Q2_0` estándar, lo que penaliza cargas de trabajo con prompts largos.
- La variante sin censura responde a solicitudes que el modelo original rechaza; el autor declara explícitamente que la responsabilidad de uso recae en el operador. Riesgo elevado en producción orientada al público.
- Riesgo de alucinación inherente a los modelos de 27B, agravado por la cuantización ternaria: la coincidencia de token superior es del 96,5 % frente al original, con KL de 0,0046.
- No hay información sobre idiomas soportados ni sobre sesgos específicos del modelo base en la documentación disponible.
- La licencia Apache-2.0 permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE.txt`; el modelo deriva de Qwen3.8-27B de Alibaba Cloud (Apache-2.0) y de la edición de AtomicChat (Apache-2.0).
- El modo thinking está activado por defecto y consume tokens adicionales; hay que reservar presupuesto de generación suficiente (por ejemplo, `-n 16384`) para evitar respuestas truncadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Ternary-Bonsai-2.5-27B-Uncensored-ROCmFPX
- Modelo base de Prism ML: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Versión sin censura de AtomicChat: https://huggingface.co/AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
