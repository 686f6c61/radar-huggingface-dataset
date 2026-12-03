# mradermacher/OFL-26B-Uncensored-GGUF

## Resumen

OFL-26B-Uncensored-GGUF es la distribucion en formato GGUF del modelo OpenferenceLabs/OFL-26B-Uncensored, publicada por el usuario mradermacher, especializado en la cuantizacion de modelos para inferencia local. El modelo original es un transformer con arquitectura de tipo "looped" (inkling2_loop) y mezcla de expertos (MoE), con 26.070.385.152 parametros totales y orientado a conversacion en ingles con un perfil de rechazo reducido ("uncensored" / "reduced-refusal"). La licencia declarada es Apache 2.0.

El repositorio incluye un conjunto amplio de cuantizaciones estaticas GGUF (desde Q2_K hasta Q8_0, ademas de IQ4_XS) y suplementos multimodales mmproj en Q8_0 y f16, lo que sugiere capacidades de vision en el modelo base. La model card del cuantizador no aporta informacion sobre contexto, datos de entrenamiento ni benchmarks; se limita a describir los ficheros generados y a remitir a la model card del modelo original.

Su relevancia practica reside en que permite ejecutar un modelo de 26B parametros en hardware de consumo mediante cuantizacion, con opciones que van de los 11 GB (Q2_K) a los 27,9 GB (Q8_0), y con variantes recomendadas por el autor (Q4_K_S y Q4_K_M) para un equilibrio entre velocidad y calidad. Al tratarse de una variante "uncensored", conviene evaluar con cuidado su comportamiento en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con lazos (looped-transformer) y mezcla de expertos (MoE), segun etiquetas del autor (inkling2_loop, moe) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 190,5 GB |
| Cuantizaciones con imatrix | disponibles en mradermacher/OFL-26B-Uncensored-i1-GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base emplea una arquitectura de transformer con lazos (looped-transformer), identificada por la etiqueta inkling2_loop, combinada con mezcla de expertos (MoE). Las etiquetas nvfp4, mxfp8 y lora sugieren el uso de formatos de precision reducida y de adaptadores LoRA en el proceso de entrenamiento o ajuste, aunque la model card del cuantizador no detalla la composicion del dataset, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica el numero de parametros activos por token, dato habitual en arquitecturas MoE.

El autor del modelo original lo describe como "uncensored" y "reduced-refusal", lo que implica un ajuste orientado a reducir los rechazos en conversacion. No se dispone de informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la documentacion consultada.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Perfil de rechazo reducido ("reduced-refusal"), orientado a respuestas menos restrictivas.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de vision en el modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo "thinking" explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un modelo de 26B en hardware de consumo: con la cuantizacion Q4_K_M (17,6 GB) puede ejecutarse en una GPU con 24 GB de VRAM, como una RTX 4090, usando llama.cpp u Ollama para prototipado y experimentacion.
- Investigacion sobre alineacion y rechazo: el perfil "uncensored" permite estudiar el comportamiento del modelo ante solicitudes que otros modelos rechazan, util en entornos controlados de evaluacion de seguridad.
- Generacion de texto conversacional en ingles: adecuado para asistentes de chat o generacion de contenido donde se prioriza la fluidez sobre las restricciones de contenido.
- Procesamiento de imagenes con el modelo multimodal: los ficheros mmproj permiten tareas de descripcion de imagenes o respuesta a preguntas visuales en ingles, siempre que se use el runtime compatible con mmproj.
- Experimentacion con arquitecturas MoE y looped-transformer: util para investigadores que quieran estudiar el comportamiento de este tipo de arquitecturas en inferencia cuantizada.
- Entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integracion en productos comerciales, previa revision del comportamiento del modelo.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un rango amplio de cuantizaciones (de Q2_K a Q8_0) para medir el impacto de la cuantizacion en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas un margen para el contexto. Q2_K ronda los 11 GB; Q4_K_M, 17,6 GB; Q8_0, 27,9 GB.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o A100/H100 para mayor contexto y throughput; para Q8_0, se requiere una GPU de 32 GB o superior, o bien dividir el modelo entre varias GPU.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB con cuantizaciones Q3_K_M a Q4_K_M; las cuantizaciones Q5 y superiores requieren 20 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y otros runtimes compatibles con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI, aunque la model card no lo confirma.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Modelo entrenado unicamente en ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Perfil "uncensored" y "reduced-refusal": puede generar contenido inapropiado, ofensivo o inseguro; requiere filtros y supervision en produccion.
- Riesgo de alucinacion: no se dispone de datos de evaluacion que permitan cuantificarlo.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin verificar la configuracion del modelo base.
- La model card del cuantizador no documenta el entrenamiento, los datos ni las capacidades reales; la informacion tecnica es escasa.
- Aunque la licencia es Apache 2.0, conviene revisar la model card del modelo base para confirmar terminos y restricciones adicionales.
- El modelo base puede requerir un runtime especifico para las capacidades multimodales (mmproj); verificar compatibilidad antes de desplegar.
- El tamano del repositorio (190,5 GB) implica descargas largas; conviene seleccionar solo la cuantizacion necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OFL-26B-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenferenceLabs/OFL-26B-Uncensored
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/OFL-26B-Uncensored-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#OFL-26B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
