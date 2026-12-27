# kingjones777/Rewrite3-27B-SuperRoc-GGUF

## Resumen

Rewrite3-27B-SuperRoc-GGUF es una cuantización en formato GGUF del modelo Rewrite3-27B, desarrollada por el usuario kingjones777 a partir del checkpoint bf16 original de aikexue170. El modelo fuente está ajustado específicamente para la reescritura de texto de novelas web en chino, aunque la model card no detalla su arquitectura interna más allá de indicar que incorpora una cabeza de borrador integrada (draft head) para decodificación especulativa MTP.

La relevancia de esta publicación radica en su empaquetado para hardware AMD: emplea el formato ROCm-FP4, diseñado para GPUs AMD con una escala por cada 32 pesos y 4,25 bits por peso, y está optimizado para el motor de inferencia Super Roc en chips Strix Halo (Ryzen AI Max+ 395, gfx1151). El archivo único ocupa 15,3 GB con una media de 4,48 bits por peso, permitiendo ejecutar un modelo de 27B de parámetros con un contexto cargado de 131.072 tokens en un sistema con memoria unificada de 128 GB.

Las mediciones publicadas en el Strix Halo alcanzan 584 tok/s de procesamiento de prompt, 22,71 tok/s de generación con contexto de 1K y 66,28 tok/s con contexto de 8K, lo que la convierte en una referencia práctica para el despliegue local de modelos grandes en plataformas AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle de capas no disponible; incluye capas recurrentes y cabeza de borrador MTP integrada) |
| Parametros totales | 27B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (contexto cargado en la configuración de referencia) |
| Tipos de cuantizacion | ROCm-FP4 (4,25 bits/peso) para capas feed-forward, atención, recurrentes y draft head; Q6_K para cabeza de salida y embedding de entrada; Q8_0 para draft head y capas recurrentes; FP32 para normas y escalas |
| Idiomas soportados | no disponible (el modelo fuente está ajustado para reescritura de novelas web en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo de 15,3 GB, 4,48 bits/peso promedio) |

## Arquitectura y entrenamiento

El modelo fuente Rewrite3-27B es un transformer de 27B de parámetros con al menos capas recurrentes, según la tabla de precisión de la model card, y una cabeza de borrador MTP (multi-token prediction) integrada que actúa como drafter para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente indica que el checkpoint original está ajustado para la reescritura de texto de novelas web en chino.

La contribución técnica de esta publicación es la cuantización ROCm-FP4, un formato de 4 bits orientado a GPUs AMD que emplea una escala compartida por cada 32 pesos. La distribución de precisión no es uniforme: las capas feed-forward, la atención, las capas recurrentes y el draft head integrado se almacenan en ROCm-FP4 (4,25 bits/peso, 13,12 GB); la cabeza de salida y el embedding de entrada en Q6_K (6,56 bits/peso, 2,09 GB); parte del draft head y de las capas recurrentes en Q8_0 (8,5 bits/peso, 81 MB); y las normas y escalas en FP32 (32 bits/peso, 11 MB). El autor reporta perplejidad de 5,33 sobre un documento técnico en inglés de 11K tokens con contexto de 4096, frente a 5,30 de una cuantización stock Q4_K_M del mismo modelo, lo que indica una degradación mínima. Además, declara compatibilidad de tool calling de 7/8 en modo required y 7/8 en modo auto.

## Capacidades

- Generación de texto y reescritura de texto en chino, tarea principal del modelo fuente.
- Razonamiento con modo thinking configurable por petición mediante el parámetro chat_template_kwargs.enable_thinking (en la configuración de referencia se desactiva con etiquetas think off).
- Tool calling / function calling con soporte declarado (7/8 en pruebas de required y auto).
- Decodificación especulativa MTP nativa con drafter integrado.
- Cache de prompt: en el turno 2 se reutilizaron 6.961 de 6.986 tokens del prompt.
- Generación de código (medición específica de 29,1 tok/s sobre dos prompts de código).
- Conversacional multi-turno.

## Casos de uso

- Reescritura editorial de novelas web en chino: el modelo está ajustado específicamente para esta tarea, por lo que puede procesar capítulos completos con coherencia narrativa y estilo consistente en una sola pasada gracias al contexto de 131K tokens.
- Corrección y pulido de estilo sobre documentos técnicos largos: la perplejidad medida (5,33) sobre documentos técnicos en inglés sugiere capacidad para reescritura más controlada, aunque el dominio principal del ajuste es la narrativa.
- Despliegue local en estaciones de trabajo con Strix Halo: la cuantización ROCm-FP4 permite ejecutar 27B con contexto largo en una APU con 128 GB de memoria unificada, sin necesidad de GPU dedicada ni de CPU offload.
- Asistentes conversacionales con tool calling: el soporte declarado de function calling y la ventana de 131K tokens lo hacen viable para agentes que consultan APIs externas en flujos multi-turno.
- Generación asistida de código en pipelines internos: los 29,1 tok/s medidos en prompts de código y el soporte de tool calling permiten tareas de autocompletado y refactorización con latencia aceptable en local.
- Prototipado de flujos de agentes multi-paso: el modo thinking activable por petición permite alternar entre respuestas rápidas y razonamiento extendido según la complejidad de la consulta.
- Evaluación de cuantizaciones AMD en investigación: útil como referencia para comparar ROCm-FP4 frente a Q4_K_M en calidad de generación con perplejidad controlada.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Perplejidad (doc. inglés 11K tokens, ctx 4096) | 5,33 (stock Q4_K_M: 5,30) |
| Prompt tok/s (p1k) | 584,0 |
| Prompt tok/s (p8k) | 597,2 |
| Generación tok/s (p1k) | 22,71 |
| Generación tok/s (p8k) | 66,28 |
| Generación de código (media 2 prompts) | 29,1 tok/s |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Tiempo de carga | 17 s |
| Prompt cache turno 2 | 6.961 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |

