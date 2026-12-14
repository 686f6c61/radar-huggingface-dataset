# ilhamfp/Pasal-CrossRef-gpt-oss-20b

## Resumen

Pasal-CrossRef-gpt-oss-20b es un adaptador LoRA de atención apilada de 45,59 MB para el modelo base openai/gpt-oss-20b, desarrollado por ilhamfp (Pasal.id). Resuelve un problema muy concreto: la extracción de referencias cruzadas entre artículos (pasal) del corpus legal indonesio, un grafo estatutario de 226.798 normas donde las citas entre artículos se rompen con enfoques basados en expresiones regulares y donde el modelo base sin ajustar alucina enlaces y consume miles de tokens en cadenas de razonamiento en inglés.

El adaptador se entrena con el pipeline White Circle Halo 1.3.1 Path A, que preserva los attention sinks preentrenados (reset_sinks: false, atención eager) y ajusta la pérdida auxiliar del router MoE de 0,9 a 0,001. La receta combina SFT (r=32) seguido de DPO balanceado (r=16) y exporta un LoRA de atención exacto de r=48 sobre las proyecciones q, k, v y o.

Es relevante porque demuestra que un adaptador pequeño sobre un MoE abierto de 20B puede superar a regex heurísticas y al modelo base en una tarea de grounding legal de dominio estrecho, con una reducción de 4,38 veces en tokens de salida y un coste de 0,0537 USD por cada 1.000 artículos en una H200 con vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE openai/gpt-oss-20b; adaptador de atención apilada en q_proj, k_proj, v_proj, o_proj |
| Parámetros totales | Adaptador de 45,59 MB; parámetros del modelo base no disponibles en la información proporcionada |
| Parámetros activos | No disponible |
| Longitud de contexto | 4096 tokens durante entrenamiento (max_length); contexto del modelo base no disponible |
| Tipos de cuantización | No disponible (el adaptador se ejecuta sobre los pesos oficiales del modelo base) |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre openai/gpt-oss-20b, un transformer con mezcla de expertos (MoE) y mecanismo de attention sinks. El LoRA final es una pila exacta de r=48 con lora_alpha=96 sobre las cuatro proyecciones de atención. El entrenamiento usó como espejo unsloth/gpt-oss-20b-BF16 (revisión cc89b3e7fd423253264883a80a4fa5abc619649f) para evitar la desquantización MXFP4 en una sola GPU, y el adaptador exportado se recarga y verifica sobre los pesos oficiales de openai/gpt-oss-20b sin deriva de attention sinks (reload_verified: true).

El pipeline Halo 1.3.1 Path A aplica correcciones críticas para gpt-oss-20b: reset_sinks: false, attn_implementation: eager, packing: false, router_aux_loss_coef: 0.001 (frente al 0,9 del Hub) y max_length: 4096, que retiene el 98,7 % de las filas de SFT y el 100 % de los pares de DPO. La receta es Stage-1 SFT con r=32, fusión local en NVMe con deriva de sinks de 0,00000, Stage-2 DPO balanceado con r=16 y exportación del LoRA de atención apilado de r=48. Todo el entrenamiento se ejecutó en una única sesión ininterrumpida en Modal con 1× H200. Los datos provienen del dataset congelado ilhamfp/PasalCrossRef-Train-ID (estatutos hasta 2024, sin etiquetas de modelos cerrados).

## Capacidades

- Extracción de referencias cruzadas entre artículos de normativa indonesia con grounding estricto (cita el artículo objetivo exacto).
- Clasificación de relaciones estatutarias (modificación, derogación, remisión, etc.) sobre el grafo legal.
- Generación de salidas en formato Harmony con tool calling nativo del modelo base.
- Reducción drástica de tokens de salida: 4,38 veces menos que el modelo base en la misma tarea.
- Mitigación de autoenlaces rotos: reduce los enlaces falsos de 23 a 6 en 1.002 ejecuciones frente a SFT.
- Capacidad multilingüe limitada a indonesio e inglés.
- Soporte de controles de tool calling (mejora de 15,0 pp en controles frescos tras DPO).
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Indexación de bases de datos legales: extraer automáticamente las referencias entre artículos al ingerir nuevas normas en Pasal.id, con un rendimiento de 23,28 artículos por segundo en una H200 y un coste de 0,0537 USD por 1.000 artículos.
- Mantenimiento de grafos estatutarios: actualizar el grafo de 226.798 normas cuando se publican leyes nuevas, sustituyendo regex frágiles que generan autoenlaces rotos (164,7 por cada 1.000 artículos en producción).
- Validación de citas en borradores normativos: comprobar que un proyecto de ley cita artículos existentes y vigentes, usando el grounding estricto del adaptador para evitar referencias inventadas.
- Asistencia a juristas y redactores: generar listados de artículos afectados por una enmienda con enlaces clicables resueltos (1.056,9 por cada 1.000 artículos).
- Auditoría de derogaciones: detectar cláusulas de derogación explícitas e implícitas que los sistemas basados en reglas pasan por alto en cláusulas de enmienda citadas.
- Pipeline de CI/CD documental: integrar el adaptador vía vLLM con enable_lora=True sobre el modelo base oficial para verificar referencias cruzadas en cada commit de un repositorio normativo.
- Investigación académica en NLP legal: usar el benchmark congelado PasalCrossRef-Bench-2026 (487 artículos, 416 familias disjuntas) como referencia reproducible para evaluar extracción de citas.

