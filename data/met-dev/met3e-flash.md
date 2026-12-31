# met-dev/met3e-flash

## Resumen
Met-3e-Flash es un prototipo de investigación de tipo MoE (mixture of experts) ruso-inglés desarrollado por met-dev, publicado como vista previa experimental en Hugging Face. Se trata de un fine-tuning del modelo abierto Bienenelfe-Mini de Aleph Alpha, del que hereda la arquitectura y la licencia Apache 2.0. El modelo no está afiliado a Aleph Alpha.

Con 11,9 mil millones de parámetros totales y aproximadamente 0,65 mil millones activos por token, el modelo busca ofrecer un equilibrio entre capacidad y eficiencia computacional, con un enfoque específico en ruso e inglés. La versión publicada corresponde a un checkpoint intermedio de la fase 2 de SFT (step 800), sin la etapa posterior de Micro-SFT, por lo que debe considerarse un snapshot de investigación y no una versión final.

Su relevancia radica en ser un ejemplo de fine-tuning accesible sobre arquitectura MoE con ventana de contexto declarada de 262.144 tokens, entrenado parcialmente en una única GPU de consumo (RTX 3060 de 12 GB), lo que lo convierte en un caso interesante para estudiar adaptaciones LoRA/QLoRA sobre modelos MoE de código abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bienenelfe1ForCausalLM (`model_type=bienenelfe1`), MoE |
| Parámetros totales | 11,9B (11.924.513.024) |
| Parámetros activos | ~0,65B por token |
| Longitud de contexto | 262.144 tokens (entrenamiento/evaluación: 1536/2048) |
| Tipos de cuantización | BF16 (safetensors); GGUF Q4_0 verificado mediante conversión con llama.cpp |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 5 shards, ~23,85 GB) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura MoE con 50 capas, 384 expertos enrutados (top-6), 1 experto compartido, dimensión oculta de 1024 y vocabulario de 128.000 tokens. Deriva de Aleph-Alpha/Bienenelfe-Mini (revisión `rl-step2000-bf16`), con deltas procedentes de Bienenelfe-Mini-Base y Bienenelfe-Mini-SFT.

El entrenamiento se dividió en dos fases. La fase 1 (QLoRA_RU) usó una mezcla SFT ruso-inglés con datos de código e instrucciones: 10.736 bloques empaquetados, 1.342 pasos, `seq_len=1024`, `lr=1e-4`, LoRA `r=16/alpha=32`, LoRA en embeddings `r=16` y LoRA en expertos enrutados `r=2/alpha=4`, con 156.039.168 parámetros entrenables y ~8,7 horas en una RTX 3060 de 12 GB. El resultado se fusionó como `W_RL + 0,345·ΔLoRA_RU`. La fase 2 (SFT) empleó 18.000 diálogos (RU/EN, hechos, TI, razonamiento, llamadas a herramientas): 1.204 pasos, `seq_len=1536`, `grad_accum=8`, `lr=3e-5`, LoRA solo en atención/router/expertos compartidos más embed/lm_head, con 15.955.968 parámetros y ~11 horas. Se seleccionó el checkpoint `step800` por mayor consistencia en parada y formato. La etapa de Micro-SFT (~7.000 ejemplos) no está incluida en esta vista previa.

