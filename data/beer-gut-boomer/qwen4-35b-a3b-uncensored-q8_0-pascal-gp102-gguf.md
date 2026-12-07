# Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF es una cuantización GGUF en Q8_0 puro del modelo Qwen4-35B-A3B-Uncensored, una variante sin censura del modelo base Qwen/Qwen4-35B-A3B de Alibaba. La publica el usuario Beer-Gut-Boomer y está específicamente auditada y optimizada para GPUs NVIDIA de arquitectura Pascal (sm_61), en particular el chip GP102 presente en Quadro P6000, Tesla P40, GTX 1080 Ti y Titan Xp.

La motivación declarada es cubrir un hueco técnico: las GPUs Pascal carecen de Tensor Cores FP16/BF16 y tienen limitaciones de memoria compartida (48 KB por bloque), por lo que muchas cuantizaciones GGUF genéricas fallan al cargar o rinden mal en sm_61. Esta release garantiza pesos 100 % Q8_0 lineales más F32 en normas y routers, sin tensores BF16/FP16 en el tronco ni cuantizaciones IQ de tabla de búsqueda, lo que permite kernels MoE con `__dp4a` INT8 y `LDG.128` en el motor sFNX que la acompaña.

El paquete incluye además un drafter especulativo DFlash2 (K=7) cuantizado en Q8_0 y un proyector de visión opcional. El modelo base es un MoE de 35B de parámetros con aproximadamente 3B activos, licencia Apache 2.0 y una ventana de contexto que el autor cifra en 131K tokens para el despliegue de referencia. Es relevante para quienes quieran ejecutar un modelo grande en hardware de segunda mano de alto VRAM (P40/P6000) sin recurrir a plataformas modernas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) |
| Parametros totales | 35B (según nombre; safetensors del repo base reportan 395.158.784 en un tensor, dato parcial) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | 131K tokens (configuración de referencia del autor) |
| Tipos de cuantizacion | Q8_0 puro + F32 en normas/routers; drafter DFlash2 en Q8_0; proyector visión F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo capacidad de un modelo grande. Esta ficha se centra en la cuantización, no en el entrenamiento del base: no se dispone en la información proporcionada de detalles sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO para la variante "Uncensored".

La innovación técnica de esta release es la auditoría de cuantización para Pascal GP102: se eliminan tensores BF16/FP16 del tronco y cuantizaciones IQ/odd-bitwidth, dejando solo Q8_0 lineal y F32 en normas, lo que habilita kernels MoE con `__dp4a` y `LDG.128` sin derrames de registros (`0 B` spills) y con paridad coseno de 1.00000000. Se incluye un drafter especulativo DFlash2 de 5 capas con K=7, y el motor sFNX reparte el modelo entre varias GPUs, manteniendo 22,3 GB de embeddings en RAM de host (`FNX_NGRAM=ram`) y 36,7 GB de pesos activos en VRAM.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento matemático (declarado AIME 2024: 9/10 en muestra de 10).
- Generación de código (declarado LiveCodeBench v5_v6 pass@1 73,3 % y suite local 75 %).
- Capacidades de visión mediante el proyector opcional `mmproj-Qwen4-35B-A3B-F16.gguf`.
- Decodificación especulativa con drafter DFlash2 (K=7) para acelerar la generación.
- Despliegue multi-GPU (2, 4 u 8 tarjetas) con el motor sFNX.
- API compatible con OpenAI y Anthropic según la model card (`endpoints_compatible`).
- Variante "Uncensored": se presenta sin los filtros de alineación del base, según el nombre.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo Pascal de segunda mano: el modelo cabe en 2× Quadro P6000 o 2× Tesla P40 (48 GB) con ~3,4/2,6 GiB de VRAM libre, permitiendo ejecutar un MoE de 35B en hardware de 2016-2017 sin Tensor Cores.
- Asistente de código en un servidor headless: el motor sFNX expone API compatible con OpenAI y Anthropic, de modo que se puede conectar a editores o pipelines CI/CD que ya hablan esos protocolos.
- Generación de código con decodificación especulativa: el drafter DFlash2 K=7 acelera la salida en tareas de código, donde el autor reporta pass@1 del 73,3 % en LiveCodeBench v5_v6 (muestra de 30).
- Razonamiento matemático asistido: con 90 % declarado en AIME 2024 (N=10), es utilizable para tutoría o resolución de problemas, siempre con verificación humana.
- Procesamiento de documentos largos: la ventana de 131K tokens permite resumir o consultar contratos, informes o bases de código extensas en una sola pasada.
- Análisis de imágenes con el proyector de visión: para tareas de descripción o extracción de información de capturas y diagramas, cargando el mmproj F16 opcional.
- Experimentación con modelos sin censura: para investigación sobre comportamiento de modelos no alineados, con las advertencias legales y de seguridad correspondientes.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| LiveCodeBench v5_v6 (N=30 estratificado) | Pass@1 | 73,3 % (22/30) | Muestra pequeña |
| LiveCodeBench v5_v6 (N=30 estratificado) | Final verified pass | 90 % (27/30) | 10/10 fácil, 10/10 medio, 7/10 difícil |
| AIME 2024 (N=10) | Accuracy | 90 % (9/10) | Muestra muy pequeña |
| coding_eval_v1 (N=20, T=0,6) | Pass rate | 75 % (15/20) | Suite local propia |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K. Las muestras son reducidas y los resultados no están verificados, por lo que deben tomarse como indicativos.

