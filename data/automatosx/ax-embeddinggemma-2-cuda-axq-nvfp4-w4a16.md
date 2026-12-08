# AutomatosX/AX-EmbeddingGemma-2-CUDA-AXQ-NVFP4-W4A16

## Resumen

AX-EmbeddingGemma-2-CUDA-AXQ-NVFP4-W4A16 es un empaquetado cuantizado del modelo de embeddings `google/embeddinggemma-2`, publicado por AutomatosX mediante su toolkit AXQuant. El modelo base es un encoder de la familia Gemma orientado a extraccion de caracteristicas (feature-extraction), con 744.371.512 parametros y una salida de embeddings de 768 dimensiones que soporta truncamiento Matryoshka a 512, 256 y 128 dimensiones. Esta version aplica cuantizacion NVFP4 (formato de coma flotante de 4 bits de NVIDIA) con bloques de 16 elementos y escalas de bloque en E4M3 sobre los pesos de atencion de lenguaje y MLP, manteniendo en BF16 las ramas de vision, audio, embeddings, normalizaciones y la proyeccion de 512 a 768.

La relevancia de este checkpoint es fundamentalmente practica: reduce el peso de los pesos de atencion y MLP a 4 bits para despliegue en GPU CUDA con soporte de NVFP4, lo que permite servir un encoder de embeddings con menor huella de memoria en hardware Blackwell o compatible. Sin embargo, el propio autor lo etiqueta explicitamente como "development evidence, not a quality certificate": no es un resultado de retrieval certificado, no declara carga en vLLM ni puntuacion MTEB, y anuncia que sera reconstruido con una version mejorada del toolkit.

Se trata, por tanto, de un artefacto de interes para quien quiera experimentar con cuantizacion NVFP4 W4A16 sobre encoders de embeddings en CUDA, no de un checkpoint recomendado para produccion sin validacion propia. La licencia Apache 2.0 del modelo base facilita su uso comercial, pero la falta de benchmarks y el aviso de reconstruccion obligan a evaluar el modelo en el dominio concreto de cada aplicacion antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia Gemma), modelo de embeddings, con ramas de vision y audio en BF16 |
| Parametros totales | 744.371.512 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 con bloques de 16 y escalas E4M3 en pesos de atencion de lenguaje y MLP; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1.4 GB), compatible con compressed-tensors |
| Dimension de embedding | 768, con truncamiento Matryoshka a 512, 256 y 128 |
| Cuantizacion de activaciones | no (dtype de activacion registrado: BF16) |
| Modelo base | google/embeddinggemma-2 (commit 914f7f89142e33e77833254d9c9b90c3cef7303b) |

## Arquitectura y entrenamiento

El checkpoint deriva de `google/embeddinggemma-2`, un modelo de la familia Gemma reutilizado como encoder de embeddings. La arquitectura es un transformer encoder que produce representaciones densas de 768 dimensiones y admite la tecnica Matryoshka, lo que permite truncar la salida a 512, 256 o 128 dimensiones y renormalizar despues del truncamiento. La model card menciona ramas de vision y audio que permanecen en BF16, ademas de una proyeccion de 512 a 768, lo que sugiere una arquitectura multimodal en el modelo base.

