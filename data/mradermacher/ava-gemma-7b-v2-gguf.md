# mradermacher/AVA-Gemma-7B-V2-GGUF

## Resumen

AVA-Gemma-7B-V2-GGUF es la distribucion en formato GGUF del modelo AVA-Gemma-7B-V2, un ajuste fino sobre la base Gemma de 7B de Google desarrollado por MehdiHosseiniMoghadam. Esta version concreta ha sido producida por mradermacher, un conocido cuantizador de la comunidad de Hugging Face que publica versiones GGUF de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo base parte de la arquitectura Gemma de Google, un transformer decoder-only con 8.537.680.896 parametros totales segun los pesos en safetensors del modelo original.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de ~8.500 millones de parametros en hardware de consumo mediante cuantizacion GGUF, con opciones que van desde 3,6 GB (Q2_K) hasta 17,2 GB (f16). El repositorio incluye 12 variantes de cuantizacion estaticas, lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

No obstante, la informacion disponible sobre el modelo base es muy limitada: la model card del repositorio GGUF es puramente tecnica sobre el proceso de cuantizacion y no detalla el entrenamiento, los datos utilizados ni las capacidades especificas del ajuste fino. El idioma declarado es unicamente ingles y la licencia no esta especificada en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma de Google) |
| Parametros totales | 8.537.680.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Gemma 7B, un transformer decoder-only desarrollado por Google. La arquitectura subyacente corresponde a la familia Gemma, que emplea atencion multi-cabeza con RoPE, normalizacion RMSNorm y activacion GeGLU, aunque la model card disponible no detalla estos aspectos ni confirma variaciones respecto al original. El numero de parametros (8.537.680.896) es coherente con un modelo de la clase 7B-8B.

No se dispone de informacion sobre el proceso de ajuste fino: ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas especificas del ajuste. La model card del repositorio GGUF se limita a describir el proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) y no aporta detalles sobre el entrenamiento del modelo original.

## Capacidades

- Generacion de texto en ingles: el modelo esta disenado para tareas de generacion de lenguaje natural, aunque no se detallan capacidades especificas del ajuste fino.
- Razonamiento y respuesta a instrucciones: al derivar de Gemma, se espera capacidad de seguir instrucciones, si bien el ajuste AVA no documenta su proposito concreto.
- Codigo y matematicas: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos del repositorio.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Despliegue local en hardware de consumo: gracias a las cuantizaciones Q4_K_M (5,4 GB) y Q5_K_M (6,2 GB), el modelo puede ejecutarse en GPUs consumer con 8 GB de VRAM o en CPU con llama.cpp, lo que permite experimentar con un modelo de ~8.500 millones de parametros sin infraestructura dedicada.
- Prototipado rapido de aplicaciones de generacion de texto en ingles: la disponibilidad de multiples cuantizaciones permite iterar desde una version ligera (Q2_K, 3,6 GB) para pruebas hasta Q8_0 (9,2 GB) para evaluacion de calidad.
- Integracion en pipelines con llama.cpp u Ollama: el formato GGUF es compatible con el ecosistema de inferencia local, lo que facilita su inclusion en flujos de trabajo existentes que ya usen estas herramientas.
- Evaluacion comparativa de ajustes finos: al ser una version cuantizada de un ajuste fino concreto (AVA-Gemma-7B-V2), sirve para comparar el comportamiento de dicho ajuste frente al Gemma base en tareas de generacion en ingles.
- Educacion e investigacion: el modelo permite estudiar el impacto de la cuantizacion en la calidad de salida comparando las distintas variantes (Q2_K frente a Q8_0) sobre el mismo modelo base.
- Despliegue en entornos con recursos limitados: la version Q2_K (3,6 GB) o IQ4_XS (4,9 GB) posibilita ejecutar el modelo en dispositivos con poca memoria, aunque con perdida de calidad documentada por el cuantizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,6 GB; Q3_K_S ~4,1 GB; Q4_K_M ~5,4 GB; Q5_K_M ~6,2 GB; Q6_K ~7,1 GB; Q8_0 ~9,2 GB; f16 ~17,2 GB. Estas cifras corresponden al tamano del archivo y deben incrementarse con el espacio para el contexto KV cache.
- GPU recomendadas: para f16 se requiere una GPU con 24 GB o mas (RTX 3090/4090, A100, H100). Para Q8_0 basta con 12-16 GB (RTX 4070 Ti, RTX 4080). Para Q4_K_M es suficiente con 8 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 3070).
- Cabe en GPU consumer: si, en la mayoria de configuraciones con cuantizacion Q4_K_M o inferior. En CPU tambien es viable con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El repositorio esta etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| AVA-Gemma-7B-V2-GGUF (este) | 8.537.680.896 | no disponible | no disponible | GGUF | Hugging Face |
| Gemma 7B (Google) | ~8.500 millones | no disponible en esta ficha | Gemma Terms of Use | safetensors, GGUF | Hugging Face, Kaggle |
| Mistral 7B | ~7.200 millones | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama 3 8B | ~8.000 millones | 8.192 tokens | Llama 3 Community License | safetensors, GGUF | Hugging Face, Meta |

La comparativa se limita a datos estructurales basicos, ya que no se dispone de resultados de benchmarks del modelo AVA que permitan una comparacion de rendimiento. La licencia del modelo AVA no esta especificada, lo que supone una desventaja frente a alternativas con licencias claras como Mistral 7B (Apache 2.0) o Llama 3 8B (licencia comunitaria).

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de ingles, por lo que su uso en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Licencia no especificada: no se indica la licencia del modelo base ni de la cuantizacion, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo original (MehdiHosseiniMoghadam/AVA-Gemma-7B-V2) antes de cualquier uso en produccion.
- Falta de documentacion: la model card no detalla el proposito del ajuste fino, los datos de entrenamiento ni las capacidades esperadas, lo que dificulta evaluar su idoneidad para tareas concretas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta escala; no hay informacion sobre mitigaciones aplicadas en el ajuste.
- Perdida de calidad por cuantizacion: las variantes Q2_K y Q3_K_M estan marcadas como de menor calidad por el cuantizador; para produccion se recomienda Q4_K_M o superior.
- Sesgos: no documentados, pero al derivar de Gemma 7B hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Contexto: no se especifica la longitud de contexto soportada, lo que limita la planificacion de aplicaciones que requieran ventanas largas.
- Madurez: el repositorio tiene 217 descargas y 0 likes, lo que sugiere una adopcion muy baja y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/AVA-Gemma-7B-V2-GGUF
- Modelo base: https://huggingface.co/MehdiHosseiniMoghadam/AVA-Gemma-7B-V2
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#AVA-Gemma-7B-V2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
