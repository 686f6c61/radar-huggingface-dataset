# Abel715/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una coleccion de cuantizaciones GGUF derivadas de Qwen/Qwen3.8-27B, un modelo multimodal de 27.000 millones de parametros con arquitectura hibrida de atencion y capacidad de contexto de hasta 1M de tokens mediante escalado YaRN. La publica el usuario Abel715, que agrupa en un unico repositorio los artefactos generados por huihui-ai con la tecnica de abliteracion (eliminacion de mecanismos de rechazo) aplicada sobre el modelo base.

El interes practico del repositorio radica en que ofrece variantes abliteradas de varias familias de cuantizacion (UD de unsloth, GSQ-RCO de ISTA-DASLab, Ternary de prism-ml, Swift y Underdog-Saluki) y un fichero de parches que permite aplicar la abliteracion sobre las cuantizaciones oficiales de unsloth sin duplicar almacenamiento. La abliteracion se aplica solo a un subconjunto de capas (tipicamente de la 17 o 22 a la 52, segun la variante) y deja intactos los modulos MTP y visual, con el objetivo de conservar capacidades del modelo original.

El repositorio ocupa 865,3 GB y esta etiquetado con licencia Apache 2.0, pipeline image-text-to-text y soporte para llama.cpp con kernels CUDA y Metal. No obstante, las variantes Ternary requieren un fork especifico de llama.cpp, por lo que no son ejecutables con el binario estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion hibrida (tag `hybrid-attention`) y modulos MTP; detalles internos no disponibles |
| Parametros totales | 27B (segun denominacion del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens con escalado YaRN (rope-scale 4 sobre 262.144 nativos); 262.144 sin escalado |
| Tipos de cuantizacion | BF16, Q8_0_L, Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_L, Q2_K_L, UD-IQ1_S a BF16 (unsloth), GSQ-RCO, Ternary (PTQ1/Q2_K/Q3_K), Swift, Underdog-Saluki |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero `mmproj` para la torre visual) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B emplea una arquitectura transformer con atencion hibrida, segun las etiquetas del repositorio, y dispone de modulos MTP (multi-token prediction) y de una torre visual que lo habilita para tareas image-text-to-text. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; todos esos datos deben considerarse no disponibles en la informacion proporcionada.

