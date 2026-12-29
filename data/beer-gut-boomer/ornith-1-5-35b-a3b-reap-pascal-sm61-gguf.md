# Beer-Gut-Boomer/Ornith-1.5-35B-A3B-REAP-Pascal-sm61-GGUF

## Resumen

Ornith-1.5-35B-A3B-REAP-Pascal-sm61-GGUF es una compilación comunitaria en formato GGUF v3 del modelo MoE `ornith-ai/Ornith-1.5-35B-A3B`, optimizada específicamente para GPUs NVIDIA Pascal (arquitectura `sm_61`, como la GTX 1080 Ti o la serie P40). La publica el usuario Beer-Gut-Boomer bajo su proyecto "Pascal Factory" y combina varios pasos de optimización propietarios: poda de expertos con REAP en precisión FP64, entrenamiento de recuperación posterior con KL-DoRA, calibración con I-Matrix en FP64 y una requantización final a formatos lineales compatibles con Pascal (`Q4_K`, `Q4_1`, `Q6_K`, `Q8_0` y `F32` para normas y routers).

La relevancia es doble. Por un lado, ofrece un modelo MoE de ~19.000 millones de parámetros totales (35B nomimal según el nombre, 18.985.723.008 parámetros en el Hub) en un rango de 10,68 a 15,03 GiB según la variante de poda (128, 160 o 192 expertos de 256), lo que lo hace desplegable en GPUs consumer con 16 GB o incluso 12 GB de VRAM. Por otro lado, evita formatos (`IQ*`, `F16`, `BF16`, `Q3_K`, `Q5_K`) que las GPUs Pascal ejecutan de forma ineficiente o no soportan mediante kernels optimizados en llama.cpp.

Es importante señalar que se trata de una versión de pruebas comunitarias previa a una suite completa de benchmarks `N=200`: el autor declaró que las verificaciones automáticas de `pf-foundry` pasaron con `issues=0`, pero que los resultados de GSM8K, ARC-C, MMLU-Pro y HumanEval aún no han sido publicados. El repositorio aún no tiene descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (archivo GGUF etiquetado `qwen35moe`, 753 tensores), con capas SSM según los routers/normas F32 mencionados en el pipeline de requantización |
| Parametros totales | 18.985.723.008 (~19B); nombre comercial del modelo base "35B-A3B" |
| Parametros activos | No disponible en la información proporcionada (A3B sugiere ~3B activos) |
| Longitud de contexto | 128K (indicado en el nombre de archivo `PF-128K`, no verificado en metadatos) |
| Tipos de cuantizacion | GGUF v3: `Q4_K`, `Q4_1`, `Q6_K`, `Q8_0` + `F32` en normas/routers/SSM; cero `BF16`/`F16`/`IQ*`/`Q3_K`/`Q5_K`/`F64` en disco |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3) |
| Variantes publicadas | REAP-128 (10,68 GiB), REAP-160 (12,85 GiB), REAP-192 (15,03 GiB), etiquetadas todas `Q4_K_M` |
| Repo size | 41,4 GB |
| Fecha de creación | 2026-12-28 |
| Pipeline HF | No disponible |
| Autor | Beer-Gut-Boomer (Pascal Factory) |
| Modelo base | ornith-ai/Ornith-1.5-35B-A3B |

## Arquitectura y entrenamiento

El modelo base es un MoE con 256 expertos, del que se derivan tres variantes con poda REAP que retienen 128, 160 y 192 expertos respectivamente. La poda se realizó con el método Lasby REAP evaluando la saliencia de expertos en precisión FP64 sobre un modelo maestro afinado con DoRA. Tras la poda, se entrenó un adaptador `KL-DoRA` de recuperación para mitigar la pérdida de calidad y se fusionó en FP64 con los pesos podados.

La cuantización final es una requantización en una sola pasada a formatos compatibles con `sm_61` tras calibrar con un `imatrix` acumulado en FP64 sobre pesos maestros en F32. El objetivo es evitar kernels ineficientes en Pascal: se eliminan IQ*, Q3_K, Q5_K, F16 y BF16, y se mantiene F32 en normas, routers y capas SSM, y Q4_K/Q4_1/Q6_K/Q8_0 en las proyecciones lineales. El nivel de optimización se clasifica como "Tier-4" en la nomenclatura interna de Pascal Factory (Tier-1: solo requantización; Tier-2: I-Matrix FP64; Tier-3: DoRA/LoRA + fusión FP64; Tier-4: poda REAP + recuperación KL-DoRA + I-Matrix FP64).

Datos de entrenamiento del modelo original (tokens totales, composición del dataset, si hubo RLHF/DPO o RLHF posterior) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional (tag `conversational` en metadatos).
- Compatibilidad con `endpoints_compatible` (tag de Hugging Face) para despliegue vía Inference Endpoints.
- Razonamiento multi-paso presumiblemente limitado por la cuantización 4-bit, aunque no hay eval publicada.
- Encoding/decoding con ventana de hasta 128K según el nombre del archivo.
- Capacidades de MoE con expertos podados: 128, 160 o 192 de 256 rutean el top-k habitual.
- Todas las demás capacidades (tool calling, agents, matemáticas, código, visión, audio, modo thinking) no están documentadas en la información proporcionada.

## Casos de uso

