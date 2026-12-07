# CanadaApollo6/Qwen4-35B-A3B-M3TiS-v2

## Resumen

Qwen4-35B-A3B-M3TiS-v2 es un paquete de pesos preparado por el usuario CanadaApollo6 para el motor de inferencia M3TiS, orientado a ejecutar el modelo Qwen4-35B-A3B en una unica GPU de consumo NVIDIA RTX 3090 con 24 GiB de VRAM. No se trata de un modelo entrenado desde cero, sino de una reorganizacion byte a byte de la cuantizacion EXL3 publicada por turboderp (revision `3.65bpw_h5_ng8`), cuyo unico cambio es agrupar los 40 x 256 expertos enrutados en un fichero `experts.m3tis` para evitar que el motor tenga que construir el pack en el primer arranque.

El modelo base es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, complementado con una tabla de embeddings n-gram PLE de 20,8 GB y un codificador visual nativo, lo que le confiere capacidad image-text-to-text. La arquitectura combina capas de atencion con capas Gated DeltaNet, hiper-conexiones, expertos compartidos y una capa MTP (multi-token prediction).

Su relevancia practica reside en el empaquetado: permite servir un MoE de 35B con vision y contexto de hasta 256K en hardware consumer, manteniendo los 10.240 expertos enrutados residentes en VRAM y leyendo la tabla n-gram bajo demanda desde NVMe mediante `O_DIRECT` e `io_uring`. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion y Gated DeltaNet, hiper-conexiones, expertos compartidos, capa MTP y vision tower |
| Parametros totales | 35B (MoE); 1.904.703.104 parametros en el shard safetensors denso |
| Parametros activos | 3B por token |
| Longitud de contexto | Hasta 256K (por defecto 65.536 tokens en la configuracion M3TiS) |
| Tipos de cuantizacion | EXL3 a 3,5 bpw (`k2=7`) para expertos enrutados; Q4 DFlash2 para el drafter; KV cache FP16 WHT-Q4 por niveles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, pack propietario `experts.m3tis` (formato `M3TISPK3`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. Su arquitectura intercala capas de atencion con capas Gated DeltaNet (un mecanismo de estado recurrente lineal), incorpora hiper-conexiones para el flujo de informacion entre capas, expertos compartidos junto a los enrutados, una capa de prediccion multi-token (MTP) y un codificador visual nativo. El modelo base suma ademas una tabla de embeddings n-gram PLE de 20,8 GB que actua como memoria de recuperacion lexica.

Este paquete concreto no ha sido entrenado ni ajustado por CanadaApollo6: todos los tensores proceden de la cuantizacion EXL3 de turboderp. M3TiS unicamente reagrupa los 40 x 256 trellises de expertos enrutados en `experts.m3tis` byte a byte, conservando dtype, forma y bytes del resto de tensores. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada.

La innovacion tecnica del bundle es de despliegue: los expertos enrutados permanecen 100% residentes en VRAM, la tabla n-gram se lee bajo demanda desde NVMe con `O_DIRECT` e `io_uring`, y se combina con un drafter DFlash2 para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y video como entrada (pipeline image-text-to-text, con `preprocessor_config.json` y `video_preprocessor_config.json`).
- Razonamiento multi-paso y soporte de agentes mediante el formato de chat incluido (`chat_template.jinja`).
- Capacidad de decodificacion especulativa a traves del drafter DFlash2 companion.
- Contexto largo de hasta 256K tokens con KV cache por niveles.
- Capacidades multilingues: no disponible en detalle.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local con contexto largo: el modelo mantiene conversaciones multi-turno de decenas de miles de tokens gracias a su ventana de hasta 256K, adecuado para analisis de documentos extensos en una sola sesion.
- Analisis de imagenes y video en local: al incluir vision tower y preprocesadores de imagen y video, puede describir, resumir o extraer informacion de contenido visual sin depender de APIs externas.
- Prototipado de agentes en una RTX 3090: el formato de chat y el servidor local `metis run` permiten iterar sobre flujos de agente en hardware de consumo sin costes de nube.
- Procesamiento de corpus largos con recuperacion lexica: la tabla PLE n-gram de 20,8 GB leida bajo demanda aporta memoria lexica util para tareas de extraccion y resumen sobre textos tecnicos.
- Evaluacion e investigacion de tecnicas de cuantizacion: el bundle sirve como banco de pruebas para comparar EXL3 a 3,5 bpw frente a otras cuantizaciones en un MoE real.
- Despliegue de un endpoint compatible con API local: el servidor en `http://127.0.0.1:8080` permite integrar el modelo en pipelines internos de pruebas o demos sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: disenado para una unica NVIDIA RTX 3090 de 24 GiB, con 5,64 GiB de VRAM libre en la configuracion por defecto (65.536 tokens de contexto).
- Almacenamiento: 36,1 GiB en NVMe para el bundle completo (repo de 38,7 GB).
- Sistema operativo: Linux, con soporte de `O_DIRECT` e `io_uring` para la lectura bajo demanda de la tabla n-gram.
- GPU recomendadas: RTX 3090 (objetivo principal); otras GPU con 24 GiB o mas de VRAM no estan documentadas en la informacion disponible.
- Cabe en GPU consumer: si, en RTX 3090.
- Opciones de despliegue: motor M3TiS (`metis pull`, `metis run`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-M3TiS-v2 | 35B (MoE) | 3B | hasta 256K | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE) | 3B | no disponible | Apache 2.0 | Hugging Face |
| turboderp/Qwen4-35B-A3B-exl3 | 35B (MoE) | 3B | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El bundle depende exclusivamente del motor M3TiS; no es cargable directamente con runtimes estandar como vLLM, llama.cpp u Ollama.
- Requiere Linux con NVMe y soporte de `O_DIRECT` e `io_uring`; el rendimiento depende de la velocidad del SSD.
- El contexto por defecto es de 65.536 tokens, no los 256K maximos; ampliarlo consume VRAM adicional.
- Al ser una reorganizacion de pesos cuantizados a 3,5 bpw, puede presentar perdida de calidad frente al modelo en precision completa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible, lo que impide garantizar calidad multilingue.
- Sin descargas ni likes en el momento de la consulta; el paquete no ha sido validado por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la cuantizacion original.

## Enlaces

- Hugging Face: https://huggingface.co/CanadaApollo6/Qwen4-35B-A3B-M3TiS-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion EXL3: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/4e07bf6fa3dcf1a1d9cd6d7c0a05e37854e2e493
- Motor M3TiS: https://github.com/CanadaApollo6/M3TiS
- Drafter DFlash2: https://huggingface.co/CanadaApollo6/Qwen4-35B-A3B-Dflash2
