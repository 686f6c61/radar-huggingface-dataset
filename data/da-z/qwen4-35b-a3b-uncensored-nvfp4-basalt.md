# da-z/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es un paquete cuantizado en formato `.basalt` del modelo Qwen4-35B-A3B en su variante "uncensored" (abliterated), preparado por el usuario da-z para el motor de inferencia Basalt sobre GPUs NVIDIA Blackwell (sm_120). El modelo original es un MoE de Qwen con 35B parametros totales y 3B activos, editado por OpenUncensored para reducir sus rechazos, y empaquetado aqui junto con dos drafters de decodificacion especulativa (MTP de Qwen y DFlash 2 de RadixArk).

El paquete integra cuantizacion NVFP4 en los expertos enrutados, int8 en proyecciones densas y cabeza de salida, FP8 en hiper-conexiones y una tabla N-gram en IQ4_NL, todo en un unico fichero de 34,4 GB. Incluye ademas la torre de vision del checkpoint original, por lo que soporta entrada image-text-to-text.

Su relevancia practica radica en que permite ejecutar un MoE de 35B con solo 3B parametros activos en una GPU de consumo (RTX 5080 de 16 GB, con offload a RAM), con velocidades de decodificacion de 355-733 tokens por segundo segun el tipo de salida. La licencia Apache 2.0 y la ausencia de filtros de rechazo lo hacen atractivo para experimentacion, aunque con riesgos evidentes de contenido danino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision; hiper-conexiones; decodificacion especulativa MTP y DFlash 2 |
| Parametros totales | 35B (familia Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 32K tokens verificados en benchmarks; contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza de salida), FP8 E4M3 (hiper-conexiones), IQ4_NL (tabla N-gram), Q8_0 (embeddings y proyecciones del drafter DFlash 2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (unico fichero, 34.384.266.313 bytes, SHA-256 `78007d80...18c53`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, desarrollado por Qwen. Sobre el se aplico una edicion abliterated por OpenUncensored (revision `0b86787a`) que reduce deliberadamente los rechazos del modelo. Este repositorio no entrena el modelo: convierte el checkpoint a formato Basalt y anade los drafters.

La conversion usa `tools/convert/convert.py` de Basalt (commit `2c7b02ca`) en varias pasadas: cuantizacion de expertos a NVFP4 con escalas ponderadas y feedback de error GPTQ calibrado sobre las estadisticas del propio modelo, int8 por filas en proyecciones densas y cabeza, FP8 en hiper-conexiones, IQ4_NL en la tabla N-gram y Q8_0 en embeddings. Se incorporan los tensores MTP de Qwen (revision `e45bb952`, 7 de diciembre de 2026) y el drafter DFlash 2 de RadixArk en Q8_0. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset original.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 32K tokens.
- Razonamiento y generacion de codigo, incluyendo salida estructurada (JSON) y tool calling, segun los benchmarks de velocidad reportados.
- Entrada multimodal image-text-to-text gracias a la torre de vision incluida en el checkpoint.
- Decodificacion especulativa con dos drafters seleccionables: DFlash 2 (por defecto) y MTP.
- Modo "uncensored": rechazos reducidos de forma intencionada, lo que amplia el rango de respuestas generadas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo mantiene velocidades de 733 tokens por segundo en salida estructurada (JSON, tool calls) con DFlash 2, lo que lo hace adecuado para pipelines que requieren respuestas rapidas y formato estricto.
- Asistentes conversacionales de contexto largo: con 32K tokens de ventana y 355 tokens por segundo en conversacion, puede gestionar dialogos multi-turno con historial extenso en una sola GPU de consumo.
- Procesamiento de documentos con imagenes: la pipeline image-text-to-text permite extraer y razonar sobre contenido de capturas, diagramas o formularios.
- Experimentacion en seguridad y alineacion: al ser una variante abliterated, sirve para estudiar comportamiento sin filtros, red teaming y evaluacion de riesgos de contenido.
- Prototipado de agentes con tool calling: la salida estructurada rapida y el soporte de drafters lo hacen util para bucles de agente con muchas llamadas a funciones.
- Despliegue en hardware de consumo: cabe en una RTX 5080 de 16 GB con offload a RAM (60 GB), lo que permite desarrollo local sin GPUs de datacenter.
- Investigacion sobre cuantizacion extrema: el paquete documenta KLD de 0,134 y acuerdo top-1 del 91,1% frente al modelo de referencia, util para estudiar el impacto de NVFP4 en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son de velocidad y de fidelidad de cuantizacion.

| Metrica | Valor |
|---|---|
| KLD frente al modelo de referencia | 0,134 (antes 0,147 en la version previa) |
| Acuerdo top-1 | 91,1% (antes 90,5%) |
| Prompt 32K tokens (tok/s) | 21,8K (RTX 5080, PCIe 5.0 x16) |
| Conversacion (tok/s) | 355 |
| Salida estructurada (tok/s) | 733 |
| Prosa (tok/s) | 301 |
| Decodificacion plana sin drafter (tok/s) | 205 |
| Preset comunitario, decodificacion (tok/s) | 577 (oficial: 591) |
| Prefill a 16K / 64K tokens (tok/s) | 19,2K / 21,7K |

## Requisitos de hardware

- VRAM: el fichero ocupa 32,02 GiB; en una RTX 5080 de 16 GB requiere offload a RAM (probado con 60 GB de RAM y `--ple-io ram`).
- GPU recomendadas: NVIDIA Blackwell sm_120 (RTX 5080, RTX 5090, B200). El motor Basalt exige arquitectura Blackwell; no es compatible con Ampere o Ada.
- Cabe en GPU de consumo: si, en RTX 5080 16 GB con offload a RAM; en RTX 5090 (32 GB) probablemente sin offload, aunque no se documenta.
- Despliegue: exclusivamente mediante Basalt 0.7.0 o superior (`basalt serve`). No compatible con vLLM, llama.cpp, Ollama ni TGI por el formato `.basalt`.
- Latencia y throughput: ver tabla de benchmarks; DFlash 2 es aproximadamente un 10% mas rapido que MTP en salida estructurada y practicamente igual en conversacion y prosa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4-Basalt (este) | 35B totales / 3B activos | 32K | `.basalt` NVFP4 | Apache 2.0 | Con drafters MTP y DFlash 2; abliterated |
| Paquete oficial Qwen4-35B-A3B-Basalt | 35B / 3B | 32K | `.basalt` | Apache 2.0 | Modelo original sin abliterar; 591 tok/s en preset comunitario |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B | no disponible | BF16 (checkpoint) | Apache 2.0 | Base de este paquete, sin cuantizar |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | 35B / 3B | no disponible | no disponible | no disponible | Drafter DFlash 2 usado en este paquete |

## Limitaciones y advertencias

- El modelo ha sido editado para reducir rechazos de forma deliberada: puede producir contenido danino, ofensivo o falso. La responsabilidad de uso recae en el operador.
- Riesgo elevado de alucinacion, agravado por la ausencia de filtros de seguridad.
- La cuantizacion NVFP4 introduce perdida de fidelidad (KLD 0,134, acuerdo top-1 91,1%): no es equivalente al modelo en BF16.
- Los drafters fueron entrenados sobre el modelo original, no sobre la variante uncensored, por lo que aceptan menos tokens en conversacion y prosa (rendimiento algo inferior al paquete oficial en esas tareas).
- Dependencia exclusiva del motor Basalt y de GPUs NVIDIA Blackwell (sm_120): no hay portabilidad a otros runtimes ni a GPUs anteriores.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas de plataforma o legales segun el contexto.
- El repositorio tiene solo 6 likes y fue creado en diciembre de 2026; la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/da-z/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Revision previa del fichero (46,2 GB): https://huggingface.co/da-z/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt/tree/5bede4fb8d99f94e3fa28633764e09787fd4bf09
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Paquete oficial Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