## Requisitos de hardware

- VRAM total de referencia: ~42,4 GiB a 131K de contexto (36,7 GB de pesos activos + ~160 MiB/card de drafter + caché KV INT8).
- Los 22,3 GB de embeddings (`token_embd.weight` + `per_layer_token_embd.weight`) residen en RAM de host con `FNX_NGRAM=ram`, sin ocupar VRAM.
- Configuraciones validadas: 2× Quadro P6000 (48 GB) o 2× Tesla P40 (48 GB) con `FNX_NCARD=2`; 4× GTX 1080 Ti (44 GB), 4× Titan Xp (48 GB), 4× P6000 o 4× P40 con `FNX_NCARD=4`; 8× GP102 con `FNX_NCARD=8`.
- CPU: compatible con Intel Xeon E5 v2 (Ivy Bridge, 2013) y posteriores; no requiere AVX2, FMA3, BMI2 ni AVX-512.
- RAM de sistema: recomendado ≥32 GB (≥64 GB ideal); alternativa `FNX_NGRAM=disk` sobre NVMe.
- Despliegue: motor sFNX (build con `build_race.sh`, GUI opcional), servidor `python -m front.server` con UI web en el puerto 8099 y endpoints OpenAI/Anthropic. No se menciona compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- No cabe en GPUs consumer modernas de 24 GB ni en tarjetas individuales de 48 GB; requiere multi-GPU Pascal.
- Latencia y throughput: no disponibles numéricamente en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102 (esta ficha) | 35B MoE (~3B activos) | 131K (referencia) | Apache 2.0 | Cuantización Q8_0 auditada para Pascal GP102 |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (~3B activos) | no disponible | Apache 2.0 | Modelo original con alineación estándar |
| Qwen4-35B-A3B-Uncensored (variante sin cuantizar) | 35B MoE (~3B activos) | no disponible | Apache 2.0 | Variante sin censura en safetensors |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter de 5 capas | no disponible | Apache 2.0 | Drafter especulativo K=7 |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Los benchmarks declarados usan muestras muy pequeñas (N=10, N=20, N=30) y no están verificados; no son representativos de rendimiento en producción.
- La variante "Uncensored" elimina filtros de alineación: puede generar contenido ofensivo, ilegal o peligroso; requiere moderación externa y evaluación legal antes de cualquier uso público.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se ha documentado mitigación específica.
- Idiomas soportados no disponibles; el rendimiento multilingüe no está caracterizado.
- Dependencia de un motor propietario de la comunidad (sFNX) y de un drafter específico; no hay soporte confirmado en llama.cpp, vLLM, Ollama ni TGI.
- Requiere hardware Pascal multi-GPU con al menos 44-48 GB de VRAM agregada; no es desplegable en una sola GPU consumer.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de censura puede incumplir términos de servicio de plataformas o normativa sectorial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- El dato de parámetros totales del safetensors (395.158.784) corresponde a un único tensor y no al total del modelo; el total de 35B proviene del nombre y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor de inferencia multi-GPU: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Dossier de benchmarks: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race/blob/main/docs/QWEN4_35B_SFNX_DFLASH2_Z420_DOSSIER.md
- Motor sFNX original: https://github.com/johnfink8/sfnx
