# local-factories/lip-reader

## Resumen

`local-factories/lip-reader` es una copia sin modificaciones de los pesos preentrenados `pretrain_AVA_CVPR.model` publicados junto al articulo "A Light Weight Model for Active Speaker Detection" (Liao et al., CVPR 2023). No se trata de un modelo de lenguaje, sino de un detector de hablante activo (active speaker detection, ASD) que combina informacion audiovisual para determinar que persona de un video esta hablando en cada instante. El repositorio de Hugging Face lo mantiene la organizacion `local-factories` unicamente como espejo de descarga fiable del fichero original alojado en GitHub.

El modelo resuelve el problema de identificar al interlocutor activo en grabaciones con multiples personas (reuniones, entrevistas, podcasts), una tarea previa habitual en pipelines de diarizacion, transcripcion selectiva o edicion automatica de video. Su relevancia actual radica en su tamano reducido: el fichero de pesos ocupa 4.175.289 bytes (aproximadamente 4,2 MB), lo que lo hace apto para despliegue en entornos con recursos limitados o incluso en tiempo real sobre CPU.

La ficha se limita a lo que declara la model card del espejo: no hay informacion sobre arquitectura interna detallada, contexto, cuantizaciones ni benchmarks publicados en el propio repositorio. Los creditos del modelo pertenecen a sus autores originales; esta copia no ha sido modificada ni avalada por ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de deteccion de hablante activo basado en el articulo Light-ASD, CVPR 2023) |
| Parametros totales | no disponible (pesos de 4.175.289 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas audiovisuales, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo audiovisual, independiente del idioma en teoria) |
| Licencia | MIT |
| Formato de pesos | fichero `.model` (checkpoint PyTorch, `pretrain_AVA_CVPR.model`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Segun la referencia al articulo "A Light Weight Model for Active Speaker Detection" (CVPR 2023), se trata de un modelo ligero de deteccion de hablante activo que combina pistas visuales (movimiento de labios) y auditivas para clasificar si un rostro concreto esta hablando. No se detalla en la informacion proporcionada el numero de capas, el tipo de backbone ni la estrategia de fusion audiovisual.

Los pesos se entrenaron sobre el conjunto AVA-ActiveSpeaker, publicado por Google Inc. bajo licencia CC BY 4.0. No se especifican en la model card el numero de tokens, horas de video, composicion exacta del dataset, ni si se aplicaron tecnicas de ajuste fino adicionales (RLHF, DPO u otras). Tampoco se documentan innovaciones tecnicas concretas mas alla de la propia propuesta del articulo.

## Capacidades

- Deteccion de hablante activo: clasifica, para cada rostro detectado en un fotograma o ventana temporal, si la persona esta hablando.
- Procesamiento audiovisual: utiliza senales visuales (labios) y, segun el articulo, pistas de audio para la decision.
- Modelo ligero: el tamano de pesos (aproximadamente 4,2 MB) permite inferencia con requisitos minimos de memoria.
- Integrable en pipelines de vision: pensado para alimentar etapas posteriores como diarizacion, transcripcion o edicion.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multilingues en el sentido textual.

## Casos de uso

- Diarizacion de reuniones: usar el modelo para etiquetar que participante habla en cada segmento antes de aplicar un sistema de reconocimiento de voz, reduciendo errores de asignacion de hablante.
- Edicion automatica de video multicamara: seleccionar el plano del interlocutor activo en entrevistas o podcasts, cambiando de camara en funcion de la deteccion.
- Transcripcion selectiva: procesar solo los segmentos en los que hay un hablante activo, ahorrando coste de ASR en grabaciones con silencios o ruido.
- Analitica de participacion: medir tiempos de habla por persona en reuniones o clases grabadas, generando informes de intervencion.
- Sistemas de subtitulado: asociar subtitulos al rostro correcto en contenido con multiples personas en pantalla.
- Prototipado en entornos con recursos limitados: al ocupar apenas unos megabytes, puede ejecutarse en dispositivos de borde o en CPU para pruebas de concepto de ASD.
- Preprocesado para modelos de lenguaje: alimentar pipelines multimodales que necesiten identificar al hablante antes de transcribir o resumir una conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye metricas (accuracy, mAP, AUC) ni comparaciones con otros detectores de hablante activo; el articulo original de CVPR 2023 podria contenerlas, pero no forman parte de los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos ocupan aproximadamente 4,2 MB, por lo que la memoria necesaria es minima (no disponible una cifra exacta).
- GPU recomendadas: cualquier GPU moderna es suficiente; no se especifican modelos concretos en la informacion disponible. El modelo esta disenado para ser ligero, por lo que una GPU de gama baja o incluso CPU deberia ser viable.
- Cabe en GPU de consumo: si, con margen amplio, dado el tamano de los pesos.
- Opciones de despliegue: al ser un checkpoint PyTorch (`.model`), requiere cargarlo con el codigo original de Light-ASD (https://github.com/Junhua-Liao/Light-ASD). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de otros detectores de hablante activo que permitan una comparacion rigurosa. Como referencia cualitativa, el propio articulo Light-ASD (CVPR 2023) se posiciona como una alternativa ligera frente a propuestas mas pesadas de ASD, pero no se dispone de cifras en esta ficha.

## Limitaciones y advertencias

- Es una copia no oficial: el repositorio no ha sido creado, modificado ni avalado por los autores originales; solo replica byte a byte el fichero `pretrain_AVA_CVPR.model`.
- Dependencia de codigo externo: para usar los pesos es necesario el codigo de Light-ASD; el repositorio de Hugging Face no incluye pipeline ni scripts de inferencia.
- Sin documentacion de sesgos: no se detallan sesgos conocidos del modelo ni del dataset AVA-ActiveSpeaker en la informacion disponible.
- Riesgo de falsos positivos/negativos: como cualquier detector de hablante activo, puede fallar con oclusiones, mala iluminacion, audio deficiente o rostros no frontales; no se cuantifica en la model card.
- Limitaciones de idioma: no se especifican; al ser audiovisual, en principio es independiente del idioma, pero no esta verificado en la informacion disponible.
- Licencia: MIT para los pesos, con la condicion de citar el articulo original si se usa. El dataset de entrenamiento (AVA-ActiveSpeaker) es CC BY 4.0 y conviene revisar sus terminos para usos derivados.
- Uso comercial: la licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del dataset y del codigo original antes de desplegar en produccion.
- Sin benchmarks publicados en el repositorio: no hay garantias cuantitativas de rendimiento documentadas en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/local-factories/lip-reader
- Codigo y pesos originales (Light-ASD): https://github.com/Junhua-Liao/Light-ASD
- Articulo: Liao, J., Duan, H., Feng, K., Zhao, W., Yang, Y., Chen, L. "A Light Weight Model for Active Speaker Detection", CVPR 2023, pp. 22932-22941.
- Dataset AVA-ActiveSpeaker (Google, CC BY 4.0): referencia citada en la model card, sin enlace directo en la informacion proporcionada.
