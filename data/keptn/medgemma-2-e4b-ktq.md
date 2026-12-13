# keptn/medgemma-2-e4b-ktq

## Resumen

keptn/medgemma-2-e4b-ktq es una cuantizacion del modelo medico multimodal google/medgemma-2-E4B-it, publicada por el usuario keptn bajo la libreria Radiance. El modelo base es un Gemma 4 de 4.000 millones de parametros (variante E4B, instruction-tuned) adaptado al dominio medico, con capacidades declaradas de vision y audio. La cuantizacion emplea el formato KTQ v1 (Kernel-Tuned Quantization) junto con EXL3 v3, orientado especificamente a GPUs AMD RDNA4 con ROCm, e incorpora soporte para decodificacion especulativa mediante los modulos DFlash y MFlash.

La relevancia de esta ficha es doble: por un lado, documenta un caso poco habitual de cuantizacion optimizada para hardware AMD de consumo (RDNA4, es decir, RX 9000 series) en lugar del ecosistema NVIDIA, y por otro, aplica ese pipeline a un modelo sanitario con acceso restringido. El repositorio ocupa 9,4 GB, lo que sugiere pesos de precision mixta orientados a inferencia en VRAM de gama alta de consumo.

No se dispone de informacion publica sobre el pipeline de la tarea, los idiomas soportados ni resultados de evaluacion. La model card del repositorio no ha sido proporcionada, por lo que los detalles tecnicos que siguen se derivan exclusivamente de los metadatos de Hugging Face y de las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 (variante E4B); detalles exactos no disponibles |
| Parametros totales | 4.000 millones (E4B, segun nomenclatura del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | KTQ v1 (Kernel-Tuned Quantization) y EXL3 v3; precision efectiva no disponible |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (acceso restringido, requiere aceptacion en Hugging Face) |
| Formato de pesos | no disponible (libreria Radiance; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base google/medgemma-2-E4B-it pertenece a la familia Gemma 4 en su variante E4B, un transformer de 4.000 millones de parametros con adaptacion al dominio medico y modalidades declaradas de vision y audio (etiquetas `vision` y `audio` en el repositorio). Al tratarse de una variante instruction-tuned (`-it`), se asume un post-entrenamiento con datos de instrucciones y, previsiblemente, ajuste por preferencias, aunque no se dispone de la composicion exacta del dataset ni del numero de tokens de entrenamiento.

La innovacion tecnica de esta ficha no reside en el modelo base sino en el pipeline de cuantizacion: KTQ (Kernel-Tuned Quantization) genera kernels especificos para el hardware objetivo, en este caso GPUs AMD RDNA4 con ROCm, y se combina con EXL3 v3, un esquema de cuantizacion de pesos de la familia ExLlamaV3. Adicionalmente, el repositorio incorpora DFlash y MFlash, mecanismos de decodificacion especulativa que aceleran la generacion mediante borradores y verificacion en bloque. No se dispone de informacion sobre la calibracion, el dataset de calibracion ni la perdida de calidad respecto al modelo original.

## Capacidades

- Generacion de texto y razonamiento en dominio medico, heredadas del modelo base MedGemma 2.
- Procesamiento de imagenes medicas (vision): la etiqueta `vision` indica soporte de entrada multimodal, presumiblemente para radiologia y otras modalidades de imagen clinica.
- Procesamiento de audio: la etiqueta `audio` sugiere entrada de audio, posiblemente para dictado clinico o transcripcion.
- Instrucciones conversacionales multi-turno (variante `-it`).
- Decodificacion especulativa integrada (DFlash, MFlash) para reducir latencia en inferencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Triaje radiologico asistido: el modelo puede recibir una imagen de radiografia junto con texto clinico y generar un borrador de hallazgos, gracias a su modalidad de vision y a su ajuste en dominio medico. Requiere validacion por radiologo en todos los casos.
- Documentacion clinica por dictado: la entrada de audio permitiria transcribir y estructurar notas de consulta, reduciendo el tiempo de tecleo del facultativo. La cuantizacion acelera la inferencia en hardware AMD de consumo, lo que facilita prototipos en estaciones de trabajo locales.
- Asistente de historia clinica electronica: integracion como generador de resumenes de episodios y respuestas a preguntas sobre el registro del paciente, aprovechando el ajuste instruccional y el contexto conversacional multi-turno.
- Educacion medica y simulacion de casos: generacion de explicaciones y preguntas de razonamiento clinico a partir de imagenes y texto, util para plataformas de formacion con despliegue local por motivos de privacidad.
- Investigacion con datos sensibles en local: al poder ejecutarse en GPUs RDNA4 con ROCm, permite experimentar con datos clinicos sin enviarlos a la nube, siempre que se cumplan los requisitos de la licencia.
- Aceleracion de pipelines de inferencia en clústeres AMD: el soporte de decodificacion especulativa (DFlash, MFlash) y los kernels KTQ permiten desplegar el modelo en infraestructura ROCm con menor latencia que una cuantizacion generica, por ejemplo en servicios de segunda opinion diagnostica.
- Prototipado de asistentes multimodales de bajo coste: el tamano de 4B y la cuantizacion permiten iterar rapidamente en una sola GPU de consumo de la familia RX 9000, ideal para pruebas de concepto antes de escalar al modelo sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 9,4 GB, por lo que se necesita al menos ese margen mas el espacio de cache KV; una estimacion conservadora es de 12 a 16 GB de VRAM para inferencia con contexto moderado, aunque la cifra exacta no esta confirmada.
- GPU objetivo: AMD RDNA4 (Radeon RX 9000 series) con ROCm, segun las etiquetas `rdna4` y `rocm`. Los kernels KTQ estan afinados para esta arquitectura.
- Compatibilidad con NVIDIA: no declarada; al ser kernels especificos de RDNA4, es probable que no funcionen en CUDA sin reconversion.
- Cabe en GPU de consumo: si, en tarjetas RDNA4 con 16 GB o mas de VRAM, sujeto a verificacion practica.
- Opciones de despliegue: libreria Radiance (declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible. El formato EXL3 sugiere soporte en el ecosistema ExLlamaV3, pero no esta confirmado para esta publicacion.
- Latencia y throughput: no disponibles; la decodificacion especulativa deberia reducirlos respecto a una generacion autoregresiva estandar, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keptn/medgemma-2-e4b-ktq | 4B | no disponible | texto, vision, audio | health-ai-developer-foundations (gated) | Hugging Face, acceso restringido |
| google/medgemma-2-E4B-it (base) | 4B | no disponible | texto, vision, audio | health-ai-developer-foundations (gated) | Hugging Face, acceso restringido |
| Modelos medicos abiertos de ~4B (p. ej. variantes de MedGemma 1) | ~4B | no disponible | texto, vision | variable | Hugging Face |

La comparativa se limita al modelo base y a la familia MedGemma porque no se dispone de datos de rendimiento de alternativas concretas en la informacion proporcionada. La diferencia principal frente al base es el formato cuantizado y el soporte de decodificacion especulativa en AMD RDNA4.

## Limitaciones y advertencias

- Modelo de uso clinico: no debe emplearse como dispositivo medico ni para decision diagnostica autonoma sin validacion regulatoria y supervision profesional.
- Acceso restringido: la descarga exige aceptar las condiciones de la licencia health-ai-developer-foundations en Hugging Face; el uso comercial esta sujeto a dichos terminos y no se detalla aqui su alcance.
- Cuantizacion con perdida: KTQ y EXL3 introducen degradacion respecto al modelo original; no se han publicado evaluaciones de la magnitud de esa perdida en tareas medicas.
- Hardware limitado: los kernels estan afinados para AMD RDNA4 con ROCm; en otras GPUs el rendimiento o la compatibilidad pueden verse comprometidos.
- Sesgos: no documentados en la informacion disponible; los modelos medicos suelen heredar sesgos de los datos de entrenamiento clinico (demograficos, de equipamiento y de idioma).
- Riesgo de alucinacion: alto en dominio sanitario, especialmente en la generacion de hallazgos o recomendaciones no respaldados por la imagen o el texto de entrada.
- Idiomas y contexto: no declarados; no se puede garantizar un rendimiento adecuado en castellano ni en conversaciones de contexto largo.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia; no hay evidencia de uso en produccion ni de validacion independiente.
- Trazabilidad: la model card no esta disponible en la informacion proporcionada, por lo que no se puede verificar el proceso de cuantizacion ni las metricas de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/medgemma-2-e4b-ktq
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a esta publicacion.
