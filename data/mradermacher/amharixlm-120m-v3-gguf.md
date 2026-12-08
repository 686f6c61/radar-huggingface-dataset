# mradermacher/AmhariXLM-120M-v3-GGUF

## Resumen

AmhariXLM-120M-v3-GGUF es la versión cuantizada en formato GGUF del modelo base fidelizML/AmhariXLM-120M-v3, un modelo de lenguaje de pequeno tamano con 121.082.880 parametros. La cuantizacion ha sido realizada por mradermacher, un perfil conocido en Hugging Face por publicar versiones GGUF de modelos de terceros para su uso con llama.cpp y herramientas compatibles.

El modelo base parece orientado a la lengua amharica (por su nombre AmhariXLM), aunque la model card del repositorio cuantizado declara unicamente el idioma "en" en sus metadatos. Se trata de un modelo de tipo transformer encoder/decoder o causal (no se especifica en la informacion disponible), con un tamano de repositorio de 1.1 GB, lo que sugiere pesos en precision completa o media junto con las multiples cuantizaciones.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 120M de parametros en hardware muy modesto (incluso CPU), y en que el autor de la cuantizacion ofrece un abanico amplio de tipos de cuantizacion (desde Q2_K hasta f16). No obstante, la informacion publicada es muy escasa: no hay datos de arquitectura detallada, entrenamiento, benchmarks ni licencia, lo que limita seriamente su evaluacion para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base fidelizML/AmhariXLM-120M-v3; probablemente transformer, sin confirmar) |
| Parametros totales | 121.082.880 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun metadatos del repo; el nombre sugiere amharico, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base fidelizML/AmhariXLM-120M-v3 en la informacion proporcionada. El nombre sugiere un modelo de lenguaje de tipo XLM (posiblemente basado en la familia XLM-R o similar) con 120M de parametros, pero no se confirma si es un transformer encoder, decoder o encoder-decoder, ni si emplea atencion estandar o alguna variante.

Tampoco se dispone de datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones por idioma), ni sobre si se aplicaron tecnicas de alineacion como RLHF, DPO o instruction tuning. La model card del repositorio cuantizado se limita a indicar que son cuantizaciones estaticas del modelo base y no incluye ninguna descripcion tecnica del mismo. No se han identificado innovaciones tecnicas destacables en la informacion disponible.

## Capacidades

- Generacion de texto: capacidad presumible por tratarse de un modelo de lenguaje, aunque no se detalla en la informacion disponible.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: los metadatos declaran unicamente "en"; el nombre del modelo sugiere soporte de amharico, pero no se confirma.
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- Ejecucion local: al estar en formato GGUF, es compatible con llama.cpp y derivados (Ollama, LM Studio, etc.), lo que constituye su principal capacidad practica verificable.

## Casos de uso

- Experimentacion con modelos de muy bajo coste computacional: al tener 121M de parametros y cuantizaciones de ~0,2 GB, permite probar pipelines de inferencia en CPU o GPUs integradas sin apenas recursos, util para prototipado rapido.
- Educacion y docencia: sirve para ilustrar el flujo completo de cuantizacion GGUF y despliegue local con llama.cpp en entornos con hardware limitado.
- Pruebas de integracion en herramientas de inferencia local: util para validar que un pipeline (Ollama, LM Studio, llama.cpp) funciona correctamente antes de escalar a modelos mayores.
- Generacion de texto de baja latencia en dispositivos edge: con cuantizaciones Q4_K_S o Q4_K_M (~0,2 GB), puede ejecutarse en Raspberry Pi o moviles con llama.cpp, para tareas de autocompletado o generacion corta.
- Filtrado o clasificacion de texto simple: si el modelo base resulta adecuado, podria emplearse para tareas ligeras de clasificacion o etiquetado en lotes grandes, donde el coste por inferencia es critico.
- Investigacion sobre modelos multilingues de bajo recursos: si el modelo base esta orientado al amharico, podria servir como punto de partida para estudios sobre lenguas de bajos recursos, aunque la falta de documentacion limita su uso riguroso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,2 GB (Q2_K a Q5_K_M) y 0,3 GB (f16) segun los tamanos de archivo publicados; el modelo completo en precision original ronda 1,1 GB de repositorio.
- GPU recomendadas: cualquier GPU consumer moderna es sobredimensionada; cabe en GTX 1050, RTX 3050, GPUs integradas Intel/AMD e incluso en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e integrada, y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base (safetensors) puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera una latencia muy baja en CPU y practicamente instantanea en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| AmhariXLM-120M-v3-GGUF | 121M | no disponible | no disponible | GGUF | Hugging Face |
| SmolLM-135M | 135M | 2.048 tokens (segun version) | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparativa es orientativa: SmolLM-135M y Qwen2.5-0.5B son alternativas de tamano similar o superior con documentacion publica y licencias permisivas, mientras que AmhariXLM-120M-v3 carece de informacion verificable sobre contexto, licencia y rendimiento.

## Limitaciones y advertencias

- Informacion insuficiente: no se dispone de datos sobre arquitectura, entrenamiento, contexto, licencia ni benchmarks, lo que impide evaluar su idoneidad para produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe contactarse con el autor del modelo base antes de cualquier despliegue comercial.
- Posible desajuste de idioma: los metadatos declaran "en" pero el nombre sugiere amharico; conviene verificar el comportamiento real antes de usarlo.
- Riesgo de alucinacion: por su tamano (120M), es esperable una calidad de generacion limitada y una tendencia alta a incoherencias en tareas complejas, aunque no hay evaluaciones publicadas.
- Sesgos: no documentados; los modelos de este tamano suelen reflejar sesgos de sus corpus de entrenamiento, que se desconocen.
- Contexto limitado: sin datos publicados, no se puede garantizar el manejo de conversaciones largas ni de documentos extensos.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad; para uso practico se recomienda Q4_K_M o superior.
- Sin garantias de mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/AmhariXLM-120M-v3-GGUF
- Modelo base: https://huggingface.co/fidelizML/AmhariXLM-120M-v3
- Pagina de resumen del autor para este modelo: https://hf.tst.eu/model#AmhariXLM-120M-v3-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Web del patrocinador (nethype GmbH): https://www.nethype.de/
