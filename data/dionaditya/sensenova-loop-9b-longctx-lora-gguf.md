# dionaditya/sensenova-loop-9b-longctx-lora-gguf

## Resumen

SenseNova-Loop-9B long-context LoRA — GGUF es una conversión a formato GGUF del adaptador LoRA de contexto largo (r=32, alpha=64) entrenado por el usuario dionaditya sobre el modelo base SenseNova-Loop-9B, de la familia SenseNova de SenseTime (la model card no detalla el desarrollador del modelo base). El adaptador se fusionó en los pesos base mediante `scripts/merge_lora.py` y se convirtió primero a BF16 y después a cuantizaciones Q4_K_M y Q2_K con una build de llama.cpp que añade soporte para la arquitectura `sensenova_loop` y MTP.

El propósito del paquete es ofrecer una distribucion lista para ejecutar en local con llama.cpp, llama-server (API compatible con OpenAI) y presumiblemente LM Studio, con dos variantes de compromiso calidad/tamano: una Q4_K_M de 5,82 GB orientada a Macs de 24 GB y una Q2_K de 2,91 GB (2,65 bpw) pensada para telefonos de 4 GB de RAM como un iPhone 12. El LoRA se entrenó durante 180 pasos con ventana de 16k y 32.768 tokens por paso (6,45M tokens en total), con una pérdida de evaluación que bajó de 0,3211 a 0,2930.

Su relevancia ahora es doble: por un lado, demuestra que la arquitectura SenseNova-Loop puede ejecutarse en cuantizaciones agresivas manteniendo coherencia; por otro, el soporte en llama.cpp depende todavía de un PR no fusionado en master (#32588), lo que condiciona cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseNova-Loop (soporte en llama.cpp: `sensenova_loop` arch + MTP); no se detalla si es transformer puro, híbrido o con routing tipo MoE |
| Parametros totales | 9B segun el nombre del modelo base; el autor advierte que el recuento de parametros del repo no esta verificado |
| Parametros activos | no disponible |
| Longitud de contexto | 16k ventana de entrenamiento; ejemplo de ejecucion documentado con -c 8192 y 7 GB totales en Apple Silicon de 24 GB; hasta 2048 tokens recomendados en la build Q2_K para telefonos |
| Tipos de cuantizacion | Q4_K_M y Q2_K (requantizacion de Q4_K_M, 2,65 bpw); puntas de embedding y tensores ffn_down/attn_v/attn_qkv_gate forzados a Q2_K en la variante Q2_K; routing mHC, conv y norms mantenidos en F32 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors del adaptador LoRA fusionado y BF16 fuente no publicados en este repo) |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B se distribuye en este repo en dos builds GGUF generados con la PR #32588 de llama.cpp, que implementa la arquitectura `sensenova_loop` junto con soporte MTP (multi-token prediction). La model card no describe en detalle el bloque base, pero menciona componentes de routing mHC, capas convolucionales y normas que se mantienen en F32 incluso en las cuantizaciones agresivas. El tokenizer y la plantilla de chat van embebidos en el GGUF.

El adaptador LoRA se entrenó con 180 pasos de 32.768 tokens (6,45M tokens en total), ventana de 16k sin truncar muestras, y una pérdida de evaluación que pasó de 0,3211 a 0,2930. El entrenamiento se hizo sobre una RTX 4090 de 24 GB con pesos base cuantizados a 4-bit NF4, a ~600 tok/s y un pico de 20 GiB de VRAM. La model card no especifica la composición del dataset (mezcla de idiomas, proporción de contexto largo, código o matemáticas) ni si hubo ajuste con RLHF o DPO. La conversión a GGUF usó el commit `0c2287f9c` de la PR #32588 y cuantización stock con `llama-quantize` (sin imatrix).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y generación de código demostrados en los ejemplos de la model card (una animación SVG de 120 líneas de un satélite en órbita).
- Capacidad de manejar contexto relativamente largo (entrenado a 16k, evaluado a 8192 tokens en los ejemplos).
- Compatibilidad con plantilla de chat Jinja (`--jinja`) y modo servidor compatible con OpenAI mediante `llama-server`.
- MTP (predicción multi-token) soportado por la build de llama.cpp asociada, orientado a reducir latencia de decodificación.
- Ajuste fino específico de contexto largo mediante el LoRA fusionado.
- Tool calling y modo agente: no documentado en la model card.
- Capacidades multimodales (visión, audio): no documentadas.

## Casos de uso

