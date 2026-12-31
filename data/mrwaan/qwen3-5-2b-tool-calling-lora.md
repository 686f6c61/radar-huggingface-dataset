# Mrwaan/qwen3.5-2b-tool-calling-lora

## Resumen

Qwen3.5-2B Tool-Calling LoRA Adapter es un adaptador LoRA desarrollado por el usuario Mrwaan sobre el modelo base Qwen/Qwen3.5-2B, orientado a la generacion de llamadas a herramientas (tool calling y function calling) en el formato XML nativo de Qwen3.5. El adaptador especializa un modelo de 2.000 millones de parametros para emitir llamadas estructuradas, incluyendo llamadas simples, paralelas y multiples, asi como la deteccion de casos en los que no debe invocarse ninguna herramienta (no_call e irrelevance).

El problema que resuelve es concreto: el modelo base logra una precision exacta del 62,1 % en el conjunto de prueba interno, mientras que el adaptador eleva esa cifra al 75,7 %. En la evaluacion de tipo BFCL v3, el adaptador alcanza el 86,3 % frente al 68,0 % del base, con mejoras especialmente marcadas en llamadas paralelas (del 32,0 % al 80,5 % en BFCL) y en la discriminacion de irrelevancia (del 75,0 % al 100,0 % en el test interno).

