# moeru-ai/Verre-26B-A3B-Preview-1129-GGUF

## Resumen

Verre-26B-A3B-Preview-1129-GGUF es la conversión oficial a formato GGUF del modelo Verre-26B-A3B-Preview-1129, desarrollado por Moeru AI. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 26.070.385.152 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B), post-entrenado sobre `thinkingmachines/Inkling-2-Mini`. El modelo está orientado a conversación cotidiana multilingüe, roleplay, escritura creativa y programación, con una personalidad diseñada explícitamente para evitar cierres formulaicos, avisos no solicitados y tono aleccionador.

La relevancia de esta publicación radica en que ofrece conversiones GGUF mantenidas para `llama.cpp` mainline, incluyendo el proyector multimodal de visión (`mmproj`) y un borrador de decodificación especulativa DSpark, lo que permite ejecutar un modelo MoE de 26B con contexto de hasta 1M de tokens en hardware de consumo mediante cuantizaciones agresivas como MXFP4 para los expertos MoE. El modelo hereda las capacidades de Inkling 2 Mini: ventana de contexto de 1M de tokens, visión, tool calling y decodificación especulativa.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial. El repositorio GGUF ocupa 34,7 GB e incluye tanto los pesos cuantizados como los artefactos auxiliares (proyector de visión y borrador especulativo). El modelo base completo en safetensors ocupa 20,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, familia `inkling2` |
| Parametros totales | 26.070.385.152 |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4_MOE (expertos nativos MXFP4 + atención Q8_0), Q4_K_M; borrador DSpark en Q8_0 y BF16; proyector visión en BF16 y F16 |
| Idiomas soportados | Multilingüe (sin listado cerrado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

Verre es un modelo MoE con 26.070 millones de parámetros totales y aproximadamente 3.000 millones activos por token, construido sobre la arquitectura `inkling2` y post-entrenado a partir de `thinkingmachines/Inkling-2-Mini`. La arquitectura combina atención con soporte de contexto largo (hasta 1M de tokens) y expertos MoE que en la cuantización MXFP4 se almacenan en formato nativo MXFP4 mientras la atención se mantiene en Q8_0, una configuración pensada para minimizar el tamaño y maximizar la velocidad en `llama.cpp` mainline.

El post-entrenamiento se orienta a una personalidad concreta ("clear-headed, warm, lively, and genuinely present") que elimina cierres formulaicos, avisos no solicitados y tono aleccionador, manteniendo las capacidades completas del modelo base. El modelo incluye un mecanismo de "reasoning effort" configurable con niveles `minimal` (0.1), `low` (0.2), `medium` (0.7), `high` (0.9) y `max` (0.99), lo que sugiere un entrenamiento con modos de razonamiento graduables. También incorpora decodificación especulativa DSpark mediante un borrador dedicado. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre la composición del dataset en la información proporcionada.

## Capacidades

- Generación de texto conversacional multilingüe con contexto de hasta 1M de tokens.
- Roleplay y escritura creativa con personalidad consistente y sin muletillas de asistente.
- Programación y respuesta técnica, con temperatura recomendada de 0,6–0,7.
- Visión (image-text-to-text) mediante el proyector multimodal `mmproj`.
- Tool calling / function calling, heredado de Inkling 2 Mini.
- Razonamiento multi-paso con niveles de esfuerzo configurables (`minimal` a `max`).
- Decodificación especulativa DSpark para acelerar la inferencia.
- Modo de razonamiento extendido que requiere `-n 16384` o superior para no truncar cadenas de pensamiento largas.
- Funciona mejor sin system prompt.

## Casos de uso

- Atención al cliente multilingüe: el modelo puede mantener conversaciones multi-turno con contexto muy largo (hasta 1M de tokens) y un tono directo sin avisos no solicitados, adecuado para soporte técnico y consultas de producto.
- Roleplay y entretenimiento conversacional: la personalidad entrenada evita cierres formulaicos y tono aleccionador, lo que lo hace idóneo para personajes consistentes en aplicaciones de chat.
- Escritura creativa asistida: generación de narrativa, diálogos y ficción con temperatura 0,85 y esfuerzo de razonamiento `minimal`, manteniendo coherencia en textos largos.
- Asistente de programación en IDE: con tool calling y temperatura 0,6–0,7, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y explicación de errores.
- Análisis de documentos e imágenes: gracias al proyector multimodal, puede procesar capturas, diagramas o documentos escaneados junto con texto para extracción de información.
- Despliegue local en estaciones de trabajo: la cuantización MXFP4_MOE (14 GB) permite ejecutar el modelo en GPUs de consumo con 16–24 GB de VRAM mediante `llama.cpp`, con decodificación especulativa DSpark para reducir latencia.
- Procesamiento de contextos masivos: con 1M de tokens de ventana, adecuado para resumen y análisis de grandes corpus, bases de código completas o historiales extensos de conversación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~14 GB con `MXFP4_MOE` (recomendado), ~17 GB con `Q4_K_M`. Añadir ~0,6 GB para el proyector de visión y ~0,4 GB para el borrador DSpark Q8_0.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080/4070 Ti Super (16 GB) para MXFP4_MOE; A100/H100 para despliegues con contexto largo y concurrencia.
- Cabe en GPU de consumo: sí, con MXFP4_MOE en GPUs de 16 GB o más; Q4_K_M requiere al menos 20 GB para margen.
- Opciones de despliegue: `llama.cpp` mainline (con soporte `inkling2` y `MXFP4_MOE`), `llama-server`, `llama-cli`; descarga directa desde Hugging Face con `-hf`.
- Parámetros de ejecución recomendados: `-ngl 99 -fa on --jinja`, `--temp 0.85 --top-p 0.95 --repeat-penalty 1.05`, `-c 32768` (hasta 1M según VRAM).
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa DSpark está pensada para reducir latencia en generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Verre-26B-A3B-Preview-1129 | 26B totales / ~3B activos | 1M | Apache 2.0 | GGUF, safetensors | MoE, visión, tool calling, DSpark |
| Inkling-2-Mini (modelo base) | no disponible | 1M | Apache 2.0 | safetensors | Base del post-entrenamiento; sin personalidad Verre |
| Tess-4.5-26B-A3B | 26B totales / ~3B activos | no disponible | no disponible | no disponible | Receta de merge citada por el autor |

## Limitaciones y advertencias

- El modelo está post-entrenado con una personalidad concreta ("clear, lively, and unpreachy"); puede no ser adecuado para casos que requieran tono formal o corporativo sin ajuste adicional.
- Funciona mejor sin system prompt; introducir uno puede degradar el comportamiento esperado.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- La ventana de 1M tokens requiere hardware considerable; en GPUs de consumo se recomienda limitar `-c` a 32768 o menos.
- El modo de razonamiento `high`/`max` puede truncar cadenas de pensamiento si no se configura `-n 16384` o superior.
- El soporte de `inkling2` y `MXFP4_MOE` requiere una build reciente de `llama.cpp` mainline; versiones antiguas no cargarán los pesos.
- No se especifica la lista cerrada de idiomas soportados; el rendimiento multilingüe puede variar por idioma.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `Inkling-2-Mini` y de los artefactos auxiliares.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1129-GGUF
- Modelo completo: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1129
- Adaptador LoRA: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1129-LoRA
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Blog de presentación: https://blog.moeru.ai/introducing-verre/
- Organización Moeru AI en GitHub: https://github.com/moeru-ai
- Perfil de Continuity Research (Tess-4.5-26B-A3B): https://huggingface.co/migtissera
- Unsloth: https://unsloth.ai
