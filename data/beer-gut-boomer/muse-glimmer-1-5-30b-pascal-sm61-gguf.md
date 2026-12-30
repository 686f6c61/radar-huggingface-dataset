# Beer-Gut-Boomer/Muse-Glimmer-1.5-30B-Pascal-sm61-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Pascal-sm61-GGUF es una cuantización GGUF publicada por Beer-Gut-Boomer (bajo el proyecto "Pascal Factory") del modelo base ggml-org/Muse-Glimmer-1.5-30B-GGUF. Su propósito no es crear un modelo nuevo, sino re-cuantizar los pesos para que funcionen de forma eficiente en GPUs NVIDIA Pascal (`sm_61`), como GTX 1080 Ti, Tesla P40 o Quadro P6000, que no tienen soporte nativo para BF16 ni para los formatos de cuantización modernos (IQ*, Q3_K, Q5_K).

El modelo está etiquetado para la tarea `image-text-to-text`, lo que indica capacidades de entrada multimodal (imagen y texto) según los metadatos del repositorio. La cuantización se ha realizado mediante un pipeline en cuatro fases que incluye upcast a BF16, calibración con `llama-imatrix` en FP64, adaptación opcional con QDoRA/LoRA y una requantización de una sola pasada a formatos lineales (Q4_K, Q6_K, Q8_0) compatibles con las instrucciones DP4A de Pascal.

Es relevante para desarrolladores que quieran ejecutar modelos de ~30B en hardware legacy de forma local: el repo ofrece variantes desde 15,25 GiB (Q4_K_M) hasta 27,58 GiB (Q8_0), permitiendo inferencia en GPUs de 22-24 GB de VRAM o mediante tensor-split en dos GTX 1080 Ti.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre de archivo menciona tensores "SSM" en los metadatos de la model card, lo que sugiere componentes de estado; no se confirma arquitectura completa) |
| Parámetros totales | 30B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (presupuesto de razonamiento) / 32.768 tokens de contexto, según la model card |
| Tipos de cuantización | Q4_K_M, Q6_K, Q8_0 (más una variante LoRA Q4_K_M); tensores internos Q4_K, Q6_K, F32 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3 estándar) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo original Muse-Glimmer-1.5-30B más allá de las referencias a "SSM" (state space models) cuando se describe qué tensores se mantienen en F32. Tampoco se describe el proceso de entrenamiento original (datos, tokens, RLHF/DPO). Lo que sí documenta es el pipeline de cuantización/optimización aplicado por Beer-Gut-Boomer en cuatro etapas: (1) upcast sin pérdida a BF16 maestro usando FP64 para escalas, (2) adaptación opcional QLoRA/QDoRA con Straight-Through Estimator sobre Q4_K y merge en FP64, (3) calibración `llama-imatrix` sobre el maestro BF16 con un corpus de coding + Python + general, y (4) cuantización lineal en una sola pasada a formatos Pascal `sm_61` (Q4_K, Q6_K, Q8_0) sin tensores BF16/F16 en el tronco.

Se distinguen cuatro tiers de optimización según el archivo. Por ejemplo, `muse-glimmer-1.5-30b-PF-Q8_0.gguf` corresponde a Tier-3 (FP64 imatrix + QDoRA con 250 pasos y merge FP64), mientras que Q4_K_M y Q6_K son Tier-2 (solo FP64 imatrix + requantización Pascal). El header menciona "always-thinking long-horizon reasoning" con 32.768 tokens de presupuesto `think`, lo que sugiere modo de razonamiento extendido mediante etiquetas think.

## Capacidades

- Generación de texto conversacional en modo instructivo (pipeline `image-text-to-text`, `conversational`).
- Procesamiento de entrada imagen + texto (según el `pipeline_tag` del repositorio, aunque la model card no detalla qué tipo de imagenes ni benchmarks multimodales).
- Razonamiento de largo horizonte con presupuesto de 32.768 tokens (etiquetas think).
- Asistencia de programación y Python (mencionado en el corpus de calibración).
- Soporte de tool calling / function calling (listado en "Suggested Uses").
- Contexto largo para chat local (32.768 tokens).
- No se declaran capacidades de audio, video ni generación de imágenes.

## Casos de uso