- **Generación de texto en GPUs Pascal de gama alta**: modelos como la GTX 1080 Ti (11 GB) o la Tesla P40 (24 GB) pueden ejecutar las variantes REAP-128 (10,68 GiB) y REAP-160 (12,85 GiB) cargando los pesos en VRAM sin offload, lo que permite obtener rendimiento MoE con 3B activos sobre hardware de 2017.
- **Investigación sobre poda de expertos en MoE**: las tres variantes REAP con distinto número de expertos permiten medir el trade-off calidad frente a la pérdida de expertos, útil para estudiar métodos de compresión selectiva de MoE.
- **Servidores de inferencia sobre Tesla P40**: despliegue vía `llama.cpp` con cuantizaciones Q4_K e instrucciones `dp4a`, soportadas nativamente por Pascal, para prototipos conversacionales offline en entornos sin GPUs recientes.
- **Reproducción de pipelines de cuantización**: los scripts y los `.audit.json` permiten reproducir la cadena FP64 imatrix → requantización `sm_61` y validar su impacto en memoria y precisión, útil como material didáctico para ingeniería de cuantización.
- **Chat conversacional de contexto medio en aplicaciones de escritorio**: la ventana de 128K permite manejar documentos largos en una sola pasada si la variante de poda elegida ajusta a la VRAM disponible.
- **Benchmarking comunitario reproducible**: el autor solicita resultados de GSM8K, ARC-C, MMLU-Pro y HumanEval para completar la evaluación pendiente, por lo que cualquier investigador con una Pascal puede contribuir con resultados válidos para la ficha del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ha ejecutado la suite `N=200` sobre estos pesos y que se trata de una versión release temprana para tests comunitarios en GPUs `sm_61`.

## Requisitos de hardware

- **VRAM estimada para inferencia**:
  - REAP-128 (10,68 GiB de pesos): ~11-12 GB con overhead de KV cache para prompts cortos.
  - REAP-160 (12,85 GiB): ~13-14 GB.
  - REAP-192 (15,03 GiB): ~16 GB.
  - KV cache para 128K de contexto puede añadir varios GB dependiendo de la longitud efectiva usada; no disponible el número exacto.
- **GPUs recomendadas**:
  - Tesla P40 (24 GB, `sm_61`): variantes REAP-160 y REAP-192 sin problema.
  - GTX 1080 Ti (11 GB): REAP-128 en el límite.
  - RTX 3090/4090 (24 GB): también compatibles aunque no son el target de optimización (kernels Ampere/Ada son igual o mejor).
  - GPUs Pascal de consumo como GTX 1060 (6 GB) o GTX 1070 (8 GB): no caben los pesos en VRAM, requerirían offload parcial.
- **Opciones de despliegue**: `llama.cpp`, `Ollama` y cualquier runtime basado en GGUF compatible con MoE y `dp4a`. `vLLM` no se menciona en la información.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-REAP-Pascal-sm61-GGUF (REAP-128) | ~19B totales (128/256 expertos) | 128K | Apache 2.0 | GGUF, repo 41,4 GB | Optimizado para `sm_61`, 10,68 GiB por archivo |
| Ornith-1.5-35B-A3B-REAP-Pascal-sm61-GGUF (REAP-160) | ~19B totales (160/256 expertos) | 128K | Apache 2.0 | GGUF | 12,85 GiB |
| Ornith-1.5-35B-A3B-REAP-Pascal-sm61-GGUF (REAP-192) | ~19B totales (192/256 expertos) | 128K | Apache 2.0 | GGUF | 15,03 GiB |
| `ornith-ai/Ornith-1.5-35B-A3B` (modelo base) | 35B-A3B nominales | No disponible en la información | No disponible | Pesos del upstream | Sin poda REAP, presumiblemente más pesado en memoria y sin cuantización optimizada para Pascal |

Otras alternativas de la misma categoría (MoE de ~3B activos en GGUF para GPUs viejas como Mixtral 8x7B Q4, Qwen MoE o modelos Gemma MoE) no están mencionadas en la información proporcionada y no se comparan aquí para evitar datos no verificados.

## Limitaciones y advertencias

- **Versión comunitaria sin evaluación completa**: la suite `N=200` no se ha ejecutado. Cualquier uso en producción debe ir precedido de una evaluación propia de calidad.
- **Poda REAP**: las variantes 128 y 160 expertos retienen solo 50% y 62,5% del total de expertos respectivamente, lo que introduce degradación de calidad no cuantificada.
- **Cuantización 4-bit agresiva**: Q4_K con algunos Q4_1 puede afectar a capacidades de razonamiento, matemáticas y código.
- **Sesgos**: no disponibles; dependerán del dataset de entrenamiento del modelo base, no documentado en la ficha.
- **Riesgo de alucinación**: elevado en un modelo sin eval publicada y cuantizado; no usar para dominios críticos sin validación.
- **Idiomas**: no especificados; asumir inglés dominante hasta confirmar.
- **Licencia Apache 2.0 del repo**, pero el modelo base `ornith-ai/Ornith-1.5-35B-A3B` tiene su propia licencia no confirmada; verificar antes de uso comercial.
- **Compatibilidad**: los kernels optimizados son específicos para `sm_61`; en GPUs más nuevas suelen funcionar mejor los GGUF estándar (Q4_K_M sin requantización Pascal).
- **Repositorio sin tracción**: 0 descargas y 0 likes en el momento de creación de esta ficha; verificar integridad con `sha256sum -c SHA256SUMS.txt`.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Ornith-1.5-35B-A3B-REAP-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Colección Pascal Factory: https://huggingface.co/Beer-Gut-Boomer/pascal-sm-61-tuned-llm-and-engine-suite-6b201cb3437f5c528d392120
- Guía visual `sm_61`: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
