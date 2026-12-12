# mradermacher/plansmall-qwen3-4b-GGUF

## Resumen

plansmall-qwen3-4b-GGUF es la version cuantizada en formato GGUF del modelo ohthatjeff/plansmall-qwen3-4b, un modelo de 4.022 millones de parametros afinado para planificacion de tareas en el ambito de la robotica. Lo publica mradermacher, un conocido mantenedor de cuantizaciones estaticas en Hugging Face, que genera versiones de distintos niveles de precision (desde Q2_K hasta f16) para facilitar la inferencia local. El modelo base deriva de la familia Qwen3 (arquitectura transformer densa de 4B) y se ha especializado mediante tecnicas de aprendizaje por refuerzo, concretamente GRPO, para producir planes de tareas estructurados.

La relevancia de este modelo radica en su enfoque: no es un modelo de proposito general, sino una herramienta compacta orientada a la descomposicion de tareas en entornos roboticos, donde el coste computacional y la latencia importan. Con 4.022 millones de parametros y un tamano de repo de 36,4 GB (que incluye todas las variantes de cuantizacion), esta pensado para desplegarse en hardware modesto, incluso en GPUs de consumo, lo que lo hace atractivo para prototipado e investigacion en robotica.

La licencia Apache 2.0 y su compatibilidad con transformadores y con el ecosistema GGUF facilitan su integracion en pipelines existentes. No obstante, la informacion publica sobre el modelo base es escasa: no se detallan la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks, lo que limita la evaluacion rigurosa de sus capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 4.022 millones de parametros, construido sobre la arquitectura de la familia Qwen3. La model card del repositorio cuantizado no detalla la configuracion interna (numero de capas, dimension oculta, cabezas de atencion), por lo que estos datos se consideran no disponibles. El entrenamiento del modelo base emplea GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo utilizada para alinear el modelo hacia la generacion de planes de tareas estructurados en el dominio de la robotica. Esta etiquetado tambien con "halo", aunque no se especifica en la informacion disponible a que se refiere exactamente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases adicionales de RLHF o DPO mas alla del GRPO mencionado. La cuantizacion la realiza mradermacher de forma estatica (sin imatrix ni quants ponderados), partiendo del modelo en formato Hugging Face y convirtiendolo a GGUF con distintas precisiones. Segun la model card, los quants ponderados o con imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Generacion de planes de tareas para robotica: el modelo esta afinado especificamente para descomponer instrucciones de alto nivel en secuencias de acciones ejecutables.
- Razonamiento multi-paso: la naturaleza de la planificacion de tareas implica encadenar pasos logicos, aunque no se documenta un modo de razonamiento explicito con etiquetas think.
- Generacion de texto conversacional: la etiqueta "conversational" indica soporte para dialogos multi-turno.
- Capacidades multilingues limitadas: solo se declara ingles ("en"), sin evidencia de soporte para castellano u otros idiomas.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de vision, audio ni otras modalidades.
- No se documenta un modo de pensamiento (thinking mode) explicito.

## Casos de uso

- Planificacion de tareas en robots manipuladores: el modelo recibe una instruccion en lenguaje natural (por ejemplo, "recoge el objeto y colocalo en la caja") y genera una secuencia de subtareas que un planificador de bajo nivel puede ejecutar. Su tamano compacto permite desplegarlo en el propio robot o en un equipo cercano.
- Prototipado rapido en investigacion robotica: gracias a sus cuantizaciones ligeras (Q4_K_S de 2,5 GB), se puede ejecutar en una GPU de consumo para iterar sobre pipelines de planificacion sin depender de infraestructura en la nube.
- Descomposicion de tareas en entornos simulados: integracion en simuladores de robotica donde se necesita un generador de planes rapido y de baja latencia que traduzca objetivos abstractos en acciones concretas.
- Asistente de planificacion para operadores humanos: el modelo puede generar borradores de planes de tareas que un operador revisa y ajusta antes de la ejecucion, reduciendo el tiempo de preparacion.
- Evaluacion de tecnicas de RL para planificacion: al estar entrenado con GRPO, sirve como referencia para investigar como el aprendizaje por refuerzo afecta a la calidad de los planes generados en modelos pequenos.
- Despliegue en entornos con recursos limitados: la version Q2_K (1,8 GB) permite ejecutar el modelo en CPU o en GPUs con poca VRAM, util para pruebas de concepto o sistemas embebidos con capacidad de computo moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2 GB (Q2_K) y 4,5 GB (Q8_0) aproximadamente, segun el tamano de cada cuantizacion; la version f16 requiere unos 8,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para las cuantizaciones Q4 y superiores; una RTX 3060, RTX 4060 o superior es suficiente. Para f16 se recomienda una GPU con 8-10 GB o mas (RTX 3070/4070 en adelante).
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas de VRAM para las cuantizaciones Q4_K_S y Q4_K_M, que la model card marca como "fast, recommended".
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. Tambien es posible usar transformers con el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre modelos comparables de planificacion de tareas en robotica con caracteristicas equivalentes en la informacion proporcionada. Como referencia generica, se puede comparar con el modelo base sin cuantizar (ohthatjeff/plansmall-qwen3-4b) y con otras cuantizaciones del mismo autor, pero no se dispone de datos de rendimiento para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| plansmall-qwen3-4b-GGUF (este) | 4.022 M | no disponible | apache-2.0 | GGUF |
| ohthatjeff/plansmall-qwen3-4b (base) | 4.022 M | no disponible | apache-2.0 | safetensors |
| Alternativas de robotica | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3, puede heredar sesgos presentes en los datos de entrenamiento originales.
- Riesgo de alucinacion: como todo modelo generativo, puede producir planes de tareas plausibles pero invalidos o fisicamente imposibles; es necesario validar las salidas antes de ejecutarlas en un robot real.
- Limitaciones de idioma: solo se declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide conocer cuantas instrucciones o pasos puede manejar en una sola generacion.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y de los datos de entrenamiento originales.
- Caveat para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K_M) pueden degradar notablemente la calidad de los planes generados; para uso en produccion se recomienda Q4_K_M o superior.
- No se documentan resultados de evaluacion, por lo que la calidad real del modelo en tareas de planificacion no puede verificarse a partir de la informacion publicada.

## Enlaces

- Repositorio Hugging Face del modelo cuantizado: https://huggingface.co/mradermacher/plansmall-qwen3-4b-GGUF
- Modelo base: https://huggingface.co/ohthatjeff/plansmall-qwen3-4b
- Pagina de descargas del autor: https://hf.tst.eu/model#plansmall-qwen3-4b-GGUF
- Repositorio de peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub del autor: https://github.com/mradermacher
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
