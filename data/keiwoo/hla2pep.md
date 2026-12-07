# keiwoo/HLA2Pep

## Resumen

HLA2Pep es un modelo publicado en Hugging Face por el usuario keiwoo bajo licencia Apache 2.0. Por su nombre y por la arquitectura declarada (encoder-decoder), apunta a una tarea de generacion de peptidos condicionada por alelos HLA, es decir, un modelo de prediccion o diseno de peptidos presentados por moleculas del complejo mayor de histocompatibilidad humano. El repositorio contiene 434.929.376 parametros en formato safetensors y ocupa 1,7 GB.

La model card publicada es practicamente vacia: solo incluye la etiqueta de licencia. No hay informacion sobre datos de entrenamiento, tokenizador, formato de entrada/salida, idiomas ni uso previsto. Cualquier evaluacion seria del modelo requiere inspeccionar los pesos y el codigo de configuracion directamente en el repositorio.

Con cero descargas y cero likes en el momento de la consulta, se trata de un modelo recien creado y sin validacion externa por parte de la comunidad. Debe tratarse como un artefacto experimental, no como una herramienta lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | encoder-decoder |
| Parametros totales | 434.929.376 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible (probablemente no lingüistico; entrada probable de secuencias de aminoacidos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag del repositorio indica una arquitectura encoder-decoder, lo que encaja con un modelo secuencia-a-secuencia: un encoder que procesa la informacion del alelo HLA (posiblemente la secuencia de la molecula o una representacion de su bolsa de union) y un decoder que genera la secuencia del peptido. El numero de parametros (unos 435 millones) es coherente con un transformer de tamanio medio, no con un modelo de lenguaje de gran escala.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens o ejemplos, la composicion del dataset, ni sobre si se aplicaron tecnicas de ajuste fino supervisado, RLHF o DPO. Tampoco hay datos sobre tokenizacion de aminoacidos, funciones de perdida ni innovaciones tecnicas (atencion lineal, decodificacion especulativa, etc.). Toda esta informacion figura como no disponible en la model card.

## Capacidades

- Generacion de secuencias de peptidos condicionada por alelos HLA (inferido del nombre del modelo, no documentado en la model card).
- Arquitectura encoder-decoder apta para tareas de traduccion secuencia-a-secuencia.
- No hay evidencia documentada de soporte de tool calling ni function calling.
- No hay evidencia documentada de capacidades de agente o razonamiento multi-paso.
- Capacidades multilingues: no disponible; es probable que el modelo no opere sobre lenguaje natural.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prediccion de presentacion de peptidos: dado un alelo HLA y una secuencia peptidica candidata, estimar o generar peptidos con alta afinidad de union, util en el cribado inicial de candidatos vacunales.
- Diseno de vacunas basadas en peptidos: generar librerias de peptidos restringidos por alelos HLA concretos para su posterior validacion in vitro.
- Analisis de neoantigenos en oncologia: aplicar el modelo a peptidos derivados de mutaciones tumorales para priorizar candidatos de inmunoterapia.
- Investigacion en inmunologia computacional: usar el modelo como baseline encoder-decoder en estudios comparativos frente a predictores clasicos de afinidad de union (NetMHCpan, MHCflurry).
- Filtrado en pipelines de proteomica: integrar el modelo como etapa de scoring en flujos que procesan grandes lotes de peptidos candidatos.
- Prototipado academico: servir de punto de partida para ajuste fino con datos propios de union peptido-MHC, dado que la licencia Apache 2.0 permite uso comercial y modificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,7 GB de pesos mas memoria de activaciones; en FP16, en torno a 0,9 GB.
- Cabe holgadamente en cualquier GPU de consumo actual (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenios.
- GPUs recomendadas para despliegue a escala: A100, H100 o L4 si se procesan grandes lotes de candidatos.
- Opciones de despliegue: transformers (PyTorch) es la via mas directa dado el formato safetensors; no hay versiones GGUF publicadas para llama.cpp u Ollama. vLLM y TGI no estan pensados para este tipo de encoder-decoder biologico y su compatibilidad no esta verificada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HLA2Pep | 434,9 M | no disponible | encoder-decoder (probable peptido-HLA) | Apache 2.0 | Hugging Face, sin validacion |
| NetMHCpan | no disponible (no neuronal publico) | no aplica | prediccion de afinidad peptido-MHC | academica | servidor web |
| MHCflurry | no disponible | no aplica | prediccion de presentacion peptido-MHC | BSD | open source |
| no disponible | - | - | - | - | - |

La comparacion directa con NetMHCpan y MHCflurry es orientativa: son predictores consolidados y ampliamente validados, mientras que HLA2Pep carece de documentacion y de evaluacion publicada.

## Limitaciones y advertencias

- Model card practicamente vacia: sin datos de entrenamiento, evaluacion ni uso previsto, lo que impide valorar su calidad cientifica.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Riesgo elevado de sobreajuste o de comportamiento no verificado en alelos HLA poco representados en el corpus de entrenamiento (si existe).
- No hay garantia de que las secuencias generadas sean biologicamente plausibles; requiere validacion experimental.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion traslada todo el riesgo de validacion al usuario.
- No hay informacion sobre sesgos, alucinacion (en el sentido de generar peptidos no funcionales) ni limitaciones de contexto.
- No apto para uso clinico ni para toma de decisiones terapeuticas sin validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keiwoo/HLA2Pep