Mediciones realizadas en Ryzen AI Max+ 395 con 128 GB, motor Super Roc 0.20.1, una petición simultánea, el 24 de noviembre de 2026.

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,3 GB de pesos; con contexto de 131K tokens es necesario espacio adicional para la KV cache, que no viene cuantificada en los datos disponibles. En un sistema Strix Halo con 128 GB de memoria unificada se ejecuta sin problemas.
- GPU recomendadas: Ryzen AI Max+ 395 (Strix Halo, gfx1151), plataforma de referencia. Existe preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) publicado en AMD Preview 1. En GPUs con menos memoria que el modelo, algunas capas se mantienen en memoria del sistema a cambio de menor velocidad.
- Compatibilidad con GPU de consumo: en placas AMD dedicadas con 16 GB o más es posible con offload parcial; no se indica compatibilidad con GPUs NVIDIA porque el formato ROCm-FP4 está orientado a AMD.
- Motores de despliegue: Super Roc (referencia), Lemonade (integrado mediante configuración de binario llamacpp.rocm_bin) y, previsiblemente, llama.cpp con soporte ROCmFPX.
- Latencia y throughput medidos: ver tabla de benchmarks. Tiempo de carga 17 s; en una petición simultánea.
- Contexto de ejecución de referencia: superroc serve con --context 131072, --speculative mtp -d 2, --min-draft-tokens 1 y --prompt-lookup.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Rewrite3-27B-SuperRoc-GGUF | 27B (sin verificar) | 131.072 tokens cargados | Apache 2.0 | GGUF ROCm-FP4 + Q6_K/Q8_0 | Optimizado para Strix Halo, perplejidad 5,33 en referencia técnica |
| aikexue170/rewrite3-27b-bf16 | 27B | no disponible | no disponible | safetensors bf16 | Checkpoint fuente sin cuantizar; requiere BF16 (más de 50 GB) |
| Cuantización stock Q4_K_M del mismo modelo | 27B | no disponible | Apache 2.0 (heredada) | GGUF | Perplejidad 5,30; sin optimización ROCm-FP4 ni cifras de rendimiento publicadas para Strix Halo |
| Otros modelos de 27B (p. ej. familias generalistas) | ~27B | variable | variable | variable | no disponible: no se aportan comparativas concretas en la información recibida |

## Limitaciones y advertencias

- El modelo fuente está ajustado para reescritura de texto de novelas web en chino; no está documentado su rendimiento generalista fuera de ese dominio.
- El formato ROCm-FP4 está soportado por llama.cpp con la extensión ROCmFPX y por Super Roc; es posible que otras herramientas (vLLM, Ollama, TGI) no reconozcan los tipos de tensor, como indica el propio autor.
- Los idiomas soportados oficialmente no están listados en la model card; el uso multilingüe más allá del chino no está verificado.
- La contabilidad de precisión proviene de las cabeceras del archivo y no de la ficha de Hugging Face, que puede mostrar valores distintos.
- El número de parámetros (27B) se infiere del nombre del repositorio y no de un recuento oficial.
- No hay cifras publicadas de rendimiento en GPUs AMD distintas de Strix Halo; las pruebas de tool calling muestran un fallo en 1 de cada 8 casos en ambos modos.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales declaradas, pero conviene verificar la licencia del modelo fuente, que no aparece en la ficha de Hugging Face.
- No se dispone de información sobre sesgos, tasa de alucinación ni datos de entrenamiento, lo que limita la evaluación de riesgos en producción.
- Uso de contexto 131K: los tok/s de generación caen de 66,28 en p8k a 22,71 en p1k en las mediciones publicadas; el rendimiento con contextos muy largos no está caracterizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Rewrite3-27B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/aikexue170/rewrite3-27b-bf16
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- AMD Preview 1 (otras GPUs AMD): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes en GPUs AMD no Strix Halo: https://github.com/kingjones30/superroc/issues/4
- ROCmFPX (formatos y contribución a llama.cpp): https://github.com/charlie12345/ROCmFPX