## Benchmarks y rendimiento

Evaluación con 3 semillas (42/43/44) en H200, vLLM 0.32.0, enable_lora=True, temperatura 0,2, top_p 0,95, top_k 64.

| Split 2026 (post-cutoff) | Regex web | Regex V3 | Base gpt-oss-20b | SFT r=32 | Ajustado r=48 | IC 95 % vs base |
|---|---:|---:|---:|---:|---:|---|
| test_gold (n=334) | 21,86 % | 72,46 % | 48,80 % (F1 39,66 %) | 83,63 % (F1 89,12 %) | 84,03 % (F1 90,49 %) | [+30,64, +39,78] pp |
| reserve_gold (n=105) | 20,00 % | 74,29 % | 45,40 % (F1 34,04 %) | 86,03 % (F1 90,27 %) | 86,67 % (F1 89,17 %) | [+33,00, +49,36] pp |
| PDFs BPK 2026 (n=48) | 41,67 % | 79,17 % | 56,94 % (F1 40,42 %) | 83,33 % (F1 89,88 %) | 85,42 % (F1 91,18 %) | [+19,05, +40,58] pp |
| Combinado 2026 (n=487) | 23,41 % | 73,51 % | 48,87 % (F1 38,42 %) | 84,12 % (F1 89,45 %) | 84,74 % (F1 90,24 %) | [+32,13, +39,81] pp |

Por semilla en test_gold: 84,43 %, 83,83 % y 83,83 % (84,0319 % ± 0,3457 %). Frente a upgraded_regex_v3: +11,58 pp [+7,21, +16,16] en test_gold (p < 1e-5). El DPO aporta +1,37 pp de micro-F1 sobre SFT, reduce un 73,9 % los autoenlaces falsos y mejora +2,08 pp en PDFs frescos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende de la cuantización del modelo base gpt-oss-20b (el adaptador añade 45,59 MB).
- GPU recomendadas: 1× H200 para el rendimiento medido (23,28 artículos por segundo, 0,0537 USD por 1.000 artículos).
- GPU de consumo: no disponible en la información proporcionada.
- Despliegue: vLLM 0.32.0 con enable_lora=True sobre openai/gpt-oss-20b oficial; el adaptador se carga como LoRA PEFT. No se documentan opciones con llama.cpp u Ollama.
- Latencia y throughput: 23,28 artículos por segundo en 1× H200; el modelo base sin ajustar rinde 9,16 artículos por segundo y consume 4,38 veces más tokens de salida.

## Comparativa con modelos similares

| Sistema | Tipo | Exact match test_gold | Coste por 1k artículos | Licencia |
|---|---|---:|---:|---|
| Pasal-CrossRef-gpt-oss-20b (r=48) | LoRA sobre gpt-oss-20b | 84,03 % | 0,0537 USD | Apache 2.0 |
| Base openai/gpt-oss-20b | MoE 20B sin ajustar | 48,80 % | 0,1365 USD | Apache 2.0 |
| SFT r=32 | LoRA intermedio | 83,63 % | 0,0553 USD | Apache 2.0 |
| upgraded_regex_v3 | Reglas heurísticas | 72,46 % | CPU | No aplica |
| prod_web_crossref | Regex en producción | 21,86 % | CPU | No aplica |

No se dispone de comparación con otros adaptadores LoRA legales de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en normativa indonesia; su rendimiento en otros ordenamientos jurídicos no está documentado.
- El contexto de entrenamiento se limita a 4096 tokens; artículos muy largos podrían truncarse.
- Riesgo de alucinación en referencias no vistas: aunque el grounding estricto reduce errores, el benchmark muestra un 3,0 por cada 1.000 artículos de autoenlaces rotos y 161,7 por cada 1.000 de referencias incorrectas inseguras.
- El DPO reduce pero no elimina los autoenlaces falsos (6 frente a 23 en SFT sobre 1.002 ejecuciones).
- Los datos de entrenamiento solo cubren estatutos hasta 2024; la generalización a normas posteriores se evalúa en el benchmark 2026 pero no está garantizada en dominios no cubiertos.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base openai/gpt-oss-20b.
- El adaptador requiere cargarse junto al modelo base oficial; no es un modelo autónomo.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilhamfp/Pasal-CrossRef-gpt-oss-20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Demo interactiva y explorador de 487 leyes: https://huggingface.co/spaces/ilhamfp/PasalCrossRef-gpt-oss
- Dataset de entrenamiento: https://huggingface.co/datasets/ilhamfp/PasalCrossRef-Train-ID
- Benchmark 2026: https://huggingface.co/datasets/ilhamfp/PasalCrossRef-Bench-2026
- Perfil del autor: https://github.com/ilhamfp
- Pasal.id: https://pasal.id
