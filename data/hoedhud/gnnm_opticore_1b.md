# Hoedhud/GNNM_opticore_1b

## Resumen

GNNM-OptiCore-1B es un modelo de lenguaje decoder-only de 1.057.581.056 parámetros (1,06B) desarrollado por Hoedhud dentro de la familia GajahMada Native Neural Model (GNNM). Se presenta como un modelo "soberano" orientado al ecosistema indonesio, con foco en indonesio, inglés, malayo, javanés y sundanés. Su arquitectura es un transformer denso personalizado (no compatible con `AutoModelForCausalLM`) servido mediante el motor en Rust `opticore-engine`, construido sobre `candle`, `safetensors` y `axum`.

El modelo se inicializa mediante upcycling de pesos que preserva la función desde `Hoedhud/GNNM_bumblecore_300m`, ampliando anchura y profundidad hasta los 1,06B parámetros. Se distribuye como checkpoint experimental de preentrenamiento continuado, con solo 20 pasos globales y 655.360 tokens procesados, lo que lo sitúa lejos de un modelo conversacional listo para producción. Su relevancia actual es principalmente como pieza de un stack de IA soberana indonesia y como ejemplo de inferencia ligera en Rust con paridad verificada frente a PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso personalizado (GNNM), no `AutoModelForCausalLM` |
| Parametros totales | 1.057.581.056 (1,06B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | id, en, ms, jv, su |
| Licencia | Apache 2.0 (código y modelo); CC BY 4.0 (documentación) |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura: `d_model` = 2048, 22 capas, atención Grouped Query Attention con `n_heads` = 16, `n_kv_heads` = 4 y `head_dim` = 128; FFN SwiGLU con `d_ff` = 5632; vocabulario de 32.000 tokens mediante `GNNMBPETokenizer`, compartido con BumbleCore-300M.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con atención GQA y FFN SwiGLU. Se inicializa desde BumbleCore-300M mediante upcycling de anchura y profundidad que preserva la función, de modo que el checkpoint de 1,06B parte de representaciones ya entrenadas en el modelo de 300M en lugar de inicialización aleatoria. La inferencia en Rust (`opticore-engine`) muestra paridad numérica con PyTorch con una diferencia máxima de logits de 2,38e-7.

El entrenamiento corresponde a un preentrenamiento continuado sobre mezclas de datos aprobadas y gestionadas mediante Supabase PostgreSQL, que incluyen streams indonesios como `fineweb2_id`, `mc4_id`, `wiki_id`, `IndoMMLU` y `SEA-PILE-v1` / `SEA-HELM Kalahi`, además de datos de razonamiento, programación, turismo, ciberseguridad y BIPs de Bitcoin. El estado del ciclo de vida es `EXPERIMENTAL_CHECKPOINT`: solo se han ejecutado 20 pasos globales y procesado 655.360 tokens, con una pérdida de validación disjunta de 6,5913 (perplejidad 728,73). No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva en indonesio, inglés, malayo, javanés y sundanés.
- Modelo base de preentrenamiento continuado: no se documenta ajuste por instrucciones ni modo conversacional certificado.
- Capacidad multilingüe centrada en el sudeste asiático, con vocabulario BPE de 32.000 tokens compartido con BumbleCore-300M.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta visión, audio, modo de razonamiento extendido ni etiquetas think.
- Integración con capas de gobernanza GajahMada (U-UAAE, AWI, G-IDFAS) en despliegues de producción, según el autor.

## Casos de uso

- Investigación sobre upcycling de pesos: el checkpoint permite estudiar cómo se comporta un modelo de 1,06B inicializado desde uno de 300M con solo 20 pasos de preentrenamiento continuado, comparando pérdida y perplejidad frente al modelo base.
- Evaluación de inferencia en Rust: `opticore-engine` sirve el modelo con paridad verificada frente a PyTorch, útil para validar stacks de inferencia ligeros en CPU o CUDA sin depender de Python.
- Experimentación multilingüe en lenguas indonesias: el vocabulario y la mezcla de datos cubren indonesio, malayo, javanés y sundanés, lo que permite probar tokenización y perplejidad en estas lenguas.
- Base para ajuste posterior: al ser un checkpoint de preentrenamiento con licencia Apache 2.0, puede servir como punto de partida para fine-tuning supervisado en tareas específicas del sudeste asiático.
- Integración en el stack GajahMada: el modelo está pensado para desplegarse detrás del router de la API GajahMada con capas AWI y RAG como respaldo cuando el gateway Rust no está disponible.
- Pruebas de despliegue con autenticación nativa: los endpoints dedicados `/v1/models/gnnm-opticore-1b/chat/completions` permiten validar flujos de credenciales aisladas y enrutado de modelos en un entorno gestionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es la pérdida de validación disjunta de 6,5913 (perplejidad 728,73) tras 20 pasos globales y 655.360 tokens procesados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia por tamaño, un modelo denso de 1,06B en FP16 requiere aproximadamente 2,1 GB de pesos, y en cuantización de 8 bits alrededor de 1,1 GB; estos cálculos son estimaciones y no aparecen en la documentación del autor.
- GPU recomendadas: no disponible. El motor `opticore-engine` declara soporte de CPU y CUDA.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de parámetros, pero no se documenta qué modelos concretos se han probado.
- Opciones de despliegue: `opticore-engine` (Rust, `candle` + `safetensors` + `axum`), compilado con `cargo build --release` y arrancado con `--model-dir`, `--host` y `--port`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GNNM-OptiCore-1B | 1,06B | 4096 | Checkpoint experimental (20 pasos) | Apache 2.0 | Hugging Face + API GajahMada |
| GNNM-BumbleCore-300M (modelo base) | 300M (según nombre) | No disponible | Modelo base del que deriva | No disponible en la información | Hugging Face |
| Alternativas de 1B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Checkpoint experimental: el propio autor indica que los checkpoints intermedios no están certificados como modelos conversacionales de producción.
- Entrenamiento muy incipiente: 20 pasos globales y 655.360 tokens procesados, con perplejidad de 728,73, muy lejos de niveles útiles para generación fiable.
- Riesgo elevado de alucinación y salidas incoherentes por el estado temprano del preentrenamiento.
- Arquitectura personalizada no compatible con `AutoModelForCausalLM`: requiere `gajahmada-gnnm` o `opticore-engine`, lo que limita la portabilidad a herramientas estándar.
- Idiomas limitados a id, en, ms, jv y su; no se documenta cobertura de castellano ni de otras lenguas.
- El autor recomienda acompañar el modelo con capas U-UAAE, AWI y G-IDFAS en producción, lo que implica dependencias de gobernanza externas al propio modelo.
- Licencia Apache 2.0 permisiva para uso comercial, pero la documentación se distribuye bajo CC BY 4.0 con atribución.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Hoedhud/GNNM_opticore_1b
- Modelo base: https://huggingface.co/Hoedhud/GNNM_bumblecore_300m
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- API gestionada GajahMada: https://gajahmada.web.id y https://ai.gajahmada.web.id
- Repositorio del motor Rust: no disponible como enlace directo (se referencia `rust/opticore-engine/Cargo.toml` en la model card)
