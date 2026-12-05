# mradermacher/Literotica-Writer-26B-A4B-SOMPOA-i1-GGUF

## Resumen

Literotica-Writer-26B-A4B-SOMPOA-i1-GGUF es una cuantizacion en formato GGUF del modelo Literotica-Writer-26B-A4B-SOMPOA, publicada por mradermacher, un creador habitual de cuantizaciones GGUF para llama.cpp. El modelo base, alojado por el usuario 26B-Suite, esta orientado a la generacion de narrativa erotica y ficcion creativa para adultos, segun se deduce de su nombre y de la model card.

La informacion disponible es muy limitada: la model card del repositorio GGUF no incluye descripcion funcional, licencia, idiomas ni detalles de arquitectura mas alla de las etiquetas de cuantizacion. El nombre "26B-A4B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, aunque este dato no esta confirmado en la documentacion proporcionada. El sufijo "SOMPOA" no aparece explicado en la informacion disponible.

El repositorio tiene un tamano de 0,1 GB y cero descargas en el momento de la consulta, lo que indica que es una publicacion reciente y practicamente sin adopcion. La utilidad practica de esta ficha es, por tanto, limitada: sirve para documentar la existencia del artefacto y sus carencias de informacion, no para evaluar su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre "26B-A4B"; no confirmada en la model card) |
| Parametros totales | 28.444.095 (dato de safetensors reportado por Hugging Face; no parece coherente con el "26B" del nombre) |
| Parametros activos | aproximadamente 4.000 millones (inferido del sufijo "A4B"; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones para llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base. El nombre "26B-A4B" es consistente con un transformer de mezcla de expertos con unos 26.000 millones de parametros totales y unos 4.000 millones activos, pero la model card no lo confirma. El identificador de safetensors reportado por Hugging Face (28.444.095 parametros) es incompatible con esa cifra y probablemente corresponde a un recuento parcial o erroneo del repositorio.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El sufijo "SOMPOA" no se explica en la informacion proporcionada. Las etiquetas de la model card indican que las cuantizaciones se generaron con pesos ponderados y matrices de importancia (imatrix), lo que suele mejorar la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto narrativo y ficcion creativa, presumiblemente orientada a contenido para adultos por el nombre del modelo.
- Generacion de texto de formato largo, si el contexto del modelo base lo permite (no confirmado).
- No hay evidencia de soporte de tool calling, function calling ni razonamiento multi-paso.
- No hay evidencia de capacidades multimodales (vision, audio).
- Capacidades multilingues: no disponibles.
- No se documenta ningun modo de razonamiento especial ni etiquetas think.

## Casos de uso

- Escritura creativa asistida para autores de ficcion para adultos: el modelo podria utilizarse para generar borradores de escenas y dialogos, aunque la falta de documentacion sobre sesgos y seguridad hace recomendable una revision humana exhaustiva.
- Experimentacion con cuantizaciones GGUF en llama.cpp: el repositorio ofrece una amplia gama de niveles de cuantizacion, util para estudiar el compromiso entre tamano y calidad en un modelo MoE.
- Pruebas de despliegue en hardware de consumo: las cuantizaciones de 2 a 4 bits permitirian, en teoria, ejecutar el modelo en GPU de gama alta para consumidores, si el tamano real se corresponde con el nombre.
- Generacion de texto de relleno en entornos de prueba: util para validar pipelines de inferencia antes de sustituir por un modelo con licencia clara.
- Analisis comparativo de tecnicas de cuantizacion (imatrix frente a cuantizacion estandar) en modelos de ficcion.
- No se recomienda su uso en produccion comercial sin antes verificar la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Si el modelo base tiene realmente 26.000 millones de parametros totales y 4.000 millones activos, una cuantizacion Q4_K_M rondaria los 15-16 GB en disco y requeriria al menos esa cantidad de VRAM o de RAM para inferencia; las cuantizaciones de 2 bits podrian situarse en torno a 8-10 GB.
- GPU recomendadas: no disponibles. Por tamano estimado, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) podrian alojar cuantizaciones de 4 bits; una A100 o H100 serian adecuadas para cuantizaciones mayores.
- Cabe en GPU de consumo: probablemente si, en cuantizaciones de 2 a 4 bits, si se confirma el tamano MoE estimado.
- Opciones de despliegue: llama.cpp, Ollama, y otros runtimes compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (ficcion para adultos con arquitectura MoE de ~26B) con datos verificables de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma.
- El contenido generado esta orientado a narrativa para adultos; requiere moderacion y cumplimiento de las politicas de contenido de la plataforma donde se despliegue.
- La licencia no esta disponible, lo que impide determinar si se permite el uso comercial.
- El recuento de parametros reportado por Hugging Face (28.444.095) no es coherente con el nombre del modelo, lo que genera dudas sobre la integridad de los metadatos.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.
- El repositorio tiene solo 0,1 GB, un tamano insuficiente para alojar cuantizaciones de un modelo de 26B; es posible que los archivos no esten subidos o que el repositorio este incompleto.
- No se recomienda su uso en produccion sin verificar previamente el modelo base, su licencia y la integridad de los archivos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Literotica-Writer-26B-A4B-SOMPOA-i1-GGUF
- Modelo base: https://huggingface.co/26B-Suite/Literotica-Writer-26B-A4B-SOMPOA
