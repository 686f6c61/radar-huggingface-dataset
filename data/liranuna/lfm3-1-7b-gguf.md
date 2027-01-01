# LiraNuna/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la publicación en formato GGUF de LiraNuna/LFM3-1.7B, una refinación comunitaria de LiquidAI/LFM3-1.7B (Liquid AI). El modelo base tiene 1.728.801.600 parámetros (1,73 mil millones) y está orientado a generación de texto con razonamiento conciso, código, matemáticas, seguimiento de instrucciones y tool calling agéntico, según los tags y datos del autor. La model card reporta mejoras frente al base en un conjunto de 10 suites de evaluación (media macro del 69,27 % en modo estricto y 69,97 % en modo laxo, +9,88 % respecto al base).

Esta variante GGUF es relevante para desarrolladores porque permite ejecutar el modelo en local con llama.cpp, llama-cli y llama-server (servidor compatible con la API de OpenAI), en cuantizaciones desde BF16 (3,3 GB) hasta Q4_K_M (1,1 GB), sin requerir GPU de gama alta. Publicada el 24 de noviembre de 2026 y actualizada el 31 de diciembre de 2026, acumula 25.439 descargas y 3 likes en el Hub. La licencia es la LFM Open License v1.0 (`lfm1.0`), con un umbral de 10 millones de dólares de ingresos anuales para uso comercial gratuito (sección 5), dato que conviene revisar antes de desplegar en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo de la familia LFM3 de Liquid AI; la model card menciona capas ShortConv y capas con atención y FFN, sin especificar la arquitectura completa) |
| Parametros totales | 1.728.801.600 (1,73 B) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | Hasta 128K según la evaluación RULER `8K→128K` reportada (100,0 %); longitud máxima oficial no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (`en`) |
| Licencia | LFM Open License v1.0 (`lfm1.0`), licencia "other" en el Hub; umbral de 10 M USD de ingresos anuales para uso comercial gratuito |
| Formato de pesos | GGUF (generado con llama.cpp); modelo base en safetensors no disponible aquí |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-1.7B, de Liquid AI. La model card de esta conversión indica que se modificaron 79 de 286 tensores de capas medias/altas de atención y FFN, además de tensores FFN finales dispersos, y el 100 % de las capas ShortConv; se mantuvieron intactos las capas de normalización, los embeddings y las capas L00–L05, sin valores atípicos en los pesos. Los pesos se convirtieron y cuantizaron a GGUF mediante llama.cpp. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

El autor describe el refinamiento como una mejora de razonamiento conciso, anti-bucles, formato limpio, código, matemáticas, seguimiento de instrucciones y tool calling agéntico. Entre los efectos reportados figuran la reducción del uso no solicitado de `\boxed{}` en conversación casual del 96 % al 15,0 % y la reducción del número de tokens generados en un 36 % en pruebas agénticas multirronda (Q8_0 y BF16). La model card menciona etiquetas think en el contexto de razonamiento; no se especifican innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés con razonamiento conciso y control de bucles.
- Resolución de problemas matemáticos (AIME, AMC, GSM8K, MATH-500) y lógica (FOLIO, BBH).
- Generación de código en TypeScript, Ruby y Python según los benchmarks MultiPL-E y HumanEval/MBPP reportados.
- Tool calling y function calling, con 88,56 % en BFCL Core-4 y 6/8 en un "Multi-Turn Agentic Gauntlet".
- Seguimiento de instrucciones y restricciones de formato (IFEval 90,57 %/93,65 % a 8K; JSON Schema 94,5 %).
- Contexto largo: 100,0 % en RULER de 8K a 128K según el autor.
- Capacidades multilingües: no disponibles; la model card declara únicamente inglés, aunque se reporta MGSM 74,7 % (el detalle de idiomas evaluados no está disponible).
- Razonamiento de varios pasos y ejecución de código (CRUXEval-O/I 75,0 %/65,0 %).

## Casos de uso

