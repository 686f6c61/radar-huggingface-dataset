# Hoedhud/GNNM_opticore_1b

## Resumen

GNNM-OptiCore-1B es un modelo de lenguaje decoder-only de 1.057.581.056 parametros (1,06B) desarrollado por Hoedhud dentro de la familia GajahMada Native Neural Model (GNNM). Se trata de un checkpoint experimental obtenido mediante upcycling de pesos con preservacion de funcion desde Hoedhud/GNNM_bumblecore_300m, un modelo base de 300M de parametros, y esta pensado para servir como pieza de un stack de IA soberana orientado al indonesio y lenguas del sudeste asiatico.

El modelo emplea una arquitectura transformer densa personalizada (no compatible con AutoModelForCausalLM) con dimension oculta de 2048, 22 capas, atencion de consulta agrupada (GQA) con 16 cabezas y 4 cabezas KV, FFN SwiGLU de 5632 y una ventana de contexto de 4096 tokens. Su vocabulario es de 32.000 tokens mediante el tokenizador GNNMBPETokenizer compartido con BumbleCore-300M. La inferencia se realiza a traves de opticore-engine, un motor en Rust basado en candle, safetensors y axum.

Su relevancia actual es limitada pero informativa: se trata de un experimento de escalado de 300M a 1B con solo 80 pasos globales y 2.621.440 tokens procesados, con una perdida de validacion de 5,0121 (perplejidad 150,22). Es util como referencia para quienes investigan tecnicas de upcycling, motores de inferencia alternativos en Rust o el ecosistema de modelos para indonesio, pero no esta certificado como modelo conversacional de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso personalizado (GNNM, no AutoModelForCausalLM) |
| Parametros totales | 1.057.581.056 (1,06B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el motor opticore-engine soporta CPU y CUDA, sin cuantizaciones documentadas) |
| Idiomas soportados | Indonesio (id), ingles (en), malayo (ms), javanes (jv), sondanes (su) |
| Licencia | Apache 2.0 (codigo y modelo); CC BY 4.0 para documentacion |
| Formato de pesos | safetensors |
| Dimension oculta (d_model) | 2048 |
| Capas (n_layers) | 22 |
| Atencion | GQA: n_heads=16, n_kv_heads=4, head_dim=128 |
| FFN | SwiGLU con d_ff=5632 |
| Vocabulario | 32.000 tokens (GNNMBPETokenizer) |
| Modelo base | Hoedhud/GNNM_bumblecore_300m |
| Libreria | gajahmada-gnnm |
| Tamano del repo | 4,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de 22 capas con atencion de consulta agrupada (16 cabezas de consulta y 4 cabezas KV, head_dim 128), dimension oculta de 2048 y FFN SwiGLU de 5632. El modelo se inicializa mediante upcycling de pesos con preservacion de funcion desde BumbleCore-300M, lo que implica que la expansion en anchura y profundidad mantiene el comportamiento funcional del checkpoint original en el momento de la inicializacion. La paridad de inferencia entre el motor Rust opticore-engine y PyTorch esta verificada con una diferencia maxima de logits de 2,38e-7.

