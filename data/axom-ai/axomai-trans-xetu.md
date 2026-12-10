# axom-ai/axomai-trans-xetu

## Resumen

AxomAI Trans Xetu es un modelo de traduccion automatica neuronal de tipo seq2seq desarrollado por axom-ai, especializado en la traduccion entre assames (as) e ingles (en). Se basa en la familia IndicTrans, una arquitectura encoder-decoder transformer disenada originalmente por AI4Bharat para lenguas del subcontinente indio, y aqui se presenta como una variante afinada y empaquetada bajo el sello "sovereign-ai" y "edge-ai" del autor. El modelo resuelve el problema de la traduccion de baja disponibilidad para el assames, una lengua indoaria hablada por unos 15 millones de personas en el noreste de la India y que cuenta con pocos recursos en herramientas comerciales.

Con 274.584.576 parametros totales (aproximadamente 275 millones), el modelo es lo bastante compacto como para desplegarse en hardware modesto o en el borde, lo que encaja con su etiqueta edge-ai. El repositorio ocupa 1,1 GB y distribuye los pesos en formato safetensors con codigo personalizado, lo que implica que la carga del modelo requiere confiar en implementaciones propias del autor. El acceso esta restringido: es necesario aceptar las condiciones en Hugging Face antes de descargarlo, y la licencia figura como "other", sin que se detallen sus terminos en la informacion disponible.

Su relevancia actual radica en la preservacion y digitalizacion de lenguas minorizadas mediante IA abierta, un nicho donde los grandes modelos multilingues genericos suelen rendir por debajo de los sistemas especializados. La ficha se basa exclusivamente en los metadatos publicados; no se dispone de model card extendida, datos de entrenamiento ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder seq2seq (familia IndicTrans) |
| Parametros totales | 274.584.576 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | assames (as), ingles (en) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo encoder-decoder orientada a traduccion automatica, heredada de IndicTrans. Esta familia se caracteriza por un encoder que procesa la secuencia fuente y un decoder autorregresivo que genera la traduccion, con atencion cruzada entre ambos. El tamano de 275 millones de parametros es coherente con las variantes compactas de IndicTrans, pensadas para inferencia eficiente y despliegue en entornos con recursos limitados. El tag custom_code indica que el repositorio incluye codigo propio para definir la arquitectura o el tokenizador, por lo que no basta con cargarlo mediante clases estandar de transformers sin revisar esa implementacion.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Los metadatos solo confirman la tarea (translation), la pipeline y los idiomas. Cualquier afirmacion sobre el proceso de entrenamiento seria especulativa y, por tanto, se omite.

## Capacidades

- Traduccion bidireccional assames-ingles e ingles-assames, segun los idiomas declarados en la model card.
- Generacion de texto seq2seq condicionada a la secuencia fuente (traduccion, no generacion libre).
- Procesamiento a nivel de frase y, presumiblemente, de parrafo, aunque la longitud maxima de contexto no esta documentada.
- Capacidad multilingue limitada estrictamente al par as-en; no se declaran otros idiomas.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documentan capacidades de vision, audio ni multimodalidad.
- Perfil orientado a edge-ai: tamano reducido apto para despliegue en dispositivos con pocos recursos.

## Casos de uso

- Traduccion de documentacion administrativa y educativa del assames al ingles: el modelo permite digitalizar y hacer accesible material publico escrito en assames, con un coste de inferencia bajo gracias a sus 275 millones de parametros.
- Localizacion de interfaces y contenidos web: integrado en un pipeline de traduccion, puede convertir cadenas de texto de productos digitales entre as y en de forma automatizada, reduciendo la dependencia de servicios en la nube.
- Atencion al ciudadano en el noreste de la India: un asistente que reciba consultas en assames y las traduzca al ingles para que un operador o un sistema posterior las procese, aprovechando el soporte nativo del par linguistico.
- Preservacion linguistica y corpus paralelos: uso del modelo para generar traducciones preliminares que luego se corrigen manualmente, acelerando la creacion de corpus as-en para investigacion.
- Investigacion en traduccion de bajos recursos: como linea base compacta para comparar tecnicas de aumento de datos, fine-tuning o destilacion en lenguas indoarias minorizadas.
- Despliegue en el borde o en entornos sin conectividad: por su tamano, puede ejecutarse en dispositivos locales o servidores modestos, util en escuelas o administraciones con infraestructura limitada.
- Subtitulado y transcripcion traducida: combinado con un sistema ASR para assames, puede traducir transcripciones al ingles en flujos de documentacion o medios locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos (275 M x 4 bytes), mas overhead de activaciones y tokenizador.
- VRAM estimada en fp16/bf16: en torno a 550 MB de pesos, con margen adicional para el decoder y la atencion.
- Cabe con holgura en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 e incluso GPUs integradas con suficiente memoria compartida.
- Ejecutable en CPU para cargas por lotes pequenas, dado el reducido numero de parametros.
- Opciones de despliegue: al usar custom_code, la via mas fiable es cargarlo con transformers y `trust_remote_code=True`; la conversion a GGUF para llama.cpp u Ollama no esta documentada y requeriria trabajo adicional por la arquitectura encoder-decoder.
- vLLM y TGI: compatibilidad no confirmada para esta arquitectura seq2seq con codigo personalizado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| AxomAI Trans Xetu | 274,6 M | no disponible | as, en | other | Restringido (gated) |
| IndicTrans2 (AI4Bharat) | Variantes de 200 M a 1 B | no disponible | 22 lenguas indias + en | MIT / open (segun variante) | Abierto |
| NLLB-200 distilled 600M | 600 M | 512 tokens | 200 lenguas | CC-BY-NC 4.0 | Abierto |
| MarianMT (Helsinki-NLP) | ~75 M por par | 512 tokens | Pares especificos | CC-BY 4.0 (variable) | Abierto |

La comparativa se ofrece a titulo orientativo a partir de conocimiento general de estos modelos; no se dispone de datos de rendimiento del modelo de axom-ai para establecer una comparacion cuantitativa. Frente a NLLB o MarianMT, la ventaja de AxomAI Trans Xetu seria la especializacion en el par as-en y su tamano reducido; la desventaja, la falta de transparencia sobre entrenamiento y evaluacion, y el acceso restringido.

## Limitaciones y advertencias

- Ausencia total de model card detallada: no hay informacion sobre datos de entrenamiento, evaluacion ni sesgos, lo que dificulta auditar su calidad.
- Riesgo de alucinacion y de traducciones infieles, especialmente en frases largas o dominios tecnicos no vistos durante el entrenamiento.
- Cobertura limitada a un unico par linguistico (as-en); no sirve para otras lenguas indias ni para traduccion multilingue general.
- Longitud de contexto desconocida: no se puede garantizar el comportamiento en documentos largos sin pruebas previas.
- Licencia "other" sin terminos publicados en la informacion disponible: es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la reproducibilidad y a la integracion en CI/CD.
- Uso de custom_code: implica ejecutar codigo del autor al cargar el modelo, con el riesgo de seguridad y mantenimiento asociado; conviene revisarlo antes de desplegarlo.
- Sin datos de benchmarks: no es posible comparar su calidad de traduccion con alternativas sin evaluacion propia.
- Posibles sesgos derivados de la composicion del corpus de entrenamiento (no documentada), especialmente en registros formales frente a coloquiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axom-ai/axomai-trans-xetu
- Perfil del autor en Hugging Face: https://huggingface.co/axom-ai
- Familia IndicTrans (referencia de arquitectura, AI4Bharat): https://github.com/AI4Bharat/IndicTrans2
- Paper IndicTrans2: https://arxiv.org/abs/2307.07656
