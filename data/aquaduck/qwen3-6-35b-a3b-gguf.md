# aquaduck/Qwen3.6-35B-A3B-GGUF

## Resumen

`aquaduck/Qwen3.6-35B-A3B-GGUF` es una distribucion en formato GGUF del modelo Qwen3.6-35B-A3B-UD, un modelo de lenguaje causal de arquitectura Qwen3.6 con aproximadamente 36.000 millones de parametros, desarrollado originalmente por Qwen Team (Alibaba Cloud). Este repositorio concreto, mantenido por Aquaduck, no entrena ni re-cuantiza el modelo: empaqueta una cuantizacion fija Q4_K_M procedente de Unsloth y anade fragmentos por capas (layer shards) para carga escalonada o distribuida en varios nodos.

El modelo base emplea atencion con GQA (16 cabezas de consulta y 2 de clave/valor), 40 capas y una dimension oculta de 2048, con una ventana de contexto nativa de 262.144 tokens. Su relevancia actual radica en que permite ejecutar un modelo de ~36B en hardware de consumo o en configuraciones multi-nodo mediante cuantizacion de 4 bits y particionado por capas, manteniendo el contexto largo caracteristico de la familia Qwen3.6.

Conviene senalar que este repositorio es una redistribucion de terceros: la calidad, los sesgos y las capacidades son las del modelo base `qwen/qwen3.6-35b-a3b`, y la cuantizacion Q4_K_M puede degradar ligeramente el rendimiento frente a precisiones mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen3.6-35B-A3B-UD, GQA (16 Q / 2 KV heads), 40 capas, hidden dim 2048 |
| Parametros totales | ~36B segun model card (metadatos Hub: 17.330.304.320 parametros de pesos) |
| Parametros activos | No disponible (la model card no confirma si es MoE pese al sufijo A3B) |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este repo) |
| Idiomas soportados | Multilingue (los mismos que el modelo base; lista no disponible) |
| Licencia | other (heredada de `qwen/qwen3.6-35b-a3b`) |
| Formato de pesos | GGUF (archivo unico y shards por capas `aqd layer-package-v1`) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de la familia Qwen3.6 con atencion de grupo de consultas (GQA) de 16 cabezas de consulta y 2 de clave/valor, 40 capas y dimension oculta 2048. La model card del repositorio no detalla si la variante "A3B" corresponde a una arquitectura Mixture-of-Experts con parametros activos reducidos; el dato de parametros activos no esta disponible en la informacion proporcionada. Tampoco se especifican los datos de entrenamiento (numero de tokens, composicion del dataset) ni si hubo fases de RLHF o DPO: esa informacion pertenece al modelo base y no se reproduce aqui.

Este repositorio no realiza entrenamiento alguno. Los pesos provienen de `qwen/qwen3.6-35b-a3b`, la cuantizacion Q4_K_M fue generada por Unsloth (`unsloth/Qwen3.6-35B-A3B-MTP-GGUF`) y Aquaduck solo aloja el GGUF completo y lo empaqueta en dos shards contiguos (capas 0-19 y 20-39) para carga escalonada. Los shards no son una nueva cuantizacion ni un modelo completo independiente: son cortes del mismo archivo Q4_K_M.

## Capacidades

