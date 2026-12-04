# minorutrist/reax-g2-w3s2avg

## Resumen

Reax-g2-w3s2avg es un modelo publicado por el usuario minorutrist en Hugging Face bajo licencia Apache 2.0. Por los tags del repositorio (`gemma4`, `reax`) y el recuento real de parametros en safetensors (31.273.088.876, aproximadamente 31,3 mil millones), se trata de una variante derivada de la familia Gemma 4 de Google, presumiblemente fruto de un proceso de fusion o mezcla de pesos (el sufijo `w3s2avg` sugiere una media ponderada de checkpoints). El repositorio esta marcado como de acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

El modelo resuelve el problema habitual de las fusiones de checkpoints: combinar las capacidades de varios modelos o etapas de entrenamiento en un unico conjunto de pesos sin necesidad de reentrenar. Al estar basado en Gemma 4, hereda la arquitectura transformer decoder-only de esa familia y su ventana de contexto, aunque la model card no detalla los hiperparametros exactos de la fusion ni los datos empleados.

Es relevante ahora por su tamano intermedio (31B) y su licencia permisiva, que lo situan en la franja de modelos desplegables en una sola GPU de 80 GB con cuantizacion. No obstante, la informacion publica disponible es muy escasa: no hay pipeline declarado, no se listan idiomas y no se han publicado resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, segun tags) |
| Parametros totales | 31.273.088.876 (aprox. 31,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 62,6 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

Segun los tags del repositorio, el modelo parte de la arquitectura Gemma 4, un transformer decoder-only con atencion por capas y normalizacion RMSNorm, aunque no se confirman en la informacion disponible los detalles concretos de esta version (dimension oculta, numero de capas, cabezas de atencion ni ventana de contexto). El recuento de parametros en safetensors (31.273.088.876) es el unico dato estructural verificado.

El nombre `reax-g2-w3s2avg` apunta a una fusion de pesos: probablemente una media ponderada (weighted average) de dos checkpoints de la familia Gemma 2 o Gemma 4, con pesos 3 y 2. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO posteriores. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Gemma 4.
- Generacion de codigo y resolucion de problemas matematicos, segun las capacidades tipicas de la familia, aunque no verificadas en este checkpoint.
- Soporte multilingue: no confirmado; los idiomas no estan listados en el repositorio.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Capacidades de vision o audio: no disponibles.
- Soporte de agentes y razonamiento multi-paso: no documentado.

## Casos de uso

- Evaluacion comparativa de fusiones de checkpoints: el modelo sirve como caso de estudio para medir si una media ponderada de pesos conserva las capacidades del modelo base, comparando sus salidas con las de Gemma 4 original en tareas de generacion libre.
- Generacion de texto asistida en local: con 31B parametros y licencia Apache 2.0, puede desplegarse en una GPU de 80 GB en BF16 o en GPUs consumer con cuantizacion a 4 bits para tareas de redaccion y resumen.
- Prototipado de asistentes conversacionales: la ventana de contexto de la familia Gemma permite conversaciones multi-turno, aunque la longitud exacta debe verificarse antes de usarlo en produccion.
- Investigacion sobre robustez de pesos fusionados: util para estudiar como afecta la interpolacion de pesos a la perplejidad y a la coherencia en dominios especificos.
- Base para fine-tuning supervisado: al estar en safetensors y con licencia permisiva, puede ajustarse con LoRA o QLoRA sobre datasets propios.
- Despliegue en entornos con requisitos de licencia laxa: Apache 2.0 facilita su integracion en productos comerciales sin las restricciones de la licencia Gemma original, siempre que se respeten las condiciones de acceso del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 62,6 GB solo para pesos, mas overhead de activaciones y cache KV; requiere GPU de 80 GB (A100, H100) para inferencia comoda.
- VRAM estimada en cuantizacion 8 bits: en torno a 32-35 GB, viable en A100 40 GB o RTX 6000 Ada.
- VRAM estimada en cuantizacion 4 bits: en torno a 18-22 GB, viable en RTX 4090 (24 GB) y RTX 3090.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16; RTX 4090 o L40S para cuantizaciones de 4-8 bits.
- Opciones de despliegue: vLLM y TGI para safetensors en BF16; llama.cpp u Ollama solo si se generan cuantizaciones GGUF, que no estan publicadas en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Benchmarks publicados |
|---|---|---|---|---|---|
| reax-g2-w3s2avg | 31,3B | no disponible | Apache 2.0 | Gated | no disponible |
| Gemma 2 27B | 27B | 8K | Gemma | Abierto | Si (MMLU, GSM8K, HumanEval) |
| Gemma 3 27B | 27B | 128K | Gemma | Abierto | Si |
| Qwen2.5 32B | 32,5B | 128K | Apache 2.0 | Abierto | Si |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no hay datos de rendimiento de reax-g2-w3s2avg que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que la fusion conserve las capacidades del modelo base; el rendimiento puede degradarse respecto a Gemma 4 original.
- Sesgos desconocidos: al no documentarse los datos de entrenamiento ni el proceso de fusion, no es posible evaluar sesgos de genero, raza o idioma.
- Riesgo de alucinacion: inherente a los modelos generativos de esta familia; sin evaluacion especifica no puede cuantificarse.
- Idiomas no confirmados: el repositorio no lista idiomas soportados, por lo que el rendimiento en castellano no esta verificado.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso es restringido (gated), lo que obliga a aceptar condiciones en Hugging Face; ademas, si los pesos derivan de Gemma, conviene revisar la compatibilidad con los terminos de la licencia original de Google.
- Contexto desconocido: no se confirma la longitud de ventana, lo que impide planificar cargas con documentos largos.
- Madurez: 7 descargas y 0 likes en el momento de la consulta; no hay comunidad ni soporte documentado.
- Formato unico: solo safetensors; no hay GGUF ni cuantizaciones listas, lo que limita el despliegue en hardware consumer sin conversion manual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/minorutrist/reax-g2-w3s2avg
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
