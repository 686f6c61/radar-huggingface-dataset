# ebfio/Ergo-Parallax-FLARE

## Resumen

Ergo-Parallax-FLARE es un núcleo de ejecución (runtime core) preparado por el usuario ebfio para el modelo Amazon Ergo de 1,1 billones de parámetros (1.1T), distribuido en el repositorio de Hugging Face `ebfio/Ergo-Parallax-FLARE`. No se trata de un checkpoint estándar, sino de un paquete que combina pesos preparados, kernels CUDA compilados para arquitecturas específicas y grafos de ejecución capturados, orientado a ejecutar el modelo completo en una única GPU NVIDIA GB300 Blackwell Ultra (SM103, 250,7 GiB de HBM3e) junto con memoria Grace LPDDR5X (496 GiB) sobre NVLink-C2C.

El modelo base, Amazon Ergo, es una arquitectura MoE de 1,1T de parámetros totales con 55B activos, 64 capas, 256 expertos enrutados más 1 experto compartido con activación ReLU², y una ventana de contexto nativa de 1.048.576 tokens. Este runtime añade decodificación especulativa de 5 capas Ergo-dspark (k = 7), un anillo de borrador aislado en BF16 exacto con SWA-8192 y compresión de KV en CPU sin pérdidas mediante 172 campos Selene ZKV1.

Su relevancia radica en que permite inferencia del modelo completo en precisión MXFP4 nativa (4,25 bpw) sin recuantización, con determinismo bit-exacto en decodificación y verificación especulativa, y con un consumo energético controlado dentro del sobre de 1.600 W del módulo GB110 en DGX Station GB300. El repositorio ocupa 593,5 GB y emplea la licencia amazon-ergo-open-weights-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos enrutados + 1 experto compartido ReLU², 64 capas) |
| Parametros totales | 1,1T (1.1 billones) |
| Parametros activos | 55B |
| Longitud de contexto | 1.048.576 tokens nativos; KV activo en GPU de 294.912 tokens (2.304 páginas, 10,69 GiB) |
| Tipos de cuantizacion | MXFP4 nativo (4,25 bpw) para expertos enrutados; BF16 para el anillo de borrador; FP8 para KV en GPU |
| Idiomas soportados | No disponible |
| Licencia | amazon-ergo-open-weights-license (etiquetada como "other") |
| Formato de pesos | Formato propietario Flare (pesos preparados + kernels CUDA compilados + grafos de ejecución capturados); no compatible con Transformers, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base Amazon Ergo emplea una arquitectura MoE con 64 capas, 256 expertos enrutados y un experto compartido con activación ReLU², con 55B parámetros activos sobre 1,1T totales. La ventana de contexto nativa alcanza 1.048.576 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El componente diferencial de este repositorio es el runtime Flare: un núcleo de ejecución para una sola GPU que integra decodificación especulativa de 5 capas Ergo-dspark con k = 7, un anillo de borrador aislado en BF16 exacto con SWA-8192, y compresión de KV en CPU sin pérdidas mediante 172 campos Selene ZKV1. La versión v3 del runtime introduce tres correcciones: coherencia de caché Blackwell PDL (eliminación de lecturas `__ldg` en `ergo_split_down.cu`), determinismo bit-exacto en decodificación y verificación especulativa (jitter de logits reducido de 3,07–5,18 a 0,000000 mediante acumulación int64 Q31.32 y compactación sin atómicos), y rangos ampliados de temperatura (1e-4 a 1,5) y top_p (0,01 a 1,0).

## Capacidades

