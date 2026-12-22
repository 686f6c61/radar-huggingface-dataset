# LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v13-GGUF

## Resumen

GeoField-Qwen4-35B-A3B-v13 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen4-35B-A3B, desarrollado por LuminaryAnalytics, distribuido en formato GGUF para inferencia local. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 56.376.690.560 parametros totales y aproximadamente 3B parametros activos, orientado a razonamiento, generacion de codigo, capacidades agenticas y vision multimodal.

El modelo destaca por combinar un entrenamiento mediante RLVR (Reinforcement Learning with Verifiable Rewards) sobre tres flujos de datos (Python/JS/Rust agentico multi-archivo, LiveCodeBench y DAPO-Math) con un LoRA quirurgico de solo 22,61M de parametros (0,06% del modelo base) aplicado unicamente sobre el backbone denso. Mantiene intactas las capacidades de vision multimodal y la decodificacion especulativa MTP (Multi-Token Prediction).

La relevancia actual reside en que el autor reporta un promedio macro del 80,87% en tres benchmarks Tier-1 (AIME 24+25, GPQA-Diamond y LiveCodeBench-v6) con solo 3B parametros activos, lo que permite ejecutar el modelo en GPUs de consumo (16 GB de VRAM con cuantizacion Q2_K) a velocidades superiores a 180 tok/s. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con vision multimodal y MTP (Multi-Token Prediction); backbone denso con LoRA quirurgico |
| Parametros totales | 56.376.690.560 (~56,4B) |
| Parametros activos | ~3B (segun el nombre del modelo y la model card) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de `llama-server` con `-c 32768`); no se especifica el maximo oficial del modelo base |
| Tipos de cuantizacion | Q4_K_M (32,5 GiB, 3 shards), Q2_K (25,2 GiB, 2 shards), denso Q8_0, `per_layer_token_embd=q4_0`, imatrix; MTP en Q4_0, Q8_0 y BF16; vision projector en Q8_0 |
| Idiomas soportados | No disponible (la model card no detalla idiomas; el entrenamiento incluye Python, JavaScript y Rust para codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards multiples); adaptadores LoRA en BF16 disponibles en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE con ~56,4B parametros totales y ~3B activos por token. Sobre esa base, LuminaryAnalytics aplica un LoRA quirurgico de 190 objetivos (22,61M parametros, 0,06% del base) restringido al backbone denso, dejando intactos los modulos de vision multimodal y las cabezas de decodificacion especulativa MTP.

El entrenamiento combina un warm-start por convex-hull de las versiones v11 y v12 con un RLVR de tres flujos balanceados: agentico multi-archivo en Python, JavaScript y Rust; LiveCodeBench en dificultad media y alta; y DAPO-Math de dificultad alta. Se emplea imatrix para la cuantizacion y se preserva la decodificacion especulativa MTP (hasta 4 tokens draft por paso) junto con el proyector de vision, lo que permite mantener capacidades multimodales y aceleracion de inferencia tras el ajuste.

## Capacidades

- Generacion de texto, razonamiento complejo y matematicas (AIME 2024 y 2025, DAPO-Math).
- Generacion de codigo en Python, JavaScript y Rust, incluyendo tareas multi-archivo y agenticas.
- Modo de razonamiento extendido ("thinking") con ventana de 16K tokens para benchmarks tipo AIME y LiveCodeBench.
- Modo no-thinking de baja latencia (hasta 215,4 tok/s en Q4_K_M con vision y MTP).
- Vision multimodal mediante proyector Q8_0 (`mmproj`), con resultados reportados de 3/3 en tareas de vision.
- Capacidades agenticas: lecturas paralelas (81,2% en Polyglot-16), parada limpia (100% en tareas aprobadas), sin lecturas distractoras ni acciones posteriores al acierto.
- Decodificacion especulativa MTP integrada (draft heads en Q4_0, Q8_0 y BF16).
- Compatible con endpoints (tag `endpoints_compatible`) y uso conversacional.
- Soporte de tool calling / function calling: no se detalla explicitamente en la informacion disponible, aunque el tag `agentic` y el entrenamiento agentico sugieren soporte; no confirmado.

## Casos de uso

- Asistente de programacion multi-archivo en local: el modelo puede editar y razonar sobre proyectos con archivos Python, JavaScript y Rust, ejecutandose en una GPU de consumo con Q2_K (16 GB) o Q4_K_M (32,5 GiB en 3 shards), lo que lo hace adecuado para entornos de desarrollo sin acceso a la nube.
- Razonamiento matematico y cientifico asistido: con modo thinking de 16K tokens y resultados reportados de 83,33% en AIME 24+25 y 79,29% en GPQA-Diamond, puede emplearse en tutoria o resolucion de problemas de nivel competicion y posgrado.
- Agentes autonomos de codigo en pipelines CI/CD: las capacidades agenticas verificadas (parada limpia, sin lecturas distractoras, lecturas paralelas) permiten integrarlo en flujos de reparacion automatica de tests o refactorizacion con verificacion.
- Analisis de imagenes y documentos tecnicos: el proyector de vision Q8_0 permite procesar capturas, diagramas o documentacion escaneada junto con texto, con velocidades reportadas de 259-267 tok/s en tareas de vision.
- Inferencia de baja latencia en produccion: el modo no-thinking con MTP alcanza 215,4 tok/s en Q4_K_M, adecuado para autocompletado, chatbots o clasificacion en tiempo real sobre GPU consumer.
- Evaluacion y benchmarking reproducible: el repo incluye JSONs de benchmarks y scripts de `llama-server`, lo que facilita replicar resultados en entornos de investigacion.
- Despliegue en hardware limitado: la variante Q2_K (25,2 GiB, 2 shards) con MTP a 187 tok/s permite servir el modelo en GPUs de 16 GB con calidad reportada de GSM8K 98,0%.

