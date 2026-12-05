# bowmanslayer/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion en formato GGUF de la variante "abliterated" (sin censura) del modelo Qwen4-35B-A3B, publicada por el usuario bowmanslayer en Hugging Face. El modelo base, Qwen/Qwen4-35B-A3B, es un modelo de mezcla de expertos (MoE) de la familia Qwen4 con capacidades multimodales de imagen a texto, segun indica la etiqueta de pipeline image-text-to-text. La version aqui documentada elimina los mecanismos de rechazo del modelo original mediante tecnicas de abliteration, orientandola a usos donde el filtrado de contenido resulta limitativo.

El repositorio tiene un tamano de 2,9 GB y declara 446.571.248 parametros en el campo de safetensors, un dato que no concuerda con la nomenclatura "35B-A3B" del nombre y que probablemente refleja una discrepancia o un subconjunto de pesos. Esta inconsistencia debe tenerse en cuenta antes de cualquier despliegue. El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face, y el repositorio esta etiquetado como not-for-all-audiences.

La relevancia de esta ficha es acotada: se trata de una publicacion con cero descargas y cero likes en el momento de la consulta, creada en diciembre de 2026, sin model card detallada ni datos de entrenamiento publicados. Toda evaluacion debe partir de la premisa de que la informacion verificable es minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal, segun etiquetas del modelo base |
| Parametros totales | 446.571.248 declarados en safetensors (discrepante con el nombre "35B-A3B") |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen/Qwen4-35B-A3B: un transformer con mezcla de expertos y capacidad multimodal de imagen a texto, segun las etiquetas del repositorio (qwen4_moe, multimodal, image-text-to-text). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO en el modelo base.

La modificacion respecto al original es la abliteration, una tecnica que identifica y neutraliza la direccion del espacio de activaciones asociada al rechazo de peticiones, de modo que el modelo deja de negarse a responder ciertos contenidos. El autor no documenta el procedimiento concreto, el conjunto de datos de calibracion ni las metricas de degradacion tras la intervencion. Tampoco se detalla el proceso de cuantizacion a GGUF ni los niveles incluidos en el repositorio.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen4.
- Procesamiento de imagen a texto (pipeline image-text-to-text), segun etiquetas del repositorio.
- Comportamiento sin censura: la abliteration elimina los rechazos ante peticiones que el modelo original denegaria.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no confirmado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE abliterated frente al original, comparando tasas de rechazo y calidad de respuesta en el mismo conjunto de prompts.
- Generacion creativa sin restricciones tematicas: escritura de ficcion con violencia, contenido adulto o temas sensibles donde los filtros del modelo base interrumpirian la generacion; requiere control editorial humano posterior.
- Analisis de contenido sensible en entornos de investigacion: clasificacion y resumen de material que el modelo original rechazaria procesar, siempre dentro de marcos legales y eticos definidos por la organizacion.
- Despliegue local con llama.cpp: el formato GGUF permite ejecutar el modelo en estaciones de trabajo sin GPU de datacenter, util para prototipado offline y entornos air-gapped.
- Pruebas de robustez de pipelines: uso como generador adversarial para evaluar si los filtros de un sistema de moderacion detectan salidas no censuradas.
- Experimentacion multimodal controlada: tareas de descripcion de imagen a texto en contextos donde se necesita ausencia de rechazos, con validacion manual obligatoria de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni metricas de degradacion tras la abliteration, y no hay datos que permitan comparar esta cuantizacion con el modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El tamano del repositorio (2,9 GB) sugiere una cuantizacion muy agresiva o un subconjunto parcial de pesos; si el modelo completo tuviera ~35B parametros, una cuantizacion Q4 requeriria del orden de 20 GB de VRAM, pero este calculo no puede confirmarse con los datos del repositorio.
- GPU recomendadas: no disponibles. Por tamano del repo, cabria en GPUs consumer con 8-12 GB si la cifra de 2,9 GB es representativa del modelo completo, extremo no verificado.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; vLLM y TGI no soportan GGUF de forma nativa para este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 446M declarados (discrepante) | No disponible | Apache 2.0 | Gated | Abliterated, GGUF, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | ~35B (MoE, A3B) | No disponible | Apache 2.0 | Publico | Modelo original con alineacion estandar |
| Otras variantes abliterated de la familia Qwen | No disponible | No disponible | Apache 2.0 | Variable | No se dispone de datos verificables en la informacion proporcionada |

La comparativa con alternativas de la misma categoria no puede completarse con rigor: no hay datos publicos en la informacion proporcionada sobre otras variantes abliterated de Qwen4 ni sobre sus especificaciones.

## Limitaciones y advertencias

- Discrepancia critica de parametros: el campo safetensors declara 446.571.248 parametros frente a los ~35B que sugiere el nombre; el repositorio podria contener pesos incompletos o mal etiquetados.
- Sin model card tecnica: no hay documentacion del proceso de abliteration, del dataset de calibracion ni de las perdidas de capacidad asociadas.
- Riesgo elevado de alucinacion y de degradacion cognitiva: la abliteration suele reducir el rendimiento en tareas de razonamiento y aumentar la generacion de contenido factualmente incorrecto.
- Contenido sin filtrar: el modelo puede producir material ofensivo, ilegal o danino; el despliegue en produccion exige moderacion externa y revision legal.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que anade friccion a la integracion en pipelines automatizados.
- Cero validacion comunitaria: sin descargas ni likes, no hay evidencia de que el artefacto funcione correctamente.
- Idiomas no declarados: no puede asumirse un rendimiento multilingue solido.
- Licencia Apache 2.0 declarada, pero la naturaleza del contenido generado puede contravenir terminos de uso de plataformas de despliegue y normativa local.
- Fecha de creacion futura (diciembre de 2026) respecto a la mayoria de referencias disponibles: verificar la autenticidad y procedencia del repositorio antes de su uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bowmanslayer/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a esta publicacion.