- **Inferencia local en GPUs Pascal**: ejecutar un modelo de ~30B en una Tesla P40, Quadro P6000 o GTX 1080 Ti mediante Q4_K_M (~15,25 GiB) o Q6_K (~21,90 GiB), aprovechando DP4A `sm_61`.
- **Chat conversacional de contexto largo en una sola máquina**: gracias a la ventana de 32.768 tokens, mantener conversaciones multi-turno extensas sin truncado agresivo en hardware de 24 GB.
- **Asistencia de código local**: usar el modelo en modo Q8_0 (Tier-3 con QDoRA) para autocompletado y generación de scripts Python cuando no se quiere usar servicios en la nube.
- **Razonamiento de largo horizonte con etiquetas think**: el presupuesto de 32.768 tokens de pensamiento permite tareas de planificación y análisis multi-paso en local.
- **Tool calling en flujos agenticos locales**: integrarlo en agentes sencillos que ejecuten herramientas vía function calling, con la latencia típica de llama.cpp en GPU legacy.
- **Entrada multimodal ligera**: pipelines image-text-to-text para descripción o QA sobre imágenes en entornos sin acceso a modelos multimodales más grandes.
- **Reproducibilidad de hardware legacy**: despliegue en flotas con CUDA 12.6-12.9 y driver 580 LTS donde los modelos BF16 modernos no funcionan de forma nativa.
- **Entornos x86 con AVX1/F16C**: hosts sin GPU moderna que aún pueden ejecutar Q4_K_M en CPU con llama.cpp (rendimiento mucho menor que en GPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: Q4_K_M 15,25 GiB, Q6_K 21,90 GiB, Q8_0 27,58 GiB y LoRA Q4_K_M 16,70 GiB (sin contar KV cache ni overhead).
- **GPU recomendadas**: Dual GTX 1080 Ti (22 GB) con tensor-split para Q4_K_M; Tesla P40 o Quadro P6000 (24 GB) para Q4_K_M y Q6_K; Q8_0 requiere >28 GB, fuera de esas tarjetas.
- **Consumer GPU**: sí en GTX 1080 Ti (11 GB) solo con cuantizaciones más pequeñas no incluidas en el repo; para Q4_K_M (~15,25 GiB) hace falta dual 1080 Ti o GPU de 24 GB. En Pascal consumer con 8-11 GB no caben estas variantes.
- **Despliegue**: compatible con llama.cpp, Ollama y el Hub de Hugging Face (etiqueta `endpoints_compatible`); no se menciona soporte explícito en vLLM ni TGI por parte del autor.
- **Requisitos de software**: driver NVIDIA 580 LTS (o `nvdriver` P2P) y CUDA 12.6-12.9 (<13.0); hosts x86 con AVX1 y F16C.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Pascal-sm61-GGUF (esta ficha) | 30B (sin verificar) | 32.768 | Apache 2.0 | Hugging Face (GGUF) | Optimizado para Pascal `sm_61` con QDoRA/imatrix |
| ggml-org/Muse-Glimmer-1.5-30B-GGUF (modelo base GGUF) | 30B | no disponible en la info | no disponible en la info | Hugging Face (GGUF) | Fuente original; sin optimización Pascal específica documentada aquí |
| Otras cuantizaciones Q4_K_M de 30B (por ejemplo, familias Mistral/Llama 30B) | ~30B | variable | según modelo base | GGUF/Q4_K_M | Comparación genérica; no se aportan cifras concretas |

No se dispone de datos de benchmarks para comparar rendimiento real frente a alternativas.

## Limitaciones y advertencias

- No hay benchmarks publicados: no se puede verificar calidad tras la requantización Pascal ni comparar numéricamente con el base.
- El "always-thinking" con 32.768 tokens de pensamiento puede aumentar latencia y consumo de VRAM/contexto en prompts simples.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base ggml-org/Muse-Glimmer-1.5-30B-GGUF y las condiciones del autor de la cuantización.
- Los formatos IQ*, Q3_K, Q5_K y BF16/F16 están excluidos: el autor advierte que estos pesos no funcionan bien en Pascal o no se ofrecen; no intentar mezclar con cuantizaciones de otras fuentes.
- Dependencia de driver 580 LTS y CUDA 12.6-12.9 (<13.0): versiones más nuevas pueden romper la compatibilidad según el autor.
- Nombres de archivo con `-PF-Q4_K_M.gguf`: el sufijo `Q4_K_M` es por interoperabilidad con Ollama/llama.cpp; los tensores reales son Q4_K + Q6_K + F32.
- Riesgo de alucinación típico de modelos de ~30B cuantizados a 4 bits: la pérdida de precisión puede afectar tareas sensibles.
- Idiomas soportados no declarados; no se garantiza buen rendimiento en castellano u otros idiomas.
- Recuento de parámetros sin verificar (advertencia explícita del Hub): no inferir VRAM exacta de esa cifra.

## Enlaces

- [Hugging Face: Beer-Gut-Boomer/Muse-Glimmer-1.5-30B-Pascal-sm61-GGUF](https://huggingface.co/Beer-Gut-Boomer/Muse-Glimmer-1.5-30B-Pascal-sm61-GGUF)
- [Modelo base GGUF: ggml-org/Muse-Glimmer-1.5-30B-GGUF](https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF)
- [Visual sm_61 Hub & GPU Finder](https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html)
- [Colección Tier Collection (GP102 Flagship)](https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp102-flagship-tier-1148-gb-6b28a1b89c724b64abd44f31)
- [Colección completa sm_61 Suite](https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120)
- [Pipeline FP64 (documentación)](https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html)
