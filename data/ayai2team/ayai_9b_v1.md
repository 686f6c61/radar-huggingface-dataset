# AyAI2Team/AyAI_9B_v1

## Resumen

AyAI 9B v1 es un modelo de generacion de texto de 9.197.093.888 parametros (9,2B), desarrollado por AyAI2Team como un ajuste fino orientado a razonamiento sobre el modelo base unsloth/Qwen3.5-9B-GGUF. Se distribuye en formato GGUF con cuantizacion Q4_K_M (5,83 GB), lo que permite su ejecucion local con offload completo en GPU. El modelo esta en fase beta temprana (v1) y su propuesta central es el razonamiento explicito mediante etiquetas think, con cadenas de pensamiento multilingues en el idioma del usuario antes de emitir la respuesta final.

El modelo se publica bajo licencia MIT, lo que facilita su uso comercial y su integracion en productos derivados. Declara soporte para 17 idiomas (entre ellos espanol, ingles, chino, turco, frances, italiano, griego, aleman, arabe, afrikaner y varias lenguas eslavas y caucasicas), aunque el propio autor advierte que la lista definitiva se cerrara en fases posteriores de entrenamiento. La ficha actual corresponde a un checkpoint intermedio con solo 20 MB de datos de SFT de razonamiento, y el roadmap anunciado contempla una expansion a 180 MB de SFT y un refuerzo con GRPO.

Es relevante ahora porque ocupa el nicho de modelos pequenos (9B) con capacidad de razonamiento visible y despliegue local soberano, un segmento en el que la mayoria de alternativas o bien carecen de cadenas de pensamiento explicitas o bien exigen hardware muy superior. No obstante, al tratarse de una beta temprana con 76 descargas y cero likes en el momento de la consulta, debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer de 9B con ajuste fino para razonamiento (derivado de Qwen3.5-9B); detalles de capas y atencion no disponibles |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,83 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | en, zh, tr, fr, es, it, el, de, la, lt, az, af, ar, sq, sr, ka, ky (17 idiomas; lista sujeta a cambios segun el autor) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 5,8 GB); safetensors no disponibles en el repositorio |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-9B-GGUF, un backbone transformer de 9B parametros, y se somete a un ajuste fino supervisado (SFT) orientado a generar cadenas de razonamiento internas antes de la respuesta final. El checkpoint v1 se entreno con un volumen inicial de 20 MB de datos de SFT de "thinking", segun la model card. El roadmap del autor contempla una segunda fase con 180 MB de SFT de alta senal para mejorar la logica y la estabilidad linguistica, y una tercera fase de refuerzo con GRPO centrada en precision matematica y seguimiento estricto de variables.

No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO mas alla del SFT y el GRPO planificado. Tampoco se detallan innovaciones arquitectonicas propias (atencion lineal, decodificacion especulativa, hibridacion SSM, etc.); la propuesta diferencial es el comportamiento de razonamiento explicito multilingue, no una modificacion estructural del transformer base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito con cadenas de pensamiento visibles (etiquetas think) antes de la respuesta final.
- Razonamiento multilingue: el monologo interno se mantiene en el idioma del usuario, segun declara el autor.
- Soporte declarado de 17 idiomas, incluido el espanol.
- Capacidades de codigo y matematicas: no confirmadas de forma especifica en la informacion disponible; el roadmap menciona mejora de precision matematica en fases futuras, lo que sugiere margen de mejora actual.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente; el modo de razonamiento por pasos es compatible con flujos agenticos, pero no hay evidencia publicada.
- Capacidades de vision o audio: no disponibles.
- Etiquetas de compatibilidad con endpoints (endpoints_compatible) en los metadatos de Hugging Face.

## Casos de uso

- Asistente de razonamiento local en espanol: el modelo puede desplegarse en una GPU de consumo con la cuantizacion Q4_K_M y mantener deliberacion paso a paso en castellano, util para prototipos de asistentes que deben operar sin conexion a la nube.
- Analisis y explicacion de problemas logicos: gracias a la cadena de pensamiento visible, es adecuado para generar explicaciones didacticas de razonamientos (por ejemplo, en herramientas educativas) donde el usuario necesita ver el proceso, no solo el resultado.
- Atencion al cliente multilingue en entornos con requisitos de soberania de datos: al soportar 17 idiomas y ejecutarse localmente, puede desplegarse en infraestructura propia para conversaciones multi-turno sin exponer datos a terceros.
- Generacion de borradores con trazabilidad de razonamiento: en flujos de redaccion tecnica donde se quiere auditar el proceso de decision del modelo antes de publicar la respuesta.
- Evaluacion e investigacion de tecnicas de razonamiento: al ser una beta con SFT de razonamiento, sirve como banco de pruebas para estudiar el comportamiento de las cadenas de pensamiento multilingues y comparar con el modelo base Qwen3.5-9B.
- Prototipado rapido con Ollama o llama.cpp: el formato GGUF y el tamano de 5,83 GB permiten iterar en estaciones de trabajo con una sola GPU consumer, reduciendo el coste de experimentacion frente a modelos mayores.
- Filtrado y clasificacion con justificacion: el modelo puede razonar sobre por que un texto cumple o no ciertos criterios, aprovechando el monologo interno para producir justificaciones en el idioma del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar, y el autor reconoce que el seguimiento estricto de variables matematicas y los cambios de idioma en casos limite estan "en evolucion".

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,8 GB en Q4_K_M para cargar los pesos; con overhead de contexto y cache KV, se recomienda un margen de 1-2 GB adicionales (entorno a 7-8 GB en total para contextos moderados).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para Q4_K_M (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090). Para mayor throughput o cuantizaciones superiores, A100 o H100.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM; el autor indica que la cuantizacion Q4_K_M esta lista para offload completo en GPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; los metadatos indican compatibilidad con endpoints. vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AyAI 9B v1 | 9,2B | No disponible | MIT | GGUF Q4_K_M | Beta temprana, razonamiento multilingue con etiquetas think |
| Qwen3.5-9B (modelo base) | ~9B | No disponible en esta ficha | Segun el modelo base (no confirmada) | GGUF y safetensors | Sin el ajuste de razonamiento de AyAI; referencia directa |
| Alternativas de 7-9B con razonamiento | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparacion cuantitativa con alternativas de la misma categoria no puede realizarse con los datos disponibles, ya que no se han publicado benchmarks del modelo ni se han facilitado especificaciones del modelo base mas alla de su identificador.

## Limitaciones y advertencias

- Estado beta temprana: el checkpoint v1 se entreno con solo 20 MB de SFT de razonamiento; el autor reconoce que la precision matematica y el seguimiento de variables aun estan en desarrollo.
- Cambios de idioma en casos limite: la model card advierte de "rare language shifts during edge-case thoughts", es decir, el monologo interno puede derivar a otro idioma en situaciones atipicas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo pequeno y en fase beta, la probabilidad de afirmaciones incorrectas es relevante y requiere verificacion en produccion.
- Sesgos: no se documentan sesgos conocidos ni procesos de alineacion mas alla del SFT; se desconoce la composicion del dataset de entrenamiento.
- Contexto: la longitud de contexto no esta disponible, lo que impide planificar cargas con documentos largos.
- Idiomas: la lista de 17 idiomas es provisional segun el propio autor; la calidad por idioma no esta evaluada y puede variar notablemente.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo base Qwen3.5-9B puede tener condiciones propias que conviene verificar antes de redistribuir.
- Madurez del proyecto: 76 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados; no se recomienda su uso en produccion sin una evaluacion propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AyAI2Team/AyAI_9B_v1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