- Ejecución local en Mac Apple Silicon: con la build Q4_K_M (5,82 GB), llama.cpp con Metal (`-ngl 99 -fa on`) y contexto de 8192, el modelo cabe en 7 GB totales incluyendo KV cache en máquinas de 24 GB; ideal para prototipado sin GPU dedicada.
- Servidor de chat interno compatible con OpenAI: `llama-server -c 8192 --port 8080` expone el modelo con endpoints compatibles con OpenAI sin infraestructura extra, útil para herramientas que ya hablan el formato de la API de OpenAI.
- Experimentación con contexto largo de hasta 16k sin servidores cloud: útil para resumen de documentos técnicos en inglés o chino, o para conversaciones multi-turno extensas, aunque el autor recomienda contextos de 8k para mantener el uso de memoria por debajo de 7 GB en Mac de 24 GB.
- Inferencia en móviles: la build Q2_K (2,91 GB) cabe en un iPhone 12 con 4 GB de RAM usando LM Studio o llama-cli con `-c 2048` y `-n 256`, orientada a casos puntuales (resúmenes cortos, respuestas conversacionales breves) con presupuesto de memoria ajustado.
- Prototipado de asistentes en chino e inglés: la mezcla de idiomas en, zh del modelo base lo hace apropiado para aplicaciones bilingües; el LoRA de contexto largo aporta cierta capacidad de resumen y diálogo con historial amplio.
- Integración en pipelines de generación de código en local: el ejemplo de SVG del README demuestra generación estructurada de código; puede usarse en tutores de código locales o generadores de snippets a baja escala, aunque no se documenta tool calling.
- Experimentación académica con arquitecturas SenseNova-Loop y MTP: el repo sirve como referencia para quien quiera reproducir cuantizaciones Q2_K preservando componentes críticos (routing mHC, conv, norms) en F32.
- Generación de texto en entornos sin GPU: aunque el Q2_K es más agresivo en calidad, permite correr el modelo en CPU en portátiles modestos con contexto corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de rendimiento documentada es la pérdida de evaluación del entrenamiento del LoRA (0,3211 → 0,2930) y el throughput durante el entrenamiento en RTX 4090 (~600 tok/s), que no son comparables con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM para inferencia: Q4_K_M (5,82 GB) con contexto de 8192 en Apple Silicon de 24 GB ocupa ~7 GB totales (pesos + KV cache); Q2_K (2,91 GB) está pensado para equipos con 4 GB de RAM en contexto corto (1–2k tokens, ejemplo con -c 2048).
- GPU recomendadas: la model card menciona RTX 4090 24 GB solo para el entrenamiento (4-bit NF4, ~600 tok/s, pico de 20 GiB). No se dan recomendaciones específicas de GPU para inferencia, más allá de Apple Silicon (Metal) y GPU con soporte de llama.cpp.
- En GPU de consumo: con Q4_K_M (5,82 GB), cabría en GPUs de 8-12 GB de VRAM o más, aunque la model card no lo verifica; el Q2_K (2,91 GB) cabe con holgura en GPUs de 4-6 GB y en móviles de 4 GB de RAM.
- Opciones de despliegue: llama.cpp (requiere la PR #32588, no fusionada en master; compilar con `cmake -B build -DGGML_METAL=ON` y los objetivos `llama-cli` y `llama-server`), llama-server con API compatible OpenAI; LM Studio para móvil según la model card (Q2_K en iPhone 12); script `run_mac.sh` disponible en el repo del autor para build + descarga + chat/servidor.
- Latencia y throughput estimados en inferencia: no disponibles. Solo se cita soporte MTP como mecanismo de aceleración.
- Verificación de carga: la model card confirma carga y generación coherente con `llama-cli` de la rama PR en la build Q2_K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|
| SenseNova-Loop-9B long-context LoRA GGUF (este repo) | 9B (según nombre) | Entrenado a 16k, uso documentado a 8k | Apache-2.0 | GGUF Q4_K_M (5,82 GB) y Q2_K (2,91 GB); requiere llama.cpp PR #32588 |
| SenseNova-Loop-9B (base) | 9B | no disponible | no disponible en esta ficha | Pesos base referenciados en la model card |
| dionaditya/sensenova-loop-9b-longctx-lora (adaptador) | LoRA r=32, alpha=64 | 16k durante entrenamiento | Apache-2.0 | Adaptador PEFT; no es GGUF |

No se dispone de información en las fuentes proporcionadas sobre modelos comparables de otros desarrolladores (tamaño 9B, contexto largo, GGUF) con la que construir una comparación numérica rigurosa. La comparativa se limita a las tres piezas del propio ecosistema del autor (base, adaptador, GGUF). Cualquier comparación con otros modelos de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Requiere llama.cpp con la PR #32588 (no fusionada en master): cualquier despliegue automatizado debe fijar el commit `0c2287f9c` o el head de la PR; cambios en la API de llama.cpp pueden romper la carga.
- Cuantización agresiva en Q2_K: 2,65 bpw con tensores de atención y FFN forzados a Q2_K implican pérdida notable de calidad; la model card recomienda contextos de 1–2k tokens en esta variante, no es apta para tareas de precisión.
- Idiomas limitados a en y zh: el uso en castellano no está soportado oficialmente y probablemente produzca degradación de calidad.
- El recuento de parámetros de 9B procede del nombre del modelo base; el propio Hugging Face advierte que no está verificado y no debe inferirse VRAM a partir de él.
- No hay benchmarks publicados: no se pueden comparar cuantitativamente con otros modelos 9B antes de desplegar en producción.
- Riesgo de alucinación no evaluado: la pérdida de evaluación del LoRA (0,2930) no informa sobre tasas de alucinación ni factualidad.
- Sesgos: no documentados; la composición del dataset de entrenamiento del LoRA no se detalla, lo que impide evaluar sesgos de dominio o idioma.
- Licencia Apache-2.0 declarada en el repo: compatible con uso comercial en principio, pero conviene verificar la licencia del modelo base SenseNova-Loop-9B en el repo original, no incluida en la información disponible.
- Tool calling y función de agente no documentados: no asumir compatibilidad con pipelines que requieran function calling.
- KV cache en móviles: en el Q2_K con 4 GB de RAM es imprescindible mantener el contexto corto (la model card recomienda 1–2k tokens).

## Enlaces

- Repo Hugging Face: https://huggingface.co/dionaditya/sensenova-loop-9b-longctx-lora-gguf
- Adaptador LoRA fuente: https://huggingface.co/dionaditya/sensenova-loop-9b-longctx-lora
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Repositorio del autor (scripts, `run_mac.sh`, `merge_lora.py`): https://github.com/dionaditya/snl-loop-lora
- PR de llama.cpp con soporte `sensenova_loop` + MTP: https://github.com/ggml-org/llama.cpp/pull/32588
- Espejo directo con soporte Range: https://loop.qilion.web.id/gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