Su relevancia radica en la eficiencia: el adaptador se entrena con LoRA de rango 16 y se ejecuta junto al modelo base cuantizado en 4 bits NF4 en una GPU NVIDIA de 4 GB de VRAM. El repositorio ocupa 0,0 GB y la licencia es Apache 2.0, por lo que resulta util para quienes construyen agentes ligeros en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adaptador (r=16, alpha=16) sobre transformer Qwen3.5-2B |
| Parametros totales | 2B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (entrenamiento con seq len 1024) |
| Tipos de cuantizacion | Base cargado en 4-bit NF4 con doble cuantizacion y computo bfloat16; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (via PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 y dropout 0,0 aplicado sobre las proyecciones q, k, v, o, gate, up y down del transformer Qwen3.5-2B. El entrenamiento se realizo con Unsloth sobre el modelo base cargado en 4 bits NF4, durante 264 pasos (1 epoca), con batch size 1, 8 pasos de acumulacion de gradiente, longitud de secuencia 1024 y sin empaquetado de secuencias. Se uso AdamW de 8 bits con tasa de aprendizaje 2e-4, esquema coseno y 10 pasos de calentamiento. El conjunto de entrenamiento contaba con 2105 filas.

La principal innovacion tecnica es el formato de salida: el adaptador genera llamadas en el XML nativo de Qwen3.5 (etiquetas `function` y `parameter`) en lugar de JSON, renderizado mediante la plantilla de chat del tokenizador con el parametro `tools=` y `enable_thinking=False`. Los datos de entrenamiento provienen de ToolACE (Apache 2.0), hermes-function-calling-v1 (conjunto func_calling_singleturn, Apache 2.0) y una coleccion sintetica de consultas de irrelevancia emparejadas con conjuntos de herramientas no relacionadas. Los datos y los resultados se evaluan en dos conjuntos: 280 filas retenidas de las mismas fuentes de entrenamiento y 1240 prompts de BFCL v3 como evaluacion externa, sin coincidencias exactas ni de 8-gramas con el entrenamiento.

## Capacidades

- Generacion de llamadas a herramientas en formato XML nativo de Qwen3.5, cubriendo llamadas simples, paralelas y multiples.
- Discriminacion explicita de casos en los que no procede invocar una herramienta (no_call) y de consultas irrelevantes respecto al conjunto de herramientas.
- Soporte de function calling con parametros tipados y validacion de nombres, valores permitidos y parametros requeridos.
- Capacidad de decidir entre emitir una llamada o responder sin ella, sin ejecutar la herramienta: el adaptador genera unicamente la llamada y su ejecucion es responsabilidad del codigo del usuario.
- Generacion de texto general heredada del modelo base Qwen3.5-2B.
- Modo thinking deshabilitado en el uso recomendado (`enable_thinking=False`); la model card no documenta el comportamiento con etiquetas think activadas.
- El adaptador no incluye vision, audio ni otras capacidades modales segun la informacion disponible.

## Casos de uso

- Agentes de atencion al cliente con herramientas de consulta: el adaptador distingue con fiabilidad cuándo debe buscar informacion en una API (87,5 % en no_call en el test interno) frente a cuándo debe responder directamente, lo que reduce llamadas innecesarias en produccion.
- Orquestacion de microservicios en un asistente: con un 71,9 % de precision en llamadas paralelas en el test interno, el modelo puede emitir varias llamadas a funciones en una sola respuesta, por ejemplo consultas simultaneas a servicios de clima, inventario y disponibilidad.
- Enrutamiento en pipelines de automatizacion: los casos multiple (69,9 % en el test interno; 89,0 % en BFCL) permiten encadenar varias herramientas dentro de un mismo turno conversacional con un modelo de 2B ejecutado en 4 GB de VRAM.
- Prototipado de agentes en portatiles o equipos de consumo: el adaptador con base en 4 bits NF4 cabe en una GPU de 4 GB, lo que permite desarrollar y probar agentes de tool calling localmente antes de escalar a modelos mayores.
- Generacion de codigo para integraciones de agentes: la salida XML con las etiquetas `function` y `parameter` puede parsearse y convertirse a JSON en capas de integracion, facilitando entornos con esquemas de herramientas definidos por el desarrollador.
- Filtrado previo de peticiones en un router de agentes: el 100 % de precision en irrelevancia del conjunto interno permite descartar consultas que no requieren herramientas antes de enviarlas a un modelo mas grande, ahorrando coste de inferencia.
- Asistentes de operaciones con APIs internas: el formato de herramientas sigue el esquema OpenAPI simplificado (name, description, parameters) usado por la plantilla de chat de Qwen3.5, asi que las especificaciones de API existentes pueden reutilizarse con ajustes minimos.

## Benchmarks y rendimiento

Conjunto interno de 280 ejemplos retenidos, metrica de coincidencia exacta de llamada a funcion (nombre y argumentos tipados, multiconjunto en llamadas paralelas):

| Modelo | Precision (IC 95 %) |
|---|---|
| Base Qwen3.5-2B | 62,1 % [56,3; 67,6] |
| Este adaptador | 75,7 % [70,4; 80,4] |

McNemar exacto emparejado: p = 1,4e-07.

Desglose por categoria en el conjunto interno:

| Categoria | n | Base | Adaptador |
|---|---|---|---|
| simple (llamada unica) | 57 | 54,4 % | 59,6 % |
| parallel | 64 | 51,6 % | 71,9 % |
| multiple | 83 | 66,3 % | 69,9 % |
| no_call | 16 | 62,5 % | 87,5 % |
| irrelevance | 60 | 75,0 % | 100,0 % |

Evaluacion de tipo BFCL v3 con reimplementacion propia del verificador AST (no es el harness oficial del leaderboard), sobre 1240 prompts:

| Modelo | Precision (IC 95 %) |
|---|---|
| Base Qwen3.5-2B | 68,0 % [65,3; 70,5] |
| Este adaptador | 86,3 % [84,3; 88,1] |

McNemar exacto emparejado: p = 6,5e-45.

| Categoria | n | Base | Adaptador |
|---|---|---|---|
| simple | 400 | 75,5 % | 87,8 % |
| multiple | 200 | 80,0 % | 89,0 % |
| parallel | 200 | 32,0 % | 80,5 % |
| parallel_multiple | 200 | 60,0 % | 85,0 % |
| irrelevance | 240 | 82,1 % | 87,5 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GB con el modelo base en 4 bits NF4 y cuantizacion doble, escenario en el que el autor verifico los resultados.
- GPU recomendadas: cualquier NVIDIA con al menos 4 GB de VRAM en la configuracion cuantizada; GPUs de gama alta como A100, H100 o RTX 4090 no son necesarias.
- Cabe en GPU de consumo: si, el autor indica que se ejecuta en una GPU NVIDIA de 4 GB.
- Opciones de despliegue: cargando el adaptador con PEFT sobre el base en transformers (requiere transformers >= 5.17, peft, accelerate y bitsandbytes); el autor no documenta despliegue alternativo con vLLM, llama.cpp, Ollama ni TGI, y el formato XML de salida exige la plantilla de chat de Qwen3.5.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito adicional: el adaptador no funciona de forma autonoma; es necesario cargar el modelo base Qwen/Qwen3.5-2B y superponer el LoRA.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Los unicos datos comparativos son frente a su modelo base:

| Modelo | Parametros | Contexto | BFCL v3 (reimpl.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3.5-2B) | 2B + LoRA | no disponible | 86,3 % | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3.5-2B base | 2B | no disponible | 68,0 % | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Todas las metricas se midieron con el modelo base en 4 bits NF4 y decodificacion voraz; no se ha evaluado en precision completa.
- El adaptador esta entrenado exclusivamente en el formato XML nativo de Qwen3.5; otros formatos de llamada pueden no funcionar.
- La mejora en llamadas simples es marginal (54,4 % a 59,6 %, n = 57 en el test interno); el punto fuerte es la gestion de llamadas paralelas y la discriminacion de no_call e irrelevancia.
- Las cifras de BFCL provienen de una reimplementacion propia del verificador AST del autor, no del harness oficial; no deben compararse directamente con el leaderboard oficial.
- El modelo base alcanzo el limite de `max_new_tokens` en 110 de los 1240 prompts de BFCL (el adaptador, en 2 de 1240), por lo que algunas puntuaciones del base pueden estar subestimadas por truncamiento.
- El adaptador solo genera la llamada; la ejecucion de la herramienta recae en el codigo del usuario.
- Sesgos conocidos: no disponibles; no se ha documentado evaluacion de sesgos en la model card.
- Riesgo de alucinacion: no documentado; como modelo de tool calling, puede generar llamadas a herramientas o parametros inexistentes, por lo que conviene validar la salida contra el esquema antes de ejecutarla.
- Idiomas soportados: no disponibles, aunque la evaluacion se realizo en ingles.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales reseñadas; el modelo base Qwen3.5-2B tambien es Apache 2.0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el adaptador es un artefacto reciente sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Mrwaan/qwen3.5-2b-tool-calling-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- ToolACE (fuente de datos): no disponible como enlace en la informacion proporcionada
- hermes-function-calling-v1 (fuente de datos): no disponible como enlace en la informacion proporcionada
- BFCL v3 (evaluacion externa): no disponible como enlace en la informacion proporcionada
- Paper, blog o repositorio adicional: no disponibles en la informacion proporcionada
