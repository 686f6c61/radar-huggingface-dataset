# byobChat/Hy4-flash-NVFP4-GPTQ-Basalt

## Resumen

Hy4-flash-NVFP4-GPTQ-Basalt es una cuantización y reempaquetado del modelo multimodal `tencent/Hy4-flash` realizada por el usuario `byobChat`, distribuida en el formato propietario `.basalt` que consume el motor de inferencia Basalt. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) desarrollado por Tencent, orientado a tareas de imagen-a-texto (pipeline `image-text-to-text`), por lo que combina un codificador visual con un núcleo lingüístico disperso.

La contribución concreta de este repositorio es sustituir los expertos enrutados (routed experts) del pack original de jesdga por una versión cuantizada en NVFP4 con GPTQ aplicado a las proyecciones gate/up, manteniendo el resto de componentes (tensores densos en Q8_0, cabeza de salida, tabla Engram, codificador visual, drafter DFly2 y tokenizador) como copia byte a byte del pack de referencia. El resultado es un fichero único de 158,7 GB que reduce el peso respecto a alternativas de mayor precisión con una pérdida de calidad medida (KLD 0,196 frente a 0,207 del pack NVFP4 de jesdga).

Su relevancia actual radica en que está optimizado para GPUs Blackwell con soporte NVFP4 (probado en RTX PRO 6000), ofrece decodificación especulativa mediante DFly2 y demuestra contexto largo funcional de hasta 254.895 tokens cuando se despliega en dos tarjetas. Es, por tanto, una pieza pensada para entornos de inferencia de gama alta, no para consumo doméstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal imagen-texto; pesos en formato Basalt con expertos enrutados NVFP4 GPTQ y tensores densos Q8_0 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262.144 tokens configurados; probado con éxito un prompt de 254.895 tokens en dos GPUs; en una sola GPU funciona a 16K y falla por encima |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, GPTQ en gate/up, down sin GPTQ), Q8_0 (tensores densos); el autor publica tambien variantes Q4_K / Q5_1 |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (basada en Apache 2.0 con terminos comerciales adicionales en la seccion 10); derivado modificado, no oficial de Tencent |
| Formato de pesos | `.basalt` (fichero unico de 158,7 GB) para el motor Basalt |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4-flash` es un transformer de mezcla de expertos con capacidad multimodal: incorpora un codificador visual que procesa imagenes y las proyecta al espacio del modelo lingüistico. La ficha del repositorio no detalla el numero de parametros totales ni activos, la composicion del dataset de entrenamiento, el volumen de tokens ni si se aplicaron fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este repositorio no reside en el entrenamiento, sino en el proceso de cuantizacion y en el runtime. Los expertos enrutados se cuantizan a NVFP4 mediante una busqueda de escalas por bloques ponderada por matriz de importancia (imatrix) seguida de redondeo GPTQ en las proyecciones gate/up, con 98.000 tokens de calibracion; las proyecciones down se cuantizan sin GPTQ. El motor Basalt incorpora ademas un drafter DFly2 para decodificacion especulativa, que en las pruebas del autor eleva el throughput de generacion hasta 268 tokens/s en modo estructurado sobre una RTX PRO 6000 Blackwell.

## Capacidades

- Generacion de texto y razonamiento general sobre el nucleo MoE del modelo base.
- Comprension de imagenes: el pipeline es `image-text-to-text` y el autor verifica lectura de formas, texto, tablas, graficos de barras y senales en ruido, incluyendo prompts con dos imagenes simultaneas.
- Procesamiento de contexto largo: recuperacion verificada de cinco codigos ocultos distribuidos entre el 5 % y el 95 % de profundidad en un prompt de 254.895 tokens.
- Decodificacion especulativa integrada mediante DFly2, activada por defecto en las pruebas de velocidad.
- Generacion estructurada: el autor reporta un regimen de salida "structured" con mayor throughput que prosa libre, lo que sugiere soporte de salidas con formato controlado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con soporte visual: el modelo puede ingerir prompts de hasta 254.895 tokens en dos GPUs, lo que permite procesar contratos, informes o expedientes completos junto con sus graficos y tablas en una sola pasada, sin fragmentacion.
- Extraccion de datos de graficos e imagenes tecnicas: dado que el autor valida la lectura de tablas, graficos de barras y senales en ruido, encaja en pipelines de digitalizacion de informes financieros o cientificos donde hay que convertir figuras en datos estructurados.
- Generacion estructurada de alta velocidad: con 268 tokens/s en modo estructurado sobre RTX PRO 6000, es adecuado para servicios que devuelven JSON o formularios rellenados a gran volumen.
- Procesamiento batch de prompts largos: los 3.519 tokens/s de prefill en una sola tarjeta permiten preprocesar lotes de documentos de 16K tokens con latencia de prefill baja antes de la generacion.
- Revision multimodal de codigo y capturas: al combinar vision con un nucleo MoE de proposito general, puede emplearse para revisar interfaces a partir de capturas de pantalla y generar descripciones o incidencias.
- Despliegue en infraestructura Blackwell con contexto largo: equipos con dos RTX PRO 6000 pueden servir una ventana de 262K tokens para asistentes de investigacion que correlacionan multiples fuentes visuales y textuales.

## Benchmarks y rendimiento

Calidad medida por el autor con `basalt-bench --quality 100` sobre wikitext-2, en dos RTX PRO 6000, tomando como referencia `hy4flash-bf16-base.kld`:

| Pack | KLD | Top-1 |
|---|---|---|
| byobChat Q4_K / Q5_1 | 0,168 | 87,31 % |
| byobChat NVFP4 GPTQ (este repo) | 0,196 | 86,51 % |
| jesdga NVFP4 | 0,207 | 86,17 % |

Comparacion emparejada frente al pack de jesdga: Q4_K / Q5_1 mejora -0,040 ± 0,004 y NVFP4 GPTQ mejora -0,012 ± 0,005 (error estandar por fragmento). El autor advierte que estos valores no son comparables con los de sus fichas GGUF, que usan otros textos.

Velocidad en una RTX PRO 6000 Blackwell, tokens/s, una ejecucion por configuracion, con drafting DFly2 activo:

| Pack | Prefill 16K | Chat | Structured | Prose |
|---|---|---|---|---|
| byobChat Q4_K / Q5_1 | 2.945 | 160 | 258 | 132 |
| byobChat NVFP4 GPTQ (este repo) | 3.519 | 163 | 268 | 137 |
| jesdga NVFP4 | 3.552 | 158 | 272 | 136 |

Contexto largo en dos tarjetas (`--gpu 0,1 --max-context 262144`): un prompt de 254.895 tokens con cinco codigos ocultos, todos recuperados, a 2.745 tokens/s de prefill. Es una prueba de aprobado/fallo, no una puntuacion de calidad. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 158,7 GB, por lo que no cabe en ninguna GPU de consumo actual; se necesitan al menos dos aceleradores de gama profesional o数据中心 con memoria agregada suficiente.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), unica tarjeta validada por el autor. No se han probado otras GPUs.
- Cabe en consumer GPU: no. Ni siquiera en una RTX 4090 (24 GB) ni en configuraciones multi-GPU de consumo por el formato y el soporte del motor.
- Opciones de despliegue: exclusivamente el motor Basalt (probado en 0.5.6, commit 9e184fd88) mediante `bin/basalt serve models/Hy4-flash-NVFP4-GPTQ.basalt --vision dynamic`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Contexto en una tarjeta: 16K tokens funciona a 3.519 tokens/s de prefill; prompts de 29.647, 59.652, 125.006 y 254.895 tokens provocan un fallo del motor (`prefill mmq: quantize: an illegal memory access`), incluso con `--kv fp8` o reservando 16 o 24 GiB. El mismo fallo ocurre con el pack de jesdga, por lo que es una limitacion del motor, no del fichero.
- Contexto en dos tarjetas: hasta 262.144 tokens configurados, con 254.895 tokens verificados.
- Throughput: 3.519 tokens/s de prefill a 16K y 137-268 tokens/s de generacion segun regimen, en una RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| byobChat NVFP4 GPTQ (este repo) | no disponible | 262.144 (2 GPU) | 0,196 | Tencent Hy License 1.0 | Hugging Face, formato `.basalt` |
| byobChat Q4_K / Q5_1 | no disponible | no disponible | 0,168 | Tencent Hy License 1.0 | Hugging Face, formato `.basalt` |
| jesdga NVFP4 (pack de referencia) | no disponible | no disponible | 0,207 | Tencent Hy License 1.0 | Hugging Face, formato `.basalt` |
| tencent/Hy4-flash (base) | no disponible | no disponible | referencia bf16 | Tencent Hy License 1.0 | Hugging Face |

Los tres packs comparados son derivados del mismo modelo base y solo difieren en el esquema de cuantizacion; no se dispone de datos para comparar con modelos de otras familias.

## Limitaciones y advertencias

- El repositorio no es una release oficial de Tencent: es un derivado cuantizado y reempaquetado por un tercero, con los riesgos de reproducibilidad que ello implica.
- El formato `.basalt` ata el modelo a un unico motor de inferencia; no hay conversion documentada a GGUF, safetensors ni otros formatos, lo que limita la portabilidad.
- En una sola GPU, prompts superiores a 16K tokens provocan un fallo del motor por acceso ilegal a memoria; el contexto largo exige dos tarjetas.
- Solo se ha validado en RTX PRO 6000 Blackwell; el comportamiento en otras arquitecturas (Hopper, Ada, AMD) es desconocido.
- No se han probado contextos superiores a 262K tokens.
- La licencia Tencent Hy License 1.0 incluye terminos comerciales adicionales en la seccion 10 que deben revisarse antes de un uso en produccion; no es Apache 2.0 pura.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica del modelo base en la documentacion proporcionada.
- Las cifras de calidad y velocidad provienen de una unica ejecucion por configuracion y de textos de wikitext-2; no deben extrapolarse a otros dominios sin validacion propia.
- El modelo no incluye garantias de soporte ni mantenimiento por parte del autor original ni del reempaquetador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/byobChat/Hy4-flash-NVFP4-GPTQ-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Pack de referencia de jesdga: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Licencia Tencent Hy License 1.0: incluida como `LICENSE` en el repositorio
