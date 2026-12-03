# MECHUK/Tideglass-OrcaRouter-Inkling-2-Mini-GGUF

## Resumen

Tideglass-OrcaRouter-Inkling-2-Mini es una familia de cuantizaciones GGUF derivadas de Thinking Machines Lab Inkling-2-Mini, un modelo de generación de texto de aproximadamente 26.070 millones de parámetros. El autor, MECHUK, no entrena el modelo desde cero: construye variantes híbridas mediante el transplante parcial de 49 tensores procedentes de la versión abliterada de OrcaRouter sobre cuantizaciones ya existentes (Unsloth Dynamic 3.1 y ISTA-DASLab GSQ-RCO). El resultado son dos builds etiquetados como Ablit49, uno en IQ3_S (10,86 GiB) y otro en IQ4_XS (14,85 GiB), pensados para inferencia local en GPUs de consumo.

La relevancia de esta ficha es doble. Por un lado, documenta un caso poco habitual de "cuantización quirúrgica": en lugar de recuantizar uniformemente, se sustituyen payloads concretos (proyecciones de atención, down projections de expertos y embeddings de tokens) manteniendo el resto byte a byte del padre. Por otro, al importar tensores abliterados, el modelo puede heredar un comportamiento de rechazo reducido, lo que exige salvaguardas adicionales en cualquier despliegue real.

El repositorio incluye además dos artefactos opcionales: un proyector de visión `mmproj-F16.gguf` y un drafter especulativo DSpark en Q8_0 con cabeza F16. La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque el propio autor advierte que la variante es experimental y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Inkling-2-Mini; variante de bucle `inkling2_loop` en el GGUF UD) |
| Parametros totales | 26.070.385.152 (~26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (GSQ-RCO), IQ4_XS (UD), Q8_0, Q6_K, IQ4_NL, Q5_1, NVFP4 (descriptor eliminado en el híbrido), F16 (proyector y cabeza del drafter) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo con safetensors y gguf; pesos principales en GGUF) |

## Arquitectura y entrenamiento

El modelo base es Thinking Machines Lab Inkling-2-Mini, del que este repositorio no aporta detalles de entrenamiento: no se especifican tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí se documenta con precisión es el proceso de construcción de las cuantizaciones. La variante UD-IQ4_XS parte del fichero fijado de Unsloth Dynamic 3.1 `Inkling-2-Mini-UD-IQ4_XS.gguf` y conserva tokenizer, metadatos tipados, formas de tensor y 675 payloads del padre. Sobre esa base se importan 49 tensores almacenados de OrcaRouter Mix-16G: las 24 proyecciones `attn_output.weight` en Q8_0, los 24 tensores `ffn_down_exps.weight` (17 en IQ4_NL y 7 en Q5_1) y `token_embd.weight` en Q6_K. Se eliminan los 20 descriptores de down-scale NVFP4 del padre.

La variante GSQ-RCO-IQ3_S arranca del fichero fijado de ISTA-DASLab `Inkling-2-Mini-GSQ-RCO-IQ3_S.gguf` (SHA-256 de fichero completo `8a351537...62aa4cb`) y copia exactamente los mismos 49 tensores desde el build UD-Ablit49 ya verificado, sin dequantizar ni recodificar. Los 655 payloads restantes, incluida la cabeza de salida, los routers y las puertas y up projections de expertos, permanecen byte a byte idénticos a GSQ. No se añaden ni eliminan descriptores de escala. El GGUF conserva metadatos tipados, tokenizer, plantilla de chat y nombre interno del padre.

