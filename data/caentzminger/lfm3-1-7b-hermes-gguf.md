# caentzminger/LFM3-1.7B-hermes-GGUF

## Resumen

LFM3-1.7B-hermes-GGUF es la version cuantizada en formato GGUF del modelo caentzminger/LFM3-1.7B-hermes, un merge de LiquidAI/LFM3-1.7B con el adaptador LoRA harness-hub/LFM3-1.7B-hermes. El modelo base pertenece a la familia LFM3 de LiquidAI, orientada a modelos pequenos de proposito general con 1.728.801.600 parametros, y el adaptador anade un ajuste fino orientado a trazas de agente Hermes. El resultado es un modelo conversacional de 1,7 B de parametros distribuido en seis ficheros GGUF con distintos niveles de cuantizacion, pensado para ejecutarse con llama.cpp y llama-server.

La relevancia practica del repositorio esta en su enfoque de despliegue: cuantizaciones entre 1,05 GB y 3,47 GB, valores de divergencia KL medidos frente al merge FP32 y una receta de ejecucion concreta con llama-server, plantilla Jinja, contexto configurado en 32.768 tokens y parametros de muestreo recomendados. Tambien documenta el soporte experimental de decodificacion especulativa con los drafters DSpark y DFlash2 de LiquidAI, junto con una advertencia sobre cambios en las salidas greedy.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 26 de diciembre de 2026. Su utilidad es fundamentalmente la de ofrecer pesos GGUF listos para inferencia local de un modelo de 1,7 B afinado para trazas de agente, con licencia LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base LFM3 de LiquidAI) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (valor configurado en el comando de ejemplo con `-c 32768`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`), con campo `license: other` en los metadatos |
| Formato de pesos | GGUF (convertido desde el merge FP32 con llama.cpp `b13709`) |

Detalle de los ficheros publicados:

| Fichero | Tamano | KL media frente a F32 (menor es mejor) |
|---|---|---|
| `LFM3-1.7B-hermes-BF16.gguf` | 3,47 GB | 0,0057 |
| `LFM3-1.7B-hermes-Q8_0.gguf` | 1,85 GB | 0,0484 |
| `LFM3-1.7B-hermes-Q6_K.gguf` | 1,43 GB | 0,1580 |
| `LFM3-1.7B-hermes-Q5_K_M.gguf` | 1,26 GB | 0,3081 |
| `LFM3-1.7B-hermes-Q4_K_M.gguf` | 1,10 GB | 0,6811 |
| `LFM3-1.7B-hermes-Q4_0.gguf` | 1,05 GB | 0,9696 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LFM3-1.7B ni el proceso de preentrenamiento de LiquidAI. Lo que si se documenta es la cadena de derivacion: se parte de LiquidAI/LFM3-1.7B, se le aplica el adaptador LoRA harness-hub/LFM3-1.7B-hermes y se hace un merge en FP32, que despues se convierte a GGUF con llama.cpp en la version `b13709`. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La cuantizacion emplea una matriz de importancia (imatrix) calibrada con trazas publicas de agente de Hermes del dataset lambda/hermes-agent-reasoning-traces y con texto de WikiText para los niveles Q6_K y inferiores. Q4_0 es una cuantizacion estandar, no la version quantization-aware (QAD) de Liquid. Las medidas de KL se calcularon sobre 49.627 tokens de trazas Hermes reservadas fuera de la calibracion, con los marcadores de chat puntuados como texto plano; el autor advierte que esos valores solo son comparables entre cuantizaciones de este mismo modelo.

## Capacidades

- Generacion de texto conversacional multi-turno, con etiquetas de plantilla de chat gestionadas mediante `--jinja` en llama-server.
- Ajuste orientado a trazas de agente Hermes, segun la procedencia del adaptador LoRA mergeado.
- Ejecucion local en CPU y GPU mediante llama.cpp y llama-server.
- Contexto configurable hasta 32.768 tokens en la receta proporcionada.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Decodificacion especulativa experimental con los drafters LiquidAI DSpark y DFlash2 (con caveats, ver limitaciones).
- No se documentan capacidades de vision, audio, tool calling explicito, modo de razonamiento extendido ni cobertura multilingue verificada.

## Casos de uso

- Inferencia local de un asistente conversacional en portatil o estacion de trabajo: el fichero Q4_K_M ocupa 1,10 GB, por lo que cabe en cualquier GPU consumer con al menos 4 GB de VRAM y en CPU con llama.cpp, gestionando conversaciones multi-turno con plantilla Jinja.
- Prototipado de agentes en local: el modelo esta ajustado sobre trazas de agente Hermes y la cuantizacion Q8_0 esta marcada como opcion sugerida por el autor para uso con agentes, con 1,85 GB de peso.
- Procesamiento de documentos largos en local: con la ventana configurada a 32.768 tokens, permite resumir o extraer informacion de contratos, informes o hilos de correo sin enviar datos a servicios externos.
- Servidor HTTP embebido para aplicaciones internas: llama-server expone una API compatible con OpenAI que puede levantarse con un solo comando apuntando directamente al repositorio de Hugging Face.
- Evaluacion comparativa de cuantizaciones: el repositorio publica seis niveles con sus valores de KL frente al merge FP32, lo que permite medir el compromiso entre tamano y fidelidad de salida para un pipeline concreto.
- Entorno de investigacion sin red o aislado: al ser ficheros GGUF autocontenidos de 1 a 3,5 GB, se pueden distribuir y ejecutar en maquinas sin acceso a internet ni GPU dedicada.
- Base para experimentos de decodificacion especulativa: sirve para probar los drafters DSpark y DFlash2 de LiquidAI, siempre que se asuma que las salidas greedy pueden variar respecto a la ejecucion sin drafter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que no se reevaluo el rendimiento en tareas despues del merge ni de la cuantizacion, y remite a la model card del adaptador harness-hub/LFM3-1.7B-hermes para los resultados de dicho adaptador.

Los unicos datos cuantitativos publicados son las medidas de divergencia KL frente al merge FP32, recogidas en la tabla de especificaciones: 0,0057 para BF16, 0,0484 para Q8_0, 0,1580 para Q6_K, 0,3081 para Q5_K_M, 0,6811 para Q4_K_M y 0,9696 para Q4_0.

## Requisitos de hardware

- VRAM estimada para pesos: aproximadamente 1,05 GB (Q4_0), 1,10 GB (Q4_K_M), 1,26 GB (Q5_K_M), 1,43 GB (Q6_K), 1,85 GB (Q8_0) y 3,47 GB (BF16), a los que hay que sumar la KV cache asociada a 32.768 tokens de contexto.
- GPU recomendadas: no hay recomendaciones publicadas por el autor. Por tamano de pesos, cualquier GPU con 6-8 GB de VRAM o mas cubre comodamente los niveles Q4 a Q8 con el contexto indicado; BF16 encaja en GPUs de 8-16 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090, entre otras) usando Q4_K_M o Q8_0, y tambien en CPU.
- Opciones de despliegue: llama.cpp y llama-server (metodo documentado por el autor, con el comando `llama-server -hf caentzminger/LFM3-1.7B-hermes-GGUF:Q8_0 --jinja -c 32768 --temp 0.1 --top-k 50 --repeat-penalty 1.1`). Otros motores compatibles con GGUF, como Ollama, no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| caentzminger/LFM3-1.7B-hermes-GGUF | 1,73 B | 32.768 en el comando de ejemplo | GGUF (6 cuantizaciones) | LFM Open License v1.0 | No disponible (solo KL frente a FP32) |
| caentzminger/LFM3-1.7B-hermes | 1,73 B (pesos completos segun metadatos del Hub) | No disponible | No disponible | LFM Open License v1.0 | No disponible |
| harness-hub/LFM3-1.7B-hermes | No disponible | No disponible | Adaptador LoRA | No disponible | Resultados del adaptador, no reproducidos aqui |
| LiquidAI/LFM3-1.7B | No disponible | No disponible | No disponible (existe base GGUF de Liquid) | No disponible | No disponible |

Los cuatro modelos comparten el mismo linaje: LFM3-1.7B de LiquidAI, sobre el que se aplica el adaptador Hermes y, en este repositorio, la cuantizacion GGUF. No se dispone de datos de rendimiento comparable entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento no verificado: el autor declara que no se reevaluo el rendimiento en tareas tras el merge ni tras la cuantizacion, por lo que las capacidades reales del modelo merged pueden diferir tanto del base como del adaptador.
- Decodificacion especulativa experimental: los drafters DSpark y DFlash2 cargan y funcionan con estos ficheros, pero en pruebas sobre CUDA alteraron salidas greedy frente a la ejecucion sin drafter, incluso en casos en los que el modelo no estaba cerca de un empate. El mismo comportamiento aparece con el GGUF base de Liquid, la causa es desconocida y se recomienda ejecutar sin drafter si se necesita reproducibilidad.
- Divergencia KL alta en niveles bajos: Q4_K_M (0,6811) y Q4_0 (0,9696) se alejan notablemente del merge FP32; para uso con agentes el autor sugiere Q8_0 (0,0484).
- Q4_0 es una cuantizacion estandar, no la version quantization-aware de Liquid.
- Comparabilidad de las medidas KL: solo son validas dentro de este modelo; el autor advierte que no son comparables con otras cuantizaciones de modelos harness evaluados sobre textos distintos.
- Idiomas: no disponibles en la informacion proporcionada, por lo que no hay garantia de cobertura multilingue.
- Licencia: LFM Open License v1.0. Los ficheros son modificados respecto al modelo base; el campo `license: other` en los metadatos del Hub indica condiciones adicionales que conviene revisar en el fichero `LICENSE` antes de cualquier uso comercial.
- Riesgo de alucinacion: no documentado en la informacion proporcionada; es un modelo de 1,7 B, con las limitaciones de fidelidad tipicas de ese tamano.
- Ventana de contexto: los 32.768 tokens corresponden al valor pasado a llama-server en el ejemplo, no a una especificacion formal declarada del modelo base.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin evaluacion comunitaria disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/caentzminger/LFM3-1.7B-hermes-GGUF
- Modelo base del merge: https://huggingface.co/caentzminger/LFM3-1.7B-hermes
- Modelo LFM3-1.7B de LiquidAI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Adaptador LoRA Hermes: https://huggingface.co/harness-hub/LFM3-1.7B-hermes
- Drafter DSpark: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark-GGUF
- Drafter DFlash2: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2-GGUF
- Dataset de trazas de agente Hermes: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
