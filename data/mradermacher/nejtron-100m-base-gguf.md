# mradermacher/Nejtron-100M-Base-GGUF

## Resumen

Nejtron-100M-Base-GGUF es la version cuantizada en formato GGUF del modelo base Jadro-ML/Nejtron-1-100M-Base, una red de lenguaje de 105.404.160 parametros entrenada sobre el dataset TinyStories (roneneldan/TinyStories). La cuantizacion la ha realizado mradermacher, un conocido publicador de versiones GGUF de modelos open source, y esta pensada para su uso con llama.cpp y motores compatibles con GGUF.

El modelo pertenece a la categoria de "small language models" orientados a generar texto narrativo sencillo en ingles, ya que TinyStories es un corpus de historias cortas con vocabulario y gramatica limitados, disenado para estudiar el aprendizaje de lenguaje en redes pequenas. No es un modelo de proposito general: no dispone de datos publicados sobre razonamiento, codigo, matematicas ni capacidades multilingues, y su utilidad practica se limita a experimentacion, docencia e inferencia en entornos muy restringidos de recursos.

Su relevancia actual radica en que permite ejecutar un transformer de ~100M de parametros en practicamente cualquier hardware, incluidos CPU y dispositivos de bajos recursos, con cuantizaciones que ocupan entre 0,1 GB y 0,3 GB en disco. La licencia Apache 2.0 facilita su reutilizacion y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (etiqueta `llama` en la model card; detalles de capas y dimensiones no disponibles) |
| Parametros totales | 105.404.160 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun el campo `language: en` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas por mradermacher; el modelo original esta en transformers/safetensors, no confirmado en la informacion disponible) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como `llama`, lo que indica una arquitectura transformer decoder-only con atencion causal al estilo de la familia Llama. No se proporcionan detalles sobre numero de capas, dimensiones de atencion, numero de cabezas ni tamano de vocabulario. El modelo base fue entrenado por Jadro-ML sobre el dataset roneneldan/TinyStories, un corpus sintetico de historias cortas en ingles generadas para contener un vocabulario reducido y estructuras gramaticales simples.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, si se aplico RLHF, DPO u otra fase de alineamiento, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. Al tratarse de un modelo "base" (sin instrucciones ni ajuste conversacional), no incorpora plantilla de chat ni modo de razonamiento.

## Capacidades

- Generacion de texto narrativo en ingles sencillo, coherente con el dominio de TinyStories (historias cortas con vocabulario basico).
- Continuacion de texto y modelado de lenguaje autorregresivo.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue no disponible: la model card solo declara ingles.
- No dispone de modo de pensamiento (etiquetas think), vision, audio ni otras modalidades.
- Al ser un modelo base, no esta ajustado para seguir instrucciones ni para mantener conversaciones multi-turno.

## Casos de uso

- Experimentacion educativa sobre transformers pequenos: el modelo permite estudiar el comportamiento de una red de ~105M de parametros en tareas de generacion de lenguaje con un corpus controlado como TinyStories, sin necesidad de GPU.
- Inferencia en CPU y dispositivos de bajos recursos: con cuantizaciones Q4_K_S o Q4_K_M (0,2 GB), puede ejecutarse en Raspberry Pi, portatiles antiguos o entornos sin GPU mediante llama.cpp.
- Pruebas de integracion de pipelines GGUF: sirve como modelo de juguete para validar cargas de GGUF, tokenizacion y generacion en herramientas como llama.cpp, Ollama o bindings de Python antes de desplegar modelos mayores.
- Generacion de historias cortas sinteticas en ingles: util para prototipar generadores de texto narrativo simple o para aumentar datos de entrenamiento en dominios de vocabulario reducido.
- Benchmarking de cuantizaciones: al ofrecer 12 variantes de cuantizacion, permite comparar perplejidad y velocidad entre Q2_K, Q4_K_M, Q8_0 y f16 en el mismo modelo, util para calibrar metodologias de evaluacion.
- Docencia y talleres de IA open source: su tamano minimo y licencia Apache 2.0 facilitan demostraciones en aula sobre cuantizacion, formatos GGUF y despliegue local sin coste de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,1 GB (Q2_K) y 0,3 GB (f16) de pesos; con overhead de contexto y runtime, el consumo real es de aproximadamente 0,2-0,5 GB.
- GPU recomendadas: cualquier GPU consumer, incluso integradas, es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU (GTX 1050, RTX 3050, iGPU modernas) y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio, text-generation-webui). El modelo original en transformers puede cargarse con la libreria transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (~105M de parametros) se espera inferencia en tiempo real incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Nejtron-100M-Base-GGUF | 105.404.160 | No disponible | Ingles | Apache 2.0 | GGUF | Cuantizado por mradermacher; base sobre TinyStories |
| Jadro-ML/Nejtron-1-100M-Base | 105.404.160 | No disponible | Ingles | Apache 2.0 | Transformers | Modelo original sin cuantizar |
| TinyStories-33M / 1M (modelos de referencia del dataset) | ~33M / ~1M | No disponible | Ingles | No disponible | No disponible | Modelos de referencia del paper TinyStories; no se dispone de datos comparativos en la informacion proporcionada |
| Otros modelos GGUF de ~100M (p. ej. variantes de Llama pequenas) | ~100M | No disponible | Variable | Variable | GGUF | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Modelo base sin ajuste instruccional: no sigue instrucciones ni mantiene dialogos; su salida es continuacion de texto.
- Entrenado exclusivamente sobre TinyStories: el vocabulario y los temas estan muy acotados, y la calidad fuera de ese dominio sera muy baja.
- Sesgos conocidos: no documentados en la informacion disponible, pero al derivar de un corpus sintetico en ingles puede reflejar los sesgos del generador de TinyStories.
- Riesgo de alucinacion: alto fuera del dominio narrativo simple; no debe usarse para tareas factuales.
- Limitacion de idioma: solo ingles segun la model card; no hay evidencia de capacidad en castellano ni otros idiomas.
- Longitud de contexto: no disponible; no se debe asumir una ventana amplia.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones con atribucion; no obstante, el modelo base original debe verificarse por si tuviera condiciones adicionales no reflejadas aqui.
- Caveat de produccion: no apto para aplicaciones de produccion que requieran fiabilidad, razonamiento o cobertura multilingue; su uso realista es experimental, educativo o como componente de pruebas.
- Las cuantizaciones Q2_K y Q3_K_S tienen calidad reducida; para uso serio se recomienda Q4_K_M o superior.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/mradermacher/Nejtron-100M-Base-GGUF
- Modelo base original: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Base
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Nejtron-100M-Base-GGUF
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia sobre GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
