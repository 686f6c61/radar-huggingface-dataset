# electroglyph/Qwen4-35B-A3B-uncensored3-GGUF

## Resumen

Qwen4-35B-A3B-uncensored3-GGUF es una distribucion en formato GGUF del modelo electroglyph/Qwen4-35B-A3B-uncensored3, un fine-tune "uncensored" (sin las capas habituales de rechazo) derivado de la familia Qwen4 de Alibaba, en su variante 35B-A3B. El autor, electroglyph, publica unicamente los pesos del backbone lingüistico cuantizados con las recetas por tensor e importance matrix de Unsloth, en dos niveles de cuantizacion (UD-Q3_K_XL y UD-Q4_K_XL). El modelo esta pensado para ejecutarse con llama.cpp y su soporte de decodificacion especulativa mediante tablas engram.

La relevancia de esta ficha es doble. Por un lado, documenta una variante sin censura de un modelo MoE de 35 mil millones de parametros totales con aproximadamente 3 mil millones de parametros activos por token, lo que lo situa en la categoria de modelos eficientes en inferencia. Por otro lado, ilustra un patron de despliegue poco habitual: el backbone no es autosuficiente y requiere una tabla engram externa (publicada por Unsloth) para funcionar, algo que debe tenerse en cuenta antes de descargar los 43 GB del repositorio.

Conviene advertir que la informacion publica disponible es muy escasa: la model card no detalla composicion del dataset de entrenamiento, idiomas soportados, resultados de benchmarks ni el procedimiento exacto de "uncensoring". Esta ficha refleja exclusivamente lo que el autor y los metadatos de Hugging Face exponen, marcando como "no disponible" todo aquello que no se puede verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con soporte de tablas engram para decodificacion especulativa |
| Parametros totales | 35.037.607.040 (35,0 B) |
| Parametros activos | ~3 B (denominacion A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q3_K_XL y UD-Q4_K_XL (recetas por tensor de Unsloth con importance matrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |
| Tamano del repo | 43,0 GB |
| Modelo base | electroglyph/Qwen4-35B-A3B-uncensored3 |
| Requiere tabla engram externa | Si (p. ej. Qwen4-35B-A3B-engram-Q8_0 de Unsloth) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), segun el tag `qwen4_moe` y la nomenclatura A3B del modelo base. Con 35,0 B de parametros totales y aproximadamente 3 B activos por token, el coste computacional por paso de inferencia se asemeja al de un modelo denso de ~3 B, mientras que la capacidad de almacenamiento de conocimiento corresponde a un modelo de 35 B. El autor no publica el numero de expertos, la tasa de activacion ni la dimension de las capas.

El entrenamiento del fine-tune "uncensored3" no esta documentado en la model card: no se especifica el volumen de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se detalla que se elimino exactamente respecto al modelo Qwen4 original. La innovacion tecnica destacable, y que condiciona todo el despliegue, es el uso de tablas engram: el backbone GGUF contiene solo el modelo de lenguaje y la inferencia requiere cargar una tabla engram separada mediante el flag `--ple` de llama.cpp, que actua como mecanismo de decodificacion especulativa o memoria asociativa externa. Las cuantizaciones usan las recetas por tensor e importance matrix de Unsloth, que preservan mejor la calidad en los niveles bajos de bits.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational` en los metadatos).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo Qwen4 base, aunque no se documentan resultados concretos.
- Soporte de decodificacion especulativa mediante tablas engram cargadas por `--ple`, lo que acelera la generacion.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue como servicio HTTP mediante llama-server.
- Capacidades multilingues: no disponibles en la informacion publicada.
- Tool calling / function calling: no documentado en la model card; no se puede confirmar.
- Modo "uncensored": el fine-tune elimina presumiblemente las capas de rechazo del modelo original, pero el autor no detalla el metodo ni el alcance.
- Vision y audio: no disponibles.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: con ~3 B parametros activos, el modelo puede ejecutarse en una unica GPU con la cuantizacion Q3_K_XL, lo que lo hace adecuado para entornos de desarrollo sin acceso a clústeres.
- Investigacion sobre alineacion y seguridad: al ser una variante sin censura, sirve para estudiar el comportamiento de modelos MoE cuando se eliminan los rechazos, comparando respuestas frente al Qwen4 original.
- Generacion de texto creativo sin restricciones tematicas: escritura de ficcion, guiones o narrativa que requiera contenido que los modelos alineados rechazan por defecto.
- Servicio de inferencia compatible con endpoints: el tag `endpoints_compatible` permite montarlo con llama-server y exponerlo como API HTTP para integrarlo en aplicaciones existentes.
- Prototipado de pipelines con decodificacion especulativa: el par backbone + tabla engram es un banco de pruebas para evaluar el impacto de `--ple` en latencia y throughput.
- Analisis de contenido sensible en entornos controlados: clasificacion o resumen de material que otros modelos rechazan procesar, siempre con revision humana posterior.
- Evaluacion comparativa de cuantizaciones: los dos niveles UD-Q3_K_XL y UD-Q4_K_XL permiten medir la degradacion de calidad frente al coste de VRAM en un MoE de 35 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y tampoco se dispone de comparaciones con el modelo Qwen4 base.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 43 GB, repartidos entre los dos ficheros GGUF. La cuantizacion Q3_K_XL deberia caber en torno a 16-18 GB de VRAM y la Q4_K_XL en torno a 20-22 GB, mas la tabla engram Q8_0 adicional (tamano no disponible en la informacion proporcionada).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_XL, RTX 4080/4070 Ti Super (16 GB) para Q3_K_XL; A100 o H100 para despliegues con mayor concurrencia.
- GPU de consumo: si, cabe en GPUs consumer de gama alta con 16-24 GB de VRAM, siempre que se sume el espacio de la tabla engram.
- Opciones de despliegue: llama.cpp y llama-server (requiere build con soporte Qwen4 y `--ple`). No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. La decodificacion especulativa via engram deberia reducir la latencia frente a un MoE sin ella, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored3-GGUF (este) | 35,0 B | ~3 B | no disponible | Apache 2.0 | GGUF | Requiere tabla engram externa |
| Qwen4-35B-A3B (original, sin uncensoring) | 35,0 B | ~3 B | no disponible | no disponible | no disponible | Modelo base de la familia Qwen4 |
| Modelos densos de ~30-35 B | ~30-35 B | ~30-35 B | variable | variable | safetensors/GGUF | Mayor coste por token al no ser MoE |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas. La comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- El backbone no funciona de forma autonoma: requiere descargar una tabla engram compatible de Unsloth y un build de llama.cpp con soporte Qwen4 y `--ple`. Sin ella, la inferencia falla.
- Al ser una variante "uncensored", es probable que genere contenido que los modelos alineados rechazan; no se documenta el alcance ni el metodo del fine-tune, por lo que el comportamiento real es incierto.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Idiomas soportados no disponibles; no se puede garantizar calidad en castellano ni en otros idiomas.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con documentos largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por una variante sin censura recae en el desplegador.
- No se documenta soporte de tool calling, vision ni audio; no deben asumirse.
- La fecha de creacion del repositorio (2026-12-07) y la ausencia de documentacion detallada aconsejan tratar el modelo como experimental.

## Enlaces

- Repositorio GGUF: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored3-GGUF
- Modelo base: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored3
- Directorio de tablas engram de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- llama.cpp (repositorio oficial): https://github.com/ggml-org/llama.cpp
