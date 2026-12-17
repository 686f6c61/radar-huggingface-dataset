# artificiallouis/SYNTHSCAN-NO-v2

## Resumen

SYNTHSCAN-NO-v2 es un clasificador de texto especializado en la deteccion de texto generado por IA en noruego (bokmal y nynorsk), desarrollado por el usuario artificiallouis y publicado en Hugging Face bajo el identificador artificiallouis/SYNTHSCAN-NO-v2. Se trata de un fine-tuning de FacebookAI/xlm-roberta-large, un transformer encoder multilingue de tipo RoBERTa, orientado a una tarea concreta de clasificacion binaria o de scoring: distinguir contenido humano de contenido sintetico en las dos variantes escritas del noruego.

El modelo se enmarca en la linea SYNTHSCAN, una familia de detectores de texto IA por idioma, y resulta relevante porque la deteccion de texto generado por modelos grandes en lenguas de menor recursos —como el noruego— es un problema poco cubierto por las herramientas comerciales, que suelen centrarse en ingles. El repositorio ocupa aproximadamente 0,2 GB, lo que corresponde a los pesos de un encoder grande en formato safetensors.

El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos. La licencia es una licencia propia denominada synthscan-research, no una licencia open source estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large, fine-tuning para clasificacion) |
| Parametros totales | no disponible (modelo base XLM-RoBERTa large, del orden de 560 M; no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | nb (noruego bokmal), nn (noruego nynorsk) |
| Licencia | synthscan-research (licencia propia, acceso restringido) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-large, un encoder transformer multilingue preentrenado con enmascaramiento de tokens sobre 100 idiomas. Sobre esa base se ha realizado un fine-tuning de clasificacion de texto (pipeline text-classification) para la tarea de deteccion de texto sintetico en noruego. Los tags del repositorio mencionan tambien intfloat/multilingual-e5-large como modelo base adicional, lo que sugiere que pudo utilizarse como encoder de referencia o en la construccion del pipeline de datos, aunque la ficha no detalla el papel exacto de cada base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas especificas. Al tratarse de un modelo de clasificacion y no de generacion, no aplican mecanismos como decodificacion especulativa o attention linear. El tamano del repositorio (0,2 GB) es coherente con un checkpoint de encoder grande en precision de 16 bits.

## Capacidades

- Clasificacion de texto: asigna una puntuacion o etiqueta indicando si un texto es humano o generado por IA.
- Deteccion especifica para noruego en sus dos variantes estandar, bokmal (nb) y nynorsk (nn).
- Procesamiento de fragmentos de texto de longitud moderada, limitada por la ventana de contexto del encoder base (no documentada).
- Integracion sencilla en pipelines de Hugging Face mediante la tarea text-classification.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No dispone de soporte documentado de tool calling, function calling ni comportamiento de agente.
- Capacidad multilingue limitada a los idiomas declarados (nb, nn); no se garantiza su comportamiento en otras lenguas.

## Casos de uso

- Moderacion de contenido en plataformas noruegas: el modelo puede puntuar envios de usuarios y marcar automaticamente aquellos con alta probabilidad de haber sido generados por IA, ayudando a aplicar politicas de contenido sintetico en foros, comentarios o formularios.
- Verificacion de trabajos academicos: universidades y centros de formacion noruegos pueden integrar el clasificador en flujos de revision para senalar ensayos o tareas con indicios de redaccion automatizada, siempre como una senal adicional y no como prueba definitiva.
- Control de calidad en medios de comunicacion: redacciones que reciben articulos de colaboradores o notas de prensa pueden pasar los textos por el modelo para detectar contenido generado automaticamente antes de su publicacion.
- Deteccion de resenas falsas en comercio electronico: el clasificador puede analizar resenas de productos en noruego y priorizar para revision humana aquellas con alta probabilidad de ser sinteticas, reduciendo el coste de moderacion manual.
- Analisis de encuestas y respuestas abiertas: en estudios de opinion o investigacion social, el modelo permite filtrar respuestas generadas por IA en cuestionarios abiertos, mejorando la validez de los datos recogidos.
- Filtrado de datasets para entrenamiento: equipos que construyen corpus en noruego pueden usar el detector para limpiar datos web y eliminar texto generado por modelos, evitando contaminacion en futuros entrenamientos.
- Monitorizacion de spam en correo y mensajeria: integrado en un pipeline de procesamiento, el modelo puede etiquetar mensajes masivos en noruego con indicios de generacion automatica para su clasificacion posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1 y 2 GB en precision FP16 para un encoder grande de ~560 M de parametros; en CPU es viable con latencias de decenas de milisegundos por fragmento.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas, aunque el modelo no aprovecha el paralelismo masivo de las GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: inferencia con transformers (PyTorch), exportacion a ONNX Runtime, y servidores de inferencia como TGI o vLLM (aunque vLLM esta orientado a modelos generativos, puede servir clasificadores con limitaciones). Para despliegues ligeros en CPU, ONNX o TorchScript son las opciones mas razonables.
- Latencia y throughput estimados: no disponibles; al ser un encoder de ~560 M, se esperan decenas de milisegundos por peticion en GPU y cientos de milisegundos en CPU, con throughput alto en lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SYNTHSCAN-NO-v2 | ~560 M (base XLM-R large) | no disponible | Deteccion de texto IA | nb, nn | synthscan-research | Gated en Hugging Face |
| XLM-RoBERTa large (base) | ~560 M | 512 tokens (tipico) | Clasificacion general | 100 idiomas | MIT | Publico |
| Detectores de texto IA en ingles (p. ej. familia RoBERTa-based) | 125 M - 560 M | 512 tokens (tipico) | Deteccion de texto IA | Ingles | variables | Publicos en su mayoria |
| Herramientas comerciales de deteccion (GPTZero, Originality.ai) | no disponible | no disponible | Deteccion de texto IA | Multiples | propietaria | API de pago |

La ventaja diferencial de SYNTHSCAN-NO-v2 es su especializacion en noruego, un nicho poco cubierto por los detectores comerciales y por la mayoria de modelos academicos publicados, que se centran en ingles. Como contrapartida, su acceso restringido y su licencia de investigacion limitan su adopcion en produccion comercial.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse sobre datos en noruego, el rendimiento puede degradarse en dialectos, jerga o registros informales poco representados.
- Riesgo de alucinacion: no aplica como tal al ser un clasificador, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion, especialmente en textos humanos muy formales o en textos IA editados manualmente.
- Limitaciones de contexto o idioma: solo cubre nb y nn; no se garantiza su comportamiento en sami, kven ni en mezclas de noruego con ingles.
- Restricciones de licencia: la licencia synthscan-research y el acceso gated implican que el uso comercial puede estar restringido o requerir autorizacion expresa; debe revisarse antes de integrarlo en productos.
- Caveat para produccion: los detectores de texto IA tienen tasas de error no despreciables y no deben usarse como unica prueba en decisiones academicas, legales o disciplinarias; se recomienda combinarlos con revision humana y otros indicios.
- El modelo no documenta la longitud maxima de secuencia soportada, por lo que textos largos deberan trocearse en fragmentos y agregar sus puntuaciones.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v2
- Modelo base XLM-RoBERTa large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo base multilingual-e5-large: https://huggingface.co/intfloat/multilingual-e5-large
