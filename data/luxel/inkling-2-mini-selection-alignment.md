# Luxel/inkling-2-mini-selection-alignment

## Resumen

Luxel/inkling-2-mini-selection-alignment es un conjunto de coeficientes de interpretabilidad (probes de activacion) publicado por el usuario Luxel sobre el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo generativo en si mismo, sino un estimador que, a partir de las activaciones internas de Inkling 2 Mini en una unica posicion de token, intenta recuperar una palabra que el modelo esta "seleccionando" mientras responde a una pregunta distinta sobre ella. El repositorio pesa 0,1 GB y contiene pesos en safetensors (float16) mas logica de inferencia descrita en la model card.

El interes tecnico reside en que la proyeccion no recibe prompt, opciones de respuesta, otra pregunta ni llamadas previas: solo ve un estado oculto concreto y unos bloques guardados. Esto lo convierte en una herramienta de probing de mecanismos internos (activation probing) para estudiar fenomenos de competicion entre respuestas en modelos de lenguaje, no en un asistente desplegable. Su licencia MIT y la ausencia de datos privados de competicion lo hacen reproducible para investigacion.

Al estar vinculado a un modelo base concreto (revision 5703cc202c340ac1bfcaa761345d5fd4cfc1d21c), su utilidad practica depende por completo de disponer de Inkling 2 Mini y de reproducir exactamente el pipeline de visitas y normalizacion descrito. No hay informacion publica sobre parametros, contexto o benchmarks del propio estimador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion ridge sobre activaciones de un transformer (modelo base: thinkingmachines/Inkling-2-Mini); no es un modelo generativo |
| Parametros totales | no disponible (el repo pesa 0,1 GB; seis matrices almacenadas en float16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base Inkling 2 Mini) |
| Tipos de cuantizacion | no disponible; los pesos se almacenan en float16 y la inferencia se hace en float32 con cast a bfloat16 |
| Idiomas soportados | no disponible (la calibracion usa palabras en ingles de WordNet 3.0) |
| Licencia | MIT |
| Formato de pesos | safetensors (weights.safetensors, SHA-256 85f20fd2046b441e6f642996964a8eec202a1ac439814967091ba965bd793986) |

## Arquitectura y entrenamiento

El estimador no es una red neuronal entrenada de extremo a extremo, sino un conjunto de mapas lineales (ridge) que operan sobre estados ocultos de Inkling 2 Mini. En las visitas 45, 46 y 47 se calcula una puntuacion escalar de compuerta (gate) aplanando los bloques 2 y 3 tras normalizacion RMS, multiplicando por gate.weight, sumando gate.bias y exigiendo un umbral de 0,5. La entrada evita parches de imagen probables usando la norma del bloque de embedding. Para cada una de las dos fuentes (s=42 y la visita actual v) se normaliza el bloque 3 o el estado h por RMS, se resta v.s.center y se multiplica por la derecha por v.s.matrix; se suman ambos resultados y se anade v.bias. Todo el calculo se hace en float32 (epsilon 1e-6 para RMS) y se castea a bfloat16 antes de aplicar la normalizacion final y la proyeccion al vocabulario de Inkling.

La calibracion se genero con 4.096 pantallas de dos palabras y 8.192 cadenas de tokenizador distintas (incluidos fragmentos), con dos peticiones de nombrado y seis peticiones de otras operaciones, repartidas en 16 disenos y 32 tipos de instruccion. Cada palabra de calibracion aporto una direccion de entrada normalizada rotada hacia el espacio de salida mediante alineamiento Procrustes ortogonal, y un estado centrado de la peticion directa de nombrado; si el modelo fallaba la peticion directa se usaba la direccion de salida centrada de su palabra. Los coeficientes fueron 0,45 y 0,15. Se anadio una proyeccion ridge de las salidas de atencion de la visita 41 sobre la parte intra-pantalla del objetivo, y se ajustaron los mapas desde los dos estados entrantes con penalizacion ridge de 0,2 y un prior hacia el estado posterior. La compuerta se entreno con un conjunto separado de palabras escritas y dibujadas, peticiones de nombrado, preguntas de propiedades y texto y fotografias no relacionadas. No se uso ningun dato privado de competicion.

## Capacidades

- Estimacion de una palabra "seleccionada" a partir de una unica posicion de activacion de Inkling 2 Mini.
- Funciona como sonda de interpretabilidad (activation probing), no como generador de texto.
- Compuerta binaria (umbral 0,5) que decide si la posicion corresponde a una seleccion de palabra o a otro tipo de calculo.
- Filtro de ortografia sobre los 192 logits mas altos en la "competition lens".
- Modo de desempate: si las dos ortografias distintas lideres estan a menos de 0,25 logits, conserva el token lider original y anade hasta siete estimaciones de palabra seleccionada antes de rellenar la linea; en caso contrario toma las diez primeras ortografias validas distintas.
- No recibe prompt, opciones de respuesta, otra pregunta ni llamadas previas: toda la senal proviene del estado oculto actual.
- No incluye la correccion prismane16 v9 (MIT) usada por el lector de referencia; hay que obtenerla por separado.
- No soporta tool calling, agentes, vision ni audio por si mismo (depende de las capacidades del modelo base).