## Benchmarks y rendimiento

Resultados reportados por el autor (Q4_K_M, 3B activos, temp=0.0, sin harness en Pass@1):

| Benchmark | GeoField v11 | GeoField v12 | GeoField v13 |
|---|---|---|---|
| AIME 2025 (30, 16K think) | 70,00% | 73,33% | 25/30 (83,33%) |
| AIME 2024 (30, 16K think) | 90,00% | 90,00% | 25/30 (83,33%) |
| AIME 24+25 combinado (60) | 80,00% | 81,67% | 50/60 (83,33%) |
| LiveCodeBench-v6 (80) Pass@1 | 81,25% | 73,75% | 64/80 (80,00%) |
| LiveCodeBench-v6 (80) 2-turn | 87,50% | 82,50% | 68/80 (85,00%) |
| GPQA-Diamond (198) | 77,78% | 81,31% | 157/198 (79,29%) |
| Promedio macro Tier-1 | 79,68% | 78,91% | 80,87% |
| Polyglot-16 (Py+JS+Rust) | — | — | 11/16 limpio |
| GSM8K (no-thinking, Q4_K_M) | — | — | 96,0% |
| HumanEval (no-thinking, Q4_K_M) | — | — | 93,90% |
| LiveCodeBench-v6 no-thinking | — | — | 63,75% |
| GSM8K (Q2_K) | — | — | 98,0% |
| LiveCodeBench-v6 no-thinking (Q2_K) | — | — | 57,50% |

Rendimiento de inferencia reportado: Q4_K_M con vision y MTP a 215,4 tok/s; Q2_K con MTP a 187,0 tok/s pico; vision a 259-267 tok/s.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere ~32,5 GiB (3 shards) mas overhead de contexto y proyector de vision; Q2_K requiere ~25,2 GiB (2 shards).
- GPU recomendadas: para Q4_K_M, GPUs con 40-48 GB (A100 40GB, A6000, L40S) o consumer de 48 GB (RTX 4090 con offload parcial); para Q2_K, GPUs de 24-32 GB (RTX 3090/4090) con margen, o 16 GB con offload segun la model card ("16 GB GPU Fit").
- Cabe en GPU consumer: si, en Q2_K para 24 GB y con offload en 16 GB; Q4_K_M requiere offload en GPUs de 24 GB.
- Opciones de despliegue: `llama-server` (ejemplo oficial con `-ngl 99 -fa on -c 32768`), llama.cpp; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 215,4 tok/s (Q4_K_M + MTP), 187,0 tok/s pico (Q2_K + MTP), 259-267 tok/s en vision (Q4_K_M).
- Decodificacion especulativa: requiere cargar `mtp-...-Q4_0.gguf` (o Q8_0/BF16) con `--spec-draft-n-max 4 --spec-draft-n-min 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| GeoField-Qwen4-35B-A3B-v13 | ~56,4B | ~3B | 32.768 (segun ejemplo) | Apache 2.0 | Fine-tune RLVR de Qwen4-35B-A3B con vision y MTP |
| Qwen/Qwen4-35B-A3B (base) | ~56,4B | ~3B | No disponible | No disponible en la info | Modelo base sin ajuste RLVR |
| GeoField v11 / v12 | ~56,4B | ~3B | No disponible | Apache 2.0 | Versiones previas; v13 supera a ambas en promedio macro Tier-1 (80,87% vs 79,68% / 78,91%) |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un fine-tune de Qwen4, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no cuantificado; los benchmarks reportados son de codigo y matematicas, no de generacion abierta factual.
- Limitaciones de contexto o idioma: el contexto verificado en el ejemplo es de 32.768 tokens; no se especifica el maximo oficial. Los idiomas soportados no estan documentados; el entrenamiento RLVR se centra en Python, JavaScript y Rust.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B (no disponible en la informacion).
- Caveats para produccion: el modelo se distribuye en GGUF con shards multiples; la decodificacion especulativa MTP requiere cargar archivos draft adicionales y flags especificos de `llama-server`. Los benchmarks son reportados por el autor sin harness externo (Pass@1 "zero harness"), lo que limita la comparabilidad directa con evaluaciones estandarizadas. El tag `vision` depende de cargar el proyector `mmproj` Q8_0. El numero de descargas (589) y likes (0) indica adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v13-GGUF
- Adaptadores LoRA BF16: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v13-Adapters
- Repositorio GitHub (codigo y benchmarks): https://github.com/LA-Rich/GeoField
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
