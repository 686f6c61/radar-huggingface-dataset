# artificiallouis/SYNTHSCAN-NO-v1.5

## Resumen

SYNTHSCAN-NO-v1.5 es un clasificador de texto para deteccion de texto generado por IA en noruego, desarrollado por el usuario artificiallouis y publicado en Hugging Face. Se trata de un fine-tuning sobre FacebookAI/xlm-roberta-large, un encoder transformer multilingue de 560 millones de parametros, con la etiqueta `text-classification` y salida binaria o de puntuacion orientada a discriminar texto humano frente a texto sintetico en bokmal y nynorsk.

El modelo aparece marcado como `deprecated` en sus propios tags y su acceso es restringido (gated): es necesario aceptar condiciones en la pagina de Hugging Face antes de descargar los pesos. El repositorio ocupa aproximadamente 0,2 GB en formato safetensors y PyTorch, lo que es coherente con pesos en precision reducida de un backbone de ese tamano. La licencia es `synthscan-research`, una licencia propia de tipo "other" que no es de codigo abierto estandar.

Su relevancia es acotada: se trata de una pieza de investigacion con cero descargas y cero likes en el momento de la consulta, orientada a un nicho concreto (deteccion de texto sintetico en noruego) y no a un uso general. Resulta util como referencia para quien necesite un detector especifico para las dos variantes escritas del noruego, pero su estado deprecado y su acceso restringido lo hacen poco adecuado como dependencia de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de FacebookAI/xlm-roberta-large) |
| Parametros totales | 560 millones (heredados de xlm-roberta-large; no se detalla en la ficha del repositorio) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors y PyTorch; el repo ocupa 0,2 GB) |
| Idiomas soportados | Noruego bokmal (nb) y noruego nynorsk (nn) |
| Licencia | synthscan-research (categoria "other") |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-large, un encoder transformer de tipo RoBERTa entrenado de forma multilingue con enmascarado de palabras y sin objetivo de generacion autoregresiva. Al tratarse de un fine-tuning para clasificacion, la cabeza de modelado de lenguaje se sustituye por una cabeza de clasificacion de secuencia, y el resultado es un modelo que asigna una puntuacion a una entrada de texto completa, no que genere texto.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del corpus de fine-tuning, ni si se aplicaron tecnicas de ajuste como DPO o RLHF (poco habituales en clasificadores). Tampoco se documenta si el entrenamiento fue supervisado con pares texto humano/texto generado, aunque la tarea declarada (`ai-text-detection`) apunta a ese esquema. La ficha tambien lista intfloat/multilingual-e5-large como segundo modelo base, algo que sugiere que el pipeline de entrenamiento o la evaluacion pudieron involucrar ese encoder como referencia o como componente adicional, pero el repositorio no aclara su papel exacto.

## Capacidades

- Clasificacion de texto para deteccion de contenido generado por IA, con etiqueta de pipeline `text-classification`.
- Especializacion en noruego en sus dos variantes escritas oficiales: bokmal (nb) y nynorsk (nn).
- Procesamiento de entradas de texto completo con un encoder multilingue como base, lo que le otorga cobertura potencial de otros idiomas derivados del preentrenamiento de XLM-R, aunque solo nb y nn estan declarados.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling ni capacidades de agente, al ser un modelo de clasificacion.
- No soporta vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al preentrenamiento heredado de XLM-R; no se documenta evaluacion fuera de noruego.

## Casos de uso