El proceso de cuantizacion lo realiza el toolkit AXQuant de AutomatosX: los pesos de atencion de lenguaje y MLP se convierten a NVFP4 con bloques de 16 elementos y escalas de bloque E4M3, mientras que vision, audio, embeddings, normalizaciones y la proyeccion de 512 a 768 se mantienen en BF16. La configuracion de cuantizacion no incluye cuantizacion de activaciones de entrada; el dtype de activacion registrado es BF16 y el autor advierte explicitamente de no convertir el modelo a float16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones para tareas de recuperacion, similitud semantica, clustering y clasificacion por similitud.
- Truncamiento Matryoshka a 512, 256 y 128 dimensiones, con renormalizacion posterior, para reducir coste de almacenamiento y busqueda vectorial.
- Prefijos de tarea definidos en `config_sentence_transformers.json`, que deben aplicarse segun el caso de uso (consulta, documento, clasificacion, etc.).
- Presencia de ramas de vision y audio en el modelo base, mantenidas en BF16 en esta cuantizacion, aunque la model card no detalla su uso ni su calidad tras el empaquetado.
- Compatibilidad declarada con la libreria `transformers` y con el pipeline `feature-extraction`.
- No se declara soporte de tool calling, function calling, agentes ni modo de razonamiento extendido, lo cual es coherente con un modelo exclusivamente de embeddings.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica en bases de conocimiento internas: el modelo genera embeddings de documentos y consultas de 768 dimensiones que se indexan en una base vectorial; la cuantizacion NVFP4 reduce la memoria de pesos en GPU y permite mantener el indice servido en hardware CUDA con menor coste.
- Motor de recuperacion para RAG: se usa como encoder de consulta y de pasaje en un pipeline de generacion aumentada por recuperacion, aplicando los prefijos de tarea correspondientes y truncando a 512 o 256 dimensiones si el volumen del corpus exige indices mas compactos.
- Deduplicacion y clustering de documentos a gran escala: los embeddings truncados a 128 dimensiones permiten calcular similitudes coseno con bajo coste de almacenamiento y agrupar contenido duplicado o tematicamente proximo.
- Clasificacion de textos por similitud con prototipos: se calculan embeddings de ejemplos etiquetados y se asigna la clase del prototipo mas cercano, una alternativa ligera a entrenar un clasificador supervisado cuando hay pocas etiquetas.
- Filtrado y moderacion de contenido: se comparan embeddings de textos entrantes contra un conjunto de referencia de contenido no deseado para priorizar revision humana, aprovechando la ventana de contexto del encoder para fragmentos largos.
- Evaluacion de la cuantizacion NVFP4 en entornos CUDA: el checkpoint sirve como banco de pruebas para medir la perdida de calidad de retrieval frente al modelo base en BF16 antes de adoptar AXQuant en otros encoders.
- Prototipado de sistemas de recomendacion basados en contenido: se representan items y perfiles de usuario en el mismo espacio de embeddings para recuperar candidatos por similitud semantica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no reclama una puntuacion MTEB ni una carga verificada en vLLM, y califica el paquete como evidencia de desarrollo en lugar de certificado de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1.4 GB; con pesos de atencion y MLP en NVFP4 y el resto en BF16, la huella en GPU deberia situarse en el entorno de 1 a 2 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: hardware NVIDIA con soporte de NVFP4 (arquitectura Blackwell y posteriores); el tag `cuda` y el formato NVFP4 condicionan el despliegue a este ecosistema.
- GPU de consumo: no se confirma compatibilidad con GPU consumer; la viabilidad depende del soporte de NVFP4 en la generacion concreta de GPU y en la version del runtime CUDA.
- Opciones de despliegue: la model card solo declara compatibilidad con `transformers` y el pipeline `feature-extraction`; no se confirma carga en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Advertencia de precision: no convertir el modelo a float16; el dtype de activacion registrado es BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|---|
| AX-EmbeddingGemma-2-CUDA-AXQ-NVFP4-W4A16 | 744.371.512 | no disponible | 768 (Matryoshka 512/256/128) | NVFP4 W4A16 + BF16 | Apache 2.0 | Paquete de desarrollo, sin MTEB |
| google/embeddinggemma-2 (base) | 744.371.512 | no disponible | 768 (Matryoshka 512/256/128) | BF16 | Apache 2.0 | Modelo de referencia |
| Otros encoders de embeddings de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de especificaciones de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- El autor califica el paquete como "development evidence, not a quality certificate": no es un resultado de retrieval certificado.
- Aviso de reconstruccion: el pack sera reconstruido con una version mejorada de AXQuant y reemplazado como nueva revision; los archivos actuales quedan en el historial, por lo que conviene fijar un commit si se depende de ellos.
- No se declara ni se ha verificado la carga en vLLM; la unica integracion confirmada es `transformers` con el pipeline `feature-extraction`.
- No hay puntuacion MTEB ni benchmarks publicados, por lo que la perdida de calidad frente al modelo base en BF16 es desconocida.
- Riesgo de degradacion por cuantizacion: los pesos de atencion y MLP en NVFP4 pueden afectar a la calidad de los embeddings en dominios especificos; es necesario validar en el corpus propio.
- Restriccion de precision: no convertir a float16; usar BF16 como dtype de activacion.
- Dependencia de hardware: NVFP4 requiere GPU NVIDIA con soporte de este formato, lo que limita el despliegue en hardware anterior o en CPU.
- Idiomas soportados no declarados en la informacion disponible.
- Longitud de contexto no declarada en la informacion disponible.
- Sesgos y riesgo de alucinacion: no disponibles para este checkpoint; al ser un modelo de embeddings, el riesgo relevante es la recuperacion de pasajes irrelevantes, no la generacion de texto.
- Uso comercial: la licencia Apache 2.0 del modelo base lo permite, pero la falta de validacion del paquete cuantizado traslada al usuario la responsabilidad de verificar su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-EmbeddingGemma-2-CUDA-AXQ-NVFP4-W4A16
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Toolkit AXQuant (referenciado en la model card, sin URL directa): no disponible
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
