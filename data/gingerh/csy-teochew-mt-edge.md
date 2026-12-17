# GingerH/CSY-Teochew-MT-Edge

## Resumen

CSY-Teochew-MT-Edge es un modelo de traduccion automatica neuronal especializado en la variante teochew (tambien conocida como chaoshanese o swatow) del chino min-nan, distribuido en formato ONNX para ejecucion en dispositivos edge y entornos offline. Lo desarrolla el usuario GingerH y se publica bajo la licencia CC-BY-NC-4.0, lo que restringe el uso comercial. El pipeline declarado en Hugging Face es `translation` y la libreria asociada es `onnxruntime`.

El modelo esta construido sobre la arquitectura Qwen3, segun las etiquetas del repositorio, y se orienta a la traduccion entre mandarin y teochew. Su propuesta de valor es cubrir un par de idiomas de bajos recursos (el teochew, una variedad min-nan con millones de hablantes pero escasa cobertura en sistemas de traduccion comerciales) con un artefacto ligero que puede desplegarse sin conexion y sin GPU dedicada.

La relevancia actual reside en la combinacion de tres factores: un modelo base moderno (Qwen3), un formato de despliegue optimizado para edge (ONNX) y un dominio linguistico poco atendido. El repositorio no presenta descargas ni likes en el momento de la consulta, por lo que se trata de una publicacion reciente y sin validacion comunitaria extensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, segun etiquetas del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX; cuantizacion concreta no especificada) |
| Idiomas soportados | teochew (chaoshanese/swatow, min-nan) y mandarin (segun etiquetas) |
| Licencia | CC-BY-NC-4.0 (uso no comercial) |
| Formato de pesos | ONNX (libreria onnxruntime) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3, una familia de transformers decoder-only con atencion causal estandar y soporte de modos de razonamiento en algunas de sus variantes. No se dispone de informacion sobre el tamano concreto del checkpoint utilizado como base, ni sobre si se trata de un ajuste fino completo, un LoRA fusionado o una destilacion hacia un modelo menor.

Tampoco se han publicado datos sobre el corpus de entrenamiento: numero de tokens, composicion del dataset, proporciones mandarin-teochew, ni si se emplearon tecnicas de alineacion como RLHF o DPO. La unica innovacion tecnica observable es la eleccion del formato ONNX con `onnxruntime` como runtime, lo que sugiere un objetivo de despliegue en CPU, movil o dispositivos empotrados con requisitos de memoria reducidos. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones.

## Capacidades

- Traduccion automatica entre mandarin y teochew (chaoshanese/swatow), segun el pipeline declarado.
- Ejecucion offline y en dispositivos edge gracias al formato ONNX y al runtime `onnxruntime`.
- Procesamiento de texto en variedades min-nan, un dominio de bajos recursos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues adicionales: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Traduccion de documentacion administrativa o sanitaria para comunidades teochew: el modelo puede desplegarse en equipos sin conexion para traducir avisos y formularios entre mandarin y teochew, util en zonas con conectividad limitada.
- Subtitulado y transcripcion asistida de contenido audiovisual en teochew: integrado en un pipeline local, permite generar subtitulos en mandarin para videos en teochew sin depender de servicios en la nube.
- Herramientas educativas para preservacion linguistica: escuelas y asociaciones culturales pueden usar el modelo en aplicaciones de escritorio para ensenar teochew a hablantes de mandarin, aprovechando su ejecucion offline.
- Atencion al ciudadano en kioscos o terminales empotrados: al ser un modelo ONNX ligero, puede incrustarse en terminales de autoservicio que traduzcan consultas en teochew a mandarin para el personal.
- Investigacion linguistica comparada: investigadores pueden usar el modelo para generar traducciones de referencia y estudiar variacion dialectal entre teochew y mandarin, siempre que el uso sea no comercial por la licencia.
- Traduccion de contenido cultural y literario en min-nan: editoriales o archivos pueden traducir textos historicos en teochew a mandarin en entornos aislados, sin enviar material sensible a terceros.
- Prototipado de aplicaciones de traduccion movil: desarrolladores pueden empaquetar el ONNX en apps Android o iOS para pruebas de concepto de traduccion teochew-mandarin sin coste de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX orientado a edge, es probable que pueda ejecutarse en CPU, pero no se especifica el tamano del checkpoint.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el formato ONNX permite ejecucion en CPU y potencialmente en GPUs de gama baja mediante `onnxruntime`, pero no hay datos confirmados.
- Opciones de despliegue: `onnxruntime` (declarado); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| CSY-Teochew-MT-Edge | no disponible | no disponible | teochew, mandarin | CC-BY-NC-4.0 | ONNX |
| Qwen3 (base) | no disponible | no disponible | multilingue | segun variante | safetensors / GGUF |
| Modelos NLLB de Meta | hasta 54B (variantes) | 512 tokens aprox. | 200 idiomas (sin teochew especifico) | CC-BY-NC-4.0 | safetensors |
| Modelos de traduccion genericos (p. ej. Helsinki-NLP) | variable | 512 tokens aprox. | pares especificos | variable | safetensors |

La comparativa es limitada porque no se dispone de datos de parametros ni de rendimiento del modelo. Frente a NLLB, la ventaja de CSY-Teochew-MT-Edge es su especializacion en teochew y su formato ONNX para edge; su desventaja es la ausencia de benchmarks publicados y una licencia no comercial.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa del autor.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de traduccion (BLEU, chrF, COMET) frente a alternativas.
- Sin informacion sobre sesgos: se desconoce el comportamiento del modelo ante variantes dialectales del teochew o ante texto informal.
- Riesgo de alucinacion en traduccion: como cualquier modelo generativo, puede producir traducciones fluidas pero incorrectas, especialmente en dominios especializados.
- Contexto y tamano desconocidos: no se puede estimar la longitud maxima de entrada ni los requisitos de memoria con precision.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Documentacion escasa: no hay model card detallada, lo que dificulta evaluar el proceso de entrenamiento y la procedencia de los datos.
- Uso en produccion: no recomendado sin una evaluacion previa con datos propios y sin aclarar la situacion legal de la licencia para el caso de uso previsto.

## Enlaces

- Hugging Face: https://huggingface.co/GingerH/CSY-Teochew-MT-Edge
