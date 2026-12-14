# mradermacher/Swift-Qwen4-35B-A3B-Uncensored-Heretic-i1-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-i1-GGUF es una cuantizacion en formato GGUF, generada con imatrix, del modelo OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic. El autor de la publicacion es mradermacher, un perfil conocido en Hugging Face por distribuir versiones cuantizadas de modelos abiertos en multiples niveles de compresion. El nombre sugiere una arquitectura MoE derivada de la familia Qwen con 35B de parametros totales y 3B activos, aunque esta informacion no se confirma en los metadatos disponibles.

El modelo base se presenta como una variante "uncensored" y "heretic", terminos que en la comunidad open source designan ajustes orientados a reducir los rechazos del modelo ante peticiones que los alineamientos convencionales bloquean. Esta publicacion concreta no aporta model card descriptiva: el README se limita a metadatos tecnicos del proceso de cuantizacion y al enlace al modelo original.

La relevancia de esta ficha es limitada por la escasez de datos verificables. No se declaran licencia, idiomas, pipeline ni resultados de evaluacion. El repositorio ocupa 26,0 GB y los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos, cifra que no concuerda con la denominacion "35B-A3B" del nombre y que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer MoE, sin confirmar) |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; el nombre indica 35B |
| Parametros activos | 3B segun el nombre del modelo (no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion con imatrix, quantize_version 2) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El nombre "Qwen4-35B-A3B" apunta a un transformer con mezcla de expertos (MoE) de la familia Qwen, con 35B de parametros totales y 3B activos por token, pero esta interpretacion no viene confirmada por ninguna fuente del repositorio. Los metadatos del Hub, que cifran los pesos completos en 56,4B parametros, contradicen esa lectura y no permiten resolver la discrepancia.

Respecto al entrenamiento, no hay datos sobre volumen de tokens, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni innovaciones tecnicas. El unico proceso documentado es la cuantizacion: el autor indica el uso de imatrix (importance matrix) y quantize_version 2, lo que mejora la calidad de las cuantizaciones de baja precision al ponderar la importancia de cada tensor. El modelo base procede de OS-Software, un perfil del que no se aportan detalles adicionales.

## Capacidades

- Generacion de texto conversacional: la unica etiqueta funcional declarada es "conversational".
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede servirse mediante la infraestructura de inferencia de Hugging Face.
- Ajuste "uncensored/heretic": el modelo base esta modificado para reducir rechazos ante peticiones sensibles, segun la denominacion del autor.
- Razonamiento, codigo, matematicas, vision, audio, tool calling y agentes: no disponible; no hay documentacion que los confirme.
- Capacidades multilingues: no disponible.

## Casos de uso

- Experimentacion con cuantizaciones GGUF: el repositorio ofrece 24 variantes de cuantizacion, lo que permite comparar calidad frente a tamano en un mismo modelo y elegir el equilibrio adecuado para cada hardware.
- Despliegue local en estaciones de trabajo: con llama.cpp u Ollama se puede ejecutar una de las cuantizaciones de menor tamano (Q2_K, IQ2_XXS) en equipos con 16-32 GB de RAM o VRAM, util para pruebas de concepto sin GPU dedicada.
- Investigacion sobre alineamiento y censura: al tratarse de una variante "uncensored", sirve para estudiar como los ajustes de alineamiento afectan a las respuestas del modelo en dominios sensibles, siempre en entornos controlados.
- Generacion de texto conversacional en prototipos: para chatbots internos o asistentes de escritura donde se prioriza la disponibilidad local sobre la calidad de referencia.
- Evaluacion de pipelines de cuantizacion: util para ingenieros que quieran medir el impacto de imatrix y de los distintos niveles de cuantizacion en la perplejidad y la coherencia.
- Fine-tuning sobre la version descomprimida: partiendo de una cuantizacion alta (Q6_K) o del modelo base original, se puede ajustar para tareas especificas, aunque el formato GGUF no es el ideal para entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion (sobre 35B totales; si los pesos reales son 56B, las cifras crecen proporcionalmente):
  - Q2_K / IQ2_XXS: aproximadamente 12-16 GB.
  - Q4_K_M / IQ4_XS: aproximadamente 20-24 GB.
  - Q6_K: aproximadamente 28-32 GB.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4; A100 40/80 GB o H100 para Q6_K y para servir el modelo con contexto largo.
- GPU de consumo: si, las cuantizaciones Q2 y Q3 caben en tarjetas de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080); Q4_K_M encaja en 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este tipo de modelo.
- Latencia y throughput: no disponible. Al ser un modelo MoE con 3B activos (segun el nombre), el throughput por token deberia ser notablemente superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones verificables del modelo base, por lo que no es posible establecer una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre licencia, idiomas, contexto ni datos de entrenamiento, lo que impide evaluar su idoneidad para produccion.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que consultar el repositorio del modelo base (OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic) antes de cualquier despliegue.
- Discrepancia en el numero de parametros: los metadatos del Hub (56,4B) no coinciden con el nombre (35B-A3B); conviene verificar el modelo original.
- Riesgo de contenido danino: la variante "uncensored/heretic" reduce deliberadamente los filtros de seguridad, lo que aumenta la probabilidad de respuestas toxicas, sesgadas o inseguras. No es adecuada para aplicaciones de cara al publico sin moderacion adicional.
- Alucinacion: sin datos de evaluacion, se debe asumir un riesgo de alucinacion no cuantificado, comun en modelos conversacionales.
- Cuantizaciones agresivas: las variantes IQ1 e IQ2 degradan la coherencia y la fidelidad factual; solo recomendables para pruebas, no para uso final.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-14) en los metadatos: posible inconsistencia que sugiere revisar la procedencia del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-Uncensored-Heretic-i1-GGUF
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Perfil del autor: https://huggingface.co/mradermacher
