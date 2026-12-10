# electroglyph/Qwen4-35B-A3B-uncensored5-GGUF

## Resumen

Qwen4-35B-A3B-uncensored5-GGUF es una distribucion en formato GGUF del modelo Qwen4-35B-A3B-uncensored5, un ajuste sin censura del modelo Qwen4-35B-A3B de Alibaba. Lo publica el usuario electroglyph en Hugging Face bajo licencia Apache 2.0. El modelo emplea una arquitectura MoE (mezcla de expertos) de tipo qwen4_moe con 35.037.607.040 parametros totales y 3.000 millones de parametros activos por token, segun indica el sufijo A3B del nombre.

El repositorio contiene unicamente los pesos cuantizados del backbone linguistico en formato GGUF, preparados con las recetas de cuantizacion por tensor e importance matrix de Unsloth. Una particularidad tecnica relevante es que la inferencia requiere una tabla engram externa, descargable desde el directorio de Unsloth, y un build de llama.cpp con soporte para Qwen4 y el flag `--ple`. Esto lo diferencia de un GGUF convencional y anade un paso de configuracion adicional.

El interes del modelo radica en dos factores: por un lado, la eficiencia computacional de un MoE con solo 3.000 millones de parametros activos sobre 35.000 millones totales, que reduce el coste de inferencia manteniendo capacidad de un modelo grande; por otro, el ajuste "uncensored" que elimina los filtros de rechazo del modelo original, algo relevante para investigadores que estudian el comportamiento de modelos sin alineamiento restrictivo. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), tag qwen4_moe |
| Parametros totales | 35.037.607.040 |
| Parametros activos | 3.000 millones (segun sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ4_NL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q4_K_XL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | electroglyph/Qwen4-35B-A3B-uncensored5 |
| Tamano del repositorio | 84,3 GB |
| Requiere tabla engram | Si (externa, no incluida) |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un transformer con arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones activos. La model card no detalla el numero de expertos, la estrategia de enrutamiento ni la composicion del dataset de entrenamiento. Tampoco se especifican los datos de preentrenamiento, el volumen de tokens ni si el ajuste sin censura se realizo mediante fine-tuning supervisado, DPO u otra tecnica.

La innovacion tecnica documentada es el uso de las recetas de cuantizacion por tensor de Unsloth con importance matrix (imatrix), que preservan mejor la calidad en cuantizaciones agresivas como IQ4_NL e IQ4_XS. Ademas, el modelo requiere una tabla engram separada que se carga en tiempo de inferencia mediante el flag `--ple` de llama.cpp, un mecanismo que el autor no describe en detalle pero que forma parte del ecosistema Qwen4. Los pesos publicados corresponden solo al backbone linguistico.

## Capacidades

- Generacion de texto conversacional, segun el tag "conversational" del repositorio.
- Razonamiento y generacion de codigo: capacidades propias del modelo base Qwen4, no verificadas en esta ficha por falta de documentacion.
- Ajuste sin censura: el modelo ha sido modificado para reducir los rechazos del modelo original, orientado a investigacion.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas esta vacio).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y censura: el modelo permite estudiar como un ajuste sin censura altera las respuestas frente al Qwen4 original, comparando tasas de rechazo y contenido generado en condiciones controladas.
- Experimentacion academica con MoE: con 3.000 millones de parametros activos sobre 35.000 millones totales, es adecuado para estudiar el comportamiento de enrutamiento de expertos y la eficiencia de inferencia en hardware limitado.
- Generacion de texto creativo sin filtros: escritura de ficcion, guiones o narrativa que requiera contenido que los modelos alineados rechazarian, siempre con supervision humana.
- Pruebas de robustez y red teaming: util como modelo adversario para evaluar clasificadores de seguridad y sistemas de moderacion.
- Despliegue local en llama.cpp: las cuantizaciones IQ4 permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo, integrandolo en herramientas locales de escritura o asistencia.
- Evaluacion comparativa de cuantizaciones: los cuatro niveles publicados (IQ4_NL, IQ4_XS, Q3_K_XL, Q4_K_XL) permiten medir la perdida de calidad frente al coste de memoria en pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa por el tamano de los ficheros GGUF, una cuantizacion Q3_K_XL ronda los 15-17 GB y una Q4_K_XL los 20-22 GB, a lo que hay que sumar la tabla engram externa (la version Q8_0 anade varios GB).
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) puede alojar las cuantizaciones IQ4 con la tabla engram en Q8_0, con margen ajustado.
- Cabe en GPU de consumo: probablemente si en RTX 3090, 4090 o GPUs con 24 GB o mas, usando IQ4_NL o IQ4_XS. No confirmado oficialmente.
- Opciones de despliegue: llama.cpp con soporte Qwen4 y `--ple` (llama-server). El autor no menciona vLLM, TGI ni Ollama; Ollama no soporta actualmente el flag `--ple` segun la documentacion citada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored5-GGUF | 35B / 3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (original) | 35B / 3B | no disponible | no disponible | no disponible |
| Qwen4-35B-A3B-GGUF (Unsloth) | 35B / 3B | no disponible | no disponible | GGUF + engram |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento ni de modelos alternativos de otras familias. No se dispone de metricas para comparar calidad, contexto o throughput.

## Limitaciones y advertencias

- El modelo esta explicitamente ajustado para eliminar la censura: puede generar contenido ofensivo, ilegal o danino. No es apto para produccion orientada al publico sin moderacion externa.
- Riesgo elevado de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar su fiabilidad.
- Requiere una tabla engram externa y un build especifico de llama.cpp con `--ple`; sin ella el modelo no funciona correctamente.
- Idiomas soportados no documentados; el rendimiento en castellano es desconocido.
- Longitud de contexto no especificada.
- Repositorio sin descargas ni validacion de la comunidad: no hay evidencia de pruebas independientes.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura conlleva riesgos legales y reputacionales que deben evaluarse por caso.
- El ajuste sin censura puede degradar capacidades de razonamiento e instruccion respecto al modelo original; no hay datos que lo confirmen o descarten.

## Enlaces

- Repositorio GGUF: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored5-GGUF
- Modelo base: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored5
- Directorio de tablas engram de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
