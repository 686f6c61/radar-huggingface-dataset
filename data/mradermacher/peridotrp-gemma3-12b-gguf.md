# mradermacher/PeridotRP-Gemma3-12B-GGUF

## Resumen

PeridotRP-Gemma3-12B-GGUF es una cuantizacion estatica en formato GGUF del modelo hardlyworking/PeridotRP-Gemma3-12B, un fine-tune de la familia Gemma 3 de Google orientado a roleplay y generacion creativa. El trabajo de cuantizacion lo realiza mradermacher, un conocido publicador de cuantizaciones GGUF para llama.cpp y derivados, que distribuye los pesos en varios niveles de precision junto con los ficheros mmproj necesarios para el procesamiento multimodal.

El modelo base se presenta como un fine-tune de 12B parametros sobre Gemma 3, aunque la model card del repositorio GGUF no detalla el proceso de entrenamiento ni el dataset utilizado. La informacion disponible es escasa: se trata de una publicacion de cuantizaciones, no de la model card original del fine-tune, por lo que muchos datos tecnicos (licencia, composicion del entrenamiento, benchmarks) no estan disponibles en esta ficha.

La relevancia de este repositorio es practica: permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama o LM Studio, con cuantizaciones que van desde las de mayor calidad hasta las mas comprimidas, e incluye los ficheros mmproj para conservar la capacidad de vision del modelo original. El numero de descargas es muy bajo (8) y no cuenta con likes, lo que sugiere una adopcion todavia muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 3, segun el nombre del modelo base) |
| Parametros totales | 421.290.864 (dato de safetensors del repo; no coherente con el nombre "12B", ver limitaciones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mmproj-Q8_0, mmproj-f16 (multi-modal); el resto de cuantizaciones no se detalla en la model card |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Modelo base | hardlyworking/PeridotRP-Gemma3-12B |
| Tamano del repo | 1,4 GB |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Gemma 3, la familia de modelos abiertos de Google basada en transformer decoder-only con atencion por ventanas deslizantes y soporte multimodal nativo. El nombre del repositorio indica una variante de 12B parametros, aunque el dato de safetensors del repositorio GGUF (421 millones de parametros) no es coherente con esa cifra y probablemente corresponde a un unico tensor o a una lectura parcial del repositorio, no al total del modelo.

No se dispone de informacion sobre el dataset de entrenamiento del fine-tune, el numero de tokens utilizados, ni si se aplicaron tecnicas de RLHF o DPO. El autor de la cuantizacion indica que no pudo generar cuantizaciones con imatrix porque el proceso fallo con el tensor `output_norm.weight` ("failed to quantize: tensor 'output_norm.weight' has invalid data"), por lo que solo se ofrecen cuantizaciones estaticas. Esta es una limitacion tecnica relevante: las cuantizaciones IQ (imatrix) suelen ofrecer mejor calidad por tamano que las estaticas equivalentes.

## Capacidades

- Generacion de texto y roleplay: el modelo esta orientado a conversacion creativa y personajes, segun el nombre "RP" (roleplay) del fine-tune.
- Procesamiento multimodal: el repositorio incluye ficheros mmproj (Q8_0 y f16) que permiten el procesamiento de imagenes con llama.cpp, heredado de Gemma 3.
- Conversacion multi-turno: capacidad esperable en un fine-tune de Gemma 3, aunque no se detalla en la model card.
- Idiomas: unicamente ingles segun los metadatos.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva en local: el modelo esta especificamente afinado para interpretacion de personajes, por lo que puede usarse en aplicaciones de chat con personalidad definida ejecutadas en hardware de consumo mediante llama.cpp u Ollama.
- Generacion creativa de ficcion: adecuado para escribir relatos, dialogos y escenas narrativas con coherencia estilistica, aprovechando el fine-tune orientado a escritura creativa.
- Prototipado de asistentes conversacionales con vision: los ficheros mmproj permiten describir imagenes en el contexto de una conversacion, util para demos de asistentes multimodales en local.
- Experimentacion con cuantizaciones GGUF: util para investigadores que quieran comparar el comportamiento de distintas cuantizaciones estaticas de un mismo modelo base en tareas de generacion creativa.
- Despliegue en entornos sin conectividad: al ser GGUF y ejecutable con llama.cpp, puede desplegarse en maquinas aisladas o edge devices para generar texto sin depender de APIs externas.
- Evaluacion de fine-tunes de Gemma 3: sirve como caso de estudio de como un fine-tune de roleplay se comporta tras la cuantizacion, incluyendo la perdida de calidad en niveles bajos de precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que la model card no detalla el conjunto completo de cuantizaciones ni sus tamanos. El repositorio ocupa 1,4 GB, lo que sugiere que las cuantizaciones incluidas son de baja precision o parciales.
- Los ficheros mmproj ocupan 0,7 GB (Q8_0) y 1,0 GB (f16), y deben cargarse junto al modelo para el procesamiento de imagenes.
- GPU recomendadas: no disponible. Para un modelo de 12B en cuantizaciones de 4-5 bits se requieren tipicamente entre 8 y 10 GB de VRAM, pero este dato no se confirma en la informacion proporcionada.
- Cabe en GPU de consumo: probablemente si, en tarjetas con 12 GB o mas de VRAM para cuantizaciones de 4 bits, aunque no se confirma.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Los tags indican "endpoints_compatible".
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PeridotRP-Gemma3-12B-GGUF | 12B (segun nombre) | no disponible | no disponible | GGUF | Fine-tune de roleplay cuantizado |
| Gemma 3 12B (Google) | 12B | 128K (segun especificaciones publicas de Gemma 3) | Gemma Terms of Use | safetensors, GGUF | Modelo base multimodal |
| Mistral Nemo 12B | 12B | 128K | Apache 2.0 | safetensors, GGUF | Alternativa abierta para fine-tunes |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community License | safetensors, GGUF | Menor tamano, amplia disponibilidad de fine-tunes |

No se dispone de datos de rendimiento comparativo para este fine-tune concreto.

## Limitaciones y advertencias

- Incoherencia en el numero de parametros: el nombre indica 12B pero el dato de safetensors del repositorio es de 421 millones, lo que puede deberse a una lectura parcial del repositorio o a un error en los metadatos. Conviene verificar el modelo base antes de usarlo en produccion.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Al derivar de Gemma 3, probablemente herede los terminos de Google, pero esto no se confirma en la informacion proporcionada.
- Cuantizaciones sin imatrix: el autor indica que fallo la generacion de cuantizaciones imatrix por un tensor invalido, por lo que solo hay cuantizaciones estaticas, con peor relacion calidad/tamano.
- Riesgo de alucinacion: inherente a los modelos de lenguaje, especialmente en fine-tunes de roleplay donde la coherencia factual no es el objetivo principal.
- Adopcion muy baja: 8 descargas y 0 likes, sin evidencia de validacion por parte de la comunidad.
- Contenido: los fine-tunes de roleplay pueden generar contenido no apto para todos los publicos; no se detalla si el autor aplico filtros o mitigaciones.
- Contexto no documentado: se desconoce la ventana de contexto efectiva tras el fine-tune.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PeridotRP-Gemma3-12B-GGUF
- Modelo base: https://huggingface.co/hardlyworking/PeridotRP-Gemma3-12B
- Pagina de descargas del autor: https://hf.tst.eu/model#PeridotRP-Gemma3-12B-GGUF
- README de referencia para GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
