# geoffsym/bottlecapai_ThinkingCap-gemma-4-26B-A4B-it-basalt

## Resumen

ThinkingCap Gemma 4 26B A4B en formato Basalt es un empaquetado cuantizado del modelo bottlecapai/ThinkingCap-gemma-4-26B-A4B-it, una variante afinada del Gemma 4 26B A4B de Google. El modelo original es un transformer de mezcla de expertos (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, disenado para generacion de texto, razonamiento y tareas multimodales. Este paquete concreto, publicado por el usuario geoffsym, no introduce ningun ajuste adicional: es una conversion de pesos al formato propietario Basalt para su uso con el motor de inferencia del mismo nombre.

La relevancia de esta publicacion es fundamentalmente de infraestructura. Basalt es un runtime de inferencia optimizado para GPUs NVIDIA Blackwell (arquitectura sm_120), y este pack aplica una receta de cuantizacion mixta: expertos enrutados en NVFP4, atencion, MLP y cabeza en FP8, y torre de vision en BF16. Ademas incorpora un modelo drafter (google/gemma-4-26B-A4B-it-assistant) para decodificacion especulativa, lo que permite acelerar la generacion de tokens.

El pack ocupa 17,2 GB y esta verificado en una RTX 5060 Ti de 16 GB con una ventana de contexto de 262.144 tokens, alcanzando 1695,4 t/s en prefill y 108,8 t/s en generacion con una tasa de aceptacion del drafter del 62,1%. Esta pensado para desarrolladores que quieran ejecutar el modelo en hardware Blackwell consumer con contexto largo, no para uso directo con bibliotecas como transformers o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) basado en Gemma 4 |
| Parametros totales | 26B (segun nombre del modelo base) |
| Parametros activos | ~4B (segun nombre del modelo base, notacion A4B) |
| Longitud de contexto | 262.144 tokens (verificado con `--max-context 262144` en Basalt) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (atencion, MLP, cabeza), BF16 (torre de vision), KV cache FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario de Basalt, 17,2 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos de la familia Gemma 4, con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. La variante ThinkingCap del autor bottlecapai incorpora un modo de razonamiento (thinking mode) sobre el modelo base, aunque los detalles exactos de su entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El modelo base Gemma 4 incluye torre de vision, lo que se refleja en este pack con pesos BF16 para dicha torre.

La innovacion tecnica de este empaquetado es doble. Por un lado, la cuantizacion mixta por componente: los expertos enrutados, que dominan el peso del modelo, se comprimen a NVFP4 (formato de 4 bits con escala por bloque optimizado para Blackwell), mientras que las capas mas sensibles (atencion, MLP, cabeza de salida) se mantienen en FP8 y la vision en BF16, preservando calidad donde mas importa. Por otro, la integracion de un modelo drafter de Google (gemma-4-26B-A4B-it-assistant) que habilita decodificacion especulativa, con una tasa de aceptacion medida del 62,1%, lo que explica el throughput de generacion reportado.

## Capacidades

- Generacion de texto y razonamiento multi-paso, incluyendo modo de razonamiento (thinking mode) heredado de la variante ThinkingCap, con etiquetas think.
- Procesamiento multimodal de imagenes gracias a la torre de vision en BF16.
- Generacion de codigo y resolucion de problemas matematicos (capacidades estandar de Gemma 4, no verificadas de forma independiente en este pack).
- Soporte de contexto largo: hasta 262.144 tokens verificados en la configuracion de referencia.
- Decodificacion especulativa mediante drafter integrado, que acelera la generacion sin cambiar la distribucion de salida.
- Capacidades multilingues: no disponible (no se detallan idiomas en la informacion proporcionada).
- Soporte de tool calling y function calling: no disponible (no confirmado en la informacion proporcionada).

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens de contexto, el modelo puede ingerir contratos, informes anuales o bases de codigo completas en una sola pasada, sin necesidad de chunking ni recuperacion externa.
- Asistentes de codigo en local: el pack cabe en una GPU consumer Blackwell de 16 GB, lo que permite desplegar un asistente de programacion privado con contexto de repositorio completo y sin coste por token en la nube.
- Procesamiento de documentacion con imagenes: la torre de vision en BF16 permite extraer informacion de capturas, diagramas y PDFs escaneados combinando texto e imagen en la misma ventana de contexto.
- Razonamiento con trazas verificables: el modo thinking con etiquetas think permite obtener cadenas de razonamiento auditables, util en entornos educativos o de analisis donde se requiere revisar el proceso, no solo la respuesta.
- Investigacion sobre cuantizacion e inferencia: el pack sirve como banco de pruebas para medir el impacto de NVFP4/FP8 frente a BF16 en calidad y velocidad, con metricas reproducibles de prefill y generacion.
- Prototipado de agentes con contexto largo: la combinacion de contexto de 256K y decodificacion especulativa permite iteraciones rapidas en bucles agente-herramienta, aunque el soporte de tool calling debe validarse antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son las metricas de inferencia del pack, verificadas en una RTX 5060 Ti de 16 GB:

| Metrica | Valor |
|---|---|
| Throughput prefill (PP) | 1695,4 t/s |
| Throughput generacion (TG) | 108,8 t/s |
| Aceptacion del drafter | 62,1% |
| VRAM utilizada | 11,27 GiB |
| RAM utilizada | 12,24 GiB |
| Contexto maximo configurado | 262.144 tokens |
| KV cache | FP16 |
| Vision | modo dinamico |

## Requisitos de hardware

- VRAM estimada: 11,27 GiB en la configuracion verificada (contexto 262K, KV FP16, vision dinamica) sobre una GPU de 16 GB.
- GPU recomendadas: cualquier GPU NVIDIA Blackwell (sm_120), como la RTX 5060 Ti 16 GB usada en la verificacion. No es compatible con arquitecturas anteriores (Ampere, Ada) segun los requisitos de Basalt 0.6.0+.
- Cabe en GPU consumer: si, en RTX 5060 Ti 16 GB y presumiblemente en otras Blackwell con 16 GB o mas.
- Opciones de despliegue: exclusivamente Basalt 0.6.0 o superior (compilado con 0.6.2.560.g9c51e137b). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.basalt` es propietario.
- Latencia y throughput: 1695,4 t/s en prefill y 108,8 t/s en generacion en la RTX 5060 Ti 16 GB de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| ThinkingCap Gemma 4 26B A4B (este pack) | 26B totales / ~4B activos | 262.144 | `.basalt` (NVFP4/FP8/BF16) | Apache 2.0 | NVIDIA Blackwell |
| bottlecapai/ThinkingCap-gemma-4-26B-A4B-it | 26B totales / ~4B activos | no disponible | safetensors (original) | Apache 2.0 | GPU generica |
| jesdga/Gemma-4-Basalt (26B-A4B) | 26B totales / ~4B activos | no disponible | `.basalt` | Apache 2.0 | NVIDIA Blackwell |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | no disponible | safetensors | Gemma Terms (no Apache) | GPU generica |

La diferencia clave frente al modelo original y al pack oficial de Basalt es que este ultimo aplica la variante ThinkingCap (con modo de razonamiento) sobre la receta de cuantizacion estandar de Basalt. Frente al Gemma 4 base de Google, la licencia cambia de los terminos de Gemma a Apache 2.0, lo que facilita el uso comercial, aunque conviene verificar la cadena de licencias del modelo base.

## Limitaciones y advertencias

- Dependencia total de Basalt: el formato `.basalt` solo funciona con el runtime Basalt 0.6.0+ y GPUs NVIDIA Blackwell (sm_120). No hay portabilidad a otros motores ni a hardware anterior.
- Sin datos de calidad: no se han publicado benchmarks que confirmen que la cuantizacion NVFP4/FP8 preserve la calidad del modelo original en razonamiento, codigo o vision.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el modo thinking no elimina las respuestas incorrectas y puede aumentar la latencia.
- Idiomas no especificados: la model card no detalla los idiomas soportados, por lo que el rendimiento en castellano no esta verificado.
- Tool calling no confirmado: no hay evidencia en la informacion disponible de soporte de function calling, lo que limita su uso en pipelines de agentes sin validacion previa.
- Licencia: Apache 2.0 en este pack, pero el modelo base ThinkingCap y Gemma 4 pueden arrastrar condiciones adicionales; conviene auditar la cadena antes de uso comercial.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- Fecha de creacion futura (2026-12-05) en los metadatos, lo que sugiere posibles inconsistencias en el registro del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geoffsym/bottlecapai_ThinkingCap-gemma-4-26B-A4B-it-basalt
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-gemma-4-26B-A4B-it
- Pack oficial de referencia: https://huggingface.co/jesdga/Gemma-4-Basalt
- Drafter: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Documentacion de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