- Generación de texto con contexto nativo de hasta 1.048.576 tokens.
- Razonamiento y generación de código, con rendimiento medido en tareas de coding (145,68 ± 3,87 tok/s en C=1 con T=0,0).
- Decodificación especulativa integrada mediante Ergo-dspark (5 capas, k = 7) con verificación determinista bit-exacta.
- Soporte de tool calling y function calling, con resiliencia ante JSON malformado (ignora bloques vacíos de etiquetas ctrl3/ctrl4 y elimina comas finales antes de `}`/`]` fuera de literales de cadena).
- Compresión de KV en CPU sin pérdidas (Selene ZKV1, ratios de 1,59× a 2,63×).
- Caché de prefijos en Grace (48 GiB en modo autónomo, 36 GiB con selene-manager).
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de código en producción: el modelo soporta tool calling con resiliencia ante JSON malformado (corrección tagged_json_resilience), lo que permite integrarlo en pipelines de CI/CD y agentes de código que invocan herramientas externas sin abortos HTTP 500 por comas finales o bloques vacíos.
- Procesamiento de documentos extensos: con 1.048.576 tokens de contexto nativo y caché de prefijos en Grace de 48 GiB, es adecuado para analizar repositorios completos, libros técnicos o expedientes largos en una sola pasada sin truncamiento.
- Asistentes de razonamiento multi-paso: la decodificación especulativa con determinismo bit-exacto (jitter 0,000000) garantiza reproducibilidad en tareas de agentes donde la consistencia entre ejecuciones es crítica.
- Servicio de inferencia de alto rendimiento en un solo nodo: con 218,13 ± 34,46 tok/s agregados en C=8 y 0 errores, es viable para servir múltiples peticiones concurrentes en un DGX Station GB300 sin GPU auxiliar RTX.
- Investigación sobre arquitecturas MoE a gran escala: el runtime expone el modelo completo en precisión MXFP4 nativa sin recuantización, útil para estudiar comportamiento de expertos enrutados y escalado de contexto.
- Despliegue con restricciones energéticas: el consumo medido (695,1 W de media en GPU, 890,5 W de media en módulo) dentro del sobre de 1.600 W permite operar en entornos con presupuesto térmico y eléctrico acotado.
- Evaluación de técnicas de decodificación especulativa: el anillo de borrador BF16 exacto con SWA-8192 sirve como banco de pruebas para comparar estrategias de draft y verificación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| C=1 coding, 1.600 W (v3, T=0,0, n=3) | 145,68 ± 3,87 tok/s |
| C=1 coding, 1.600 W (v1) | 158,15 ± 16,76 tok/s |
| C=8 agregado E2E (1.600 W, n=2) | 218,13 ± 34,46 tok/s (rango 193,76–242,50; 34,43 ± 1,50 por petición; 0 errores) |
| Prefill en frío (~24K) | 2.060,47 ± 3,35 tok/s |
| Prefill en frío (~49K) | 2.042,12 ± 23,88 tok/s |
| Consumo GPU (pico) | 695,1 W media / 735,9 W instantáneo |
| Consumo módulo (pico) | 890,5 W media / 933,3 W instantáneo |
| Frecuencia | 2.070,0 MHz estable, 0 sw_power_cap |
| Arranque en frío | 60–64 s |
| Jitter de logits en decodificación/verificación | 0,000000 (6/6 byte-idénticos en 5 prompts) |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU obligatoria: 1× NVIDIA GB300 Blackwell Ultra (SM103, 250,7 GiB HBM3e) junto con Grace LPDDR5X (496 GiB) sobre NVLink-C2C, en plataforma DGX Station GB300 (aarch64).
- No cabe en GPU de consumo: el modelo completo requiere 319,64 GiB de pesos mapeados en Grace más los pesos en HBM, muy por encima de cualquier RTX 4090 o similar.
- GPU auxiliar: no requiere RTX PRO 6000; de hecho, el diseño libera los 96 GB de la RTX y desbloquea el sobre completo de 1.600 W del módulo GB110 cuando no hay tarjeta RTX instalada (o 1.250–1.400 W con tarjeta RTX limitada mediante opensloshd).
- Memoria de host: reserva de RAM de 48 GiB en modo autónomo o 36 GiB con selene-manager activo (arena de 24 GiB en /dev/shm); ajustar `[prefix_cache] memory = "36GiB"` (9.216 slots) para mantener MemAvailable positivo.
- Almacenamiento: paquete de ~553 GiB (70 archivos nativos, máximo 10,07 GB por archivo); repositorio total de 593,5 GB.
- Opciones de despliegue: exclusivamente el binario Flare precompilado `bin/linux-aarch64/flare` (SHA-256 a3981db6…) o compilación desde `recipe/`; requiere NVIDIA/hyperflare-inference@be4092d7 con PR #710, zero_kv_pages y tagged_json_resilience. No compatible con vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (145,68 tok/s en C=1, 218,13 tok/s agregados en C=8, prefill ~2.040–2.060 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ergo-Parallax-FLARE (este) | 1,1T totales / 55B activos | 1.048.576 | amazon-ergo-open-weights-license | Solo runtime Flare en GB300 |
| Amazon-FMR/Ergo | 1,1T totales / 55B activos | 1.048.576 | amazon-ergo-open-weights-license | Checkpoint MXFP4 estándar en HF |
| Amazon-FMR/Ergo-dspark | No disponible | No disponible | No disponible | Checkpoint borrador en HF |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario: los archivos Flare no se pueden cargar con Transformers, vLLM, SGLang ni llama.cpp; para checkpoints estándar debe usarse Amazon-FMR/Ergo o Amazon-FMR/Ergo-dspark.
- Hardware muy específico: requiere una GB300 SM103 con Grace LPDDR5X sobre NVLink-C2C; no hay soporte para GPUs convencionales ni para x86.
- Dependencia de un binario y un parche concretos: el runtime exige NVIDIA/hyperflare-inference@be4092d7 con PR #710, zero_kv_pages y tagged_json_resilience; versiones distintas pueden romper la ejecución.
- Licencia restrictiva: amazon-ergo-open-weights-license (etiquetada como "other"); deben revisarse los términos antes de cualquier uso comercial.
- Idiomas soportados no disponibles: no se documenta cobertura multilingüe.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Gestión de memoria delicada: la convivencia con selene-manager exige ajustar la caché de prefijos a 36 GiB para evitar fallos por agotamiento de RAM de host.
- El repositorio tiene 0 descargas y 1 like, lo que indica un despliegue muy reciente y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ebfio/Ergo-Parallax-FLARE
- Rama gb300: https://huggingface.co/ebfio/Ergo-Parallax-FLARE/tree/gb300
- Modelo base Amazon-FMR/Ergo: https://huggingface.co/Amazon-FMR/Ergo
- Borrador Amazon-FMR/Ergo-dspark: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Runtime NVIDIA/hyperflare-inference: https://github.com/NVIDIA/hyperflare-inference
- Utilidad opensloshd: https://github.com/ebfio/opensloshd