- Generacion de texto conversacional en modo instruct y modo pensamiento (etiquetas think), segun la documentacion del modelo base.
- Razonamiento multi-paso y cadenas de pensamiento, siempre que se use la plantilla de chat del modelo base.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen3.6).
- Ventana de contexto larga de 262.144 tokens, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingues (lista concreta de idiomas no disponible en la informacion proporcionada).
- Soporte de tool calling / function calling: no disponible en la model card de este repositorio; debe consultarse la del modelo base.
- Soporte de agentes: no disponible en la model card de este repositorio; debe consultarse la del modelo base.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Ejecucion local en un solo nodo: usar `Qwen3.6-35B-A3B-UD-Q4_K_M.gguf` con llama.cpp para inferencia conversacional offline en una estacion de trabajo con GPU de 24-32 GB de VRAM.
- Carga escalonada en memoria limitada: los shards `layers-0-20` y `layers-20-40` permiten cargar por etapas el modelo en el cliente de escritorio de Aquaduck o en un orquestador compatible con `aqd layer-package-v1`, util cuando la VRAM no permite mantener el archivo completo residente.
- Despliegue multi-nodo: el particionado por capas facilita repartir el modelo entre dos maquinas conectadas por red, reduciendo el requisito de VRAM por nodo a unos 11-12 GB.
- Analisis de documentos largos: la ventana nativa de 262.144 tokens permite procesar contratos, informes o bases de codigo extensas en una sola pasada sin troceado agresivo.
- Asistente de programacion local: integrado en editores o pipelines mediante llama.cpp, aprovechando las capacidades de generacion de codigo del modelo base en un entorno sin conexion.
- Prototipado rapido de aplicaciones conversacionales: el formato GGUF es compatible con llama.cpp, Ollama y servidores derivados, lo que simplifica pruebas de concepto antes de migrar a pesos de mayor precision.
- Evaluacion comparativa de cuantizaciones: este repo sirve como referencia fija Q4_K_M para medir la perdida de calidad frente a pesos originales en tareas de razonamiento y codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay evaluaciones separadas para el GGUF alojado ni para los shards, y remite a la model card de `qwen/qwen3.6-35b-a3b`.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M completo ocupa ~22,66 GB, por lo que se necesitan aproximadamente 24 GB de VRAM para cargarlo entero con margen para el contexto KV.
- Con shards por capas: cada mitad ocupa ~11,08 GB (capas 0-19) y ~11,60 GB (capas 20-39), reduciendo el requisito por nodo a unos 12-16 GB segun la longitud de contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el archivo completo; RTX 3090/4090 o GPUs de 16 GB para configuraciones con shards o contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con el GGUF completo y contexto moderado; en GPUs de 16 GB solo con shards o cuantizaciones menores no incluidas en este repo.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF), Ollama, servidores compatibles con llama.cpp; los shards requieren el cliente Aquaduck u orquestador compatible con `aqd layer-package-v1` y no funcionan como modelo completo en llama.cpp estandar.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aquaduck/Qwen3.6-35B-A3B-GGUF | ~36B (17,33B en metadatos Hub) | 262.144 | Q4_K_M + shards | other | Hugging Face, 766 descargas |
| unsloth/Qwen3.6-35B-A3B-MTP-GGUF | ~36B | 262.144 (heredado) | Q4_K_M y otras | other | Hugging Face (fuente de la cuantizacion) |
| qwen/qwen3.6-35b-a3b | ~36B | 262.144 | Pesos originales | other | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; las diferencias se limitan al empaquetado (shards) y a la cuantizacion Q4_K_M frente a los pesos originales.

## Limitaciones y advertencias

- Sesgos: los mismos que el modelo base `qwen/qwen3.6-35b-a3b`; la model card no detalla sesgos concretos.
- Alucinacion: riesgo inherente al modelo base; la cuantizacion Q4_K_M puede incrementar ligeramente los errores frente a pesos de mayor precision.
- Contexto e idioma: la ventana de 262.144 tokens es nativa, pero el rendimiento en contextos muy largos no esta verificado en esta model card; la lista de idiomas soportados no esta disponible.
- Licencia: "other", heredada del modelo base; deben revisarse los terminos de `qwen/qwen3.6-35b-a3b` antes de cualquier uso comercial.
- Los shards `*-layers-*.gguf` no son modelos completos y no funcionan en llama.cpp estandar; usarlos como modelo independiente produce fallos.
- Es obligatorio usar la plantilla de chat del modelo base (incluidos los modos thinking e instruct); otras plantillas dan resultados incorrectos.
- Este repositorio es una redistribucion de terceros sin evaluaciones propias; la responsabilidad de calidad recae en el modelo base y en la cuantizacion de Unsloth.
- El uso esta pensado para el cliente de escritorio de Aquaduck; la descarga manual de archivos es posible pero no es el flujo principal documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aquaduck/Qwen3.6-35B-A3B-GGUF
- Modelo base: https://huggingface.co/qwen/qwen3.6-35b-a3b
- Fuente de la cuantizacion GGUF: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-MTP-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/aquaduck