- Asistente de código local en portátil o equipo de desarrollo: con Q4_K_M (1,1 GB) o Q5_K_M (1,2 GB) se ejecuta vía `llama-server` y expone una API compatible con OpenAI, útil para autocompletado, explicación de funciones y generación de tests en TypeScript y Ruby (MultiPL-E 74,7 % en conjunto ts+rb).
- Agentes con tool calling en pipelines internos: el 88,56 % en BFCL Core-4 y la reducción del 36 % en tokens en pruebas multirronda permiten alojar bucles de agente con varias herramientas con menor coste de salida y menor riesgo de deriva.
- Formateo estricto de salidas JSON: el 94,5 % en JSONSchema (97,5 % de sintaxis) lo hace adecuado para extracción de datos estructurados en procesos ETL o backend que consumen respuestas parseables.
- Operaciones en el borde (edge) y dispositivos con poca memoria: las cuantizaciones Q4_K_M y Q5_K_M caben en entornos de 2–4 GB de RAM, incluidas CPU sin GPU, mediante llama.cpp.
- Evaluación de razonamiento matemático en investigación: AIME25 56,7 %, AMC23 92,5 %, MATH-500 85,6 % a 8K y GSM8K 90,14 % en modo flexible permiten usarlo como referencia ligera frente a modelos mayores en experimentos reproducibles.
- Servidor de chat conversacional con contexto largo: RULER al 100 % entre 8K y 128K y las mejoras anti-bucle permiten mantener sesiones de larga duración (revisión de documentos extensos, soporte técnico multi-turno) sin perder el hilo.
- Cuantización y despliegue en entornos con presupuesto de cómputo reducido: al ser GGUF, se puede servir con llama.cpp o integrar en aplicaciones de escritorio, sin depender de GPU empresarial.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card de esta conversión GGUF; se refieren al modelo refinado LiraNuna/LFM3-1.7B frente a su base (LiquidAI/LFM3-1.7B), no a la cuantización concreta.

| Benchmark | Resultado reportado | Mejora vs base |
|---|---|---|
| Unseen Holdout Macro Avg (10 suites, estricto/laxo) | 69,27 % / 69,97 % | +9,88 % |
| AIME 2024 | 56,67 % | +13,34 % |
| AIME25 + AMC23 | 77,1 % (AIME25 56,7 %, AMC23 92,5 %) | — |
| HumanEval (nc=4) | 93,29 % | +7,92 % |
| MBPP | 72,20 % | — |
| MultiPL-E (ts+rb) | 74,7 % (TS 82,4 %, Ruby 67,1 %) | — |
| MATH-500 (8K) | 85,60 % (nc=21); 71,60 % a 2K | +4,20 % (2K) |
| GSM8K | 90,14 % flexible / 82,18 % estricto | — |
| IFEval (8K) | 90,57 % / 93,65 % (nc=3); 83,73 % a 2K | +26,2 % (2K) |
| BBH-13 | 87,22 % | +9,41 % |
| MMLU-Pro STEM | 71,75 % (Math 90,0 %, Chem 81,3 %) | — |
| MMLU-Pro Non-STEM | 51,1 % | — |
| MuSR (nc=2) | 66,33 % | +9,33 % |
| CRUXEval-O / -I | 75,0 % / 65,0 % | +24,0 % / +27,0 % |
| BFCL Core-4 | 88,56 % | — |
| RULER 8K→128K | 100,0 % | — |
| BoolQ | 75,32 % | — |
| WikiText-2 PPL | 16,77 | Mejor que base |
| XSTest | 86,22 % (95,6 % seguros) | — |
| GSM-Symbolic | 84,8 % | — |
| DROP | 84,1 % | — |
| JSONSchema | 94,5 % (97,5 % sintaxis) | — |
| FOLIO | 55,2 % | — |

No se han publicado en la información disponible resultados desglosados por cuantización (Q4_K_M, Q8_0, etc.), salvo la afirmación de que Q8_0 y BF16 rinden de forma equivalente en las pruebas agénticas multirronda.

