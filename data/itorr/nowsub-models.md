# itorr/nowsub-models

## Resumen

NowSub Marian INT8 ONNX es un conjunto de pesos de traduccion automatica derivados de la arquitectura Marian, publicados por el usuario itorr para el proyecto NowSub. El repositorio no contiene un modelo unico, sino cuatro conjuntos de pesos separados (encoder y decoder para cada direccion) que cubren la traduccion chino-japones y japones-chino. El modelo esta convertido a formato ONNX con cuantizacion INT8, una decision orientada a la inferencia en CPU sin aceleracion por GPU.

La relevancia de esta publicacion es acotada pero concreta: se trata de un artefacto de despliegue ligero (0,3 GB de repositorio) pensado para integrarse en una aplicacion de subtitulado, presumiblemente en tiempo real, donde el coste computacional y la latencia en CPU son factores criticos. No es un modelo de proposito general ni compite en la liga de los grandes modelos multilingues; es una pieza de infraestructura para un par de idiomas especifico.

La informacion publicada es muy escasa: la model card se limita a listar los directorios de pesos, los checksums SHA256 y las notas de atribucion al modelo original. No se especifican parametros, contexto, datos de entrenamiento ni resultados de evaluacion. Esta ficha refleja esa limitacion de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | chino (zh), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuantizado INT8) |

## Arquitectura y entrenamiento

La arquitectura de referencia es Marian, un modelo transformer encoder-decoder desarrollado originalmente en el ecosistema de traduccion automatica neuronal de Helsinki-NLP y ampliamente utilizado en tareas de traduccion de pares de idiomas. El repositorio contiene cuatro conjuntos de pesos: encoder y decoder para zh-ja y encoder y decoder para ja-zh, lo que implica dos modelos independientes, uno por direccion de traduccion, en lugar de un unico modelo bidireccional.

No se dispone de informacion sobre el numero de parametros, el volumen de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de ajuste fino como RLHF o DPO. La unica innovacion tecnica documentada es la conversion a ONNX con cuantizacion INT8, que reduce el peso y acelera la inferencia en CPU, presumiblemente mediante operadores de quantize/dequantize propios del runtime ONNX. El archivo NOTICE.txt del repositorio contiene las notas de atribucion y conversion, pero su contenido no se ha proporcionado.

## Capacidades

- Traduccion de texto chino a japones.
- Traduccion de texto japones a chino.
- Inferencia en CPU gracias al formato ONNX INT8.
- Ejecucion ligera: el repositorio completo ocupa 0,3 GB.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla de los pares zh-ja y ja-zh.
- No se documenta modo de razonamiento, vision ni audio.

## Casos de uso

- Subtitulado automatico chino-japones: el modelo encaja en un pipeline de generacion de subtitulos donde el texto reconocido por un ASR en chino debe mostrarse en japones (o viceversa) con baja latencia, y la cuantizacion INT8 permite ejecutarlo en el mismo equipo que captura el audio sin GPU dedicada.
- Traduccion de subtitulos en directo para streaming: al ser un modelo pequeno y ONNX, puede desplegarse en el cliente o en un servidor modesto, reduciendo el coste por minuto de video procesado frente a APIs de traduccion en la nube.
- Post-procesado de transcripciones: para reuniones o grabaciones con participantes chinos y japoneses, el modelo puede traducir la transcripcion completa una vez finalizada, sin requisitos de tiempo real.
- Traduccion de documentacion tecnica entre chino y japones: para equipos que mantienen manuales o notas en ambos idiomas y necesitan una primera pasada automatica antes de la revision humana.
- Integracion en herramientas de escritorio de accesibilidad: aplicaciones de lectura o navegacion que ofrecen traduccion emergente de fragmentos zh-ja o ja-zh en entornos sin GPU.
- Prototipado y pruebas de pipelines de traduccion: al ser un artefacto ONNX pequeno y con licencia Apache 2.0, sirve para validar infraestructura de inferencia (ONNX Runtime, servidores de traduccion) antes de sustituir el modelo por uno mayor.
- Traduccion de contenido de comunidades y foros: moderacion o localizacion de mensajes entre comunidades chinas y japonesas donde el volumen es alto y el coste por token debe ser minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, el peso INT8 del repositorio completo es de 0,3 GB, por lo que la memoria necesaria seria inferior a 1 GB incluyendo overhead del runtime.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU.
- Cabe en cualquier GPU consumer, e incluso en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), y en general cualquier runtime compatible con ONNX; no se documenta soporte nativo de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; dependeran del hardware y de la longitud de las secuencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| NowSub Marian INT8 ONNX | no disponible | no disponible | zh, ja | Apache 2.0 | ONNX INT8 |
| Helsinki-NLP opus-mt-zh-ja | no disponible en esta ficha | no disponible | zh, ja | Apache 2.0 | safetensors / PyTorch |
| NLLB-200 distilled 600M | 600 M | 512 tokens | 200 idiomas | CC-BY-NC 4.0 | safetensors / PyTorch |

La comparacion con Helsinki-NLP opus-mt-zh-ja es la mas directa por procedencia arquitectonica (Marian) y licencia, aunque no se dispone de datos para contrastar calidad. NLLB-200 ofrece cobertura multilingue mucho mayor y contexto documentado, pero su licencia CC-BY-NC restringe el uso comercial, a diferencia de la Apache 2.0 de este repositorio. No se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Informacion tecnica muy escasa: no se publican parametros, contexto ni datos de entrenamiento, lo que dificulta evaluar su idoneidad para produccion.
- Solo cubre el par chino-japones en ambas direcciones; no es un modelo multilingue.
- La cuantizacion INT8 puede degradar la calidad de traduccion respecto al modelo original en float32, especialmente en terminologia especializada o frases largas.
- Riesgo de alucinacion y de traducciones incorrectas en dominios tecnicos, nombres propios y jerga, sin datos de evaluacion que lo cuantifiquen.
- No hay informacion sobre sesgos; al derivar de un corpus de traduccion desconocido, pueden heredarse sesgos de genero, registro o culturales.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar NOTICE.txt para confirmar las obligaciones de atribucion respecto al modelo upstream.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- No se documenta el proceso de conversion ni la herramienta utilizada, lo que complica la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/itorr/nowsub-models
- Notas de atribucion y conversion: https://huggingface.co/itorr/nowsub-models/blob/main/NOTICE.txt
- Checksums: https://huggingface.co/itorr/nowsub-models/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/itorr/nowsub-models/blob/main/LICENSE.txt
