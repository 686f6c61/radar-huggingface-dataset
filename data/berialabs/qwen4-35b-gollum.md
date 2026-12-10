# BeriaLabs/qwen4-35b-gollum

## Resumen

BeriaLabs/qwen4-35b-gollum es un modelo de lenguaje derivado de Qwen/Qwen4-35B-A3B mediante un proceso de fine-tuning orientado a eliminar el alineamiento de seguridad (abliteration) y publicar una variante sin censura. Lo desarrolla BeriaLabs, un colectivo que distribuye versiones "abliterated" y "uncensored" de modelos populares. El modelo hereda de su base la arquitectura MoE de Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B del identificador.

La relevancia de esta ficha es doble: por un lado documenta una practica creciente en la comunidad open source (la publicacion de variantes sin filtros de seguridad sobre modelos de referencia); por otro, advierte de que el repositorio esta vacio (0,0 GB), tiene cero descargas y cero likes, y el acceso es restringido, por lo que no hay pesos verificables ni model card tecnica publicada. Toda la informacion disponible proviene de los metadatos de Hugging Face.

El modelo se distribuye bajo licencia Apache 2.0, lo que en principio permite uso comercial, aunque la condicion de acceso restringido y la ausencia de documentacion sobre el proceso de abliteration limitan seriamente su evaluacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen4-35B-A3B; detalles no disponibles |
| Parametros totales | 35.000 millones (inferido del identificador y del modelo base) |
| Parametros activos | aproximadamente 3.000 millones por token (inferido de la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (etiqueta del repo); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (etiqueta); repo de 0,0 GB, pesos no verificables |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos de Qwen. La variante de BeriaLabs aplica tecnicas de abliteration, un procedimiento que identifica las direcciones de activacion asociadas al rechazo de peticiones y las proyecta fuera de los pesos para reducir la tasa de negativas del modelo. No se ha publicado informacion sobre el dataset de abliteration, el numero de tokens utilizados, si hubo etapas adicionales de fine-tuning o si se aplico RLHF o DPO posterior.

No hay datos sobre innovaciones tecnicas propias de esta variante, ni sobre cambios en la atencion, decodificacion especulativa o estrategias de entrenamiento. La unica informacion tecnica disponible es la herencia de la arquitectura del modelo base y la etiqueta GGUF del repositorio.

## Capacidades

- Generacion de texto: capacidades heredadas del modelo base Qwen4-35B-A3B, sin documentacion especifica de la variante.
- Razonamiento y matematicas: presumiblemente equivalentes al base, aunque no hay evaluaciones publicadas de esta version.
- Generacion de codigo: heredada del base; no verificada tras la abliteration.
- Tool calling y function calling: no confirmado en esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles; los idiomas no estan declarados en el repo.
- Modo de razonamiento explicito (etiquetas think): no documentado para esta variante.
- Comportamiento sin censura: la abliteration reduce los rechazos, pero no hay mediciones publicadas de la tasa de negativas ni de la degradacion de capacidades.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration afecta a la tasa de rechazos y a la calidad de las respuestas, comparando contra el base Qwen4-35B-A3B en tareas controladas.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion que deben detectar contenido generado por modelos sin alineamiento.
- Generacion creativa sin restricciones: escritura de ficcion con tematicas adultas o violentas donde los filtros del base suponen un obstaculo, siempre con revision humana.
- Red teaming interno: simulacion de adversarios que intentan extraer contenido sensible, para calibrar defensas en productos propios.
- Experimentacion con cuantizaciones GGUF: al publicarse en formato GGUF, permite probar despliegues en llama.cpp u Ollama en hardware modesto, aunque la ausencia de pesos verificables impide confirmarlo.
- Analisis de sesgos y toxicidad: comparar las salidas de la variante con las del base para cuantificar el efecto de eliminar el alineamiento en distintos dominios.
- Fine-tuning posterior en dominios especializados: el tamano MoE con pocos parametros activos facilita ajustes con recursos limitados, aunque la falta de model card obliga a validar el comportamiento antes de cualquier uso productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision al no existir pesos publicados. Como referencia, un MoE de 35.000 millones en GGUF Q4_K_M suele requerir del orden de 20-22 GB de VRAM o RAM unificada; en Q8 se aproxima a 37-38 GB. Son estimaciones genericas, no mediciones de este modelo.
- GPU recomendadas: para cuantizaciones de 4 bits, una RTX 4090 (24 GB) o una RTX 3090 podrian alojar el modelo; para 8 bits se necesitan A100 40 GB, A6000 48 GB o H100.
- Cabe en GPU de consumo: probablemente en RTX 4090 y RTX 3090 con cuantizacion de 4 bits, sujeto a verificacion al no haber pesos publicados.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; vLLM y TGI requeririan pesos en safetensors, que no estan disponibles en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BeriaLabs/qwen4-35b-gollum | 35B totales / ~3B activos | no disponible | Apache 2.0 | Acceso restringido, repo vacio |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Publico en Hugging Face |
| Otras variantes abliterated de la familia Qwen | variable | variable | variable | Publicas, con model card habitualmente |

La comparacion con el base es la mas relevante: misma arquitectura y licencia, pero la variante de BeriaLabs carece de documentacion, evaluaciones y pesos verificables, mientras que el base cuenta con model card oficial y soporte del equipo Qwen.

## Limitaciones y advertencias

- Repositorio vacio: el tamano del repo es de 0,0 GB, por lo que no hay pesos descargables ni verificables en el momento de redactar esta ficha.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que anade friccion y limita la reproducibilidad.
- Cero descargas y cero likes: sin evidencia de uso o validacion por parte de la comunidad.
- Sin model card tecnica: no hay informacion sobre el proceso de abliteration, datos de entrenamiento ni evaluaciones.
- Abliteration sin evaluar: eliminar el alineamiento puede degradar capacidades de razonamiento y coherencia, y aumenta el riesgo de generar contenido toxico, ilegal o danino sin aviso.
- Riesgo de alucinacion: no medido en esta variante; la abliteration puede alterar la calibracion del modelo.
- Idiomas no declarados: se desconoce el soporte multilingue real.
- Licencia Apache 2.0: permite uso comercial, pero el desarrollador no ofrece garantias ni soporte, y el usuario asume la responsabilidad legal del contenido generado.
- Uso responsable: no apta para aplicaciones orientadas al publico sin capas adicionales de moderacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BeriaLabs/qwen4-35b-gollum
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
