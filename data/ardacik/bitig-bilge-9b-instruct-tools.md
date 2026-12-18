# ardacik/Bitig-Bilge-9B-Instruct-Tools

## Resumen

Bitig-Bilge-9B-Instruct-Tools es un modelo de lenguaje de 9.031.693.312 parámetros (9B denso) desarrollado por el usuario ardacik, obtenido mediante ajuste fino supervisado sobre el modelo base BILGEM-AI/Bilge-9B-base, entrenado desde cero por TÜBİTAK BİLGEM con prioridad al turco. La arquitectura es Qwen3 densa en precisión bf16, con soporte nativo de tool calling en formato Hermes/Qwen y un modo de razonamiento opcional (etiquetas think). El modelo se distribuye bajo licencia bilge-community-1.0 y cubre principalmente turco e inglés, además de capacidades experimentales en turco otomano, chagatai y túrquico antiguo.

Su relevancia radica en ser una de las pocas alternativas abiertas orientadas al turco con soporte robusto de function calling, cadenas multi-paso de llamadas a herramientas y modo de pensar activable. El contexto efectivo es de unos 8K tokens, lo que limita su uso a tareas de ventana moderada. Existe una versión GGUF (Q8_0 y Q5_K_M) publicada en un repositorio separado, lo que facilita el despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen3 |
| Parametros totales | 9.031.693.312 (9B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | ~8K tokens efectivos |
| Tipos de cuantizacion | bf16 (repo principal), Q8_0 y Q5_K_M (repo GGUF) |
| Idiomas soportados | turco (principal), inglés; capacidades experimentales en otomano, chagatai y túrquico antiguo |
| Licencia | bilge-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B parámetros con arquitectura Qwen3, ajustado por instrucciones a partir de Bilge-9B-base. El ajuste fino combina varios datasets de tool calling y conversación: NousResearch/hermes-function-calling-v1, Tuguberk/turkish-hermes-function-calling, atasoglu/turkish-tool-calling-10k, bilalabic/turkish-tool-calling, nvidia/When2Call, OpenAssistant/oasst_top1_2023-08-25, turkish-nlp-suite/InstrucTurca, AlicanKiraz0/Turkce-Atlas-Instruct, MarulAI/Marul-SFT-TR, AlicanKiraz0/Turkish-CoT-Instruct-Dataset y malhajar/gsm8k-tr. No se detalla el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

Entre las innovaciones destacables está el soporte de modo de razonamiento opcional mediante etiquetas think (activado con `enable_thinking=True`), compatible con el uso de herramientas, y una plantilla de chat que mapea las llamadas de función al formato `<tool_call>{...}</tool_call>` y los resultados a `<tool_response>`. El tokenizador emplea un pre-tokenizer llamado "bilge" que requiere versiones recientes de llama.cpp (PR #34408, 2026-12-11 o posterior) y LM Studio con runtime llama.cpp 2.87.0 o superior.

## Capacidades

- Generación de texto conversacional en turco e inglés con seguimiento de instrucciones.
- Tool calling y function calling en formato Hermes/Qwen, con soporte de llamadas paralelas y cadenas multi-paso (llamada, resultado, nueva llamada, respuesta).
- Modo de razonamiento opcional con etiquetas think antes de la respuesta, también operativo durante el uso de herramientas.
- Uso consistente de una herramienta de calculadora cuando el problema lo requiere, emitiendo la expresión completa antes de calcular.
- Consulta de la hora y la fecha mediante herramientas para resolver preguntas temporales ("este año", edad, años transcurridos).
- Capacidades multilingües centradas en turco e inglés.
- Capacidades experimentales en turco otomano (con alfabeto árabe), chagatai y túrquico antiguo (escritura orkhon, rango Unicode U+10C00–U+10C4F): glosado, traducción y transcripción.
- Comportamiento controlado ante herramientas: no invoca herramientas si no son necesarias, pide información faltante y rechaza cuando no existe una herramienta adecuada.

## Casos de uso

- Asistentes de atención al cliente en turco: el modelo gestiona conversaciones multi-turno con contexto de hasta ~8K tokens y puede invocar herramientas de consulta de pedidos o estado de cuenta mediante function calling.
- Automatización de operaciones con herramientas: integración en pipelines que requieran encadenar varias llamadas (por ejemplo, consultar fecha, calcular importe y registrar resultado) gracias al soporte multi-paso.
- Cálculo financiero con calculadora: descuentos, IVA y operaciones aritméticas compuestas donde el modelo delega el cálculo en una herramienta y reproduce el resultado literal.
- Procesamiento de documentos históricos en turco otomano o chagatai: transcripción y glosado asistido, adecuado para proyectos de digitalización con revisión humana posterior.
- Enrutamiento de consultas a APIs en aplicaciones turcas: el modelo decide cuándo llamar a una herramienta, cuándo pedir más datos y cuándo rechazar, útil como capa de decisión previa a la ejecución.
- Generación de respuestas con razonamiento explícito: activando el modo think, el modelo produce cadenas de razonamiento en turco antes de responder, útil para tareas educativas o de análisis paso a paso.
- Despliegue local en estaciones de trabajo: gracias a las versiones GGUF Q5_K_M (~6,8 GB) y Q8_0 (~9,6 GB), puede ejecutarse en GPUs de consumo mediante llama.cpp o LM Studio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una prueba interna de aritmética simple ("20+18") con los ajustes de muestreo recomendados, donde el modelo obtuvo 9/9 aciertos, frente a fallos frecuentes con temperature 1.0 y repeat penalty 1.25.

## Requisitos de hardware

- VRAM estimada en bf16: ~19,5 GB con contexto de 8K (pesos ~18 GB).
- VRAM estimada en Q8_0: ~11 GB con contexto de 8K.
- VRAM estimada en Q5_K_M: ~8 GB con contexto de 8K.
- GPU recomendadas: A100, H100 o L40S para bf16; RTX 4090 (24 GB) para bf16 o Q8_0; GPUs de 8-12 GB para Q5_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090 con bf16 o Q8_0, y en GPUs de 8-12 GB con Q5_K_M.
- Opciones de despliegue: transformers (>=5), llama.cpp (llama-server con `--jinja`), LM Studio (runtime llama.cpp 2.87.0 o superior), text-generation-inference y endpoints compatibles con OpenAI.
- Latencia y throughput: no disponible.
- Ajustes de muestreo recomendados: temperature 0.6-0.7, top_p 0.8, top_k 20, repeat penalty desactivado (1.0), min_p 0-0.05.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bitig-Bilge-9B-Instruct-Tools | 9B denso | ~8K | Turco + tool calling | bilge-community-1.0 | Hugging Face (safetensors y GGUF) |
| Qwen3-8B | 8B denso | no disponible en esta ficha | Multilingüe general + tool calling | Apache 2.0 (según familia Qwen3) | Hugging Face |
| Bilge-9B-base | 9B denso | no disponible en esta ficha | Base turco de TÜBİTAK BİLGEM | bilge-community-1.0 | Hugging Face |

La comparación con Qwen3-8B se apoya en que el modelo hereda la arquitectura Qwen3, pero no se dispone de datos de benchmarks que permitan contrastar rendimiento entre ambos. Frente a Bilge-9B-base, la diferencia principal es el ajuste por instrucciones y el soporte de tool calling y modo think.

## Limitaciones y advertencias

- Contexto efectivo limitado a ~8K tokens, insuficiente para documentos largos o conversaciones extensas.
- El repeat penalty debe permanecer desactivado; valores por defecto de LM Studio (1.1) o superiores degradan la precisión aritmética.
- Las capacidades en turco otomano, chagatai y túrquico antiguo se aprendieron de datos generados por un motor basado en diccionarios y no han pasado por revisión experta.
- El modelo no es una versión oficial de TÜBİTAK BİLGEM y no está aprobado, probado ni respaldado por TÜBİTAK.
- La licencia bilge-community-1.0 no es una licencia estándar abierta; conviene revisar sus términos en https://bilge.gov.tr/license antes de uso comercial.
- Riesgo de alucinación en consultas factuales y en la generación de argumentos de herramientas cuando faltan datos.
- El soporte de tool calling depende de la plantilla de chat; el cliente debe devolver las llamadas como `tool_calls` en formato OpenAI y los resultados como mensajes de rol tool.
- La compatibilidad con llama.cpp requiere versiones recientes que incluyan el pre-tokenizer "bilge".
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face (repo principal): https://huggingface.co/ardacik/Bitig-Bilge-9B-Instruct-Tools
- Hugging Face (GGUF): https://huggingface.co/ardacik/Bitig-Bilge-9B-Instruct-Tools-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- Proyecto Bilge: https://bilge.gov.tr/license
