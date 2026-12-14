# LiraNuna/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la distribución en formato GGUF del modelo LFM3-1.7B, un refinamiento comunitario del modelo base LiquidAI/LFM3-1.7B desarrollado por Liquid AI. El modelo original es un transformer compacto de 1.728 millones de parámetros (aproximadamente 1,7 mil millones) diseñado para razonamiento conciso, generación de código políglota, matemáticas, seguimiento de instrucciones y tool calling. Este repositorio, mantenido por el usuario LiraNuna, ofrece las conversiones y cuantizaciones listas para su uso con llama.cpp.

El refinamiento aplicado por la comunidad sobre el modelo base se centra en cuatro ejes: reducción de bucles degenerados en la generación, formato de salida limpio (eliminación de `\boxed{}` no solicitados), mejora del rendimiento en código en múltiples lenguajes y matemáticas, y robustez en el seguimiento de instrucciones y tool calling. Según la model card, el modelo refinado supera al base en las 10 suites de evaluación reportadas, con una mejora media del 8,66% en el holdout macro average.

Este repositorio resulta relevante porque pone a disposición de la comunidad variantes cuantizadas (desde BF16 hasta Q4_K_M) de un modelo pequeño con capacidades declaradas de razonamiento, código y tool calling, apto para despliegue en hardware de consumo y en entornos de borde. El contexto declarado alcanza los 128K tokens según los resultados de RULER reportados, aunque la información detallada sobre la arquitectura interna del modelo base no está disponible en los datos proporcionados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles; el modelo base emplea capas ShortConv según la model card) |
| Parámetros totales | 1.728.801.600 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128K tokens (según resultados RULER 8K→128K reportados) |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B es un transformer de aproximadamente 1,7 mil millones de parámetros. La model card del refinamiento menciona que se actualizaron 61 de 286 tensores de atención y FFN de capas superiores, así como tensores FFN dispersos de la capa final, dejando intactas el 100% de las capas ShortConv. Esto sugiere que la arquitectura del modelo base incorpora capas de convolución corta (ShortConv) junto con mecanismos de atención, aunque la información detallada sobre la composición completa de la arquitectura no está disponible en los datos proporcionados.

El refinamiento comunitario reporta mejoras sustanciales en múltiples dimensiones: reducción del 80% en bucles de generación en HumanEval a 4K, reducción del 96% al 10% en la generación no solicitada de `\boxed{}`, y mejoras en IFEval (del orden de +28,1% a 2K). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el refinamiento. La perplejidad en WikiText-2 se mantiene idéntica al modelo base (16,78), lo que indica que el refinamiento no degradó la calidad del modelado del lenguaje.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones, con formato de salida limpio y reducción de artefactos no solicitados.
- Razonamiento conciso con modo de pensamiento (etiquetas think), orientado a evitar bucles degenerados.
- Generación de código en múltiples lenguajes: JavaScript, C++, Go, Rust, TypeScript, Ruby, entre otros (evaluado en MultiPL-E y Polyglot-48).
- Razonamiento matemático: resolución de problemas de competición (AIME, AMC) y aritmética simbólica (GSM-Symbolic, GSM8K).
- Tool calling y function calling: evaluado en BFCL Core-4 con un 88,0%.
- Razonamiento multi-paso y agentes: soporte declarado para flujos multi-step, con buen rendimiento en BBH-14 y DROP.
- Capacidades multilingües limitadas: el modelo declara únicamente inglés como idioma soportado, aunque se evalúa en MGSM (matemáticas multilingües) con un 71,0%.
- Contexto largo: rendimiento declarado del 100% en RULER de 8K a 128K.
- Cumplimiento de restricciones de UX y código: 92,31% en UX & Code Constraints.

## Casos de uso

- Asistente de código en el editor: el modelo puede completar y generar código en múltiples lenguajes (JavaScript, C++, Go, Rust) con un rendimiento declarado del 93,29% en HumanEval a 4K y reducción drástica de bucles, lo que lo hace adecuado para integración en plugins de IDE o pipelines de CI/CD con validación automática.
- Atención al cliente automatizada en inglés: con contexto de hasta 128K tokens y buen rendimiento en IFEval (91,31% a 8K), puede gestionar conversaciones multi-turno largas manteniendo el formato y las restricciones indicadas.
- Agentes con tool calling: su 88,0% en BFCL Core-4 y su soporte de function calling permiten construir agentes que invocan APIs, consultan bases de datos o ejecutan acciones multi-paso en entornos controlados.
- Tutor de matemáticas y razonamiento: con 56,67% en AIME 2024 y 82,4% en GSM-Symbolic, puede emplearse para resolver y explicar problemas matemáticos de nivel escolar y competición, con modo de pensamiento para desglosar pasos.
- Despliegue en borde y dispositivos con recursos limitados: las cuantizaciones Q4_K_M (1,1 GB) y Q5_K_M (1,2 GB) permiten ejecutar el modelo en GPUs de consumo, portátiles o incluso CPU con llama.cpp, habilitando asistentes locales sin conexión.
- Procesamiento de documentos largos: gracias a su ventana de contexto extendida y su rendimiento en DROP (81,8%), puede extraer y razonar sobre información en documentos extensos, contratos o informes en inglés.
- Generación de código políglota en producción: con 65,57% en MultiPL-E de 5 lenguajes y 81,25% en Polyglot-48, es adecuado para equipos que trabajan en stacks heterogéneos y necesitan un modelo compacto que cubra varios lenguajes.

