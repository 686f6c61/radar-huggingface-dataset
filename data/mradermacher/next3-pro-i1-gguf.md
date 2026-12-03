# mradermacher/next3-pro-i1-GGUF

## Resumen

next3-pro es un modelo multimodal de tipo vision-language desarrollado por el proyecto lamapi (identificador `thelamapi` en Hugging Face). Se distribuye como modelo base `thelamapi/next3-pro` y esta orientado a tareas de codigo, razonamiento, uso de herramientas (tool-use) y contexto largo, segun las etiquetas declaradas por el autor. El repositorio que nos ocupa, `mradermacher/next3-pro-i1-GGUF`, no contiene el modelo original, sino una coleccion de cuantizaciones GGUF generadas por mradermacher a partir de los pesos originales, empleando tecnicas de imatrix para mejorar la calidad de los cuantizados de baja precision.

El modelo cuenta con aproximadamente 26.896 millones de parametros (dato extraido de los pesos en safetensors del modelo base), lo que lo situa en la categoria de modelos de ~27B, un rango que permite despliegue en GPU de gama alta de consumo mediante cuantizacion agresiva. El repositorio GGUF ocupa 305,8 GB en total, lo que refleja la presencia de multiples variantes de cuantizacion (desde IQ1_S de 7,8 GB hasta Q6_K de 22,2 GB), no un unico conjunto de pesos.

La relevancia de esta ficha radica en que el modelo original no publica informacion tecnica detallada en la model card disponible (arquitectura, contexto, licencia o idiomas aparecen como "no disponible"), por lo que la evaluacion practica debe apoyarse en los metadatos y en las caracteristicas declaradas en las etiquetas. El modelo esta etiquetado como multimodal, con soporte para vision, contexto largo, razonamiento, codigo y tool-use, y con idiomas declarados ingles y turco. La fecha de creacion del repositorio (27 de noviembre de 2026) y el volumen de descargas (3.640) indican un interes moderado pero existente en la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer multimodal de tipo vision-language segun etiquetas del autor) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra concreta) |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | ingles (en) y turco (tr) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Las etiquetas del autor lo describen como multimodal y vision-language, lo que implica un componente de codificacion de imagenes conectado a un modelo de lenguaje, aunque no se especifica si se trata de un transformer denso, un hibrido o una variante con atencion lineal. El recuento de parametros (26,9B) corresponde a los pesos en safetensors del modelo base `thelamapi/next3-pro`, pero no se detalla la distribucion entre el codificador visual y el decodificador de lenguaje.

En cuanto al entrenamiento, la model card cita los datasets `openai/gsm8k` y `google-research-datasets/mbpp` como parte del material de referencia, lo que sugiere un enfasis en razonamiento matematico (GSM8K) y generacion de codigo en Python (MBPP). No se especifica el numero de tokens de entrenamiento, la composicion completa del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones mas alla de la etiqueta "instruction-tuned". Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion eficiente. Las cuantizaciones de este repositorio emplean imatrix (importance matrix) generada por mradermacher, lo que mejora la fidelidad de los cuantizados de baja precision respecto a los cuantizados estaticos, disponibles en el repositorio hermano `mradermacher/next3-pro-GGUF`.

## Capacidades

- Generacion de texto y razonamiento: el modelo esta etiquetado como "reasoning" y entrenado con referencia a GSM8K, lo que indica capacidad para resolver problemas matematicos de varios pasos.
- Generacion de codigo: la referencia a MBPP y la etiqueta "coding" apuntan a sintesis de codigo, probablemente centrada en Python.
- Vision-language: el modelo es multimodal y procesa imagenes junto con texto; los ficheros mmproj (proyector multimodal) se distribuyen en el repositorio estatico `next3-pro-GGUF`, no en este.
- Tool calling / function calling: la etiqueta "tool-use" indica soporte declarado para invocacion de herramientas, aunque no se documenta el formato exacto.
- Razonamiento multi-paso y agentes: la combinacion de "reasoning" y "tool-use" sugiere uso en pipelines agenticos, sin detalle de protocolo.
- Contexto largo: etiqueta "long-context" sin cifra publicada de ventana maxima.
- Multilingue: ingles y turco declarados en la model card; no se declara castellano.
- Ajuste por instrucciones: etiqueta "instruction-tuned", lo que implica formato conversacional.

## Casos de uso

