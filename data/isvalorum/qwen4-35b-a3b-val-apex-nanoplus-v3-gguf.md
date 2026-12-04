# IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF

## Resumen

Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF es una cuantizacion GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario independiente IsValorum bajo la serie "APEX Quantization". No se trata de un modelo entrenado desde cero, sino de una redistribucion optimizada del modelo Qwen4-35B-A3B de Alibaba/Qwen, empaquetada en formato GGUF para su uso con llama.cpp y otros motores compatibles. El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal (vision-lenguaje).

La relevancia de esta publicacion radica en el trabajo de cuantizacion selectiva por tensor ("surgical tensor quantization"): el autor aplica precisiones distintas a grupos de tensores segun su funcion (por ejemplo, Q6_K en proyecciones de salida y atencion, Q4_K en proyecciones de query/key/value, BF16/F32 en las rutas recurrentes SSM), con el objetivo de preservar calidad en los componentes mas sensibles. Incluye ademas ficheros complementarios para el proyector de vision (mmproj) y para prediccion multi-token (mtp).

El modelo base declara 55.518.065.792 parametros totales segun los safetensors, con una arquitectura MoE (expertos mezclados) y componentes SSM/recurrentes, aunque el nombre comercial "35B-A3B" sugiere 35 mil millones de parametros con 3 mil millones activos. Esta discrepancia entre el nombre y el recuento real de parametros no se aclara en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con componentes SSM/recurrentes (segun mapa de tensores: ssm_a, ssm_conv1d, ssm_beta_alpha, ple_conv1d, attn_qkv_gate); modelo base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (safetensors del modelo base); el nombre comercial indica 35B |
| Parametros activos | 3B (segun el sufijo A3B del nombre); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla por tensor: Q4_K, Q6_K, Q4_0, Q8_0, BF16, F16, F32; variantes NanoPlus (22.13 GiB) y MiniPlus (24.90 GiB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros complementarios mmproj Q8_0 y mtp Q4_0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion transformer con rutas de estado recurrente (SSM), segun se deduce del mapa de tensores auditado: capas con `attn_qkv_gate`, `attn_q/k/v/output` y, en paralelo, parametros `ssm_a`, `ssm_conv1d`, `ssm_beta_alpha` y `ple_conv1d/ple_key/ple_value`. La presencia de `attn_qkv_gate` en 30 capas sugiere mecanismos de compuerta en la atencion. Se trata de un modelo MoE, dado el tag `moe` y el sufijo A3B (parametros activos reducidos frente al total).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO o etapas de alineacion, ya que la model card proporcionada corresponde a la cuantizacion y no al modelo base. La innovacion destacable de esta publicacion es la cuantizacion quirurgica por tensor: se preservan en BF16/F32 los parametros de las rutas recurrentes (SSM) y en Q6_K las proyecciones de salida y de atencion, mientras que las proyecciones Q/K/V y las compuertas se comprimen a Q4_K. Incluye un fichero `mtp` (multi-token prediction) en Q4_0, lo que habilita decodificacion especulativa o prediccion multi-token en motores compatibles.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con proyector de vision mmproj incluido en Q8_0.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Prediccion multi-token (fichero mtp) para acelerar la decodificacion en motores que lo soporten.
- Soporte de arquitectura MoE con activacion dispersa (3B activos segun el nombre).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente: el autor distribuye V-Agent, un agente de escritorio Windows con siete servidores MCP, como entorno de ejecucion recomendado, pero no se detallan capacidades de agente nativas del modelo.

## Casos de uso

- Inferencia local multimodal en estacion de trabajo: cargar el GGUF NanoPlus (22.13 GiB) junto con el mmproj Q8_0 en llama.cpp para tareas de descripcion de imagenes y respuesta a preguntas sobre documentos escaneados, aprovechando el proyector de vision incluido.
- Asistente conversacional en escritorio: integrar el modelo en V-Agent (agente Windows del mismo autor) para flujos con busqueda web, lectura de paginas y gestion de ficheros mediante servidores MCP, con inferencia 100% local sin telemetria.
- Procesamiento de documentos con contexto largo: usar el modelo para resumir y extraer informacion de contratos o informes, siempre que se verifique la ventana de contexto real del modelo base (no disponible en esta ficha).
- Generacion de codigo asistida en local: desplegar el GGUF con llama.cpp u Ollama para autocompletado y explicacion de codigo en entornos sin conexion, aprovechando el reducido numero de parametros activos para mantener latencia baja.
- Prototipado de pipelines vision-lenguaje: emplear la variante MiniPlus (24.90 GiB) cuando se requiera mayor fidelidad numerica en las rutas recurrentes, por ejemplo en tareas de razonamiento sobre graficos o tablas.
- Evaluacion comparativa de cuantizaciones: usar los dos niveles (NanoPlus y MiniPlus) para medir el impacto de la compresion Q4_K/Q6_K frente a la mezcla mas conservadora en tareas propias, dado que el autor publica el mapa por tensor auditado.
- Despliegue en servidores con GPU de 24 GB: la variante NanoPlus cabe en una RTX 4090 o A10G de 24 GB si se ajusta el contexto, permitiendo servir el modelo como API compatible con endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de perplejidad comparativas entre las variantes NanoPlus y MiniPlus.

## Requisitos de hardware

- VRAM estimada: NanoPlus ocupa 22.13 GiB en disco; en VRAM se requiere aproximadamente esa cifra mas el proyector de vision (585.74 MiB) y el fichero mtp (1.12 GiB) si se usan, mas la memoria para el contexto KV.
- MiniPlus ocupa 24.90 GiB, por lo que excede los 24 GB de una RTX 4090 si se carga por completo en GPU; requiere offloading parcial a CPU o GPU de 32 GB o superior (A100 40 GB, H100, L40S 48 GB).
- Consumer GPU: NanoPlus puede caber en una RTX 4090 (24 GB) con contexto reducido y sin cargar mtp simultaneamente; en RTX 3090 (24 GB) el margen es muy ajustado. En GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) sera necesario offloading parcial.
- Despliegue: llama.cpp (CUDA, Vulkan, CPU) es el motor de referencia; tambien compatible con Ollama y LM Studio. V-Agent integra llama.cpp, Strata/PolyStrata y Strata Rust como motores locales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3 (este) | 55.5B totales (nombre 35B), 3B activos | no disponible | Apache 2.0 | GGUF | Cuantizacion quirurgica por tensor, incluye mmproj y mtp |
| Qwen4-35B-A3B-APEX-I-MiniPlus-V3 | 55.5B totales (nombre 35B) | no disponible | Apache 2.0 | GGUF | Variante mas conservadora, 24.90 GiB |
| Qwen/Qwen4-35B-A3B (base) | 55.5B totales | no disponible | Apache 2.0 | safetensors | Pesos sin cuantizar del modelo original |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion Q4_K en proyecciones de atencion y compuertas puede degradar la calidad frente al modelo base en tareas sensibles; el autor solo preserva en mayor precision las rutas SSM y algunas proyecciones.
- El recuento real de parametros (55.5B) difiere del nombre comercial (35B); conviene verificar la arquitectura exacta antes de dimensionar infraestructura.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de fidelidad en esta publicacion.
- No se especifican idiomas soportados ni cobertura multilingue verificada.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene revisar los terminos del modelo Qwen original para uso comercial.
- Modelo publicado por un autor independiente con 0 descargas en el momento de la consulta; no hay validacion de la comunidad sobre la calidad de la cuantizacion.
- El fichero mtp y el mmproj requieren motores con soporte especifico; su ausencia limita las capacidades multimodales y de decodificacion especulativa.
- La model card incluye promocion del agente V-Agent del autor; no constituye una evaluacion independiente del modelo.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MiniPlus: https://huggingface.co/IsValorum/Qwen4-35B-A3B-APEX-I-MiniPlus-V3-GGUF
- Repositorio V-Agent: https://github.com/IsValorum/V-Agent
- Descargas de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Notas de version de V-Agent: https://github.com/IsValorum/V-Agent/releases
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
