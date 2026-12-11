# BobClawblaw/Ling-3.2-flash-EXL3-5bpw-h8

## Resumen

Ling-3.2-flash-EXL3-5bpw-h8 es una cuantizacion mixta de precision del modelo multimodal Ling-3.2-flash, desarrollado originalmente por inclusionAI (equipo vinculado a Ant Group) y cuantizado por el usuario independiente BobClawblaw. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidad de vision, orientado a tareas de agente, tool calling y conversacion multi-turno, que en su version original cuenta con aproximadamente 204.700 millones de parametros totales.

La particularidad de esta ficha es que no es el modelo original, sino una distribucion cuantizada en formato EXL3 (una variante de cuantizacion orientada a Apple Silicon y Metal) que mantiene en BF16 las capas criticas (backbones de atencion, capas densas, router, embeddings, lm_head, torre de vision y la capa MTP de decodificacion especulativa) y solo cuantiza los 512 expertos enrutados por capa. Las primeras 60 capas MoE usan 5.0 bpw y las 8 ultimas mas la capa MTP se elevan a 8.0 bpw para preservar la fidelidad en tool calling.

Es relevante ahora porque demuestra una via practica para ejecutar un modelo multimodal de mas de 200.000 millones de parametros en hardware de consumo de gama alta (Apple M5 Ultra con 512 GB de memoria unificada), con decodificacion especulativa nativa y contexto de 262.144 tokens. El repositorio ocupa 409,5 GB y esta publicado bajo licencia MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion KDA/MLA, torre de vision Qwen3-VL de 27 capas y capa MTP nativa (bailing_moe_v3_vl) |
| Parametros totales | 204.714.340.912 (~204,7 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (RoPE plano nativo) |
| Tipos de cuantizacion | EXL3 mixta: 5.0 bpw en expertos MoE de capas L04-L63; 8.0 bpw en expertos de capas L64-L71 y capa MTP L72; BF16 verbatim en backbones, densas, router, normas, embeddings, lm_head y torre de vision |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (144 shards, 381,4 GiB de pesos; repo de 409,5 GB) |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-flash emplea una arquitectura MoE con 512 expertos enrutados por capa, combinando capas de atencion con mecanismos KDA/MLA y una torre de vision Qwen3-VL de 27 capas y 333 tensores (861 MiB) que aporta capacidades imagen-texto. Incluye ademas una capa MTP (multi-token prediction) nativa en la posicion 72 que actua como drafter para decodificacion especulativa. La cuantizacion EXL3 se calibro con un pase de Hessian en streaming de 98.304 tokens orientado a tool calling, y solo afecta a los expertos enrutados; el resto de componentes se conserva en BF16 para evitar degradacion en rutado y generacion.

Los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable de esta distribucion es la combinacion de cuantizacion mixta por capas con decodificacion especulativa MTP nativa, que segun la model card logra una aceleracion de 2,41x (hasta 2,63x) en decodificacion con una tasa de aceptacion del 88% y paridad exacta de hash SHA en 4 de 4 pruebas.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (thinking) activable y desactivable; la model card reporta 10/10 en pruebas de logica en ambos modos y cero fugas de etiquetas think.
- Capacidades de vision: descripcion de color y forma, OCR de codigo, conteo de objetos, layout espacial, comparacion multi-imagen y lectura de graficos de barras (6/6 en las pruebas reportadas).
- Soporte de tool calling y function calling, con 5/5 en pruebas de herramientas y 18/18 en salidas estructuradas.
- Razonamiento agéntico multi-paso: supera la prueba agentic-hermes de 12K-35K tokens con 7 respuestas, lectura de 4/4 modulos de traza y cero relecturas.
- Procesamiento de PDF e imagenes en el mismo pipeline (vision-pdf).
- Decodificacion especulativa mediante capa MTP nativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo multi-turno: el modelo puede mantener sesiones agénticas de hasta 35K tokens leyendo y releyendo modulos de un repositorio, como demuestra la prueba agentic-hermes, lo que lo hace adecuado para asistentes de refactorizacion o depuracion sobre bases de codigo grandes.
- Automatizacion de tool calling en produccion: con 5/5 en pruebas de herramientas y 18/18 en salidas estructuradas, puede integrarse como motor de function calling en pipelines que requieran invocar APIs de forma fiable y con formato JSON estricto.
- Analisis de documentos con vision y PDF: la torre de vision BF16 y el soporte vision-pdf permiten extraer informacion de facturas, informes o graficos directamente, sin un pipeline OCR separado.
- Atencion al cliente con contexto largo: sus 262.144 tokens de ventana permiten gestionar conversaciones multi-turno con historial extenso y documentacion adjunta sin truncar.
- Razonamiento con modo thinking para tareas analiticas: activando el modo de pensamiento puede resolver problemas de logica y matematicas paso a paso; desactivandolo se obtiene menor latencia para respuestas directas.
- Despliegue local en estaciones de trabajo Apple Silicon: gracias a la cuantizacion EXL3 y al recetario TensorFold, es viable ejecutarlo en un unico equipo con M5 Ultra y 512 GB de memoria unificada, util para entornos con requisitos de privacidad de datos.
- Generacion de codigo asistida con cache caliente: la cache de prompt al 83,2% y los tiempos de TTFT de 0,46-0,71 s lo hacen apto para asistentes IDE con contexto persistente.

## Benchmarks y rendimiento

Los datos disponibles son pruebas de cualificacion internas del autor sobre Apple M5 Ultra, no benchmarks academicos estandar:

| Prueba | Resultado | Detalle |
|---|---|---|
| agentic-hermes (12K-35K multi-turno) | PASS | 7 respuestas, 4/4 modulos leidos, 0 relecturas, pico 34.767 tokens |
| Prefill en frio (4K / 8K / 16K / 32K) | PASS | 1.039,1 / 1.194,4 / 1.121,0 / 964,9 tok/s |
| MTP especulativo vs sin drafter | PASS | 36,4 vs 15,1 tok/s (2,41x, hasta 2,63x), 88% de aceptacion, 4/4 hash SHA exacto |
| Decode ruler (c=1) | PASS | 33,3-37,1 tok/s en frio; 33,4-37,5 tok/s tras cache |
| Logica (thinking off / on) | PASS 10/10 y 10/10 | 27,0 / 28,8 tok/s, 0 errores |
| Vision BF16 | PASS 6/6 | 21,6 tok/s |
| Estructurado / herramientas / sampling | PASS | 18/18, 5/5, 9/9 |
| Reanudacion de sesion | PASS | 0,586 s en caliente vs 5,105 s en frio |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 381,4 GiB de pesos en 144 shards; el repo completo ocupa 409,5 GB. Requiere al menos 512 GB de memoria unificada en el hardware de referencia.
- GPU recomendadas: Apple M5 Ultra con 512 GB de memoria unificada (unico hardware verificado en la model card). No hay datos de despliegue en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no en el sentido habitual; 381 GiB de pesos exceden la VRAM de cualquier GPU consumer actual (RTX 4090 tiene 24 GB). Solo es viable en configuraciones con memoria unificada muy grande o en clusters multi-GPU con suficiente VRAM agregada.
- Opciones de despliegue: TensorFold (tensorfold-native serve) con Metal 4 NAX en Apple Silicon; el recetario ling-32-flash-exl3-m5-ultra automatiza el arranque. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: prefill de 964,9-1.194,4 tok/s segun longitud; decodificacion de 33-37 tok/s con MTP; TTFT de 0,46-0,71 s con cache caliente; 1.044,3 tok/s en el primer turno de la prueba agéntica.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base inclusionAI/Ling-3.2-flash comparte arquitectura y parametros, pero se distribuye presumiblemente en BF16 y sin la cuantizacion EXL3; esta version sacrifica precision en los expertos MoE a cambio de reducir el espacio en disco y hacer viable el despliegue en Apple Silicon. No hay datos verificables de otros modelos MoE multimodales de tamano similar en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.2-flash-EXL3-5bpw-h8 | ~204,7 B | 262.144 | MIT | safetensors EXL3 mixto | Cuantizado, orientado a Apple Silicon |
| inclusionAI/Ling-3.2-flash | ~204,7 B (base) | no disponible | MIT | no disponible | Modelo original sin cuantizar |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision en los expertos MoE: el SNR reportado es de 25,15-28,22 dB en las capas de 5 bpw, lo que puede degradar tareas sensibles mas alla de lo que las pruebas internas detectan.
- Los benchmarks son pruebas de cualificacion del propio autor, no evaluaciones academicas independientes; deben interpretarse con cautela.
- El hardware de referencia es un Apple M5 Ultra de 512 GB, una configuracion poco comun; el rendimiento en otras plataformas no esta verificado.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo thinking y el tool calling pueden mitigarlo parcialmente, pero no lo eliminan.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base inclusionAI/Ling-3.2-flash para usos comerciales concretos.
- El formato EXL3 y el runtime TensorFold son especificos del ecosistema del autor; la portabilidad a otros motores de inferencia no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Ling-3.2-flash-EXL3-5bpw-h8
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Repositorio TensorFold: https://github.com/BobClawblaw/TensorFold/tree/feat/ling-3.2-flash-metal-exl3
- Commit de TensorFold verificado: https://github.com/BobClawblaw/TensorFold/commit/cff1252efc60841b3549f159cd08f52bb5525e8d
- Recetario de despliegue: https://github.com/BobClawblaw/ling-32-flash-exl3-m5-ultra
- Dashboard de telemetria: https://bobclawblaw.github.io/recipe-harness/target/ling-32-flash-exl3-5bpw-h8-m5/
- Ejecucion verificada: https://bobclawblaw.github.io/recipe-harness/target/ling-32-flash-exl3-5bpw-h8-m5/20261211-001946-quick/
- Trazas de logica: https://bobclawblaw.github.io/recipe-harness/logic/ling-32-flash-exl3-5bpw-h8-m5/
- Estadisticas de cuantizacion: https://huggingface.co/BobClawblaw/Ling-3.2-flash-EXL3-5bpw-h8/blob/main/quant_stats.jsonl
