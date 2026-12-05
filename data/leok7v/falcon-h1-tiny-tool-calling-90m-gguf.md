# leok7v/Falcon-H1-Tiny-Tool-Calling-90M-GGUF

## Resumen

Falcon-H1-Tiny-Tool-Calling-90M es un modelo de lenguaje causal decoder-only de muy pequeno tamano (aproximadamente 90 millones de parametros, 107.908.288 en los pesos safetensors) desarrollado por el equipo Falcon-LLM del Technology Innovation Institute (TII) de Abu Dabi. Forma parte de la familia Falcon-H1-Tiny, una serie de modelos extremadamente pequenos orientados a despliegue en el borde (edge) y a tareas de llamada a herramientas (tool calling) en entornos con recursos muy limitados.

La arquitectura es hibrida, combinando capas de transformer con capas basadas en Mamba (State Space Models), lo que permite un coste de atencion reducido y un mejor comportamiento en secuencias largas a un coste computacional muy bajo. El modelo esta especializado en conversacion y en invocacion de funciones, y esta pensado para integrarse en agentes ligeros, asistentes embebidos o pipelines donde el coste por inferencia debe ser minimo.

Este repositorio concreto (leok7v/Falcon-H1-Tiny-Tool-Calling-90M-GGUF) es un espejo no oficial del repositorio original de TII en formato GGUF. Incluye el fichero Q8_0 sin modificar y un fichero derivado (Q4_0 con el tensor de salida reemplazado por su version Q8_0). Es relevante ahora porque demuestra que es posible ejecutar tool calling funcional en hardware de consumo y en dispositivos de borde con un modelo de menos de 100 MB en cuantizacion Q4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: transformer + Mamba (causal decoder-only) |
| Parametros totales | 107.908.288 (aproximadamente 90M nominales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y Q4_0 (con tensor de salida Q8_0 en el derivado) |
| Idiomas soportados | Ingles |
| Licencia | Falcon-LLM License (con Acceptable Use Policy) |
| Formato de pesos | GGUF (tambien disponible en safetensors en el repo original) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que combina bloques de transformer con bloques Mamba. Esta mezcla reduce el coste cuadratico de la atencion clasica y permite procesar secuencias largas con un consumo de memoria y computo mucho menor que un transformer puro del mismo tamano. Al tratarse de un modelo decoder-only causal, es adecuado para generacion autoregresiva y para conversacion multi-turno.

Los detalles concretos del entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card remite al blogpost tecnico de la familia Falcon-H1-Tiny para el protocolo completo. El modelo esta afinado especificamente para tool calling y conversacion, segun indica su nombre y sus etiquetas. La innovacion principal es la propia escala: conseguir capacidades de invocacion de funciones en un modelo de 90M parametros gracias a la eficiencia de la arquitectura hibrida.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling / function calling: el modelo esta afinado para emitir llamadas a herramientas en formato estructurado.
- Razonamiento multi-paso basico orientado a agentes ligeros.
- Integracion en pipelines de agentes con contexto de conversacion.
- Ejecucion en dispositivos de borde gracias a su reducido tamano.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision, audio y modo de razonamiento explicito (thinking): no disponibles.

## Casos de uso

- Asistentes embebidos en dispositivos de borde: el modelo cabe en menos de 100 MB en Q4_0, por lo que puede ejecutarse en moviles, Raspberry Pi o microcontroladores con suficiente RAM para gestionar comandos y llamadas a funciones locales.
- Enrutamiento de intenciones y tool calling en agentes: dado su enfoque en function calling, puede usarse como primer nivel de un agente que decide que herramienta invocar (busqueda, calculo, API) antes de delegar en un modelo mayor.
- Automatizacion de tareas de escritorio: integrado en herramientas tipo CLI (llama.cpp, ollama) para lanzar comandos o scripts a partir de lenguaje natural con bajo coste.
- Prototipado rapido de pipelines de agentes: sirve para validar flujos de tool calling en local antes de escalar a modelos mayores, reduciendo coste de GPU.
- Clasificacion y extraccion estructurada en streaming: su baja latencia permite procesar flujos de texto continuos en tiempo real en hardware modesto.
- Filtrado y preprocesado en pipelines de datos: usar el modelo para etiquetar, resumir o decidir rutas en grandes volumenes de texto donde el coste por token es critico.
- Educacion y demos: ejemplo practico de arquitectura hibrida transformer+Mamba y de tool calling a escala minima para cursos y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blogpost tecnico de la familia Falcon-H1-Tiny para la evaluacion detallada, pero no se incluyen cifras concretas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las cuantizaciones. El fichero Q4_0 derivado ocupa 70,7 MB y el Q8_0 completo esta en torno a 100-120 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con 1 GB o mas.
- GPU recomendadas: cualquier GPU moderna, incluidas GTX 1050, RTX 3050, RTX 4090, A100 o H100; el modelo no aprovecha la capacidad de estas ultimas por su tamano, pero funciona.
- Cabe en GPU de consumo: si, en practicamente todas, y tambien en CPU y en dispositivos de borde.
- Opciones de despliegue: llama.cpp, ollama, vLLM, sglang, transformers y mlx, segun la model card.
- Latencia y throughput: no disponibles de forma oficial; por el tamano, se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Enfoque |
|---|---|---|---|---|---|
| Falcon-H1-Tiny-Tool-Calling-90M | ~90M (107,9M reales) | no disponible | Hibrida transformer+Mamba | Falcon-LLM | Tool calling en edge |
| Qwen2.5-0.5B-Instruct | ~500M | 32K (segun version) | Transformer | Apache 2.0 | Conversacion general |
| SmolLM2-135M-Instruct | ~135M | 8K | Transformer | Apache 2.0 | Conversacion general |
| TinyLlama-1.1B | ~1,1B | 2K | Transformer | Apache 2.0 | Conversacion general |

La comparativa con estos modelos es orientativa: Falcon-H1-Tiny destaca por su menor tamano y su especializacion en tool calling, mientras que las alternativas ofrecen mayor capacidad general y contextos mas amplios a cambio de mas parametros y, en general, licencias mas permisivas (Apache 2.0 frente a Falcon-LLM). Los datos de contexto de Falcon-H1-Tiny no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse principalmente en ingles, puede presentar sesgos culturales y linguisticos propios de ese corpus.
- Riesgo de alucinacion: alto en relacion con modelos mayores; con 90M parametros el conocimiento factual es muy limitado y las llamadas a herramientas pueden ser incorrectas o inventadas.
- Limitaciones de idioma: solo ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no esta disponible; no debe asumirse una ventana larga.
- Licencia: Falcon-LLM License con Acceptable Use Policy; es necesario revisar los terminos antes de uso comercial. El repositorio es un espejo no oficial, no mantenido por TII.
- El fichero derivado Q4_0-out-Q8_0 modifica un tensor respecto al original de los autores; conviene validar su comportamiento antes de usarlo en produccion.
- Para tareas que requieran razonamiento complejo, matematicas avanzadas o codigo de calidad, este modelo no es adecuado; debe usarse como componente ligero dentro de un sistema mayor.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/leok7v/Falcon-H1-Tiny-Tool-Calling-90M-GGUF
- Repositorio original de TII: https://huggingface.co/tiiuae/Falcon-H1-Tiny-Tool-Calling-90M-GGUF
- Blogpost tecnico de Falcon-H1-Tiny: https://huggingface.co/spaces/tiiuae/tiny-h1-blogpost
- Licencia Falcon-LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- TII: https://www.tii.ae
- Servidor Discord del equipo Falcon-LLM: https://discord.gg/trwMYP9PYm
