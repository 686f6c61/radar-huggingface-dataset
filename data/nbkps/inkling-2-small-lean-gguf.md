# nbKPS/Inkling-2-Small-Lean-GGUF

## Resumen
Inkling 2 Small Lean (GGUF) es una derivada podada y cuantizada a 2 bits del modelo MoE thinkingmachines/Inkling-2-Small, publicada por nbKPS bajo licencia Apache 2.0. Reduce el modelo base de 594B a 326,81B de parametros totales eliminando expertos de bajo uso por capa (se conservan 10.053 de 18.432) y cuantizando los expertos restantes a 2,37 bits por peso, lo que deja un archivo GGUF de 96,74 GB.

El objetivo es ejecutar un modelo MoE de gran escala en estaciones de trabajo con memoria unificada de 128 GB o mas (AMD Strix Halo o Apple Silicon), manteniendo capacidades de programacion, ingenieria de software, razonamiento y tool calling nativo. La arquitectura es un MoE hibrido de 48 capas con convoluciones causales cortas (ShortConv4) combinadas con atencion global, 8 expertos activos por token y 18,85B de parametros activos.

Es relevante porque demuestra una via practica para servir modelos de cientos de miles de millones de parametros en hardware de consumo de gama alta, con ventana de contexto entrenada de 1M tokens y verificada en vivo hasta 492.568 tokens, aunque con el coste de eliminar la torre de vision y de una perdida de calidad fuera de los dominios de codigo, ingenieria y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido de 48 capas: ShortConv4 (convolucion causal depthwise de 4 tokens) + atencion global; numero variable de expertos por capa; 8 expertos activos por token |
| Parametros totales | 326.809.023.813 (326,81B) |
| Parametros activos | 18,85B |
| Longitud de contexto | 1.048.576 tokens (1M) entrenados; verificado en vivo hasta 492.568 tokens en 128 GB de memoria unificada |
| Tipos de cuantizacion | IQ2_XXS en expertos gate/up, IQ2_S en expertos down, Q8_0 en atencion, embeddings y cabeza de salida; proyecciones attn_output de capas 44-47 en F32 (2,37 bpw) |
| Idiomas soportados | No disponible (la model card indica uso para ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico de 96.743.408.896 bytes, 90,10 GiB) |

## Arquitectura y entrenamiento
El modelo base es un Mixture-of-Experts hibrido de 48 capas que combina convoluciones causales cortas de 4 tokens (ShortConv4) con atencion global, con 8 expertos activos por token. La derivada Lean aplica un podado por capa basado en calibracion de uso de expertos sobre codigo, ingenieria de software, tool use, razonamiento y prosa: conserva 10.053 de 18.432 expertos con recuento variable por capa (media de ~209), de forma que las capas de mayor importancia mantienen mas capacidad mientras el cuerpo completo cabe en 128 GB con margen para la cache KV de contexto largo.

Los expertos gate/up se cuantizan a IQ2_XXS y los down a IQ2_S con matriz de importancia; embeddings, atencion y cabeza de salida permanecen en Q8_0. Sobre esa base se aplico un ajuste fino ligero por autodestilacion (v2) con 93 turnos correctos generados por el propio modelo podado (73 de razonamiento, prosa y formato; 20 de tool calling nativo e ingenieria de software; ningun item de evaluacion en entrenamiento). Se entreno una LoRA de rango 8 (alpha=16) sobre attn_output de las capas 44 a 47 con kith-incubator en Apple Metal y se fusiono en F32 exacto; el resto de tensores es identico byte a byte a la base podada y cuantizada. No hay ablacion de rechazos ni uncensoring. El autor proporciona un drafter especulativo opcional (dspark/Inkling-2-Small-DSpark-reap-r1.gguf, 3,54 GB).

## Capacidades
- Generacion de texto en ingles orientada a programacion, ingenieria de software, matematicas, ciencia y razonamiento.
- Tool calling / function calling nativo, con turnos estructurados de llamadas a herramientas.
- Flujos agente y razonamiento multi-paso.
- Ventana de contexto muy larga: 1M tokens entrenados, 492.568 tokens verificados en 128 GB.
- Modo de razonamiento configurable (reasoning_effort).
- Decodificacion especulativa opcional mediante drafter DSpark.
- Sin vision: la torre de vision del modelo original fue eliminada.
- Multilingue: no disponible; la model card limita el uso a ingles.