Como innovación técnica destaca el propio método de transplante: lectura por rangos HTTPS fijados en lugar de descarga completa del donante, y un manifiesto que registra nombres exactos, tramos de origen, tipos y SHA-256 resultante de los 724 payloads. El autor realizó una prueba de humo textual en una Radeon RX 6700 XT (`gfx1031`) con `strata-poly`, decodificación greedy, sin draft ni lookup: tanto el padre como el híbrido acertaron 7/7 tareas benignas (JSON, dos traducciones y cuatro preguntas diagnósticas), con secuencias generadas distintas en las siete. La NLL media en una continuación forzada de 12 tokens pasó de 0,088526 a 0,078850 nats/token del padre al híbrido. El autor aclara que no hubo falsos rechazos en el padre en ese conjunto, por lo que la prueba no demuestra reducción de rechazos ni ganancia general de calidad.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat heredada del padre.
- Razonamiento y respuesta a preguntas diagnósticas, según la prueba de humo del autor.
- Generación de JSON estructurado (validado en la prueba de humo).
- Traducción entre idiomas (dos traducciones validadas en la prueba de humo).
- Capacidad de visión opcional mediante el proyector `mmproj-F16.gguf`, aunque el autor indica que visión no fue probada en la variante GSQ.
- Decodificación especulativa opcional mediante el drafter `dspark-Inkling-2-Mini-Q8_0-F16-head.gguf`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; solo se validaron dos traducciones sin especificar pares de idiomas.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el build IQ3_S ocupa 11.657.665.280 bytes (10,86 GiB) y el IQ4_XS 15.940.078.688 bytes (14,85 GiB), lo que permite ejecutarlos en tarjetas con 12-16 GB de VRAM usando llama.cpp u Ollama, con la advertencia de que el autor solo validó el IQ3_S en una RX 6700 XT.
- Investigación sobre abliteración: al importar 49 tensores de OrcaRouter, el modelo sirve para estudiar cómo afecta el transplante parcial de pesos abliterados al comportamiento de rechazo, siempre con salvaguardas a nivel de aplicación.
- Generación de JSON para pipelines de datos: la prueba de humo confirma salida JSON válida con decodificación greedy, útil para extracción de campos y formateo de registros en procesos batch.
- Traducción automática ligera: las dos traducciones validadas en la prueba de humo permiten usarlo como traductor local en entornos sin conexión, aunque sin datos formales de calidad por par de idiomas.
- Prototipado de asistentes conversacionales: la plantilla de chat y los metadatos tipados heredados facilitan integrarlo en servidores compatibles con endpoints de Hugging Face para demos internas.
- Evaluación de decodificación especulativa: el drafter DSpark incluido permite medir aceleraciones en pipelines de llama.cpp comparando con y sin draft, en el hardware del autor o en otros.
- Análisis multimodal exploratorio: con el proyector F16 se puede probar entrada de imagen, aunque el autor no validó visión en la variante GSQ y no hay métricas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta la prueba de humo descrita: 7/7 tareas benignas correctas en padre e híbrido, y NLL media de 0,088526 a 0,078850 nats/token en una continuación forzada de 12 tokens (padre a híbrido). No hay datos de MMLU, HumanEval, GSM8K ni comparaciones formales con otros modelos.

## Requisitos de hardware

- VRAM estimada: el IQ3_S requiere al menos ~11,7 GB para los pesos; el IQ4_XS, ~15,9 GB. Añadir margen para contexto y caché KV según la longitud de secuencia.
- GPU validadas por el autor: Radeon RX 6700 XT (`gfx1031`) con `strata-poly`, solo para el build GSQ-RCO-IQ3_S en pruebas de texto.
- GPU recomendadas: no disponibles en la información; el autor no probó otras GPU, LM Studio ni otros backends para la variante GSQ.
- ¿Cabe en GPU de consumo? El IQ3_S es apto para tarjetas de 12 GB o más; el IQ4_XS requiere 16 GB o más. No hay confirmación del autor para ninguna de las dos más allá de la RX 6700 XT.
- Opciones de despliegue: llama.cpp y compatibles con GGUF; el autor menciona `strata-poly`, LM Studio (no probado) y endpoints compatibles con Hugging Face por los tags del repo. vLLM, TGI y Ollama no se mencionan explícitamente.
- Latencia y throughput: no disponibles. No se reportan tokens por segundo ni tiempos de respuesta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tideglass-OrcaRouter-Inkling-2-Mini (este) | ~26,07 B | no disponible | IQ3_S, IQ4_XS | Apache 2.0 | GGUF en HF |
| Unsloth Inkling-2-Mini-GGUF (UD 3.1) | ~26,07 B (mismo base) | no disponible | UD-IQ4_XS y otras | Apache 2.0 (heredada) | GGUF en HF |
| ISTA-DASLab Inkling-2-Mini-GSQ-RCO-GGUF | ~26,07 B (mismo base) | no disponible | GSQ-RCO-IQ3_S | Apache 2.0 (heredada) | GGUF en HF |
| OrcaRouter Inkling-2-Mini-abliterated-GGUF | ~26,07 B (mismo base) | no disponible | Mix-16G | Apache 2.0 (heredada) | GGUF en HF |

Las tres alternativas comparten el mismo modelo base y tamaño; las diferencias están en el esquema de cuantización y en el grado de abliteración. No hay datos de rendimiento comparativo publicados entre ellas en la información disponible.

## Limitaciones y advertencias

- El build importa tensores abliterados y puede heredar un comportamiento de rechazo reducido; ese comportamiento no fue evaluado por el autor.
- El autor califica el modelo como de investigación y recomienda añadir salvaguardas a nivel de aplicación antes de desplegarlo.
- La prueba de humo es muy limitada (7 tareas benignas, una GPU, decodificación greedy) y no demuestra calidad general ni reducción de rechazos.
- Visión, drafters, LM Studio y otro hardware no fueron probados en la variante GSQ.
- En el build UD, el donante se leyó por rangos HTTPS sin verificación de fichero completo; el manifiesto solo registra el SHA-256 anunciado, no el verificado.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero la procedencia mixta de tensores (abliterados) puede plantear dudas de trazabilidad que conviene revisar antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MECHUK/Tideglass-OrcaRouter-Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización GSQ de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Cuantización UD de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Modelo abliterado de OrcaRouter: https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated-GGUF
- Notas sobre el drafter DSpark (RedStrata): https://github.com/0FL01/RedStrata/blob/c0dd0e52/docs/goals/2026-11-21-inkling2-dspark.md
- README del drafter DSpark (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF/blob/8078d149286eec7193795413b9e0643da6d11fa1/dspark/README.md