## Casos de uso

- Investigacion de mecanismos internos: usar el estimador para comprobar si, cuando Inkling 2 Mini responde a una pregunta sobre una palabra, su estado oculto contiene informacion recuperable de esa palabra en una posicion concreta, sin acceso al prompt.
- Estudios de competicion entre respuestas: analizar casos en los que dos ortografias compiten (diferencia menor de 0,25 logits) y observar como el estimador desempata y anade hasta siete candidatos.
- Auditoria de sesgos de seleccion: detectar situaciones en las que el estimador favorece un distractor impreso, omite un concepto implicito o suprime la respuesta inmediata, documentando la sensibilidad al fraseo y a la posicion de lectura.
- Validacion de pipelines de interpretabilidad: reproducir el protocolo de visitas (41, 42, 45, 46, 47), normalizacion RMS y cast a bfloat16 para verificar resultados frente al SHA-256 publicado.
- Analisis de robustez multimodal: emplear la compuerta basada en la norma del bloque de embedding para separar posiciones de texto de posibles parches de imagen en entradas con fotografias.
- Docencia y reproduccion cientifica: servir como ejemplo reproducible (MIT, sin datos privados) de como construir una sonda lineal con Procrustes y ridge sobre activaciones de un transformer.
- Evaluacion comparativa de lectores: contrastar este estimador con el lector de referencia que usa la correccion prismane16 v9 y medir el impacto de dicha correccion en las predicciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el protocolo de calibracion (4.096 pantallas, 8.192 cadenas de tokenizador, 16 disenos, 32 tipos de instruccion) y los hiperparametros (coeficientes 0,45 y 0,15; ridge 0,2; umbral de compuerta 0,5; epsilon RMS 1e-6), sin metricas de exactitud ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada: no disponible para el estimador en si (repo de 0,1 GB, seis matrices en float16); el requisito real lo marca Inkling 2 Mini, cuyas especificaciones no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible; al operar en float32 sobre estados ocultos, se recomienda una GPU con soporte bfloat16 y suficiente memoria para cargar el modelo base.
- Cabe en GPU de consumo: no disponible, dependera del tamano de Inkling 2 Mini.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; la model card describe un pipeline manual en PyTorch con visitas concretas y calculo en float32.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luxel/inkling-2-mini-selection-alignment | Sonda de interpretabilidad sobre Inkling 2 Mini | no disponible (0,1 GB en float16) | no disponible | MIT | Hugging Face |
| prismane16/inkling2-mini-corrected-lens | Lente/lector corregido para Inkling 2 Mini | no disponible | no disponible | MIT | Hugging Face |
| thinkingmachines/Inkling-2-Mini | Modelo base generativo | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de parametros de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- El estimador puede favorecer un distractor impreso, pasar por alto un concepto implicito o suprimir la respuesta inmediata.
- Es sensible al fraseo y a la posicion de lectura; pequenos cambios en el texto pueden alterar la prediccion.
- Sus predicciones por si solas no establecen un mecanismo causal ni identifican una tarea de competicion oculta.
- Depende de una revision concreta del modelo base (5703cc202c340ac1bfcaa761345d5fd4cfc1d21c); otras revisiones pueden invalidar los resultados.
- No incluye la correccion prismane16 v9 necesaria para el lector de referencia; sin ella, las predicciones pueden diferir.
- La calibracion usa palabras en ingles de WordNet 3.0 y fotografias de COCO 2017 (CC BY 2.0); no hay garantia de generalizacion a otros idiomas o dominios.
- No se distribuyen imagenes, listas de palabras originales ni pesos de Inkling; el uso comercial esta permitido por MIT, pero las fuentes de calibracion conservan sus propias licencias.
- El calculo debe hacerse en float32 (epsilon 1e-6) y castearse a bfloat16; hacerlo en otra precision puede degradar la fidelidad del resultado.
- No es un modelo desplegable como asistente: carece de pipeline, soporte de tool calling y capacidades generativas propias.

## Enlaces

- Hugging Face: https://huggingface.co/Luxel/inkling-2-mini-selection-alignment
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Correccion prismane16 v9: https://huggingface.co/prismane16/inkling2-mini-corrected-lens/tree/886c0e68749189e3c9d721569d3b21e2e47f732f
- Princeton WordNet 3.0: https://wordnet.princeton.edu/
- Microsoft COCO: https://cocodataset.org/#download
- Licencia CC BY 2.0: https://creativecommons.org/licenses/by/2.0/
