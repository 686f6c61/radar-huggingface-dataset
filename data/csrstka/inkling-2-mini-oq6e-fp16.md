# csrstka/Inkling-2-Mini-oQ6e-fp16

## Resumen

Inkling-2-Mini-oQ6e-fp16 es una cuantizacion mixta del modelo multimodal Inkling-2-Mini, publicada por el usuario csrstka en Hugging Face. El checkpoint conserva el modelo de lenguaje completo (26.388 millones de parametros) y un codificador de vision de 318 millones de parametros, empaquetados en un total de 26.707 millones de parametros logicos con un peso efectivo medio de 5,543 bits por parametro. El resultado ocupa 18,5 GB en disco, lo que lo hace viable en equipos con memoria unificada de gama alta.

La cuantizacion se ha realizado con oQ (oMLX v0.8.3), una herramienta de cuantizacion de precision mixta que asigna distintos formatos numericos a cada tensor segun su sensibilidad. La mayor parte del peso (76,3 %) se almacena en NVFP4 con grupo de 16, mientras que las capas mas delicadas conservan 6 u 8 bits afines, y pequenas porciones permanecen en BF16, FP16 y FP32. El formato de pesos es safetensors y la libreria de inferencia es MLX, el framework de Apple Silicon.

El modelo es relevante para quienes despliegan modelos multimodales de ~26B en hardware Apple (M-series con memoria unificada) y necesitan un equilibrio entre calidad y tamano. No se dispone de informacion publica sobre el modelo base original, su licencia, idiomas ni datos de entrenamiento; esta ficha se limita a lo que el repositorio documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + codificador de vision); detalles internos no disponibles |
| Parametros totales | 26.707 millones logicos (26.388 M en el modelo de lenguaje, 318 M en vision) |
| Parametros activos | no disponible (no se documenta si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 grupo 16, affine 6-bit grupo 64, affine 8-bit grupo 64, BF16, FP16, FP32; media efectiva 5,543 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repositorio | 18,5 GB (17,232 GiB) |
| Descargas | 102 |
| Fecha de creacion | 2026-11-23 |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base mas alla de su naturaleza multimodal: un modelo de lenguaje de 26.388 millones de parametros junto a un modulo de vision de 318 millones. No se especifica si emplea atencion completa, atencion lineal, mezcla de expertos o una combinacion hibrida, ni se detalla la longitud de contexto ni el esquema de atencion. Tampoco hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica documentada es la propia cuantizacion. oQ distribuye el peso en cinco formatos: NVFP4 con grupo de 16 para el 76,3 % de los parametros (4,50 bits efectivos), affine 6-bit con grupo de 64 para el 15,3 % (6,50 bits), affine 8-bit con grupo de 64 para el 5,9 % (8,50 bits), BF16 para el 1,19 % y FP32 para el 1,33 %. Esta asignacion por capas busca preservar la precision en los tensores mas sensibles (normalizaciones, embeddings o proyecciones criticas) mientras comprime agresivamente el resto. El codificador de vision completo se almacena en 1,186 GiB, lo que sugiere que se mantiene en un formato de mayor precision relativa.

## Capacidades

- Generacion de texto y razonamiento: el modelo de lenguaje de 26,4B soporta tareas generativas generales, aunque no se publican evaluaciones que cuantifiquen su calidad.
- Procesamiento de vision: el modulo de 318 M parametros permite entrada de imagenes junto a texto, habilitando tareas de descripcion, respuesta visual a preguntas y comprension de documentos.
- Conversacion multi-turno: al ser un modelo de lenguaje completo, puede mantener dialogos con historial, si bien se desconoce la ventana de contexto efectiva.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas en los metadatos.
- Modo thinking o decodificacion extendida: no disponible en la informacion proporcionada.
- Audio: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta pensado para MLX y ocupa 18,5 GB, por lo que encaja en equipos con 32 GB o mas de memoria unificada. Se usaria para ejecutar un modelo multimodal de ~26B sin conexion a la nube, con la privacidad que ello implica.
- Analisis de documentos con imagenes: gracias al codificador de vision, puede procesar capturas, diagramas o paginas escaneadas y generar descripciones o extraer informacion en texto, integrado en un pipeline local de gestion documental.
- Prototipado de asistentes multimodales: util para equipos que desarrollan asistentes que combinan texto e imagen y necesitan un modelo de referencia ejecutable en un portatil Mac antes de escalar a infraestructura mayor.
- Investigacion sobre cuantizacion: el repositorio sirve como caso de estudio de precision mixta (NVFP4 + affine 6/8-bit + BF16/FP32) para medir el impacto de cada formato en la perplejidad y en tareas downstream.
- Evaluacion comparativa de formatos: al conservar porciones en FP32 y BF16, permite analizar que capas requieren mayor precision y cuales toleran 4 bits, informando futuras recetas de cuantizacion.
- Despliegue en entornos con restricciones de red: al ser un paquete autocontenido de safetensors para MLX, puede distribuirse a estaciones de trabajo aisladas para tareas de generacion y vision sin dependencias externas.
- Educacion y demos: su tamano moderado y su formato MLX lo hacen adecuado para demostraciones en vivo de modelos multimodales en portatiles de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint pesa 17,232 GiB (18,5 GB) en disco; la inferencia en MLX requiere cargar los pesos completos, por lo que se recomienda un minimo de 24 GB de memoria unificada y 32 GB para trabajar con margen de contexto y cache KV.
- GPU recomendadas: Apple Silicon M-series con memoria unificada (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max y superiores). No es compatible de forma nativa con CUDA sin conversion previa a otro formato.
- Cabe en GPU de consumo: si, en equipos Apple con 32 GB o mas de memoria unificada. En GPUs NVIDIA de consumo (RTX 4090 con 24 GB) requeriria conversion del formato MLX y posiblemente cuantizacion adicional para ajustar el margen.
- Opciones de despliegue: MLX (libreria nativa del checkpoint) y mlx-lm para el modelo de lenguaje; para otros runtimes seria necesaria una conversion a GGUF o a formatos compatibles con vLLM/TGI, no documentada en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre el modelo base Inkling-2-Mini ni sobre alternativas directamente comparables en la documentacion proporcionada. La siguiente tabla recoge unicamente los datos del checkpoint frente a categorias genericas, marcando como no disponible lo que no se conoce.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ6e-fp16 | 26,7B (26,4B LM + 0,3B vision) | no disponible | no disponible | safetensors (MLX) | Hugging Face, 102 descargas |
| Alternativa multimodal ~26B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa multimodal ~26B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: al no especificarse la licencia, no puede confirmarse el uso comercial; es imprescindible contactar con el autor o con el propietario del modelo base antes de desplegarlo en produccion.
- Modelo derivado: es una cuantizacion de un modelo original no identificado en el repositorio; los terminos del modelo base podrian imponer restricciones adicionales.
- Precision reducida: el 76,3 % de los pesos esta en NVFP4 (4,50 bits efectivos), lo que puede degradar tareas sensibles a la precision numerica, como matematicas o generacion de codigo, en comparacion con el modelo original.
- Idiomas no declarados: no hay garantia de calidad en castellano ni en otros idiomas; se desconoce el reparto linguistico del entrenamiento.
- Contexto desconocido: sin datos sobre la ventana de contexto, no puede planificarse su uso en tareas de documento largo sin pruebas previas.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones ni evaluaciones de fidelidad.
- Sesgos: no se publica informacion sobre sesgos demograficos, culturales o linguisticos del modelo base.
- Dependencia de MLX: el formato esta atado al ecosistema Apple; migrar a CUDA o a servidores x86 exige conversion y validacion adicionales.
- Repositorio de baja traccion: 102 descargas y 0 likes en la fecha de consulta, sin senales de validacion por parte de la comunidad.
- Fecha de creacion futura respecto a la consulta: el repositorio figura creado el 2026-11-23, lo que conviene verificar antes de tratarlo como referencia estable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/csrstka/Inkling-2-Mini-oQ6e-fp16
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
