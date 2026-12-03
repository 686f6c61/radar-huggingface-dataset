# mradermacher/Omega-Arsenal-26B-A4B-Final-i1-GGUF

## Resumen

Omega-Arsenal-26B-A4B-Final-i1-GGUF es una cuantizacion en formato GGUF del modelo base ReadyArt/Omega-Arsenal-26B-A4B-Final, publicada por el usuario mradermacher, conocido por distribuir versiones cuantizadas de modelos abiertos. El modelo original es un modelo de lenguaje conversacional de aproximadamente 25.230 millones de parametros (segun los pesos en safetensors), disenado especificamente para roleplay, narrativa adulta y contenido explicito, con etiquetas que incluyen NSFW, ERP, horror y violencia.

La nomenclatura "A4B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 4.000 millones de parametros activos, aunque esta informacion no se confirma de forma explicita en la model card disponible. El modelo esta entrenado principalmente en ingles y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial con las condiciones habituales de atribucion.

La relevancia de esta ficha radica en que se trata de una cuantizacion practica (imatrix y estatica) que permite ejecutar un modelo de 26B en hardware de consumo mediante llama.cpp y derivados, algo inviable con los pesos originales en precision completa. El repositorio acumula mas de 8.200 descargas, lo que indica interes en la comunidad de roleplay y generacion creativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (presuntamente MoE, segun nomenclatura A4B; no confirmado en la model card) |
| Parametros totales | 25.233.142.046 (aprox. 25,2B) |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B activos, sin confirmacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix y estaticas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni el proceso de entrenamiento en la model card proporcionada. La nomenclatura del modelo base ("26B-A4B") es consistente con un transformer de tipo mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, un patron habitual en modelos como Mixtral o Qwen-MoE. Sin embargo, esta interpretacion no se confirma explicitamente en la documentacion disponible.

Respecto al entrenamiento, la model card unicamente indica que el modelo esta orientado a roleplay, contenido explicito, horror y violencia, y que se trata de un modelo "unaligned". No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion publicada por mradermacher emplea archivos imatrix (importance matrix) para mejorar la calidad de las cuantizaciones de baja precision, y se ofrecen tanto variantes i1 (imatrix) como estaticas en un repositorio separado.

## Capacidades

- Generacion de texto conversacional multi-turno orientada a roleplay y narrativa.
- Contenido adulto explicito (ERP, erotica) y tematicas maduras como horror y violencia.
- Modo instruct y conversacional, segun las etiquetas del modelo.
- Capacidad de vision: la model card indica explicitamente "This is a vision model", con archivos mmproj disponibles en el repositorio estatico.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la metadata.
- Modo thinking: no disponible.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo esta afinado especificamente para mantener personajes y tramas en conversaciones multi-turno, lo que lo hace adecuado para plataformas de entretenimiento interactivo con contenido adulto.
- Escritura creativa de ficcion adulta: generacion de narrativa erotica, terror y violencia explicita para autores que necesiten asistencia en generacion de borradores.
- Motores de videojuegos narrativos para adultos: integracion como backend de dialogo en videojuegos con clasificacion por edades, aprovechando su tolerancia a contenido maduro y su formato GGUF para despliegue local.
- Investigacion sobre modelos "unaligned": estudio de comportamientos de modelos sin alineamiento estricto para analisis de seguridad, sesgos y filtros de contenido.
- Despliegue local en hardware de consumo: las cuantizaciones i1-Q4_K_M (16,9 GB) e i1-Q4_K_S (15,6 GB) permiten ejecutar el modelo en GPUs de 16-24 GB de VRAM mediante llama.cpp, util para prototipado sin infraestructura en la nube.
- Generacion de contenido para comunidades de rol por texto: Discord bots o foros que requieran un modelo permisivo con tematicas adultas y capacidad de mantener coherencia en sesiones largas.
- Experimentacion con vision (si se usa el mmproj): analisis de imagenes en contextos narrativos o de roleplay, aunque la informacion sobre esta capacidad es limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - i1-IQ1_S / i1-IQ1_M: 8,4-8,8 GB (calidad muy degradada, solo para pruebas).
  - i1-IQ2_XXS a i1-IQ2_M: 9,4-10,5 GB.
  - i1-IQ3_XXS a i1-IQ3_M: 11,4-12,5 GB.
  - i1-IQ4_XS: 14,0 GB.
  - i1-Q4_K_S / i1-Q4_K_M: 15,6-16,9 GB (recomendadas para equilibrio calidad/velocidad).
  - i1-Q5_K_M: 19,2 GB.
  - i1-Q6_K: 22,7 GB (calidad practicamente equivalente a Q6_K estatica).
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4_K_M a Q6_K; RTX 4080/4070 Ti Super (16 GB) para Q4_K_S con offloading parcial; A100/H100 para despliegues en produccion con contexto largo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q6_K, y en GPUs de 16 GB con Q4_K_S o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp; vLLM y TGI no soportan GGUF de forma nativa (requeririan el modelo base en safetensors).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Omega-Arsenal-26B-A4B-Final-i1-GGUF | 25,2B (MoE presunto) | no disponible | Apache 2.0 | GGUF | Roleplay adulto, ingles, cuantizaciones imatrix |
| ReadyArt/Omega-Arsenal-26B-A4B-Final | 25,2B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| mradermacher/Omega-Arsenal-26B-A4B-Final-GGUF | 25,2B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas del mismo modelo |
| Alternativas de roleplay NSFW (generico) | variable | variable | variable | variable | No disponible comparativa concreta en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo con otros modelos de roleplay adulto en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido explicito y potencialmente perturbador: el modelo esta etiquetado como NSFW, con tematicas de erotismo, horror y violencia; no es apto para uso general ni para menores.
- Modelo "unaligned": no ha pasado por procesos estrictos de alineamiento, por lo que puede generar contenido ofensivo, sesgado o inapropiado sin filtros.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar hechos, especialmente fuera de contextos narrativos.
- Idioma: solo ingles documentado; el rendimiento en castellano no esta garantizado.
- Contexto: no se especifica la longitud de contexto soportada, lo que limita la planificacion de despliegues con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material adulto; el despliegue debe cumplir con la legislacion aplicable.
- Cuantizaciones de muy baja precision (IQ1, IQ2) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- La capacidad de vision no esta confirmada en detalle; los archivos mmproj se encuentran en el repositorio estatico, pero su funcionamiento no se documenta.

## Enlaces

- Repositorio Hugging Face (cuantizaciones imatrix): https://huggingface.co/mradermacher/Omega-Arsenal-26B-A4B-Final-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Omega-Arsenal-26B-A4B-Final-GGUF
- Modelo base: https://huggingface.co/ReadyArt/Omega-Arsenal-26B-A4B-Final
- Pagina de conveniencia del autor: https://hf.tst.eu/model#Omega-Arsenal-26B-A4B-Final-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
