# hogwarts-lab/hogwarts-r2-v7

## Resumen

hogwarts-r2-v7 es un modelo de lenguaje publicado por el usuario hogwarts-lab en Hugging Face, distribuido en formato safetensors y etiquetado con el identificador de arquitectura "gemma4". Cuenta con 31.273.088.876 parametros totales segun los metadatos reales del repositorio (62,6 GB), lo que lo situa en la franja de los modelos de aproximadamente 31 mil millones de parametros. La licencia declarada es Apache 2.0 y el acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargarlo.

El modelo se presenta como una revision (v7) de una familia denominada "r2", sin que la informacion disponible incluya model card, documentacion tecnica, pipeline declarado ni idiomas soportados. El repositorio tiene un volumen muy bajo de adopcion (13 descargas y 0 likes) y fue creado y actualizado en diciembre de 2026, con apenas cinco minutos entre ambas fechas, lo que sugiere una publicacion automatizada o de caracter experimental.

Por tanto, esta ficha se limita a los datos verificables del repositorio. No hay informacion publica sobre datos de entrenamiento, contexto, cuantizaciones, benchmarks ni capacidades declaradas, y los resultados de busqueda web disponibles no guardan relacion con el modelo (remiten a la franquicia Harry Potter), por lo que no aportan nada tecnicamente relevante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "gemma4" en los metadatos) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. La unica referencia disponible es la etiqueta "gemma4" incluida en los metadatos del repositorio, que sugiere una base o inspiracion en la familia Gemma, pero no confirma detalles como el tipo de transformer, el uso de atencion lineal, mezcla de expertos o mecanismos hibridos. El recuento de parametros (31.273.088.876) es consistente con un modelo denso de aproximadamente 31B, aunque no se puede descartar otra configuracion sin documentacion.

Tampoco hay datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones multilingues), sobre si se aplicaron tecnicas de alineacion como RLHF o DPO, ni sobre innovaciones tecnicas declaradas. El tamano del repositorio (62,6 GB) es coherente con pesos en precision de 16 bits para 31B de parametros, lo que apunta a una publicacion de pesos completos sin cuantizaciones incluidas.

## Capacidades

- No hay model card ni documentacion que declare capacidades concretas.
- No se confirma soporte de generacion de texto, razonamiento, codigo o matematicas mas alla de lo implicito en un modelo de lenguaje de esta escala.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- No se confirma capacidad multilingue ni lista de idiomas.
- No se confirma modo de razonamiento explicito (etiquetas think), vision ni audio.

## Casos de uso

- Evaluacion experimental en laboratorio: dado el bajo numero de descargas y la ausencia de documentacion, el uso mas razonable es la evaluacion controlada por parte de investigadores que quieran caracterizar el modelo antes de considerarlo en produccion.
- Pruebas de inferencia con pesos completos: los 62,6 GB en safetensors permiten cargar el modelo en precision de 16 bits en infraestructura con memoria suficiente para experimentar con generacion de texto.
- Comparativas internas de la familia "r2": si el autor mantiene otras revisiones, este checkpoint puede servir para medir la evolucion entre versiones.
- Fine-tuning supervisado de referencia: la licencia Apache 2.0 permite adaptar los pesos a dominios concretos, siempre que se valide previamente la calidad del modelo base.
- Reproduccion de pipelines de evaluacion: util para equipos que quieran incorporar el modelo a sus baterias de benchmarks y comprobar su comportamiento frente a alternativas conocidas.
- Analisis de seguridad y sesgos: al no haber informacion de alineacion, resulta un candidato para estudios de robustez y sesgo en modelos de 31B sin documentar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 62-65 GB solo para pesos, mas memoria para cache KV y overhead del runtime; se recomienda al menos 80 GB.
- GPU recomendadas para fp16: NVIDIA A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2 x RTX 4090 de 24 GB con tensor parallelism).
- Cuantizacion: no se ofrecen pesos cuantizados en el repositorio; para ejecutarlo en consumer GPU seria necesario cuantizar manualmente (por ejemplo, a 8 o 4 bits), lo que reduciria el requisito a unos 32 GB o 16-18 GB respectivamente, con la perdida de calidad que ello implique.
- Opciones de despliegue: al ser safetensors, es compatible con vLLM, TGI o transformers; para cuantizaciones locales habria que generar los GGUF con llama.cpp u Ollama a partir de los pesos originales.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables dentro de la misma familia ni se dispone de datos de rendimiento del modelo que permitan una comparacion fundamentada con alternativas de tamano similar.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, sesgos, alineacion ni evaluaciones, lo que impide garantizar un comportamiento seguro en produccion.
- Riesgo elevado de alucinacion y de respuestas no alineadas, al no constar procesos de RLHF o DPO.
- Contexto e idiomas desconocidos: no se puede planificar su uso en tareas que requieran ventanas largas o cobertura multilingue.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la evaluacion y al despliegue automatizado.
- Adopcion practicamente nula (13 descargas, 0 likes) y publicacion en pocos minutos, lo que sugiere falta de validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la falta de documentacion hace recomendable una auditoria propia antes de cualquier despliegue en produccion.
- La etiqueta "gemma4" no debe interpretarse como una certificacion oficial de Google; conviene verificar el origen real de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/hogwarts-lab/hogwarts-r2-v7
- Resultados de busqueda web: sin relevancia tecnica (remiten a la franquicia Harry Potter y no aportan informacion sobre el modelo).