- Asistencia de codigo en Python: el modelo se ha entrenado con referencia a MBPP y esta etiquetado como "coding", por lo que es adecuado para autocompletado, generacion de funciones y explicacion de fragmentos de codigo en ese lenguaje; su tamano de ~27B permite ejecutarlo cuantizado en una sola GPU de 24 GB.
- Razonamiento matematico asistido: la referencia a GSM8K sugiere uso en resolucion de problemas aritmeticos y algebraicos de varios pasos, util en herramientas educativas o de validacion de calculos.
- Procesamiento de documentos con imagenes: al ser un modelo vision-language, puede extraer informacion de capturas, diagramas o formularios combinando el codificador visual con el decodificador de texto, siempre que se descargue el fichero mmproj del repositorio estatico.
- Automatizacion con tool calling: la etiqueta "tool-use" permite integrarlo en agentes que invocan APIs o funciones externas, por ejemplo para consultar bases de datos o ejecutar comandos en un pipeline de automatizacion.
- Despliegue local en estaciones de trabajo: las cuantizaciones i1-Q4_K_M (16,8 GB) e i1-Q5_K_M (19,4 GB) caben en GPU de consumo de 24 GB (RTX 3090, RTX 4090), lo que facilita prototipado sin infraestructura en la nube.
- Traduccion y asistencia en turco e ingles: dado que la model card declara ambos idiomas, puede emplearse en tareas de traduccion o atencion al cliente bilingue en ese par linguistico, con la cautela de que no se declara castellano.
- Investigacion sobre cuantizacion: el repositorio incluye 23 variantes de cuantizacion mas el fichero imatrix, lo que lo convierte en un banco de pruebas para estudiar la degradacion de calidad entre IQ1_S y Q6_K en un modelo de ~27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos; solo se citan los datasets GSM8K y MBPP como material de referencia de entrenamiento, sin cifras de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8 y 10 GB para cuantizaciones IQ1/IQ2 (calidad muy degradada), 12-15 GB para IQ3, 16-17 GB para Q4_K_M, 19-20 GB para Q5_K_M y 22-23 GB para Q6_K, segun los tamanos de fichero publicados.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q4_K_M y Q5_K_M con contexto moderado; A100 40 GB o H100 para pesos de mayor precision y contexto largo; GPU de 12-16 GB solo admiten cuantizaciones IQ2/IQ3 con perdida notable de calidad.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con Q4_K_M (16,8 GB) o Q5_K_M (19,4 GB); en GPUs de 12 GB solo con IQ2/IQ3.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, koboldcpp) para los ficheros GGUF; vLLM y TGI no consumen GGUF de forma nativa, por lo que para esos motores habria que usar los pesos safetensors del modelo base. Para vision es necesario descargar el fichero mmproj desde `mradermacher/next3-pro-GGUF`.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo ni de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| next3-pro (este) | ~26,9B | no disponible | no disponible | GGUF / safetensors | Multimodal, en/tr, tool-use, long-context |
| Alternativas de ~27B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas concretas: no se conocen los resultados de benchmarks del modelo ni las especificaciones verificables de modelos de la misma categoria y mismo rango de parametros dentro del material consultado.

## Limitaciones y advertencias

- Ausencia de licencia declarada: la model card no especifica licencia, lo que impide determinar si el uso comercial esta permitido; es imprescindible contactar con el autor antes de un despliegue en produccion.
- Idiomas limitados: solo se declaran ingles y turco; no hay soporte declarado de castellano, por lo que su uso en espanol no esta garantizado.
- Contexto sin cifra: la etiqueta "long-context" no viene acompanada de una longitud maxima concreta, lo que impide dimensionar la ventana de forma fiable.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni tecnicas de mitigacion; como en cualquier LLM, la generacion de codigo y de razonamiento matematico debe validarse.
- Sesgos desconocidos: no se publica informacion sobre composicion del dataset ni sobre evaluaciones de sesgo, por lo que no pueden caracterizarse.
- Cuantizaciones de baja precision: las variantes IQ1 e IQ2 (7,8-10,5 GB) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Vision incompleta en este repositorio: los ficheros mmproj necesarios para el procesamiento de imagenes no estan en este repositorio, sino en el estatico; un uso solo de texto no los requiere.
- Falta de benchmarks publicados: no hay evidencia numerica de rendimiento frente a modelos comparables, lo que dificulta la seleccion frente a alternativas.
- Modelo base poco documentado: la model card del modelo original no detalla arquitectura, entrenamiento ni evaluacion, lo que limita la confianza en entornos regulados.

## Enlaces

- Repositorio GGUF (este): https://huggingface.co/mradermacher/next3-pro-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/next3-pro-GGUF
- Modelo base: https://huggingface.co/thelamapi/next3-pro
- Pagina de descargas del autor: https://hf.tst.eu/model#next3-pro-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