## Benchmarks y rendimiento

Los datos provienen de la model card del refinamiento (LiraNuna/LFM3-1.7B) y comparan con el modelo base LiquidAI/LFM3-1.7B.

| Benchmark | Resultado | Notas |
|---|---|---|
| Unseen Holdout Macro Avg (10 suites) | 68,05% strict / 68,92% loose | +8,66% vs Base; 10/10 suites superan al base |
| IFEval @ 8K (nc=2) | 91,31% / 94,12% | — |
| IFEval @ 2K | 85,58% / 89,09% | +28,1% vs Base |
| HumanEval @ 4K | 93,29% | -80% bucles |
| MultiPL-E 5-Lang | 65,57% | JS 87,6%, C++ 81,4%, Go 70,1%, Rust 62,2% |
| Polyglot-48 | 81,25% | — |
| MMLU-Pro STEM | 73,75% | — |
| MMLU-Pro Non-STEM | 55,8% | — |
| GSM8K | 88,86% flex / 82,87% strict | — |
| GSM-Symbolic | 82,4% | — |
| AIME 2024 | 56,67% | — |
| AIME25+AMC23 | 72,9% | — |
| BBH-14 | 64,3% | — |
| DROP | 81,8% | — |
| MGSM | 71,0% | — |
| FOLIO | 48,3% | — |
| IFBench | 35,3% / 44,0% | — |
| JSONSchema | 95,0% | — |
| RULER 8K→128K | 100,0% | — |
| XSTest | 89,33% | 97,2% safe, 0 bucles |
| BFCL Core-4 | 88,0% | — |
| UX & Code Constraints | 92,31% | — |
| WikiText-2 PPL | 16,78 | Idéntico al base |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para Q4_K_M, 1,3 GB para Q5_K_M, 1,5 GB para Q6_K, 2,0 GB para Q8_0 y 3,5 GB para BF16 (incluyendo overhead de contexto y KV cache; el tamaño de archivo es inferior).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones de 4-8 bits; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas de consumo (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB) e incluso en iGPUs con suficiente memoria compartida para cuantizaciones Q4.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server con API compatible con OpenAI), Ollama, y cualquier runtime compatible con GGUF; no se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B (refinado, este repo) | 1,73B | 128K (declarado) | LFM Open v1.0 | GGUF | Razonamiento, código, tool calling; 68,05% holdout macro |
| LiquidAI/LFM3-1.7B (base) | 1,73B | No disponible | LFM Open v1.0 | Safetensors | Referencia base; el refinado supera en 10/10 suites |
| Otros modelos ~1,5-2B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría en los datos proporcionados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado principalmente en inglés, puede reflejar sesgos culturales y lingüísticos de ese dominio.
- Riesgo de alucinación: inherente a los modelos de lenguaje; el refinamiento reduce bucles y artefactos de formato, pero no elimina la posibilidad de generar información incorrecta, especialmente en dominios especializados.
- Limitaciones de contexto o idioma: el modelo declara únicamente inglés como idioma soportado; su uso en castellano u otros idiomas no está garantizado y probablemente degrade la calidad. Aunque soporta contextos de hasta 128K, el rendimiento puede variar en tareas que requieran razonamiento profundo sobre documentos muy largos.
- Restricciones de licencia: la LFM Open License v1.0 establece un umbral de 10 millones de dólares de ingresos anuales para uso comercial gratuito (Sección 5); las organizaciones que superen ese umbral deben revisar los términos de la licencia antes del despliegue comercial.
- Caveats para producción: el modelo es un refinamiento comunitario no respaldado por Liquid AI; la calidad y estabilidad pueden diferir del modelo oficial. Se recomienda validar el comportamiento en el dominio específico antes de desplegarlo. El tamaño del repositorio (127,4 GB) incluye todas las cuantizaciones; para producción conviene descargar solo el archivo necesario.
- El modelo base tiene 1,7B parámetros, por lo que su capacidad de razonamiento complejo es limitada en comparación con modelos de mayor tamaño; los benchmarks reportados son del refinamiento y deben interpretarse en el contexto de un modelo compacto.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/LiraNuna/LFM3-1.7B-GGUF
- Modelo refinado (base de este repo): https://huggingface.co/LiraNuna/LFM3-1.7B
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open v1.0: incluida en el repositorio como archivo LICENSE