## Casos de uso
- Asistente de programacion local: el modelo puede resolver tareas de generacion y refactorizacion de codigo en una estacion de 128 GB sin depender de la nube, gracias a sus 18,85B de parametros activos y a la ventana de contexto de hasta 492K tokens verificados para repositorios completos.
- Agente de ingenieria de software: con tool calling nativo y razonamiento multi-paso, puede encadenar lectura de archivos, ejecucion de comandos y edicion en pipelines de desarrollo; la model card reporta 150/150 en su suite interna de ingenieria de software.
- Automatizacion de atencion al cliente tecnica: conversaciones multi-turno con contexto largo e historial extenso, con llamadas a herramientas para consultar estado de tickets o APIs internas.
- Analisis de repositorios y revision de codigo: la ventana de 1M tokens permite cargar arboles de proyecto amplios y hacer preguntas cruzadas sobre varios ficheros en una sola pasada.
- Razonamiento matematico y cientifico asistido: resolucion de problemas paso a paso con modo de razonamiento, util en entornos de investigacion con requisitos de privacidad y sin salida a internet.
- Servicio de inferencia local con lotes sincronizados: el motor Annul soporta batching lockstep multi-lane y un pool KV global TQ4 de 4 bits, adecuado para servir varias peticiones concurrentes en Strix Halo o Apple Silicon.
- Prototipado de agentes con contexto masivo: experimentacion con tareas de recuperacion y sintesis sobre documentos muy largos (hasta ~500K tokens) en hardware de escritorio.

## Benchmarks y rendimiento
La model card publica una evaluacion interna propia de 904 preguntas (no es un benchmark publico), en una sola pasada (pass@1) con temperature=0.85, top_p=1.0, top_k=0, min_p=0.05, reasoning_effort="low" y herramientas nativas en ventana:

| Categoria | Resultado (1 intento) |
|---|---:|
| Overall | 902 / 904 (99,8%) |
| Hard Tier | 60 / 60 (100,0%) |
| Agentic (tool calls nativos) | 133 / 133 (100,0%) |
| Software Engineering | 150 / 150 (100,0%) |
| Math | 171 / 171 (100,0%) |
| Science | 150 / 150 (100,0%) |
| Coding | 149 / 150 (99,3%) |
| Reasoning | 149 / 150 (99,3%) |

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores son de la suite interna del autor y deben interpretarse con cautela.

## Requisitos de hardware
- VRAM/memoria unificada: el GGUF completo ocupa 96,74 GB (90,10 GiB); se necesita una maquina de 128 GB de memoria unificada para el modelo mas cache KV de contexto largo (verificado hasta 492.568 tokens).
- GPU recomendadas: AMD Strix Halo con 128 GB y Apple Silicon con 128 GB o mas (M-series con memoria unificada). No cabe en GPUs consumer de 24-48 GB.
- Opcion de drafter especulativo: 3,54 GB adicionales.
- Motores de despliegue: Annul (Apache 2.0, compilacion desde fuente, backends AMD Strix Halo y Apple Silicon, pool KV global TQ4, batching lockstep y drafting especulativo). El lanzador HTTP publico esta en fase de verificacion de un solo turno (--tool-witness).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos de benchmarks publicos ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base thinkingmachines/Inkling-2-Small tiene 594B de parametros totales y conserva la torre de vision, mientras que esta derivada reduce a 326,81B totales, elimina la vision y cuantiza a 2,37 bpw para caber en 128 GB. La comparativa con alternativas de la misma categoria (otros MoE de gran escala cuantizados para memoria unificada) queda como no disponible.

## Limitaciones y advertencias
- Solo texto: la torre de vision del modelo original ha sido eliminada.
- El podado agresivo a 2 bits por peso puede degradar tareas muy alejadas de programacion, ingenieria de software, tool use y razonamiento.
- Uso previsto en ingles; el soporte multilingue no esta documentado.
- Los benchmarks publicados son una suite interna del autor (904 preguntas), no comparables con benchmarks publicos; el 99,8% debe tomarse como indicativo y no como rendimiento garantizado.
- Riesgo de alucinacion inherente a modelos de lenguaje, potencialmente mayor por la cuantizacion extrema de expertos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta hecho ni respaldado por Thinking Machines Lab; conserva la identidad de IA del modelo base.
- Requiere el motor Annul (compilacion desde fuente) por el numero variable de expertos por capa; no es compatible con motores GGUF estandar como llama.cpp sin adaptacion.
- El lanzador HTTP publico de Annul esta limitado hoy a verificacion de un solo turno.
- No se han documentado sesgos especificos; deben asumirse los del modelo base y los derivados de los datos de calibracion.

## Enlaces
- Hugging Face: https://huggingface.co/nbKPS/Inkling-2-Small-Lean-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Motor Annul: https://github.com/Kith-Precision-Services/annul
- Herramienta de entrenamiento kith-incubator: https://github.com/Kith-Precision-Services/kith-incubator
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
