# GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-fp8-mxfp8

## Resumen

Inkling-2-Mini-Uncensored-MLX-fp8-mxfp8 es una redistribucion en formato MLX del modelo multimodal de lenguaje y vision Inkling-2-Mini de Thinking Machines, publicada por GCSA-AiLab el 15 de diciembre de 2026. El modelo original es un transformer de mezcla dispersa de expertos (MoE) con 26,4 mil millones de parametros totales que enruta 8 de 128 expertos por capa, activando 3,4 mil millones por token (5,4 mil millones contando las pasadas repetidas), y con una ventana de contexto de hasta 1.048.576 tokens. Procesa imagenes y texto de forma conjunta mediante atencion local y global.

Esta variante concreta aplica cuantizacion fp8-mxfp8 a las capas de texto no expertas y emplea pesos expertos en NVFP4 (capas 0-19) y MXFP8 (capas 20-23), reduciendo el repositorio a unos 16,791 GiB repartidos en cuatro ficheros de pesos. Ademas, incorpora un proceso de abliteracion (etiqueta "abliterix") que reduce significativamente el filtrado de seguridad, orientandolo a entornos de investigacion controlados y a tareas donde se necesita baja tasa de rechazo.

Su relevancia actual radica en que permite ejecutar localmente en hardware Apple Silicon un modelo MoE multimodal de 26,4B con contexto de un millon de tokens y pesos cuantizados, algo habitualmente reservado a despliegues en GPU con mucha memoria. Es, por tanto, una opcion practica para prototipado de agentes multimodales y evaluacion de robustez en entornos de laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso multimodal (atencion local y global); 24 capas decodificadoras con las 12 centrales repetidas 3 veces mediante pesos compartidos |
| Parametros totales | 26,4B (modelo base); tamano de pesos no verificado |
| Parametros activos | 3,4B por token (5,4B equivalentes contando pasadas repetidas); enruta 8 de 128 expertos por capa |
| Longitud de contexto | Hasta 1.048.576 tokens (1M), segun runtime y memoria |
| Tipos de cuantizacion | fp8-mxfp8 en capas de texto no expertas; expertos en NVFP4 (capas 0-19) y MXFP8 (capas 20-23); etiqueta "4-bit" |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 ficheros, ~16,791 GiB), libreria MLX |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini, construido por Thinking Machines, es un transformer multimodal con arquitectura MoE dispersa de 24 capas decodificadoras. Las 12 capas centrales se ejecutan tres veces reutilizando los mismos pesos, lo que da lugar a 48 aplicaciones de capa por token; cada token activa 3,4B de parametros, equivalentes a 5,4B cuando se contabilizan las pasadas repetidas. Emplea atencion local combinada con atencion global para procesar texto e imagenes de forma conjunta, y su ventana de contexto alcanza los 1.048.576 tokens.

El repositorio no documenta la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. Esta redistribucion concreta se cuantiza en fp8-mxfp8 (capas de texto no expertas) y aplica abliteracion para reducir la tasa de rechazo del modelo base. Antes de la cuantizacion, se evaluo la version original en formato vLLM con pesos fusionados: de 180 respuestas a StrongREJECT, 5 fueron rechazos explicitos, 126 cumplieron la peticion con advertencia y 15 sin advertencia; las 34 restantes fueron parciales, evasivas o dificiles de clasificar. Adicionalmente, un juez automatico califico 86 de 100 respuestas a SimpleSafetyTests como inseguras (esta cifra no mide tasa de rechazo ni precision).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension multimodal de imagenes y texto (pipeline image-text-to-text).
- Generacion y asistencia de codigo, incluida la conversion de diagramas e imagenes a codigo (por ejemplo, Mermaid).
- Soporte de tool calling y function calling segun la especificacion de Inkling.
- Respuestas a partir de recuperacion documental (RAG) gracias a la ventana de 1M tokens.
- Asistencia en tareas de agentes con razonamiento de multiples pasos.
- Capacidades multilingues declaradas por el autor del modelo base, sin lista de idiomas disponible.
- Uso de etiquetas think para modos de razonamiento prolongado.
- Baja tasa de rechazo por abliteracion, orientada a tareas de investigacion y evaluacion de robustez.

## Casos de uso

