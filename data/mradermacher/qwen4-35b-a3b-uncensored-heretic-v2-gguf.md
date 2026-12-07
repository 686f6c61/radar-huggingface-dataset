# mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF es una cuantizacion estatica en formato GGUF del modelo OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2, publicada por el usuario mradermacher. Se trata de una variante "abliterated" o "decensored" de un modelo Qwen4 con arquitectura MoE (mezcla de expertos), en la que se han eliminado o atenuado los mecanismos de rechazo y alineacion de seguridad del modelo original. El repositorio contiene unicamente pesos cuantizados, no el modelo base en precision completa.

El modelo base declara 56.376.690.560 parametros totales segun los safetensors del modelo original, aunque el nombre comercial indica "35B-A3B", lo que sugiere 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token en la arquitectura MoE. Esta discrepancia entre el nombre y el recuento real de parametros debe tenerse en cuenta al planificar el despliegue. La licencia declarada es Apache 2.0 y los idiomas soportados son ingles y japones.

La relevancia de esta ficha radica en que documenta un caso tipico de cuantizacion comunitaria de un modelo derivado: pesos GGUF listos para usar con llama.cpp y ecosistema compatible, con implicaciones de seguridad y licencia que conviene evaluar antes de un uso en produccion. El repositorio no incluye model card tecnica detallada del modelo base, por lo que muchos datos de arquitectura y entrenamiento no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun tags del repositorio |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); el nombre indica 35B totales |
| Parametros activos | aproximadamente 3B (segun el sufijo A3B del nombre); no confirmado en model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 (segun tags del repositorio); mmproj en Q8_0 y f16 |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); mmproj para componente multimodal |
| Tamano del repo | 36,7 GB |
| Modelo base | OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2 |
| Cuantizador | mradermacher |
| Fecha de creacion | 2026-12-07 |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base emplea una arquitectura MoE (mezcla de expertos), tal como reflejan los tags `moe` y el sufijo `A3B` del nombre, que en la convencion habitual de Qwen indica parametros activos por token. No se dispone de detalles sobre el numero de expertos, la estrategia de enrutamiento, la longitud de contexto nativa ni la composicion del dataset de entrenamiento en la informacion proporcionada.

Los tags `heretic`, `uncensored`, `decensored` y `abliterated` indican que el modelo base ha sido sometido a un proceso de "abliteration" o eliminacion de direcciones de rechazo en el espacio de activaciones, orientado a reducir las negativas del modelo ante peticiones que el modelo original rechazaria. No se documenta en la informacion disponible el metodo exacto, el numero de tokens de entrenamiento, ni si hubo fases de RLHF o DPO posteriores. La cuantizacion realizada por mradermacher es estatica (no se ofrecen cuantizaciones con imatrix o ponderadas en el momento de la publicacion).

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Razonamiento multi-turno y conversacion (tag `conversational`).
- Capacidades multimodales: el repositorio incluye ficheros `mmproj` (Q8_0 y f16), lo que sugiere soporte de entrada de imagen en el modelo base.
- Comportamiento "uncensored": menor tasa de rechazo ante peticiones que el modelo original bloquearia.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas con el modelo original en tareas controladas, util para equipos que investigan mecanismos de rechazo.
- Generacion creativa sin restricciones tematicas: escritura de ficcion, guiones o narrativa que aborde temas que los modelos alineados suelen declinar, en entornos editoriales controlados.
- Procesamiento de texto en japones e ingles: tareas de resumen, traduccion o analisis de documentos en ambos idiomas gracias al soporte declarado.
- Despliegue local con llama.cpp u Ollama: al estar en GGUF, puede ejecutarse en estaciones de trabajo sin GPU de数据中心, usando cuantizaciones Q4_K_S (35,3 GB) o inferiores.
- Analisis de contenido multimodal: con los ficheros mmproj, puede emplearse para describir o analizar imagenes en pipelines de investigacion.
- Prototipado de asistentes conversacionales de dominio especifico: la ventana de contexto y el comportamiento sin filtros permiten experimentar con personajes o asistentes tematicos sin las negativas habituales del modelo base.
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion de calidad entre Q2_K, Q4_K_M y Q8_0 en un MoE de este tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 35,3 GB para Q4_K_S; el repo completo ocupa 36,7 GB, por lo que Q8_0 y f16 requeriran bastante mas.
- GPU recomendadas: A100 80 GB o H100 para cuantizaciones altas y contexto largo; RTX 4090 (24 GB) no es suficiente para Q4_K_S completo sin offloading a RAM.
- Cabe en consumer GPU: solo con cuantizaciones muy bajas (Q2_K, Q3_K_S) y offloading parcial; en RTX 3090/4090 requerira dividir pesos entre VRAM y RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (koboldcpp, text-generation-webui). Para el componente multimodal se requiere llama.cpp con soporte mmproj.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen fuertemente del hardware y del grado de offloading.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF (este) | ~56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantizacion estatica de un derivado abliterated |
| Modelo base OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2 | ~56,4B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Version sin cuantizar, con alineacion reducida |
| Qwen4-35B-A3B original (referencia de familia) | ~35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo alineado de referencia; datos concretos no disponibles |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo "uncensored" o "abliterated", puede generar contenido inapropiado, ofensivo o danino; no es adecuado para aplicaciones de cara al publico sin filtros externos.
- Riesgo elevado de alucinacion y de respuestas no verificadas, especialmente en dominios especializados.
- La discrepancia entre el nombre (35B) y el recuento real de parametros (56,4B) puede provocar errores en la planificacion de recursos.
- Solo se declaran ingles y japones; el rendimiento en castellano no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el autor del derivado no ofrece garantias sobre el cumplimiento legal del contenido generado ni sobre la cadena de derivacion.
- No se documentan datos de entrenamiento, por lo que no puede evaluarse la presencia de sesgos especificos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que limita la validacion comunitaria.
- No se ofrecen cuantizaciones con imatrix, que suelen preservar mejor la calidad en modelos MoE.
- La fecha de creacion (2026-12-07) y la existencia de un "Qwen4" deben tratarse con cautela: verificar la procedencia del modelo base antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