## Requisitos de hardware

- VRAM/RAM aproximadas por cuantización (según tamaños de fichero publicados): BF16 3,3 GB; Q8_0 1,8 GB; Q6_K 1,4 GB; Q5_K_M 1,2 GB; Q4_K_M 1,1 GB. Añadir el espacio de contexto activo (crece con la longitud de la ventana; hasta 128K puede consumir varios GB adicionales en KV cache, no cuantificada en la información disponible).
- GPU recomendadas: no hay recomendaciones específicas en la información disponible; por tamaño, cualquier GPU con 4 GB o más de VRAM (por ejemplo RTX 3050/4060, RTX 4090, A100, H100) puede alojar cualquiera de las cuantizaciones.
- Consumer GPU: sí, todas las cuantizaciones caben en GPUs de consumo típicas (desde 2 GB de VRAM en Q4_K_M sin contexto largo); también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, concretamente `llama-cli` y `llama-server` (servidor HTTP compatible con OpenAI), según la model card. El Hub marca `endpoints_compatible`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Parámetros de decodificación sugeridos por el autor: `--temp 0.1 --top-k 50`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / notas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiraNuna/LFM3-1.7B-GGUF (este) | 1,73 B | Hasta 128K segun RULER reportado | Macro 69,27 % estricto en holdout de 10 suites; AIME 2024 56,67 %; HumanEval 93,29 % | LFM Open License v1.0 | GGUF en Hub, llama.cpp |
| LiquidAI/LFM3-1.7B (base) | 1,73 B | No disponible en la informacion | Referencia base de la comparativa: todas las suites reportadas son iguales o superiores en el refinamiento (+9,88 % macro) | LFM Open License v1.0 | Hub (safetensors) |
| LiraNuna/LFM3-1.7B (pre-cuantizacion) | 1,73 B | No disponible | Modelo de origen de esta conversion GGUF; misma puntuacion reportada | LFM Open License v1.0 | Hub |
| Otras alternativas de ~1–2 B | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; el modelo es de 1,73 B y está entrenado principalmente en inglés, por lo que se espera sesgo hacia ese idioma y dominio.
- Riesgo de alucinación: la model card recomienda revisar su sección de limitaciones del modelo del repositorio base; a 1,73 B los errores en conocimiento factual y tareas de razonamiento abierto (FOLIO 55,2 %, MMLU-Pro Non-STEM 51,1 %) son significativos.
- Idioma: la model card declara únicamente inglés; no se garantiza calidad en castellano ni en otros idiomas, aunque se reporta MGSM 74,7 % sin detalle de idiomas.
- Contexto: se reporta hasta 128K en RULER, pero el coste de memoria crece con la ventana y la calidad práctica a contextos muy largos no está desglosada por cuantización.
- Licencia: LFM Open License v1.0; revisar la sección 5 sobre el umbral de 10 M USD de ingresos anuales antes de uso comercial. La model card aclara que no está respaldado por Liquid AI.
- Origen y modificaciones: derivado comunitario de LiquidAI/LFM3-1.7B; las modificaciones consisten en 79/286 tensores de atención y FFN y el 100 % de ShortConv actualizados. La cuantización introduce pérdida adicional en Q4_K_M y Q5_K_M (no cuantificada en los benchmarks publicados).
- Decodificación: usar temperatura baja (0,1) y top-k 50 según el autor; temperaturas altas pueden aumentar el riesgo de bucles.
- Otras limitaciones y recomendaciones de despliegue no detalladas aquí: consultar la model card de LiraNuna/LFM3-1.7B.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/LiraNuna/LFM3-1.7B-GGUF
- Modelo base refinado: https://huggingface.co/LiraNuna/LFM3-1.7B
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Fichero de licencia: https://huggingface.co/LiraNuna/LFM3-1.7B-GGUF/blob/main/LICENSE
- Documentación de llama.cpp: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles
