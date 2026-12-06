# mradermacher/Agentic-LongLive-Planner-Qwen3-8B-GGUF

## Resumen

Agentic-LongLive-Planner-Qwen3-8B es un modelo de lenguaje de 8.190.735.360 parametros construido sobre Qwen3-8B y ajustado por Efficient-Large-Model para actuar como planificador de memoria en entornos agénticos de larga duracion (long-live agents). El modelo incorpora tecnicas de aprendizaje por refuerzo y adaptadores LoRA para especializarse en la gestion y planificacion de memoria a largo plazo, una tarea critica cuando un agente debe mantener coherencia entre multiples sesiones y contextos extensos.

La version aqui descrita es una cuantizacion estatica en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El repositorio incluye 12 variantes de cuantizacion que van desde Q2_K (3,4 GB) hasta f16 (16,5 GB), lo que facilita el despliegue en GPUs de gama media y alta.

El modelo es relevante porque aborda un problema practico emergente: los agentes basados en LLM necesitan decidir que recordar, que descartar y como estructurar su memoria a lo largo del tiempo. Con licencia Apache 2.0 y un tamano manejable de 8B, se posiciona como una opcion accesible para experimentacion e integracion en pipelines agénticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B) con ajuste LoRA y RL |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only, y se especializa mediante un proceso de reinforcement learning con adaptadores LoRA para la tarea de planificacion de memoria en agentes de larga duracion. El pipeline declarado en Hugging Face es reinforcement-learning, y las etiquetas del modelo (agentic-longlive, longlive, memory-planner, lora, reinforcement-learning) confirman este enfoque.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de RL (por ejemplo, funcion de recompensa o algoritmo concreto). Tampoco se especifica si se aplico RLHF, DPO u otra variante. La informacion publica se limita a la model card del cuantizador, que remite al modelo base de Efficient-Large-Model para detalles adicionales no incluidos en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Planificacion de memoria para agentes de larga duracion: el modelo esta especializado en decidir que informacion retener, resumir o descartar a lo largo de interacciones extendidas.
- Razonamiento multi-paso orientado a tareas agénticas.
- Integracion en pipelines de reinforcement learning y agentes autonomos.
- Soporte de conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de codigo, matematicas o vision: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Gestion de memoria en agentes conversacionales de larga duracion: el modelo actua como planificador que decide que fragmentos de la conversacion persistir en memoria, permitiendo a un agente mantener coherencia entre sesiones sin saturar la ventana de contexto.
- Sistemas de asistencia personal persistente: un asistente que recuerda preferencias y decisiones del usuario a lo largo de semanas puede usar este modelo para priorizar y estructurar los recuerdos relevantes.
- Orquestacion de agentes multi-paso: el modelo puede planificar la secuencia de acciones y que contexto necesita recuperar en cada paso, integrandose en frameworks agénticos que requieran un modulo de planificacion de memoria.
- Investigacion en agentes autonomos: sirve como componente evaluable en experimentos sobre memoria a largo plazo, al ser un modelo pequeno (8B) con licencia permisiva que facilita la reproducibilidad.
- Prototipado rapido en local: gracias a las cuantizaciones GGUF (desde 3,4 GB), se puede desplegar en una estacion de trabajo para iterar sobre disenos de agentes sin depender de APIs externas.
- Despliegue en entornos con recursos limitados: la version Q4_K_M (5,1 GB) permite ejecutar el modelo en GPUs de consumo como la RTX 3060 o superiores, habilitando pruebas de agentes de memoria en hardware asequible.
- Educacion y divulgacion: util para demostrar tecnicas de RL aplicadas a planificacion de memoria en cursos o talleres, dado su tamano manejable y su licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K (3,4 GB): aproximadamente 4-5 GB de VRAM.
  - Q4_K_M (5,1 GB): aproximadamente 6-7 GB de VRAM.
  - Q8_0 (8,8 GB): aproximadamente 10-11 GB de VRAM.
  - f16 (16,5 GB): aproximadamente 18-20 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100. Las cuantizaciones Q4_K_S y Q4_K_M son las recomendadas por el autor para un equilibrio entre velocidad y calidad.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB (Q4_K_M o Q5_K_M) hasta una RTX 4090 (Q8_0 o f16). Las cuantizaciones Q2_K y Q3_K_S podrian ejecutarse en GPUs con 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agentic-LongLive-Planner-Qwen3-8B (este) | 8,19B | no disponible | Apache 2.0 | GGUF / safetensors | Especializado en planificacion de memoria agéntica |
| Qwen3-8B (base) | ~8B | no disponible | Apache 2.0 | safetensors / GGUF | Modelo generalista sin especializacion agéntica |
| Otros planificadores de memoria agéntica de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas directas documentadas en la informacion proporcionada |

La comparativa con alternativas especificas de planificacion de memoria agéntica no esta disponible en la informacion proporcionada. El modelo base Qwen3-8B es la referencia natural, pero no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Qwen3-8B, hereda los sesgos del modelo base, no cuantificados aqui.
- Riesgo de alucinacion: no cuantificado; como todo LLM, puede generar planes de memoria incoherentes o inventar informacion al resumir.
- Limitacion de idioma: el modelo declara unicamente ingles; su rendimiento en castellano no esta garantizado.
- Longitud de contexto: no disponible; un planificador de memoria depende criticamente de este dato, por lo que se recomienda consultar la model card del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base (Efficient-Large-Model/Agentic-LongLive-Planner-Qwen3-8B) y de Qwen3-8B para confirmar compatibilidad.
- Caveat para produccion: las cuantizaciones Q2_K y Q3_K_M pueden degradar la calidad; el autor recomienda Q4_K_S o Q4_K_M para uso general y Q8_0 para maxima calidad.
- El modelo esta especializado en planificacion de memoria; usarlo como LLM generalista puede dar resultados inferiores a Qwen3-8B sin ajustar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Agentic-LongLive-Planner-Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Efficient-Large-Model/Agentic-LongLive-Planner-Qwen3-8B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Agentic-LongLive-Planner-Qwen3-8B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Agentic-LongLive-Planner-Qwen3-8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
