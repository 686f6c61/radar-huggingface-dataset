# ifosh/Qwen3-4B

## Resumen

Qwen3-4B es un modelo de lenguaje causal de 4.000 millones de parametros (3.600 millones sin contar los embeddings) desarrollado por el equipo Qwen de Alibaba. Se trata de la version instruct de la familia Qwen3, una generacion que combina modelos densos y de mezcla de expertos (MoE) y que introduce como innovacion principal la capacidad de alternar entre un modo de razonamiento explicito (thinking mode) y un modo de respuesta directa (non-thinking mode) dentro de un mismo modelo.

El modelo resuelve el problema de tener que elegir entre un modelo rapido para conversacion general y un modelo de razonamiento para tareas complejas: con el parametro `enable_thinking` se activa o desactiva la generacion de etiquetas think antes de la respuesta final. Con 36 capas, atencion con GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN, esta pensado para despliegues en hardware de consumo y entornos de produccion con requisitos moderados de VRAM.

Es relevante ahora porque la familia Qwen3 se publica bajo licencia Apache 2.0, lo que facilita su uso comercial, y porque el modelo es compatible con los principales motores de inferencia (vLLM, SGLang, llama.cpp, Ollama, LMStudio, MLX-LM) y con la API de transformers. Esta ficha concreta corresponde a la copia `ifosh/Qwen3-4B`, un mirror del modelo oficial `Qwen/Qwen3-4B` con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV |
| Parametros totales | 4.022.468.096 (~4,0B); 3,6B sin embeddings |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con YaRN |
| Tipos de cuantizacion | No especificados en la model card; compatible con cuantizacion via llama.cpp, GGUF, MLX y transformers (torch_dtype auto) |
| Idiomas soportados | Mas de 100 idiomas y dialectos segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

Qwen3-4B es un transformer causal denso con 36 capas y atencion con Grouped Query Attention (32 cabezas de consulta y 8 de clave/valor), lo que reduce el coste de memoria de la cache KV frente a atencion multi-cabeza completa. El modelo se entrena en dos fases: preentrenamiento y postentrenamiento, segun indica la model card. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO.

La innovacion tecnica destacada es el soporte nativo de dos modos de operacion en un unico modelo: thinking mode (generacion de etiquetas think para razonamiento logico, matematicas y codigo) y non-thinking mode (dialogo general eficiente). El cambio se controla mediante `enable_thinking` en `apply_chat_template` y tambien en las APIs de SGLang y vLLM. La model card recomienda usar `Temperature=0.6`, `TopP=0.95` en thinking mode y ajustar `presence_penalty=1.5` para evitar repeticiones infinitas. La ampliacion de contexto a 131.072 tokens se realiza con YaRN.

## Capacidades

- Generacion de texto conversacional y de proposito general en modo non-thinking.
- Razonamiento explicito en modo thinking para logica, matematicas y programacion.
- Generacion de codigo y resolucion de problemas matematicos.
- Soporte de tool calling y function calling en ambos modos (thinking y non-thinking).
- Capacidades de agente y razonamiento multi-paso con integracion de herramientas externas.
- Multilingue: mas de 100 idiomas y dialectos, con instrucciones y traduccion.
- Alineacion con preferencias humanas: escritura creativa, role-playing y dialogos multi-turno.
- Conmutacion dinamica entre thinking y non-thinking mediante `enable_thinking`.
- Compatibilidad con TGI, vLLM, SGLang, Ollama, LMStudio, llama.cpp, MLX-LM y KTransformers.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto nativo (131.072 con YaRN) y puede desactivar el modo thinking para respuestas rapidas y de bajo coste en consultas sencillas.
- Generacion de codigo en produccion: con tool calling y modo thinking activado, puede integrarse en pipelines de CI/CD para revisar parches, generar tests o resolver errores de compilacion con razonamiento explicito.
- Asistentes de agentes: la model card destaca su rendimiento en tareas de agente complejas; se puede usar como cerebro de un agente que invoca APIs y herramientas en varios pasos.
- Traduccion y atencion multilingue: con soporte de mas de 100 idiomas, es adecuado para sistemas de traduccion o soporte en varios idiomas sin cambiar de modelo.
- Tutoria y resolucion de problemas matematicos: el modo thinking permite mostrar el razonamiento paso a paso antes de la respuesta final, util en entornos educativos.
- Despliegue local en estaciones de trabajo: al ser un modelo de 4B con cuantizacion, cabe en GPUs de consumo y se puede servir con Ollama o llama.cpp para prototipos y entornos sin conexion.
- Generacion de contenido creativo y role-playing: la model card menciona mejoras en alineacion con preferencias humanas para escritura creativa y dialogos immersivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog, GitHub y documentacion oficiales de Qwen3 para las evaluaciones detalladas, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa basada en el tamano (4,0B parametros, repo de 8,1 GB en safetensors), la inferencia en precision completa requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2,5-3 GB; estas cifras son estimaciones y no aparecen en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano de 4B y el soporte de llama.cpp, Ollama y LMStudio sugieren viabilidad en GPUs de consumo, pero no hay datos oficiales en la ficha.
- Opciones de despliegue: transformers (>=4.51.0), vLLM (>=0.8.5), SGLang (>=0.4.6.post1), Ollama, LMStudio, MLX-LM, llama.cpp, KTransformers y text-generation-inference (tag del repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para realizar una comparativa rigurosa. Los modelos de la misma categoria (dense ~4B con contexto de 32K+) no aparecen referenciados en la model card mas alla de la mencion generica a QwQ y Qwen2.5 instruct. Comparativa: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado con datos web a gran escala, son previsibles sesgos genericos no cuantificados.
- Riesgo de alucinacion: no se reporta una tasa concreta; la model card advierte de repeticiones infinitas en algunos casos y recomienda `presence_penalty=1.5` y parametros de muestreo concretos.
- Limitaciones de contexto o idioma: el contexto nativo es de 32.768 tokens; superarlo requiere configuracion YaRN para llegar a 131.072. El soporte de mas de 100 idiomas es una afirmacion de la model card sin evaluacion detallada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el mirror `ifosh/Qwen3-4B` no es el repositorio oficial; se recomienda verificar la procedencia de los pesos antes de usarlo en produccion.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes y fue creado el 14 de diciembre de 2026; es un mirror no verificado del modelo oficial `Qwen/Qwen3-4B`, por lo que para produccion conviene usar el repositorio oficial de Qwen. Requiere `transformers>=4.51.0` (con versiones anteriores se produce `KeyError: 'qwen3'`).
- El modo thinking consume mas tokens de salida y aumenta la latencia; para cargas de baja latencia debe desactivarse con `enable_thinking=False`.

## Enlaces

- Hugging Face (mirror): https://huggingface.co/ifosh/Qwen3-4B
- Hugging Face (modelo oficial): https://huggingface.co/Qwen/Qwen3-4B
- Licencia: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Chat: https://chat.qwen.ai/
- Paper referenciado (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
