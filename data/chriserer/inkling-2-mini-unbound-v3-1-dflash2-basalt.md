# Chriserer/Inkling-2-Mini-Unbound-v3.1-DFlash2-Basalt

## Resumen

Inkling-2-Mini-Unbound-v3.1-DFlash2-Basalt es un empaquetado listo para inferencia del modelo base thinkingmachines/Inkling-2-Mini, un Mixture of Experts (MoE) de 26.4B parametros totales y 3.4B activos (aproximadamente 5.4B efectivos con el bucle de capas) desarrollado por Thinking Machines Lab. El pack lo publica el usuario Chriserer y combina tres piezas: los pesos del modelo base con contexto de 1M de tokens y capacidad texto+imagen, una ablacion de la direccion de rechazo (abliteration) basada en LoRA procedente de nokeepai/Inkling-2-Mini-Unbound v3.1, y un drafter de decodificacion especulativa DFlash2 embebido. Todo ello empaquetado en formato Basalt con cuantizacion NVFP4.

El objetivo declarado por el autor es resolver dos problemas practicos: el bucle repetitivo (looping) que afectaba al modelo en el runtime Basalt y la perdida de velocidad que introducia la ablacion Unbound v3.1 al usar un drafter mas lento (dspark). Al integrar el drafter DFlash2 en los pesos Unbound v3.1, el autor reporta mas de 90 tok/s de decodificacion y mas de 2000 tok/s de prefill en su sistema (RTX 5060 Ti de 16 GB con 64 GB de RAM). Es, por tanto, un artefacto orientado a rendimiento en hardware de consumo, no un modelo nuevo entrenado desde cero.

