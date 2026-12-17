# kataguru/Deepseek-4.1-SpitTake

## Resumen

Deepseek-4.1-SpitTake es una edición modificada del formato Basalt del modelo oficial `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario kataguru. Se trata de un modelo MoE multimodal (image-text-to-text) derivado íntegramente de los pesos oficiales sin ningún tipo de entrenamiento adicional (0-SGD), cuyo objetivo es reducir el tamaño de los expertos enrutados de 269,1 GiB a 72,09 GiB (-73,2 %) mediante anchuras variables por experto (Kide V2) y cuantización mixta de tres niveles (IQ3_XXS / IQ2_XXS / IQ1_M).

El modelo conserva los 384 expertos enrutados por capa (15.360 en total, repartidos en 40 capas), el codificador de visión, el borrador especulativo DSpark y una memoria Engram FP8 sin pérdida de 188,83 GiB, con un contexto nativo de 1.048.576 tokens (1M) en MLA elástico FP8. El artefacto único ocupa 277,73 GiB y requiere una versión modificada del runtime Basalt (v9.2 Kide V2 Mixed-IQ), con un parche incluido en el repositorio.

Su relevancia radica en hacer viable la ejecución de un MoE de frontera en estaciones de trabajo con 48 GB de VRAM y 128 GB de RAM sin volcar decenas de gigabytes de expertos a SSD, manteniendo el 100 % de los expertos vivos y preservando precisión particularmente en finés y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) derivada de DeepSeek-V4.1-Flash-1214, con atención MLA, Engram y borrador especulativo DSpark |
| Parametros totales | no disponible (384 expertos enrutados por capa × 40 capas = 15.360 expertos; ancho medio ponderado n_ff de 1.179 sobre 2.304) |
| Parametros activos | no disponible (enrutamiento dinámico con min_k = 6, max_k = 12, cum_n_ff = 13.824, θ = 0,40, ρ = 0,15, pure_s_ext = true) |
| Longitud de contexto | 1.048.576 tokens (1M), MLA FP8 elástico (≤ 0,97 GiB de KV) |
| Tipos de cuantizacion | Mixta por experto en 3 niveles: IQ3_XXS (3,063 bpw), IQ2_XXS (2,063 bpw), IQ1_M (1,750 bpw); Engram en FP8 sin pérdida; tronco en FP8 |
| Idiomas soportados | Inglés (en) y finés (fi) |
| Licencia | MIT |
| Formato de pesos | `.basalt` (archivo único de 277,73 GiB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura MoE de DeepSeek-V4.1-Flash-1214, con 384 expertos enrutados por capa a lo largo de 40 capas y pesos originales en MXFP4. SpitTake aplica la compresión Kide V2 G72: en lugar de eliminar expertos completos, asigna a cada experto una anchura de neuronas personalizada entre 256 y 2.304 (redondeada a múltiplos de 256 con relleno de ceros exacto) según su saliencia ponderada por dominio, reteniendo el 49,4 % de las neuronas reales y manteniendo vivos los 384/384 expertos por capa. La cuantización se reparte en tres niveles: los 64 expertos más usados por capa en IQ3_XXS (91,9 % de anchura media, 66,0 % del tráfico de enrutamiento en finés y 61,9 % en código), los siguientes 64 en IQ2_XXS (76,5 % de anchura) y los 256 más fríos en IQ1_M (32,0 % de anchura) con imatrix de Hessiano diagonal.

No hubo entrenamiento, ajuste fino ni LoRA: el modelo es estrictamente 0-SGD y se deriva de forma matemática de los pesos oficiales. Se conservan intactos el codificador de visión (0,91 GiB), el borrador especulativo DSpark (7,43 GiB) y la memoria Engram FP8 sin pérdida (188,83 GiB), que se transmite desde NVMe mediante O_DIRECT sin consumir RAM ni VRAM. El enrutamiento dinámico cum_n_ff va incorporado en los metadatos del archivo `.basalt`, sin necesidad de variables de entorno. El tamaño total de expertos es de 72,09 GiB (1,139 bits por parámetro original; 2,225 bpw almacenados; 2,665 bpw ponderados por enrutamiento en finés).

## Capacidades

- Generación de texto y razonamiento multilingüe en inglés y finés.
- Generación de código con enrutamiento especializado (61,9 % del tráfico de los expertos calientes corresponde a código).
- Capacidades multimodales de visión (pipeline image-text-to-text) gracias al codificador de visión preservado.
- Contexto largo nativo de 1.048.576 tokens con MLA FP8 elástico.
- Decodificación especulativa mediante el borrador DSpark incluido.
- Enrutamiento dinámico de expertos con rango variable k (6 a 12) incorporado en los metadatos.
- Memoria Engram FP8 sin pérdida para recuperación de conocimiento de largo alcance.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en finés e inglés: el modelo puede gestionar conversaciones multi-turno con hasta 1M tokens de contexto, lo que permite mantener historiales extensos y documentación de producto sin truncar, con enrutamiento dinámico que activa entre 6 y 12 expertos según la complejidad de cada turno.
- Generación de código en producción: el sesgo de enrutamiento hacia código (61,9 % en expertos IQ3_XXS) y la retención del 91,9 % de anchura en los expertos calientes lo hacen adecuado para autocompletado y revisión de código en repositorios grandes que caben en el contexto de 1M tokens.
- Procesamiento de documentos largos con visión: al combinar el codificador de visión con contexto de 1M tokens, puede analizar informes escaneados, contratos o expedientes completos en una sola pasada sin fragmentación.
- Asistente de análisis para morfología finesa: la preservación de precisión en finés (2,665 bpw ponderados por enrutamiento) y el Engram sin pérdida evitan la degradación típica de cuantizaciones agresivas en lenguas con morfología rica.
- Ejecución local en estación de trabajo: con 72,09 GiB de expertos y transmisión de Engram desde NVMe, es viable en máquinas de 48 GB de VRAM y 128 GB de RAM sin volcar expertos a SSD, útil para prototipado offline con datos sensibles.
- Investigación en compresión de MoE: el modelo sirve como referencia reproducible de cuantización mixta por experto con anchuras variables, con ledger detallado por nivel y paper en Zenodo.
- Razonamiento especulativo de baja latencia: el borrador DSpark incluido permite acelerar la decodificación en despliegues interactivos donde la latencia por token es crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de compresión y de enrutamiento (tamaño de expertos, bits por peso, porcentaje de anchura retenida y cuota de enrutamiento por nivel), así como una referencia a que cuantizar Engram a Q4_0 provoca KL = 0,0509 y una pérdida de Top-1 de -6,32 pp, motivo por el que se conserva en FP8 sin pérdida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el diseño apunta a ejecución sin volcado a SSD en máquinas con 48 GB de VRAM y 128 GB de RAM, con los 72,09 GiB de expertos y el Engram de 188,83 GiB transmitido desde NVMe vía O_DIRECT (0 GiB de RAM y 0 GiB de VRAM para Engram).
- GPU recomendadas: no disponible; la model card menciona el tag `blackwell`, lo que sugiere soporte orientado a GPU Blackwell.
- Cabe en GPU de consumo: el objetivo declarado es evitar el volcado a SSD en estaciones de trabajo de 48 GB de VRAM; no se especifican modelos concretos de GPU de consumo.
- Opciones de despliegue: requiere el runtime modificado Basalt v9.2 Kide V2 Mixed-IQ, con parche incluido en `runtime/basalt_v92_patch.diff`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; se incluye borrador especulativo DSpark para acelerar la decodificación.

## Comparativa con modelos similares

| Modelo | Expertos enrutados | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Deepseek-4.1-SpitTake (G72) | 72,09 GiB (384/384 vivos, mixto IQ3_XXS/IQ2_XXS/IQ1_M) | 1.048.576 tokens | MIT | Hugging Face, runtime Basalt modificado |
| DeepSeek-V4.1-Flash-1214 (oficial) | 269,1 GiB en MXFP4 | 1M (según base) | no disponible en la información | Hugging Face |
| AdaMix (cuantización de terceros) | 141,7 GiB | no disponible | no disponible | no disponible |

SpitTake reduce el tamaño de expertos un 73,2 % frente al modelo oficial y un 49,1 % frente a AdaMix, manteniendo los 384/384 expertos vivos. No se dispone de datos de rendimiento comparativo en benchmarks para establecer diferencias de calidad.

## Limitaciones y advertencias

- Solo se declaran idiomas inglés y finés; el rendimiento en castellano u otros idiomas no está garantizado.
- El modelo no ha sido entrenado ni ajustado (0-SGD); cualquier mejora o degradación respecto al base depende exclusivamente de la compresión, no de datos adicionales.
- La cuantización agresiva en el nivel frío (IQ1_M, 32,0 % de anchura media) puede degradar tareas que dependan de expertos de cola larga.
- Requiere un runtime modificado (Basalt v9.2 Kide V2 Mixed-IQ) con parche; no es compatible con runtimes estándar como llama.cpp, vLLM u Ollama según la información disponible.
- El Engram de 188,83 GiB debe residir en NVMe y transmitirse vía O_DIRECT; el almacenamiento y el ancho de banda de disco son requisitos críticos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- La licencia MIT permite uso comercial, pero el modelo base y el runtime modificado pueden tener condiciones adicionales no detalladas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Deepseek-4.1-SpitTake
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paper en Zenodo (Part I): https://doi.org/10.5281/zenodo.25297127
- Parche de runtime: `runtime/basalt_v92_patch.diff` (incluido en el repositorio)