La innovacion principal de esta ficha no esta en el entrenamiento sino en el post-procesado: la abliteracion elimina direcciones de activacion asociadas a rechazos mediante una implementacion de prueba de concepto basada en `remove-refusals-with-transformers`, sin emplear TransformerLens. En las variantes mas recientes solo se abliteran las capas 17-52 o 22-52 (indice base 0) y se preservan sin tocar las 15 primeras capas, los modulos MTP y la parte visual. Ademas, los pesos objetivo de la abliteracion (`token_embd`, `output`, `ffn_down`, `ssm_out`, `attn_output`) se promocionan a Q8_0 (sufijo `_L`) o BF16 en las cuantizaciones bajas para mitigar la perdida de calidad, lo que explica que Q2_K_L pueda ocupar mas que Q3_K o Q4_K estandar.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`, plantilla Jinja).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text, fichero `mmproj`).
- Razonamiento de multiples pasos y cadenas de pensamiento; la model card no detalla etiquetas think, pero el modelo base Qwen3 las emplea.
- Contexto extenso de hasta 1M de tokens con YaRN, adecuado para documentos largos y conversaciones multi-turno prolongadas.
- Ejecucion en dispositivo con llama.cpp, con soporte CUDA y Metal.
- Variantes de cuantizacion extrema (ternaria de 2 bits, UD-IQ1_S) orientadas a despliegue en memoria reducida.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto mediante YaRN, el modelo puede ingerir libros tecnicos completos, expedientes o bases de codigo y responder preguntas sobre ellos sin troceado previo.
- Asistente multimodal en local: el fichero `mmproj` permite pasar imagenes junto a texto en un servidor llama.cpp propio, util para extraccion de informacion de capturas, diagramas o documentos escaneados en entornos sin conexion.
- Investigacion sobre seguridad de LLM: las variantes abliteradas permiten estudiar como se distribuyen los comportamientos de rechazo en las capas del modelo y evaluar el impacto de la abliteracion parcial (capas 22-52) frente a la total.
- Despliegue en estaciones de trabajo con dos GPU: la configuracion documentada con BF16 y 1M de contexto sobre 2x RTX 6000 Pro sirve como referencia para servidores de inferencia privados con llama-server.
- Evaluacion de cuantizaciones extremas: las series Ternary, GSQ-RCO y UD-IQ1_S permiten comparar calidad frente a tamano en un mismo modelo base, usando el fork PrismML-Eng/llama.cpp para las ternarias.
- Prototipado de agentes conversacionales sin filtros: en entornos de investigacion controlados, la ausencia de rechazos facilita probar prompts adversarios y medir robustez antes de pasar a un modelo alineado.
- Ahorro de almacenamiento en pipelines de cuantizacion: el fichero `patch-all-5.gguf` con 27 pesos nuevos permite abliterar sobre las cuantizaciones de unsloth ya descargadas en lugar de mantener copias duplicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio advierte explicitamente que el recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM. Como referencia de la model card, la variante BF16 con 1M de contexto se ejecuta en 2x RTX 6000 Pro con `-ngl 99` y cache K/V en BF16.
- GPU recomendadas: 2x RTX 6000 Pro para BF16 con contexto completo; para cuantizaciones bajas (Q2_K_L, Q3_K_L, UD-IQ1_S) el requisito de memoria es sustancialmente menor, aunque no se publican cifras.
- GPU de consumo: no disponible; las variantes de 2 bits y ternarias estan etiquetadas como `on-device`, pero no se especifica que tarjetas consumer las soportan.
- Opciones de despliegue: llama.cpp y llama-server (con `--jinja`, `-fa on`, `--rope-scaling yarn`), kernels CUDA y Metal; las variantes Ternary requieren el fork PrismML-Eng/llama.cpp y no funcionan con llama.cpp estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-GGUF | 27B | Hasta 1M con YaRN | Apache 2.0 | GGUF en Hugging Face | Abliterado en capas 17/22-52; multiples familias de cuantizacion |
| Qwen/Qwen3.8-27B | 27B | 262.144 nativos | no disponible | Modelo base oficial | Version alineada sin abliterar |
| unsloth/Qwen3.8-27B-GGUF | 27B | Igual que el base | no disponible | GGUF en Hugging Face | Cuantizaciones UD oficiales; compatible con el parche de este repo |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | no disponible | no disponible | GGUF ternario | Requiere fork de llama.cpp |

## Limitaciones y advertencias

- La abliteracion es una implementacion de prueba de concepto y puede degradar la coherencia, la utilidad y la seguridad del modelo; no hay evaluaciones publicadas que cuantifiquen el dano.
- Solo se abliteran capas parciales (17-52 o 22-52 segun la variante), por lo que el comportamiento puede ser inconsistente entre prompts.
- Las cuantizaciones bajas con sufijo `_L` no son estandar: Q2_K_L puede superar en tamano a Q3_K o Q4_K, lo que complica la planificacion de almacenamiento.
- Las variantes Ternary no se ejecutan con llama.cpp estandar; requieren el fork de PrismML-Eng.
- El repositorio ocupa 865,3 GB, lo que exige planificacion de disco y ancho de banda considerables.
- Al eliminar los rechazos se incrementa el riesgo de generar contenido danino, sesgado o alucinado sin aviso; no es apto para produccion orientada al publico sin capas adicionales de moderacion.
- La licencia Apache 2.0 del repositorio no garantiza que el modelo base Qwen/Qwen3.8-27B tenga terminos equivalentes; conviene verificar la licencia del modelo base antes de uso comercial.
- No se documentan idiomas soportados, sesgos conocidos ni resultados de benchmarks.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para dimensionar hardware.

## Enlaces

- Repositorio: https://huggingface.co/Abel715/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantizaciones de referencia: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Metodo de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Fork de llama.cpp para kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- Serie Ternary: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Serie GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Serie Swift: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Serie Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Documentacion del parche: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/tree/main/patch-unsloth
