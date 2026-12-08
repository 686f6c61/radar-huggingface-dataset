# mradermacher/curadobia-llama-GGUF

## Resumen

curadobia-llama-GGUF es la versión cuantizada en formato GGUF del modelo curadobia-llama, publicado por el usuario uMorit4 en Hugging Face y convertido por mradermacher, un conocido generador de cuantizaciones de la comunidad. Se trata de un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones), lo que lo sitúa en la categoría de modelos de tamano medio orientados a inferencia local y despliegue en hardware de consumo.

El modelo base sigue la estela de la familia Llama, como indica su nombre, y está etiquetado como conversacional. La relevancia de esta ficha radica en que el repositorio ofrece una bateria completa de cuantizaciones GGUF (desde Q2_K hasta f16), lo que permite ejecutar el modelo en configuraciones de memoria muy diversas, desde equipos con poca VRAM hasta estaciones de trabajo con GPU dedicadas.

No obstante, la informacion publicada es muy limitada: no se detalla la arquitectura exacta, el contexto, los datos de entrenamiento ni los resultados de benchmarks. Esta ficha recoge unicamente los datos verificables del repositorio y marca explicitamente como "no disponible" todo aquello que el autor no ha documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como Llama; detalles no publicados) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (el modelo base se distribuye en formato transformers/safetensors) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base curadobia-llama. Por el nombre y por el tamano de parametros (7,6 B), es plausible que se trate de un transformer decoder-only de la familia Llama, pero el autor no documenta ni la arquitectura exacta, ni el numero de capas, ni las dimensiones de atencion. Tampoco se especifica si emplea atencion agrupada (GQA), atencion lineal u otras variantes.

Respecto al entrenamiento, no hay datos sobre el numero de tokens, la composicion del dataset, la posible aplicacion de RLHF, DPO u otras tecnicas de alineamiento. La model card del repositorio cuantizado se limita a indicar que es una cuantizacion estatica del modelo uMorit4/curadobia-llama y a listar los ficheros GGUF generados. No se documentan innovaciones tecnicas como decodificacion especulativa o modos de razonamiento.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y orientado a dialogos multi-turno.
- Generacion de texto general en ingles: unico idioma declarado.
- No hay evidencia publicada de soporte de tool calling ni function calling.
- No hay evidencia publicada de capacidades de agente o razonamiento multi-paso.
- No hay evidencia publicada de capacidades de vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Prototipado de asistentes conversacionales en local: gracias a las cuantizaciones Q4_K_S y Q4_K_M (4,6-4,8 GB), el modelo puede ejecutarse en un portatil con GPU de 6-8 GB de VRAM para experimentar con dialogos multi-turno sin depender de la nube.
- Despliegue en entornos con recursos limitados: la cuantizacion Q2_K (3,1 GB) permite ejecutar el modelo en equipos con 4 GB de VRAM o incluso en CPU, util para demos y pruebas de concepto.
- Generacion de texto en ingles para tareas de redaccion asistida: el modelo puede emplearse para borradores, resumenes o reescritura en ingles, siempre que se valide la calidad con pruebas propias dado que no hay benchmarks publicados.
- Investigacion sobre cuantizacion: el repositorio ofrece doce variantes de cuantizacion (de Q2_K a f16), lo que lo convierte en un banco de pruebas util para estudiar el impacto de la cuantizacion en la calidad de salida de un modelo de 7,6 B.
- Fine-tuning y experimentacion academica: al ser un modelo pequeno y de pesos abiertos en GGUF, puede servir como base para experimentos de ajuste o para comparativas en entornos docentes.
- Inferencia en CPU con llama.cpp u Ollama: los ficheros GGUF son directamente compatibles con estas herramientas, lo que permite desplegar el modelo en servidores sin GPU para tareas de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~3,1 GB; Q3_K_S ~3,6 GB; Q3_K_M ~3,9 GB; Q3_K_L ~4,2 GB; IQ4_XS ~4,4 GB; Q4_K_S ~4,6 GB; Q4_K_M ~4,8 GB; Q5_K_S ~5,4 GB; Q5_K_M ~5,5 GB; Q6_K ~6,4 GB; Q8_0 ~8,2 GB; f16 ~15,3 GB.
- GPU recomendadas: para Q4_K_M basta una RTX 3060 de 12 GB o una RTX 4060 Ti de 8 GB; para Q8_0 se recomienda una RTX 4070/4080 o superior; para f16 se necesita una GPU de 16 GB o mas (RTX 4080, A100, H100).
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6 GB o mas de VRAM usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base (transformers) puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| curadobia-llama-GGUF | ~7,6 B | no disponible | no disponible | GGUF | Hugging Face |
| Llama 3.1 8B Instruct (referencia de categoria) | 8 B | 128 K | Llama 3.1 Community License | safetensors, GGUF | Hugging Face, Ollama |
| Mistral 7B Instruct (referencia de categoria) | 7,3 B | 32 K | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |
| Qwen2.5 7B Instruct (referencia de categoria) | 7,6 B | 128 K | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |

La comparativa se ofrece como referencia de categoria, ya que no se dispone de datos de rendimiento del modelo curadobia-llama que permitan una comparacion cuantitativa. Los tres modelos alternativos cuentan con documentacion tecnica completa, benchmarks publicados y licencias claras, ventajas que el modelo objeto de esta ficha no ofrece actualmente.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se conocen arquitectura, contexto, datos de entrenamiento ni proceso de alineamiento, lo que dificulta evaluar su calidad y seguridad.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; se recomienda contactar con el autor antes de cualquier despliegue en produccion.
- Solo ingles: el modelo no declara soporte de castellano ni de otros idiomas, por lo que su uso en espanol producira resultados probablemente deficientes.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones publicadas, no hay evidencia sobre la fiabilidad factual del modelo.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos de genero, raza, idioma o dominio.
- Modelo de nicho con muy poca traccion: 49 descargas y 1 like en el momento de la consulta, lo que limita la comunidad de soporte y la validacion externa.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la coherencia de la salida; se recomienda Q4_K_M o superior para uso real.
- No se han publicado cuantizaciones con imatrix (weighted), lo que puede reducir la calidad frente a cuantizaciones ponderadas de otros modelos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/curadobia-llama-GGUF
- Modelo base: https://huggingface.co/uMorit4/curadobia-llama
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#curadobia-llama-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