El entrenamiento corresponde a un continued pretraining sobre mezclas de datos aprobadas y gobernadas en Supabase PostgreSQL, que incluyen streams en indonesio (fineweb2_id, mc4_id, wiki_id, IndoMMLU), SEA-PILE-v1 / SEA-HELM Kalahi, datos de razonamiento, programacion, turismo, ciberseguridad y BIPs de Bitcoin. El estado del ciclo de vida es EXPERIMENTAL_CHECKPOINT, con 80 pasos globales y 2.621.440 tokens procesados. La perdida de validacion disjunta es de 5,0121 (perplejidad 150,22). No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en indonesio, ingles, malayo, javanes y sondanes.
- Razonamiento basico y continuacion de texto, condicionado por el estado experimental del checkpoint.
- Programacion: el dataset de entrenamiento incluye datos de codigo, aunque no se reportan evaluaciones especificas.
- Matematicas y razonamiento: el dataset incluye streams de razonamiento, sin benchmarks publicados.
- Capacidades multilingues centradas en el sudeste asiatico (id, ms, jv, su) e ingles.
- Integracion con el stack GajahMada: capas U-UAAE, AWI y G-IDFAS para despliegue en produccion.
- Servido via API alojada con endpoints dedicados (`POST /v1/models/gnnm-opticore-1b/chat/completions` y `GET /v1/models/gnnm-opticore-1b`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre upcycling de pesos: el modelo sirve como caso de estudio reproducible de expansion funcional de 300M a 1B, con perdida de validacion y numero de pasos documentados, para validar tecnicas de inicializacion en modelos pequenos.
- Evaluacion de motores de inferencia en Rust: opticore-engine (candle + safetensors + axum) permite medir paridad numerica frente a PyTorch (max_logit_diff 2,38e-7) y comparar rendimiento en CPU y CUDA frente a vLLM o llama.cpp.
- Prototipado de modelos para indonesio y lenguas regionales: con vocabulario de 32.000 tokens y datos de fineweb2_id, mc4_id y wiki_id, es adecuado para experimentos de continuacion de texto en javanes y sondanes, idiomas con escasa cobertura en modelos abiertos.
- Base para fine-tuning posterior: al ser un checkpoint intermedio con licencia Apache 2.0, puede usarse como punto de partida para ajuste supervisado en tareas especificas del sudeste asiatico.
- Pruebas de integracion en pipelines GajahMada: el patron de despliegue con Model Router, gateway HTTPS autenticado y fallback transparente a AWI/RAG permite validar la orquestacion antes de sustituir por un modelo certificado.
- Experimentos de seguridad y gobernanza: el modelo forma parte de un stack con capas U-UAAE, AWI y G-IDFAS, util para probar flujos de autenticacion aislada por credenciales (GAJAHMADA_INFERENCE_KEY_OPTICORE_1B) y enrutado condicional.
- Docencia y divulgacion: por su tamano (1,06B) y su contexto de 4096 tokens, es manejable en hardware modesto para demostrar conceptos de GQA, SwiGLU y tokenizacion BPE en lenguas austronesias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion reportado es la perdida de validacion disjunta de 5,0121 (perplejidad 150,22) tras 80 pasos globales y 2.621.440 tokens procesados.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 2,1 GB para los 1,06B parametros, mas overhead de activaciones y cache KV para 4096 tokens (GQA con 4 cabezas KV reduce el coste de cache).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,1 GB; en 4 bits, alrededor de 0,6 GB (estimaciones teoricas, no documentadas por el autor).
- GPU recomendadas: no disponible. El motor opticore-engine soporta CPU y CUDA, pero no se especifican GPUs validadas.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM en fp16, y en GPUs integradas o CPU con cuantizacion, aunque no hay datos de rendimiento publicados.
- Opciones de despliegue: opticore-engine (Rust, candle + safetensors + axum) como opcion nativa; API alojada de GajahMada (gajahmada.web.id / ai.gajahmada.web.id) con endpoints dedicados; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada (no AutoModelForCausalLM) sugiere que no funcionara sin adaptacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| GNNM-OptiCore-1B (Hoedhud) | 1,06B | 4096 | id, en, ms, jv, su | Apache 2.0 | Experimental (80 pasos, PPL 150,22) |
| GNNM BumbleCore-300M (Hoedhud) | 300M | No disponible | No disponible | Apache 2.0 (segun modelo base) | Checkpoint origen del upcycling |
| No disponible | - | - | - | - | - |

No se dispone de datos publicados de modelos comparables de la misma categoria (1B multilingue para indonesio) en la informacion proporcionada. La comparativa con alternativas como Gemma, Qwen o Llama en el rango de 1B no puede realizarse con rigor sin datos de benchmarks del propio modelo.

## Limitaciones y advertencias

- Checkpoint experimental (EXPERIMENTAL_CHECKPOINT): no esta certificado como modelo conversacional de produccion; solo ha visto 80 pasos globales y 2,62M tokens, muy por debajo de lo necesario para un modelo instructivo.
- Perplejidad alta (150,22) en validacion disjunta: indica que la calidad de generacion sera limitada y propensa a incoherencias.
- Riesgo de alucinacion elevado por el estado temprano del entrenamiento y la ausencia de RLHF/DPO documentado.
- Arquitectura personalizada no compatible con AutoModelForCausalLM: requiere el motor opticore-engine o adaptacion manual para cargar los pesos, lo que limita la portabilidad frente a ecosistemas estandar (vLLM, TGI, llama.cpp).
- Ventana de contexto de 4096 tokens: adecuada para tareas cortas, insuficiente para documentos largos o conversaciones extensas.
- Cobertura linguistica limitada a cinco idiomas (id, en, ms, jv, su); el rendimiento fuera de ese conjunto no esta evaluado.
- Sesgos conocidos: no documentados por el autor; la mezcla de datos incluye fuentes como mc4_id y wiki_id, con los sesgos habituales de corpus web.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; la documentacion se distribuye bajo CC BY 4.0.
- Dependencia del stack GajahMada: el autor recomienda emparejar el modelo con las capas U-UAAE, AWI y G-IDFAS en produccion, lo que introduce dependencias propietarias no incluidas en el repositorio.
- Uso de la API alojada gratuito sin cargos por token hasta el 11 de enero de 2027, segun la model card; conviene verificar condiciones antes de depender de ella.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hoedhud/GNNM_opticore_1b
- Modelo base: https://huggingface.co/Hoedhud/GNNM_bumblecore_300m
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- API alojada de GajahMada: https://gajahmada.web.id y https://ai.gajahmada.web.id
- Repositorio de codigo (ruta rust/opticore-engine): no disponible como URL publica en la informacion proporcionada.