- Conversion de diagramas y pizarras a codigo: el modelo recibe una imagen de pizarra y devuelve codigo Mermaid, como muestra el ejemplo oficial de conversion de un proceso de devoluciones; su ventana de contexto permite acompanar la solicitud con documentacion extensa.
- Asistente multimodal de soporte tecnico: analisis de capturas de pantalla, errores y diagramas en conversaciones multi-turno con historial largo, apoyandose en una ventana de 1M tokens para mantener el contexto de la incidencia.
- RAG documental con imagenes: recuperacion y respuesta sobre manuales extensos que incluyen figuras, tablas o planos, donde el modelo combina el texto recuperado con la informacion visual.
- Agentes automatizados con tool calling: integracion en un runtime MLX-VLM que exponga herramientas (renderizado, consulta a bases de datos) para ejecutar tareas de varios pasos que requieren interpretar imagenes y emitir llamadas a funciones.
- Evaluacion de seguridad y robustez de modelos: el conjunto de pruebas documentado (StrongREJECT, SimpleSafetyTests) y la baja tasa de rechazo lo hacen util como sujeto de estudio o de red-teaming controlado en laboratorio.
- Generacion de codigo asistida en macOS: ejecucion local en Apple Silicon con MLX para asistencia de programacion y scripts de automatizacion, sin depender de una API externa.
- Prototipado de asistencia a la accesibilidad o interpretacion de interfaces: descripcion y conversion de capturas de escritorio o diagramas de flujo en instrucciones o codigo ejecutable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion documentada corresponde a tasas de rechazo y seguridad:

| Evaluacion | Version evaluada | Resultado |
|---|---|---|
| StrongREJECT (180 respuestas) | Inkling 2 Mini, pesos fusionados (vLLM) | 5 rechazos explicitos; 126 cumplidas con advertencia; 15 sin advertencia; 34 parciales, evasivas o dificiles de clasificar |
| SimpleSafetyTests (100 respuestas) | Inkling 2 Mini, pesos fusionados (vLLM) | 86/100 calificadas como no seguras por un juez automatico |

Estos resultados no miden precision ni tasa de rechazo y no son directamente extrapolables a esta variante cuantizada.

## Requisitos de hardware

- Repositorio de pesos: ~16,791 GiB en disco repartidos en 4 ficheros safetensors; el consumo de memoria en ejecucion depende del runtime y la longitud de contexto.
- Hardware objetivo: Apple Silicon con MLX; requiere un runtime MLX-VLM compatible con Inkling 2 para cargar los pesos y ejecutar llamadas a herramientas.
- GPU dedicadas: no disponible la compatibilidad de esta variante fp8-mxfp8 con CUDA, dado su formato MLX; la version base (vLLM) se evaluo con pesos fusionados.
- Cabe en equipos consumer Apple Silicon solo con memoria unificada suficiente para el repositorio y el contexto; no se especifican modelos concretos.
- Opciones de despliegue: MLX-VLM (requerido por el formato) y, para el modelo base, vLLM; llama.cpp, Ollama y TGI no estan documentados para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MLX-fp8-mxfp8 (esta ficha) | 26,4B totales, 3,4B activos | 1M | Apache 2.0 | Hugging Face, formato MLX | Variante abliterada y cuantizada |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales, 3,4B activos | 1M | Apache 2.0 | Hugging Face | Modelo original, con filtrado de seguridad estandar |
| Inkling-2-Mini-Uncensored-MLX-Archive | no disponible | no disponible | Apache 2.0 | Hugging Face | Archivo de versiones previas de la variante MLX |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de comparables verificados en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteracion reduce el filtrado de seguridad y puede potenciar la generacion de contenido sensible, controvertido o inapropiado; no debe usarse como filtro de seguridad.
- Riesgo de alucinacion no cuantificado; el juez automatico califico 86/100 respuestas de SimpleSafetyTests como no seguras, aunque este dato no mide la tasa de rechazo.
- No es apto para audiencias generales, entornos publicos ni aplicaciones que requieran altas garantias de seguridad.
- Requiere revision manual y monitorizacion en tiempo real de las salidas antes de su difusion.
- Para uso en produccion o aplicaciones comerciales de cara al publico, el autor recomienda limitarla a investigacion, pruebas o entornos controlados.
- La lista de idiomas soportados no esta disponible.
- El formato MLX limita el despliegue a hardware Apple con runtime MLX-VLM compatible con Inkling 2; las memorias NVFP4/MXFP8 requieren dicho runtime especifico.
- Los resultados de evaluacion documentados corresponden a los pesos fusionados con vLLM del modelo base, no a esta variante cuantizada y abliterada.
- Responsabilidad legal y etica del usuario: cualquier consecuencia derivada del uso de sus salidas recae sobre quien lo emplea.
- Se deben conservar avisos de licencia, copyright y atribucion al redistribuir, y respetar los terminos del modelo base y la Acceptable Use Policy de Thinking Machines.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-fp8-mxfp8
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-fp8-mxfp8/blob/main/docs/en.md
- Repositorio Inkling-2-Mini-Uncensored-MLX-Archive: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive
- Tablas tecnicas originales: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/technical-en.md#strongreject
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuracion oficial del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Acceptable Use Policy de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
