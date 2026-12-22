# Modcall/NemoChonk-Flash-422B-A24B-Preview-FITQ-t3

## Resumen

NemoChonk-Flash-422B-A24B-Preview-FITQ-t3 es una cuantizacion de tipo FITQ 1.0 (perfil `t3`, 3.0 bits por peso) del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario Modcall. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 422.000 millones de parametros totales y aproximadamente 24.000 millones activos por token, disenado para ejecutarse en dos GPU NVIDIA Ampere de 80 GiB (sm_80, TP=2) con decodificacion especulativa MTP de 3 tokens.

El checkpoint aplica cuantizacion FITQ-t3 sobre los 37 bloques MoE enrutados (36 del tronco mas 1 del modulo MTP) y poda sin perdida de neuronas muertas (`w2 == 0`) con anchos variables por experto, reduciendo el almacenamiento de los expertos de 206,39 GiB (MXFP4) a 122,83 GiB (-40,5%). Las capas sensibles (embeddings, lm_head, router, indexer DSA, conv1d, normas y torre de vision Pixtral) se conservan en BF16 original. El conjunto ocupa 156,96 GiB en disco y 73,45 GiB por GPU en configuracion TP=2.

Su relevancia radica en que permite servir un modelo de 422B con contexto de hasta 1.048.576 tokens sobre hardware Ampere de 80 GiB, con una degradacion media de perplejidad del +0,26% y un 97,61% de coincidencia top-1 frente al modelo de referencia sin cuantizar, segun las mediciones del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con bloques GDP (Mamba/gated delta) y Sparse-MQA; 52 bloques, dim=5632, vocab=262.144 (Tekken v15), max_pos=1.048.576 |
| Parametros totales | 422B (denominacion del modelo) |
| Parametros activos | 24B (denominacion A24B) |
| Longitud de contexto | 1.048.576 tokens (max_pos); cache KV/SSM en GPU de 204K-231K tokens mas offload nativo a CPU de +825K tokens |
| Tipos de cuantizacion | FITQ 1.0 t3 (3.0 bpw, W3A8 en MoE enrutados), MXFP8 Marlin W8A16 en capas densas, BF16 en capas sensibles; KV en fp8_ds_mla (software E4M3FN Triton) y SSM en float32 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, pl, ro, sv, tr, uk, vi, hi, nl, cs, th |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria "other") |
| Formato de pesos | safetensors (shards BF16 consolidados) y bins FITQ (`fitq_t3/`, 37 bins + `manifest.json`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida de 52 bloques que combina bloques GDP (Mamba/gated delta) con bloques Sparse-MQA (multi-head attention dispersa). El tronco MoE consta de 36 capas mas 1 capa en el modulo MTP, cada una con 512 expertos enrutados de los que 10 estan activos, dimension latente de 1536 y activacion Clamped-ReLU² con escala 16,0. El vocabulario Tekken v15 tiene 262.144 entradas y la longitud maxima de posicion es de 1.048.576 tokens. Incluye un experto compartido, proyecciones latentes, un indexer DSA y una torre de vision Pixtral.

La cuantizacion FITQ 1.0 t3 aplica `tp_div=2`, `align=128` (TP=2 con `rot_mid=64`) y `rot=(128, 64, 128)`, calibrada con 131K activaciones. La poda sin perdida de neuronas muertas (`w2 == 0`) elimina hasta un 74,7% de neuronas en capas dispersas tempranas (L9) y un 15,9% de media en las 37 capas MoE, con un delta de reconstruccion estrictamente nulo (0,000000). Los 75.776 tensores de expertos enrutados son bit-identicos a los del checkpoint abliterado hermano, ya que este solo edito 64 tensores BF16 no-MoE.

El entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no esta documentado en la informacion disponible. La decodificacion especulativa MTP de 3 tokens viene incluida en el paquete.

## Capacidades

- Generacion de texto en 24 idiomas, con enfasis en razonamiento, codigo y matematicas (dominios evaluados: Code Edit, Code Gen & Reasoning, Tools, Math & STEM, General & Multi Chat).
- Modo de razonamiento con etiquetas think (razonamiento explicito `[THINK]...[/THINK]` en trazas de Math & STEM).
- Soporte de tool calling y function calling, incluyendo llamadas paralelas y flujos multi-paso (evaluado en dominios Tools Single/Parallel y Tools Multi-Step).
- Capacidades agenticas y razonamiento multi-paso.
- Torre de vision Pixtral incluida en BF16 (omitida en despliegue de 2x80 GiB con `--language-model-only`).
- Decodificacion especulativa MTP k=3 integrada para acelerar la generacion.
- Soporte multilingue amplio (24 idiomas listados en la model card).

## Casos de uso

- Edicion de codigo asistida: el modelo muestra un 99,39% de coincidencia top-1 y un delta de perplejidad de +0,05% en el dominio Code Edit, por lo que es adecuado para tareas de modificacion de codigo en produccion donde se requiere fidelidad al modelo de referencia.
- Generacion de codigo y razonamiento tecnico: con un 98,51% de top-1 y +0,24% de delta de perplejidad, puede integrarse en pipelines de generacion de codigo y revision automatica.
- Agentes con tool calling: soporta llamadas paralelas y multi-paso (97,90% y 96,12% de top-1 respectivamente), adecuado para orquestacion de herramientas en flujos agenticos.
- Razonamiento matematico y STEM: con modo de razonamiento explicito (97,07% de top-1, +0,13% de delta de perplejidad) para resolucion de problemas tecnicos y analisis.
- Atencion al cliente multi-turno: el contexto de hasta 1.048.576 tokens (con offload a CPU) permite conversaciones largas con historial extenso.
- Despliegue en infraestructura Ampere existente: al ejecutarse en 2x80 GiB sm_80 con vLLM y alcanzar mas de 100 tok/s segun el autor, permite servir un modelo de 422B en clusters A100 sin necesidad de H100.
- Analisis de documentos largos y vision: la torre Pixtral y el contexto de 1M tokens habilitan tareas multimodales y de documentos extensos (con vision desactivada en el perfil de 2x80 GiB).

## Benchmarks y rendimiento

Evaluacion de calidad del autor sobre 120 conversaciones retenidas (78.478 tokens de asistente, <=2.048 tokens, vocabulario completo 262.144 en FP32, KL frente a la referencia BF16+MXFP4 sin cuantizar):

| Dominio | Filas | Tokens asst. | Mean KL | Top-1 Match | Ref top-1 en top-5 | Ref PPL -> Cand PPL | Delta PPL |
|---|---:|---:|---:|---:|---:|---|---:|
| Code Edit | 20 | 13.076 | 0,00351 | 99,39% | 99,96% | 1,1877 -> 1,1883 | +0,05% |
| Code Gen & Reasoning | 20 | 12.210 | 0,00547 | 98,51% | 100,00% | 1,3886 -> 1,3920 | +0,24% |
| Tools (Single/Parallel) | 20 | 8.573 | 0,00690 | 97,90% | 100,00% | 1,7117 -> 1,7156 | +0,23% |
| Math & STEM (20/20 think) | 20 | 24.109 | 0,00702 | 97,07% | 99,99% | 1,8399 -> 1,8423 | +0,13% |
| General & Multi Chat | 20 | 10.588 | 0,01234 | 96,76% | 99,96% | 1,9339 -> 1,9385 | +0,24% |
| Tools (Multi-Step) | 20 | 9.922 | 0,01589 | 96,12% | 99,98% | 2,6307 -> 2,6550 | +0,92% |
| OVERALL | 120 | 78.478 | 0,00802 | 97,61% | 99,98% | 1,7109 -> 1,7153 | +0,26% |

KL p95 por fila global: 0,02417. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 73,45 GiB por GPU en configuracion TP=2 (147 GiB totales); el checkpoint ocupa 156,96 GiB en disco.
- GPU recomendadas: 2x NVIDIA Ampere de 80 GiB (A100 80GB, sm_80) con TP=2; el runtime esta optimizado para sm_80.
- No cabe en GPU consumer (requiere 2x80 GiB).
- Opciones de despliegue: vLLM con el runtime companion `ToyBox456/vllm-ml5-fitq` (Apache-2.0) y receta Docker; requiere `VLLM_ML5_SM80_DENSE_FP8=marlin` para capas densas MXFP8 Marlin W8A16 y kernels `_fitq_C.fitq_moe_relu2_fused` para MoE FITQ-t3 W3A8.
- Latencia y throughput: mas de 100 tok/s segun el autor, con decodificacion especulativa MTP k=3 y CUDA Graph.
- Cache KV/SSM: 204K-231K tokens en GPU con fp8_ds_mla mas offload nativo a CPU de +825K tokens con 16 GiB de RAM de host.
- Advertencia de despliegue: mantener la cache Mamba/GDP SSM en float32 por defecto; usar bfloat16 induce deriva recurrente severa a partir de 12K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-FITQ-t3 | 422B totales / 24B activos | 1.048.576 | Delta PPL +0,26% y 97,61% top-1 frente a la referencia BF16+MXFP4 | mistral-5-ecosystem-open-weight-license | Hugging Face (16 descargas) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (BF16+MXFP4) | 422B totales / 24B activos | 1.048.576 | Referencia sin cuantizar | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Modcall/NemoChonk-Flash-422B-A24B-Preview-abliterated-FITQ-t3 | 422B totales / 24B activos | 1.048.576 | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |

No se dispone de datos de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion media de perplejidad del +0,26% y un 2,39% de perdida de coincidencia top-1 respecto a la referencia; el dominio Tools (Multi-Step) es el mas afectado (+0,92% de delta de perplejidad).
- La cache Mamba/GDP SSM debe mantenerse en float32; el uso de bfloat16 provoca deriva recurrente severa a partir de 12K tokens.
- La torre de vision Pixtral debe omitirse en despliegues de 2x80 GiB con `--language-model-only`; las capacidades multimodales completas requieren mas VRAM.
- El checkpoint depende de un runtime vLLM parcheado especifico (`ToyBox456/vllm-ml5-fitq`) y de kernels FITQ personalizados; no es un despliegue estandar de vLLM.
- La licencia `mistral-5-ecosystem-open-weight-license` es de categoria "other"; deben revisarse las restricciones de uso comercial en el archivo LICENSE.md antes de produccion.
- La cuantizacion puede acentuar sesgos y alucinaciones del modelo base; no se han publicado evaluaciones de sesgo en la informacion disponible.
- El modelo solo esta evaluado en 120 conversaciones (78.478 tokens); la cobertura de casos extremos y contextos muy largos no esta verificada empiricamente en la model card.
- El checkpoint tiene 16 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-21) sin validacion amplia de la comunidad.
- El modelo base no documenta datos de entrenamiento, composicion del dataset ni proceso de alineacion (RLHF/DPO).

## Enlaces

- Hugging Face: https://huggingface.co/Modcall/NemoChonk-Flash-422B-A24B-Preview-FITQ-t3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Checkpoint hermano abliterado: https://huggingface.co/Modcall/NemoChonk-Flash-422B-A24B-Preview-abliterated-FITQ-t3
- Runtime vLLM SM80 companion: https://github.com/ToyBox456/vllm-ml5-fitq