Su relevancia es acotada pero clara: demuestra un flujo de trabajo de optimizacion (abliteration + decodificacion especulativa + cuantizacion NVFP4) sobre un MoE de contexto largo, y sirve como configuracion de referencia para quien quiera ejecutar Inkling-2-Mini sin censura y con baja latencia en una GPU consumer. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes (24 capas, las 12 centrales se aplican 3 veces) |
| Parametros totales | 26.4B |
| Parametros activos | 3.4B (aproximadamente 5.4B efectivos con el bucle) |
| Longitud de contexto | 1M tokens (recomendado max-context 262144 en Basalt) |
| Tipos de cuantizacion | NVFP4 (modelopt); KV cache recomendada en fp8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`) con drafter DFlash2 embebido; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE de 24 capas en el que las 12 capas centrales se ejecutan tres veces (bucle interno), lo que eleva los parametros efectivos de 3.4B a unos 5.4B por token sin aumentar el coste de memoria de los pesos. El contexto alcanza 1M de tokens y el modelo procesa texto e imagen. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base, no incluida en la informacion disponible.

Sobre esta base, el pack aplica dos transformaciones. Primero, una abliteration basada en LoRA (nokeepai/Inkling-2-Mini-Unbound v3.1) que elimina la direccion de rechazo y se fusiona en los pesos. Segundo, la integracion del drafter DFlash2, un modelo de difusion por bloques de 5 capas con tamano de bloque 8 que atiende a las capas objetivo 5/23/41/48 del modelo principal para generar borradores de tokens y acelerar la decodificacion especulativa. Los pesos resultantes se cuantizan a NVFP4 mediante modelopt y se empaquetan en formato Basalt.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventanas de hasta 1M tokens.
- Procesamiento de imagen (vision dinamica) ademas de texto.
- Decodificacion especulativa integrada mediante el drafter DFlash2, que acelera la generacion sin necesidad de un modelo auxiliar externo.
- Modo sin censura (uncensored): la abliteration reduce los rechazos del modelo base, lo que permite respuestas sobre temas que el modelo original declinaria.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; depende de las capacidades del modelo base, que no se detallan.
- Capacidades multilingues: no disponibles.
- No se documentan modos de razonamiento explicito (thinking) ni capacidades de audio.

## Casos de uso

- Inferencia local de contexto largo en GPU consumer: con 26.4B parametros en NVFP4 y un drafter embebido, el pack esta pensado para ejecutarse en tarjetas de 16 GB como la RTX 5060 Ti, gestionando documentos extensos gracias al contexto de 1M tokens (limitado a 262144 en la configuracion recomendada).
- Procesamiento de documentos con imagenes: la vision dinamica permite extraer y razonar sobre contenido de PDFs escaneados, capturas o diagramas en un mismo flujo de texto e imagen.
- Generacion de codigo asistida de baja latencia: los mas de 90 tok/s reportados en decodificacion lo hacen util para autocompletado o agentes de codigo en local, siempre que se valide el soporte real de tool calling del modelo base.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated, sirve para estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo en tareas sensibles y a su tasa de alucinacion.
- Evaluacion de tecnicas de aceleracion: el pack es un banco de pruebas para medir el impacto de la decodificacion especulativa DFlash2 y de la cuantizacion NVFP4 sobre un MoE con capas recurrentes.
- Prototipado de asistentes conversacionales sin restricciones de contenido: util en entornos de investigacion donde se necesita explorar respuestas que un modelo alineado rechazaria, con la advertencia de que requiere supervision humana.
- Despliegue en estaciones de trabajo con poca VRAM: la combinacion de cuantizacion NVFP4 y drafter integrado reduce los requisitos frente a ejecutar el modelo base en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es el reportado por el autor en su hardware (RTX 5060 Ti 16 GB + 64 GB RAM): mas de 90 tok/s en decodificacion y mas de 2000 tok/s de prefill sobre una ventana de mas de 100 millones de tokens procesados en pruebas.

## Requisitos de hardware

- VRAM estimada: los pesos en NVFP4 de un modelo de 26.4B ocupan del orden de 13-15 GB, por lo que encajan ajustadamente en GPUs de 16 GB; el autor lo ejecuta en una RTX 5060 Ti de 16 GB con 64 GB de RAM de apoyo.
- GPU recomendadas: RTX 5060 Ti 16 GB (configuracion validada por el autor), RTX 4080/4090, RTX 5090, A100 y H100 para mayor margen de contexto y KV cache.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas con cuantizacion NVFP4; con contextos de 262144 tokens la KV cache en fp8 exige VRAM adicional.
- Opciones de despliegue: exclusivamente el runtime Basalt (formato `.basalt`); no hay pesos en safetensors, GGUF ni compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Configuracion recomendada: `kv fp8`, `max-context 262144`, `spec 12`, `parallel 1`.
- Latencia y throughput: mas de 90 tok/s de decodificacion y mas de 2000 tok/s de prefill segun el autor en la RTX 5060 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3.1-DFlash2-Basalt | 26.4B totales / 3.4B activos | 1M | Apache 2.0 | Basalt NVFP4 | Drafter DFlash2 embebido, abliterated |
| thinkingmachines/Inkling-2-Mini (base) | 26.4B totales / 3.4B activos | 1M | Apache 2.0 | no disponible en la informacion | Modelo alineado, sin abliteration ni drafter |
| nokeepai/Inkling-2-Mini-Unbound v3.1 | 26.4B totales / 3.4B activos | 1M | Apache 2.0 | no disponible en la informacion | Abliterated, sin drafter DFlash2 integrado |
| ykarout/Inkling-2-Mini-DFlash2 | 26.4B totales / 3.4B activos | 1M | Apache 2.0 | no disponible en la informacion | Pack Basalt con drafter, sin abliteration confirmada |

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo del modelo: puede producir contenido inapropiado, inseguro o legalmente problematico sin filtros, lo que exige supervision y politicas de uso en cualquier despliegue.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual para esta variante; la abliteration puede alterar el comportamiento del modelo base de formas no medidas.
- El bucle repetitivo (looping) que motivo el uso de Unbound v3.1 solo esta "resuelto lo suficiente" segun el autor, no eliminado por completo.
- Con `kv: nvfp4` el runtime Basalt 0.6.1 falla al restaurar la cache de conversacion (issue #1424); es obligatorio usar `kv: fp8`.
- El contexto maximo practico recomendado es 262144 tokens, no el 1M nominal, por limitaciones de memoria y del runtime.
- Dependencia total del runtime Basalt: no hay pesos en formatos estandar, lo que limita la portabilidad a vLLM, llama.cpp u otros motores.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles sin evaluacion propia.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del pack modificado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad ni reportes independientes de calidad.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/Chriserer/Inkling-2-Mini-Unbound-v3.1-DFlash2-Basalt
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Abliteration Unbound v3.1: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Drafter DFlash2 (referencia del autor): https://huggingface.co/ykarout/Inkling-2-Mini-Uncensored-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
- Issue de Basalt sobre la KV cache: https://github.com/jesdga95/basalt/issues/1424
