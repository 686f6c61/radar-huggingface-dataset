# hx168/llm

## Resumen

`hx168/llm` es un repositorio espejo (mirror) de modelos de lenguaje en formato GGUF orientados a tareas de subtitulado: segmentacion de frases (split), traduccion y correccion (proofread). Lo publica el autor hx168 bajo licencia Apache 2.0 y esta pensado para integrarse con la herramienta SrtGUI, un cliente de subtitulos que consume modelos locales a traves de llama.cpp. No es un modelo entrenado por el autor, sino una recopilacion de pesos GGUF organizados por tramos de VRAM (4g, 8g, 12g, 16g y 24g) para que el usuario elija el que cabe en su GPU.

El repositorio declara 26.895.998.464 parametros (unos 26,9 mil millones) segun los metadatos de safetensors, aunque el contenido real son ficheros GGUF cuantizados y el tamano del repo alcanza 158,6 GB, lo que sugiere la presencia de multiples variantes y cuantizaciones en lugar de un unico modelo. La model card es extremadamente escasa: apenas describe la finalidad (subtitulos) y el esquema de organizacion por VRAM, sin detallar arquitectura base, datos de entrenamiento ni benchmarks.

Su relevancia es practica y acotada: sirve como catalogo de modelos listos para usar en un flujo de postproduccion de subtitulos sin conexion, con alias derivados del nombre del fichero y soporte de endpoints compatibles. Para evaluacion generalista de capacidades (razonamiento, codigo, matemáticas) no aporta informacion suficiente, por lo que esta ficha se limita a lo declarado y marca como no disponible todo lo que la model card no especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pesos GGUF; arquitectura base no declarada) |
| Parametros totales | 26.895.998.464 (26,9 mil millones, segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en tramos de VRAM 4g / 8g / 12g / 16g / 24g (niveles concretos no especificados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 158,6 GB; incluye metadatos safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base. El repositorio contiene pesos en formato GGUF, lo que implica que los modelos originales han sido convertidos y cuantizados para inferencia con llama.cpp. Los tags incluyen `imatrix`, lo que indica que al menos algunas cuantizaciones se han generado con matrices de importancia (importance matrix) para preservar calidad en bits bajos, una tecnica habitual en el ecosistema llama.cpp.

No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo ajuste por RLHF o DPO. Tampoco se detalla que modelos originales se han espejado: el autor solo indica que son LLM locales para segmentacion, traduccion y correccion de subtitulos, organizados por huella de VRAM y con alias igual al nombre del fichero. Cualquier afirmacion sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, MoE) seria especulativa y no se incluye.

## Capacidades

- Generacion de texto orientada a tareas de subtitulado: segmentacion de frases (split), traduccion y correccion (proofread).
- Conversacion multi-turno: el tag `conversational` sugiere soporte de dialogos, aunque no se detalla el formato de plantilla.
- Compatibilidad con endpoints (`endpoints_compatible`): pensado para servirse mediante APIs compatibles con el ecosistema de inferencia local.
- Integracion con SrtGUI: los alias y tramos de VRAM estan disenados para que la herramienta seleccione el modelo adecuado automaticamente.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Tool calling, agentes, vision, audio o modo de razonamiento: no disponibles.

## Casos de uso

- Segmentacion de subtitulos (split): el modelo divide lineas largas en fragmentos legibles respetando pausas y sintaxis, adecuado porque el repositorio esta organizado precisamente para esta tarea dentro de SrtGUI.
- Traduccion de subtitulos: se puede usar para traducir pistas SRT entre idiomas manteniendo la sincronizacion temporal, aprovechando que los pesos estan cuantizados para ejecucion local sin conexion.
- Correccion y proofreading de subtitulos: revisa ortografia, puntuacion y coherencia de las lineas generadas o traducidas, un paso habitual en flujos de postproduccion.
- Despliegue en equipos con GPU modesta: al existir variantes de 4g y 8g, encaja en portatiles o estaciones con VRAM limitada para tareas de subtitulado en lote.
- Procesamiento por lotes de bibliotecas de video: al ejecutarse con llama.cpp y endpoints compatibles, se puede automatizar la generacion de subtitulos para catalogos completos sin depender de servicios en la nube.
- Entornos con requisitos de privacidad: al ser inferencia local, permite procesar material audiovisual sensible sin enviar audio ni transcripciones a terceros.
- Prototipado de pipelines de subtitulado: sirve como banco de pruebas para comparar cuantizaciones (4g frente a 24g) y medir el equilibrio calidad/VRAM en la propia herramienta SrtGUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el propio repositorio se organiza por tramos de 4 GB, 8 GB, 12 GB, 16 GB y 24 GB, de modo que existe una variante para cada uno de esos perfiles.
- GPU recomendadas: no disponibles de forma explicita; por los tramos declarados, las variantes de 4g y 8g caben en GPU de consumo (gama RTX xx60/xx70), mientras que las de 16g y 24g requieren RTX 4080/4090 o GPU de datacenter (A100, H100) si se busca holgura.
- GPU de consumo: si, al menos las variantes de 4g y 8g; las de 24g encajan en RTX 3090/4090.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por los tags, servidores con endpoints compatibles; Ollama o vLLM no se mencionan explicitamente (vLLM requiere conversion desde GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| hx168/llm | 26,9 mil millones (segun safetensors) | no disponible | GGUF | Apache 2.0 | Mirror para subtitulado (split/traduccion/proofread) |
| Alternativas especializadas en subtitulado | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables dentro de la documentacion proporcionada; la model card no cita alternativas ni resultados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card no identifica el modelo base ni la arquitectura, por lo que no se puede verificar que capacidades generales conserva tras la cuantizacion.
- Ausencia total de benchmarks: no hay evidencia publicada de calidad en traduccion, segmentacion o correccion.
- No se declaran idiomas soportados; el uso en castellano u otros idiomas no esta garantizado por la documentacion.
- El repositorio mezcla multiples variantes y cuantizaciones (158,6 GB), lo que puede complicar la seleccion y el almacenamiento; conviene descargar solo el tramo de VRAM necesario.
- Riesgo de alucinacion y sesgos: no evaluado ni documentado por el autor.
- Aunque la licencia es Apache 2.0, al tratarse de un mirror de pesos de terceros, la licencia de los modelos originales podria imponer condiciones adicionales no reflejadas en la model card; verificar antes de uso comercial.
- El proyecto parece dependiente de la herramienta SrtGUI (alias, lista de modelos retirados `_DELISTED_MODELS`); su mantenimiento futuro no esta garantizado.
- Fechas de creacion y actualizacion del repositorio (2026) no coinciden con el calendario habitual de publicaciones, lo que conviene tener en cuenta al evaluar su vigencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hx168/llm
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repositorios o demos).