## Capacidades
- Generación de texto conversacional en ruso e inglés.
- Modos de razonamiento configurables: `reasoning_effort=none` (respuesta directa sin cadena de pensamiento) y `medium` (genera etiquetas think antes de responder).
- Soporte de llamadas a herramientas mediante plantilla con etiquetas tool_call (los argumentos JSON requieren validación).
- Razonamiento de múltiples pasos en modo `medium`.
- Fine-tuning orientado a hechos, TI, razonamiento y llamadas a herramientas.
- Capacidad multilingüe limitada a ruso e inglés.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso
- Asistente conversacional ruso-inglés: el modelo gestiona diálogos multi-turno en ambos idiomas, con un modo de razonamiento opcional para preguntas complejas.
- Generación de respuestas con razonamiento explícito: activando `reasoning_effort=medium`, el modelo produce una cadena de pensamiento antes de la respuesta, útil para tareas de análisis o resolución de problemas.
- Integración en pipelines con llamadas a herramientas: la plantilla soporta etiquetas tool_call, lo que permite conectar el modelo a funciones externas en prototipos de agentes.
- Experimentación académica con MoE: sirve como caso de estudio de fine-tuning LoRA sobre arquitecturas MoE de código abierto con recursos limitados.
- Evaluación de inferencia en GPU de consumo: con cuantización Q4_0 y llama.cpp, el modelo se ejecuta íntegramente en una RTX 3060 de 12 GB a ~175-211 tok/s, adecuado para pruebas locales.
- Generación de texto en contextos largos (experimental): aunque la ventana declarada es de 262.144 tokens, el contexto largo no está validado, por lo que su uso en producción con secuencias extensas debe tratarse con cautela.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son métricas de validación durante el entrenamiento:

| Fase | Métrica | Antes | Después |
|---|---|---|---|
| Fase 1 (QLoRA_RU) | val_ru | 1,640641 | 1,535646 |
| Fase 1 (QLoRA_RU) | val_en_code | 1,977438 | 1,947317 |
| Fase 2 (SFT) | step800 | — | 0,725285 / 0,556194 |
| Fase 2 (SFT) | final | — | 0,723172 / 0,553153 |

Rendimiento de inferencia verificado con llama.cpp (Q4_0, RTX 3060 12 GB, `-ngl 99`): ~175 tok/s en modo `none` y ~211 tok/s en modo `medium`.

## Requisitos de hardware
- VRAM estimada: ~23,85 GB en BF16 para los pesos completos; con cuantización Q4_0 el modelo cabe en una GPU de 12 GB.
- GPU recomendadas: RTX 3060 12 GB (verificado con Q4_0 y llama.cpp); para BF16 se requiere una GPU con al menos 24 GB (p. ej., RTX 3090/4090, A100, H100).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con cuantización Q4_0 y descarga completa de capas (`-ngl 99`).
- Opciones de despliegue: llama.cpp (soporta la arquitectura `bienenelfe1` desde builds recientes; verificado con `v1.2.0-dev`, commit `c5d32a1`). No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: ~175 tok/s en modo `none` y ~211 tok/s en modo `medium` con Q4_0 en RTX 3060 12 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Met-3e-Flash (este) | 11,9B total / ~0,65B activos | 262.144 (no validado) | Apache 2.0 | Hugging Face (vista previa) |
| Aleph-Alpha/Bienenelfe-Mini | no disponible en la información | no disponible | Apache 2.0 | Hugging Face |
| Bienenelfe-Mini-Base | no disponible en la información | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos ni de especificaciones detalladas de los modelos base en la información proporcionada.

## Limitaciones y advertencias
- El código generado puede ser sintácticamente válido pero semánticamente incorrecto.
- El texto en ruso consume ~3,15 veces más tokens por palabra que el inglés, lo que reduce la longitud efectiva en ese idioma.
- El contexto largo (hasta 262.144 tokens) no está validado; el entrenamiento y la evaluación se realizaron con 1536/2048 tokens.
- No se realizó alineación de seguridad ni red-teaming; se heredan los riesgos del modelo base.
- Los modos de razonamiento distintos de `none` y `medium` (p. ej., `low`, `high`) no están soportados y pueden provocar razonamiento largo, bucles o degradación.
- Las llamadas a herramientas requieren validación de los argumentos JSON.
- Es una vista previa experimental sin Micro-SFT; no debe considerarse una versión final para producción.
- Licencia Apache 2.0 heredada de Bienenelfe-Mini; se incluyen LICENSE, NOTICE y RESPONSIBLE_USE.md (este último es guía del upstream, no una restricción adicional).
- El modelo se distribuye "AS IS" sin garantías; met-dev no está afiliado a Aleph Alpha ni cuenta con su respaldo.

## Enlaces
- Hugging Face: https://huggingface.co/met-dev/met3e-flash
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Repositorio de llama.cpp (para conversión GGUF y ejecución): no se proporciona URL en la información disponible.