- Moderacion de contenido en plataformas noruegas: el modelo puede puntuar envios de texto y marcar aquellos con alta probabilidad de haber sido generados por IA, integrándose en un pipeline de revision previa a la publicacion en foros o comentarios.
- Deteccion de fraude en formularios: en la recepcion de solicitudes o reclamaciones en noruego, el clasificador puede servir como senal adicional para identificar textos producidos de forma masiva por herramientas generativas.
- Filtrado de resenas falsas en comercio electronico: aplicado sobre resenas en bokmal o nynorsk, permite priorizar manualmente las sospechosas antes de aplicar sanciones o retirar contenido.
- Investigacion academica sobre deteccion de texto sintetico: como baseline especifico para noruego en estudios comparativos frente a detectores multilingues genericos.
- Control de calidad en datasets: al construir corpus de entrenamiento en noruego, el modelo puede usarse para auditar y retirar muestras que puedan ser generadas por IA.
- Analisis de medios y verificacion periodistica: como primera pasada de triaje sobre articulos o comunicados en noruego para senalar posibles textos automatizados antes de la verificacion humana.
- Evaluacion de sistemas de generacion en noruego: para medir la "humanidad" percibida de las salidas de modelos de lenguaje afinados en nb/nn dentro de un banco de pruebas interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un backbone XLM-R large de 560 millones de parametros con pesos en safetensors de 0,2 GB sugiere que los pesos publicados estan en precision reducida (probablemente fp16 o int8). En fp16 se requeririan del orden de 1,1-1,5 GB de VRAM, y en int8 alrededor de 0,6-0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente para inferencia en lotes pequenos; una A100, H100 o L40S permite procesar lotes grandes con alta tasa de secuencias por segundo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, y en GPUs integradas con al menos 4 GB dedicados.
- Opciones de despliegue: el repositorio esta en safetensors/PyTorch, por lo que se puede servir con Transformers y, si se exporta, con TGI o vLLM en modo clasificador. Para CPU, requiere conversion a ONNX o a un formato llameante compatible; no se proporcionan ficheros GGUF.
- Latencia y throughput: no disponibles. Al ser un encoder, la latencia tipica de un XLM-R large en GPU moderna es del orden de decenas de milisegundos para secuencias medias, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| artificiallouis/SYNTHSCAN-NO-v1.5 | 560 M (XLM-R large) | No disponible | Deteccion de texto IA en noruego | synthscan-research (other, acceso restringido) | Gated en Hugging Face |
| FacebookAI/xlm-roberta-large | 560 M | 512 tokens (configuracion estandar de XLM-R) | Encoder multilingue de proposito general | MIT (en el modelo original) | Abierto en Hugging Face |
| intfloat/multilingual-e5-large | 560 M | 512 tokens | Embeddings multilingues | MIT (en el modelo original) | Abierto en Hugging Face |
| Detectores generales de texto IA en ingles (p. ej. RoBERTa-base fine-tuned) | 125 M | 512 tokens | Deteccion de texto IA | Variable segun autor | Variable |

No se dispone de comparativas de rendimiento cuantitativas: no hay resultados publicados de SYNTHSCAN-NO-v1.5 que permitan contrastarlo con alternativas especificas para noruego. Los modelos de la tabla son los referenciados como base o familia, no necesariamente comparables en calidad de deteccion.

## Limitaciones y advertencias

- El propio repositorio etiqueta el modelo como `deprecated`, lo que indica que el autor no garantiza su mantenimiento ni recomienda su uso continuado.
- El acceso es restringido: hay que aceptar condiciones en Hugging Face, lo que impide su uso directo en pipelines automatizados sin gestion previa de credenciales.
- La licencia `synthscan-research` no es una licencia de codigo abierto estandar y condiciona el uso a terminos propios; no se detalla en la informacion disponible si permite uso comercial, por lo que debe asumirse que requiere revision legal previa.
- Solo declara noruego bokmal y nynorsk; no hay evaluacion de robustez frente a mezclas de idiomas, errores tipograficos o jerga.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si de falsos positivos y falsos negativos. Los detectores de texto IA son vulnerables a parafraseo adversarial y a generadores no vistos en el entrenamiento.
- Cero descargas y cero likes en el momento de la consulta: no existe evidencia publica de uso ni validacion por terceros.
- No se documentan sesgos conocidos ni resultados de evaluacion, lo que impide anticipar su comportamiento en dominios especializados (legal, medico, tecnico).
- No es un modelo generativo: no puede sustituir a un LLM en tareas de redaccion o razonamiento, solo se emplea como clasificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v1.5
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo base secundario listado: https://huggingface.co/intfloat/multilingual-e5-large
