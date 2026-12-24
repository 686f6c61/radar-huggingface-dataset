# mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-GGUF` es la coleccion de cuantizaciones GGUF estaticas del modelo `electroglyph/Qwen4-35B-A3B-uncensored-lucid2-v2`, una variante "uncensored" afinada sobre una base Qwen4 de tipo MoE (mezcla de expertos) con 35B de parametros totales y unos 3B activos por token, segun la nomenclatura del identificador. La publica mradermacher, un autor habitual de cuantizaciones GGUF en el ecosistema Hugging Face, a partir del checkpoint en formato transformers de electroglyph.

El modelo original incorpora la etiqueta `shared-subspace-steering`, lo que indica que la eliminacion o mitigacion de restricciones de contenido se ha realizado mediante tecnicas de steering en subespacios compartidos mas que con un ajuste fino convencional. El repositorio ofrece 11 cuantizaciones distintas (desde Q2_K con 25,7 GB hasta Q8_0 con 60,4 GB) mas dos ficheros `mmproj` que indican soporte multimodal en la arquitectura original.

Es relevante para desarrolladores que quieran ejecutar localmente un modelo de razonamiento y conversacion de gran tamano con salidas menos filtradas, aprovechando la eficiencia computacional de un MoE de ~3B activos y la portabilidad de GGUF en llama.cpp, Ollama o LM Studio. El repositorio ocupa 413,0 GB y los metadatos del Hub registran 56.376.690.560 parametros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) segun nomenclatura del ID (`35B-A3B`); detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub; ~35B segun el nombre del modelo) |
| Parametros activos | ~3B (inferido del sufijo `A3B`; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16; quants imatrix ponderados en repositorio separado (`-i1-GGUF`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en transformers/safetensors |
| Tecnica de alineacion o edicion | `shared-subspace-steering` (etiqueta de la model card) |
| Capacidades | Conversacional; `mmproj` disponible (soporte multimodal indicado en el modelo base) |
| Compatibilidad | `endpoints_compatible` (etiqueta del Hub) |

## Arquitectura y entrenamiento

La model card disponible corresponde a la cuantizacion de mradermacher y no describe la arquitectura interna ni el proceso de entrenamiento del modelo original. Los unicos indicios tecnicos son la nomenclatura `35B-A3B` (propia de Qwen para modelos MoE con ~35B totales y ~3B activos por token), la etiqueta `shared-subspace-steering` —que suele indicar la aplicacion de vectores de direccion aprendidos en subespacios de activaciones para modular el comportamiento del modelo sin reentrenar pesos— y la presencia de ficheros `mmproj`, típicos de modelos multimodales con proyector de vision en formato GGUF.

No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones de atencion o decodificacion. No debe asumirse ninguna cifra al respecto. El sufijo `uncensored` en el nombre implica que se ha reducido el filtrado de contenido respecto al modelo original, pero el metodo exacto no se documenta.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta `conversational`).
- Razonamiento generico y respuestas de dominio abierto (capacidades tipicas de modelos Qwen4, no verificadas en la documentacion proporcionada).
- Soporte multimodal indicado por los ficheros `mmproj` (Q8_0 y f16), lo que sugiere capacidad de entrada de imagen en el modelo base.
- Salidas con filtrado de seguridad reducido (`uncensored`), pensadas para investigacion y casos de uso que requieran menor moderacion por defecto.
- Idiomas: unicamente ingles declarado en los metadatos.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Ejecucion local en estaciones de trabajo potentes: con 35B totales y ~3B activos (MoE), la cuantizacion Q4_K_M (36,7 GB) permite un equilibrio razonable entre calidad y velocidad en GPUs de 48 GB o configuraciones con descarga parcial a CPU, util para desarrollo y pruebas sin dependencia de la nube.
- Investigacion en seguridad de modelos: el steering en subespacios compartidos y la naturaleza `uncensored` lo hacen interesante para estudiar el efecto de las tecnicas de red teaming sobre la alineacion.
- Prototipos de asistentes conversacionales: la etiqueta `conversational` y `endpoints_compatible` indican que puede desplegarse detras de una API compatible con endpoints tipo OpenAI.
- Escenarios multimodales: los ficheros `mmproj` permiten combinar el modelo con entrada de imagen en llama.cpp, util para generar descripciones o responder preguntas sobre imagenes en local.
- Investigacion en cuantizacion: la coleccion completa de 11 cuantizaciones permite comparar el impacto de PD (perplejidad) y calidad entre Q2_K y Q8_0, asi como contrastar quants estaticos con los `i1` imatrix disponibles en el repositorio hermano.
- Fine-tuning o adaptaciones posteriores: disponer del checkpoint en transformers (via el modelo base de electroglyph) facilita trabajar con LoRA o pipeline propios, aunque el material del repositorio en si es solo GGUF.
- Evaluacion comparativa de modelos abiertos: util para validar rendimiento de tecnicas de steering en un MoE de la familia Qwen4 frente a variantes filtradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo aporta las tablas de cuantizaciones y enlaces a graficas de comparacion de calidad entre tipos de cuantizacion (perplejidad), sin cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia (grosso modo, con margen para KV cache y overhead):
  - Q2_K (25,7 GB): ~28-32 GB de VRAM.
  - Q3_K_S / Q3_K_M / Q3_K_L (27,9-31,0 GB): ~32-36 GB.
  - Q4_K_S / Q4_K_M (35,3-36,7 GB): ~40-44 GB, recomendado por el autor para rendimiento.
  - Q5_K_S / Q5_K_M (40,8-41,6 GB): ~45-50 GB.
  - Q6_K (51,8 GB): ~55-60 GB.
  - Q8_0 (60,4 GB): ~64-70 GB.
- GPUs recomendadas: A100 80 GB o H100 80 GB para Q6_K y Q8_0; A6000 48 GB o RTX 6000 Ada 48 GB para Q4 y Q5; RTX 4090 24 GB solo puede manejar quants pequenos con descarga parcial a CPU (offload) y penalizacion de latencia.
- Cabe en consumer GPU: si, parcialmente, en RTX 4090 24 GB o similar con offload a CPU; no encaja completo en 24-32 GB de VRAM salvo con cuants muy agresivas y rendimiento degenerado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros clientes que consuman GGUF; los endpoints compatibles del Hub permiten exponerlo via infraestructura estándar.
- Latencia y throughput estimados: no disponibles; al ser MoE con ~3B activos deberia ser sensiblemente mas rapido por token que un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato principal | Observaciones |
|---|---|---|---|---|---|
| mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-GGUF | ~35B totales / ~3B activos (segun ID) | No disponible | No disponible | GGUF | Cuantizacion estatica del modelo de electroglyph; steering en subespacios |
| mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-i1-GGUF | ~35B totales / ~3B activos | No disponible | No disponible | GGUF (imatrix ponderado) | Mismo modelo base, quants i1 de mayor calidad; repo hermano |
| electroglyph/Qwen4-35B-A3B-uncensored-lucid2-v2 | ~35B totales / ~3B activos | No disponible | No disponible | transformers/safetensors | Checkpoint original sin cuantizar |
| Otros MoE Qwen4 no censurados | No disponible | No disponible | No disponible | No disponible | No se dispone de datos detallados para compararlos |

No se han identificado modelos directamente comparables con datos suficientes en la informacion proporcionada. La comparativa entre el repositorio GGUF y su variante i1 es la mas directa: misma arquitectura y base, distinto esquema de cuantizacion.

## Limitaciones y advertencias

- La informacion disponible no documenta la licencia del modelo; antes de un uso comercial habria que verificarla en el repo del modelo base (`electroglyph/Qwen4-35B-A3B-uncensored-lucid2-v2`) y en el modelo original de Qwen.
- Idioma declarado: solo ingles (`en`). El rendimiento en castellano u otros idiomas no esta garantizado y es probable que sea sensiblemente inferior.
- Naturaleza `uncensored` mediante steering en subespacios: la reduccion de filtros puede aumentar la probabilidad de contenido sensible, inseguro o inexacto. Requiere moderacion o revision por capa en produccion.
- Riesgo de alucinacion: inherente a modelos de este tamano; no se aportan evaluaciones de factualidad.
- Sin datos de contexto: la longitud maxima real no esta documentada; no asumir capacidades de contexto largo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a modelos similares; las cuantizaciones Q2_K y Q3_K_M estan marcadas por el propio autor como de menor calidad.
- Repositorio muy grande (413,0 GB): la descarga y almacenamiento requieren planificacion; conviene bajar solo la cuantizacion objetivo.
- Los ficheros `mmproj` implican dependencias adicionales de soporte multimodal en el cliente GGUF; sin ellos, la modalidad imagen no funciona.

## Enlaces

- Repositorio GGUF (este): https://huggingface.co/mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-GGUF
- Modelo base: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored-lucid2-v2
- Quants i1 (imatrix ponderado): https://huggingface.co/mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-i1-GGUF
- Lista resumida de descargas: https://hf.tst.eu/model#Qwen4-35B-A3B-uncensored-lucid2-v2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones y FAQ de mradermacher: https://huggingface.co/mradermacher/model_requests
