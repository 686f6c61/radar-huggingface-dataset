# mradermacher/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-i1-GGUF

## Resumen

EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated, publicada por el usuario mradermacher. El modelo base es un merge de la familia Qwen3.5 de 4.326 millones de parametros, al que se le han aplicado tecnicas de abliteration (eliminacion de direcciones de rechazo) y biproyeccion con preservacion de normas. La cuantizacion emplea el metodo i1 (imatrix) de mradermacher, que genera archivos optimizados para inferencia local con llama.cpp y derivados.

El modelo se presenta como multimodal (vision) y orientado al razonamiento, con soporte declarado para ingles y chino. Su relevancia practica reside en que ofrece todas estas capacidades en un paquete de aproximadamente 4.300 millones de parametros que puede ejecutarse en GPUs de consumo mediante cuantizaciones de 2 a 4 bits, con tamanos de archivo que van desde 1,7 GB hasta 3,0 GB en las variantes listadas. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos.

Al tratarse de un modelo derivado (merge + abliteration + cuantizacion), conviene tratarlo como un artefacto experimental mas que como un modelo de referencia. No se han publicado resultados de benchmarks ni detalles completos del proceso de entrenamiento en la informacion disponible, por lo que su evaluacion debe hacerse de forma empirica en el caso de uso concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), multimodal con vision |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_M, IQ3_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_0, IQ4_XS, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un merge de la familia Qwen3.5, una arquitectura transformer de 4.326 millones de parametros con capacidad multimodal (vision). Sobre esa base se han aplicado dos transformaciones declaradas en las etiquetas: abliteration, que elimina direcciones de activacion asociadas a rechazos, y biproyeccion con preservacion de normas (norm-preserving), una tecnica de edicion de pesos que busca mantener la coherencia de las representaciones internas tras la modificacion. El resultado es un modelo "hybrid" que combina las capacidades del modelo original con un comportamiento menos restrictivo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se detalla el proceso exacto de merge ni los pesos relativos de los modelos combinados. La cuantizacion i1 de mradermacher utiliza ficheros imatrix para calibrar la cuantizacion, lo que en la practica suele mejorar la calidad respecto a cuantizaciones estaticas del mismo tamano. Los archivos mmproj (proyector multimodal) se distribuyen en el repositorio estatico asociado, no en este repositorio i1.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-paso, con etiquetas think para modos de pensamiento extendido (segun las etiquetas del modelo base).
- Procesamiento de imagenes (vision), con soporte de proyector multimodal en el repositorio estatico.
- Capacidades de codigo y matematicas heredadas de la familia Qwen3.5 (no verificadas con benchmarks).
- Comportamiento "abliterated": menor tendencia a rechazar peticiones, lo que puede ser util para investigacion sobre alineamiento y para casos de uso creativos.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema transformers/GGUF.
- No se confirma soporte de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Inferencia local en equipos de consumo: con cuantizaciones i1-Q4_K_M (3,0 GB) o i1-IQ4_XS (2,8 GB) el modelo cabe en GPUs con 6-8 GB de VRAM, lo que permite desplegar un asistente conversacional multimodal en un portatil con GPU dedicada.
- Prototipado rapido de aplicaciones de vision-lenguaje: cargando el mmproj del repositorio estatico junto con el GGUF, se pueden construir demos de descripcion de imagenes o extraccion de informacion de capturas sin depender de APIs externas.
- Investigacion sobre alineamiento y seguridad: la variante abliterated permite estudiar como cambia el comportamiento del modelo al eliminar direcciones de rechazo, comparandolo con el modelo base sin modificar.
- Generacion de texto en ingles y chino para aplicaciones de traduccion o redaccion bilingue en entornos con recursos limitados.
- Experimentos de razonamiento con modo think: util para comparar la calidad de cadenas de razonamiento en un modelo de 4B frente a alternativas mayores, con coste de computo muy bajo.
- Educacion y experimentacion offline: al ejecutarse con llama.cpp u Ollama, el modelo puede desplegarse en entornos sin conexion a internet, como aulas o laboratorios con hardware modesto.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece una matriz completa de cuantizaciones i1 (de IQ1 a Q6_K), lo que permite medir el impacto de la compresion en la calidad para un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB para cuantizaciones de 2-4 bits (IQ2_XXS a Q4_K_M), 4-5 GB para Q5_K_M y Q6_K, mas el espacio del contexto y del proyector multimodal.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para las cuantizaciones de 4 bits; RTX 3060, RTX 4060, RTX 4070 o superiores son adecuadas. Para las cuantizaciones de mayor calidad (Q6_K) se recomienda 8 GB o mas.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas graficas modernas con 6-8 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para vision es necesario cargar el archivo mmproj del repositorio estatico.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-i1-GGUF | 4.326 M | no disponible | Apache 2.0 | GGUF en HF |
| Qwen3.5-4B (modelo base de la familia) | ~4.000 M | no disponible | no disponible | HF |
| mradermacher/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-GGUF (cuantizaciones estaticas) | 4.326 M | no disponible | Apache 2.0 | GGUF en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado y experimental: combina merge, abliteration y cuantizacion, por lo que su comportamiento puede diferir del modelo base de formas no documentadas.
- La abliteration elimina mecanismos de rechazo, lo que puede producir contenido inapropiado o no filtrado; no se recomienda su despliegue directo en aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: como todo modelo de 4B, la precision factografica es limitada y puede inventar datos, especialmente en tareas de razonamiento complejo.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- No se dispone de informacion sobre la longitud de contexto real soportada ni sobre el impacto de la cuantizacion en tareas multimodales.
- Las cuantizaciones de 1 y 2 bits (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- La licencia Apache 2.0 del artefacto no garantiza que el modelo base o los datos de entrenamiento subyacentes no tengan restricciones adicionales; conviene verificar la licencia del modelo base EEU/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated antes de un uso comercial.
- No hay resultados de benchmarks publicados que permitan validar las capacidades declaradas.

## Enlaces

- Repositorio Hugging Face (i1-GGUF): https://huggingface.co/mradermacher/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-GGUF
- Modelo base: https://huggingface.co/EEU/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated
- Pagina de descargas del autor: https://hf.tst.eu/model#EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
