# IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B VAL-APEX MiniPlus V3 Abliterated es una cuantizacion GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario independiente IsValorum bajo la serie "VAL-APEX". Se trata de una variante "abliterated": se ha aplicado una modificacion quirurgica sobre el flujo residual en BF16 con la herramienta Heretic para reducir el comportamiento de rechazo del modelo base, manteniendo el resto de capacidades. El resultado se empaqueta en formato GGUF con cuantizaciones optimizadas mediante imatrix para su uso en llama.cpp y entornos compatibles.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 55.518.065.792 parametros totales y aproximadamente 35B activos por token (de ahi la denominacion A3B), orientado a tareas conversacionales y de imagen-texto. Esta version cuantizada reduce el peso sin NGRAM a 14,17 GiB (24,90 GiB en configuracion de dos shards), lo que la hace desplegable en hardware de consumo de gama alta, frente a los 103,46 GiB de la referencia BF16.

La relevancia actual de esta ficha reside en su naturaleza de artefacto comunitario: combina un modelo base reciente con tecnicas de cuantizacion agresiva, abliteration y soporte para agentes locales a traves de la aplicacion V-Agent del mismo autor. Es un ejemplo de la cadena de valor de la IA open source donde un tercero redistribuye y modifica pesos bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con atencion lineal y componentes de hiperconexion (hc_*) segun la model card |
| Parametros totales | 55.518.065.792 |
| Parametros activos | Aproximadamente 35B (denominacion A3B); no disponible el desglose exacto |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix; niveles MiniPlus V3 (14,17 GiB sin NGRAM / 24,90 GiB en 2 shards) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 256 expertos enrutados, atencion lineal (linear_attn) y mecanismos de hiperconexion (hc_*), segun los detalles tecnicos filtrados en la model card de la cuantizacion. La variante abliterated se genera con Heretic, un motor de modificacion quirurgica del flujo residual que opera en BF16 nativo: aplica un modificador conservador MPOA sobre las proyecciones attn.o_proj y linear_attn.out_proj (pico 2.07, suelo 1.07) mientras deja practicamente intactas las proyecciones mlp.down_proj (0.01-0.06). El alcance quirurgico cubre los 256 expertos enrutados y los componentes de hiperconexion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO. La cuantizacion se realiza con calculo independiente en clusters cloud financiados por el autor, e incluye tecnicas de imatrix para preservar la calidad en niveles de compresion altos. La model card menciona etiquetas relacionadas con ngram y ple (probablemente positional language encoding o similar), aunque no se detalla su funcion exacta.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline image-text-to-text del modelo base.
- Procesamiento de imagen y texto combinados (capacidad multimodal heredada del modelo base).
- Razonamiento y respuesta a instrucciones en formato conversacional.
- Reduccion del comportamiento de rechazo: aproximadamente 80% de no rechazo en pruebas de palabras clave, con un 20% de impactos residuales frente al 75% de linea base.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible, aunque el ecosistema V-Agent sugiere integracion con servidores MCP.
- Capacidades de agente multi-paso: la model card promociona flujos de agente reales a traves de V-Agent con siete servidores MCP (archivos, comandos, busqueda web, navegador, escritorio, descargas HTTP y Hugging Face).
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantizacion MiniPlus V3 de 14,17 GiB permite ejecutar un MoE de 55B parametros totales en tarjetas con 16-24 GB de VRAM, algo inviable con la referencia BF16 de 103,46 GiB.
- Agente de escritorio automatizado: integrado en V-Agent, el modelo puede gestionar tareas de sistema de archivos, ejecucion de comandos y navegacion web mediante los siete servidores MCP incluidos, con aprobaciones por accion y espacios de trabajo aislados.
- Asistente conversacional sin restricciones tematicas: la abliteration reduce los rechazos en aproximadamente un 80%, lo que resulta util en entornos de investigacion sobre seguridad y alineacion donde se necesita estudiar respuestas sin filtros.
- Procesamiento de documentos e imagenes: al heredar el pipeline image-text-to-text del modelo base, puede emplearse en tareas de extraccion de informacion de capturas, diagramas o documentos escaneados combinados con texto.
- Investigacion en cuantizacion: el artefacto sirve como caso de estudio para evaluar el impacto de imatrix y de la abliteration sobre la divergencia KL (0.1515) y la calidad de generacion en modelos MoE.
- Prototipado rapido de aplicaciones conversacionales: la licencia Apache 2.0 permite integrar el modelo en productos comerciales sin restricciones de uso, siempre que se respete la atribucion.
- Busqueda web aumentada: a traves de V-Agent, el modelo puede consultar DuckDuckGo y leer paginas para responder con informacion actualizada, util en asistentes de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas del proceso de abliteration: KeywordRate de no rechazo aproximadamente 80% (20,0% de impactos residuales frente a 75,0% de linea base), KL Divergence de 0,1515, y picos quirurgicos de atencion de 2,07 (suelo 1,07) con proyecciones mlp.down_proj entre 0,01 y 0,06.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,17 GiB en la cuantizacion MiniPlus V3 sin NGRAM; 24,90 GiB en configuracion de dos shards. La variante NanoPlus V3 ocupa 11,40 GiB (22,13 GiB en 2 shards) y MicroPlus V3 9,87 GiB (20,60 GiB en 2 shards).
- GPU recomendadas: RTX 4090 (24 GB) para la variante de 14,17 GiB con margen para contexto; RTX 3090 o 4080 (16 GB) para la variante MiniPlus con cuantizacion mas agresiva; A100 o H100 para despliegues multiusuario o contexto largo.
- Cabe en GPU de consumo: si, en tarjetas de 12-24 GB segun la variante elegida (MicroPlus V3 en 12 GB, MiniPlus V3 en 16-24 GB).
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (con motores llama.cpp, Strata/PolyStrata, Strata Rust/RustingStrata y Project Maya opcional), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion minima | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B VAL-APEX MiniPlus V3 Abliterated | 55,5B (MoE, ~35B activos) | No disponible | 14,17 GiB GGUF | Apache 2.0 | Hugging Face, V-Agent |
| Qwen4-35B-A3B VAL-APEX NanoPlus V3 Abliterated | 55,5B (MoE, ~35B activos) | No disponible | 11,40 GiB GGUF | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B VAL-APEX MicroPlus V3 Abliterated | 55,5B (MoE, ~35B activos) | No disponible | 9,87 GiB GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16 referencia) | 55,5B (MoE, ~35B activos) | No disponible | 103,46 GiB BF16 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La abliteration reduce los rechazos en aproximadamente un 80%, pero introduce una divergencia KL de 0,1515 respecto al modelo base, lo que puede degradar sutilmente la coherencia o la calidad en tareas sensibles.
- El 20% de impactos residuales de palabras clave indica que el modelo aun puede rechazar ciertas solicitudes, por lo que no es un modelo completamente sin filtros.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion agresiva puede amplificarlo en niveles de compresion altos.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado para confirmar compatibilidad de terminos.
- El modelo es un artefacto comunitario no oficial: el autor no es el desarrollador original de Qwen, por lo que no hay garantias de soporte ni de mantenimiento a largo plazo.
- El uso de la abliteration puede tener implicaciones eticas y legales en determinados contextos; se recomienda evaluar su idoneidad antes de desplegarlo en produccion.
- La aplicacion V-Agent es un componente separado del modelo y su uso conlleva sus propios terminos y dependencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante base MiniPlus V3: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante NanoPlus V3 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante MicroPlus V3 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Referencia BF16 VAL-Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- Repositorio V-Agent: https://github.com/IsValorum/V-Agent
- Ultima release de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Documentacion de arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
