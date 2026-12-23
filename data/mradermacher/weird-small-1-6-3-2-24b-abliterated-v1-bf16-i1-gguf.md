# mradermacher/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-i1-GGUF

## Resumen

Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-i1-GGUF es una coleccion de cuantizaciones GGUF con imatrix generada por mradermacher a partir de un modelo fusionado (merge) de la serie Weird-Small, publicado bajo el identificador Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16. El modelo original es un merge de terceros con 23.572.403.200 parametros (aproximadamente 24B) en precision bf16, creado con mergekit, lo que se deduce de las etiquetas asociadas al repositorio. No se trata de un modelo entrenado desde cero, sino de una combinacion de pesos existentes orientada a conversacion.

El paquete resulta relevante para desarrolladores que quieren ejecutar un modelo de ~24B en hardware local mediante llama.cpp, Ollama o cualquier runtime compatible con GGUF. Al incluir cuantizaciones con imatrix (calibracion ponderada) en un rango amplio que va de 5,4 GB (i1-IQ1_S) a 16,4 GB (i1-Q5_K_S), el repositorio ofrece opciones adaptadas tanto a VRAM limitada como a calidad cercana al bf16. El repo completo ocupa 253,6 GB por el numero de variantes incluidas.

La informacion disponible es limitada: no se publican datos sobre arquitectura detallada, contexto, licencia, composicion de datos de entrenamiento ni benchmarks.Esta ficha documenta lo que se puede verificar en los metadatos y en la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun modelo base de la libreria `transformers`) |
| Parametros totales | 23.572.403.200 (~24B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S (y quants adicionales listados por el cuantizador: Q5_K_M, Q6_K) |
| Idiomas soportados | en (ingles) segun la model card |
| Licencia | no disponible |
| Formato de pesos | GGUF (con fichero imatrix auxiliar); modelo base en bf16 |

## Arquitectura y entrenamiento

El modelo original (Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16) es un merge de pesos realizado con mergekit, segun las etiquetas del repositorio. No se documenta la arquitectura subyacente (tipo de atencion, si hay capas MoE o embeddings compartidos), ni los datos de preentrenamiento, ni si hubo ajuste por RLHF, DPO u otro metodo posterior. El termino "Abliterated" del nombre sugiere que el modelo base proviene de una familia de merges con filtrado o supresion de comportamientos de rechazo, pero no se incluye en la informacion proporcionada ninguna descripcion tecnica que lo confirme.

El aporte de este repositorio concreto es la cuantizacion con imatrix (calibracion de matriz de importancia) generada por mradermacher. Se publica tambien un fichero `.imatrix.gguf` para permitir que otros usuarios creen sus propias cuantizaciones, junto con una variantehermana de cuantizaciones estaticas sin calibracion imatrix en mradermacher/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-GGUF.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como `conversational`, orientado a dialogos multiruno.
- Modelo fusionado a partir de pesos de terceros: su comportamiento depende integramente del modelo base y de los componentes del merge.
- Soporte de cuantizacion en multiples niveles, permitiendo ejecucion en CPU con llama.cpp y en GPU.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` segun las etiquetas del Hub).
- Capacidades documentadas de razonamiento, tool calling, agentes o multimodalidad: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card solo declara ingles (`en`).

## Casos de uso

- Ejecucion local de un modelo de ~24B en GPU de consumo: las cuantizaciones i1-Q4_K_M (14,4 GB) e i1-Q4_K_S (13,6 GB) caben en tarjetas de 16 GB con contexto moderado, lo que permite probar un merge de 24B sin servidores externos.
- Prototipos de chatbot conversacional en ingles: la etiqueta `conversational` y el tamano ~24B lo hacen apto para pruebas de interaccion multiturno en entornos de desarrollo.
- Evaluacion comparativa de merges: el paquete ofrece 20+ niveles de cuantizacion, util para estudiar la degradacion de calidad segun el tamano en modelos fusionados.
- Despliegue en servidores con GPU de 24-48 GB: usando Q4_K_M o Q5_K_S se puede servir con llama.cpp server o vLLM si el formato GGUF se convierte, para cargas internas sin requisitos de alta precision.
- Creacion de cuantizaciones propias: el fichero `.imatrix.gguf` suministrado permite re-generar quants con otros metodos (por ejemplo, distintos k-quants) sin recalibrar.
- Integracion en pipelines de fine-tuning o experimentacion en investigacion sobre merges: el modelo base bf16 disponible en Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16 permite partir de pesos sin cuantizar y su version GGUF permite ejecutar evaluaciones rapidas antes de invertir en bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, el contexto y el estado del KV cache suman aparte):
  - IQ1_S: ~5,4 GB; IQ2_M: ~8,2 GB; IQ3_M: ~10,8 GB; IQ4_XS: ~12,9 GB; Q4_K_M: ~14,4 GB; Q5_K_S: ~16,4 GB.
  - Para bf16 del modelo base se requieren aproximadamente 44-48 GB de VRAM.
- GPU recomendadas: con Q4_K_M o Q5_K_S cabe en RTX 4090 (24 GB), RTX 3090, L40S o A6000; los quants IQ2/IQ3 son opcionales para RTX 4080/4070 (12-16 GB); para bf16 se recomienda A100 80 GB o H100.
- Cabe en consumer GPU en configuraciones de 16-24 GB con quants de Q4 o inferiores; los quants IQ1/IQ2 requieren perdida significativa de calidad segun las notas del cuantizador.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, text-generation-webui, LM Studio; con conversiones previas tambien se puede usar vLLM o TGI (no se documenta formato distinto a GGUF en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Weird-Small-1.6-3.2-24B-Abliterated-v1 (este repo, i1-GGUF) | ~24B | no disponible | no disponible | GGUF con imatrix | Merge de terceros, solo ingles declarado, 20+ quants |
| Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16 | ~24B | no disponible | no disponible | safetensors/bf16 | Modelo base del repo; requiere ~48 GB de VRAM |
| mradermacher/Weird-Small-1.6-3.2-24B-Abliterated-v1-GGUF | ~24B | no disponible | no disponible | GGUF estatico | Misma familia sin calibracion imatrix |
| Otros merges de ~24B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos de comparacion |

El unico diferencial concreto frente al modelo base es el formato y el tamano: la version GGUF con imatrix permite ejecutar el modelo en hardware con 8-16 GB menos de VRAM que la bf16, a costa de la perdida de calidad propia de cada nivel de cuantizacion.

## Limitaciones y advertencias

- Licencia no disponible: el repositorio no declara licencia; antes de usar el modelo en produccion o distribuir derivados debe verificarse la licencia del modelo base (Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16) y de los componentes del merge, algo que no se documenta en la informacion dada.
- Al ser un merge de terceros con nombre "Abliterated", no hay informacion sobre sesgos, dataset de entrenamiento ni evaluaciones de seguridad; el riesgo de alucinacion es desconocido y no se ha validado.
- Idiomas: solo se declara ingles; no hay garantia de calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin medirla previamente.
- Los quants de menor tamano (IQ1_S, IQ1_M, IQ2_XXS) tienen avisos explicitos del cuantizador ("for the desperate", "mostly desperate"); su uso conlleva degradacion notable de calidad.
- No hay resultados de benchmarks ni comparativas publicadas en el repo; cualquier decision de adopcion debe basarse en evaluacion propia.
- Al tratarse de un merge no publicado por el equipo que creo los modelos originales, la trazabilidad de origen de los pesos no esta garantizada.

## Enlaces

- [Hugging Face: mradermacher/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-i1-GGUF](https://huggingface.co/mradermacher/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-i1-GGUF)
- [Modelo base: Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16](https://huggingface.co/Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16)
- [Repositorio de cuantizaciones estaticas (sin imatrix)](https://huggingface.co/mradermacher/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-GGUF)
- [Pagina de resumen del cuantizador](https://hf.tst.eu/model#Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-i1-GGUF)
- [Fichero imatrix para crear cuantizaciones propias](https://huggingface.co/mradermacher/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-i1-GGUF/resolve/main/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16.imatrix.gguf)
- [Guia de uso de GGUF (TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
