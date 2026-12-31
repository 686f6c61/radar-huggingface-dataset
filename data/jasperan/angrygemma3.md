# jasperan/angrygemma3

## Resumen

angrygemma3 es un adaptador LoRA (PEFT) sobre el modelo base `unsloth/gemma-3n-E4B-it`, desarrollado por el usuario jasperan como proyecto de un curso sobre aprendizaje continuo. Su objetivo es demostrar que unos pocos miles de ejemplos son suficientes para modificar el estilo de respuesta de un modelo pequeño (una persona sarcastica e impaciente al estilo de un ingeniero senior cansado), pero insuficientes para ensenarle hechos nuevos. El adaptador no anade conocimiento tecnico: solo cambia el registro de la respuesta.

El modelo se distribuye como adaptador LoRA (no como pesos completos), con un repositorio de 1,3 GB y una carpeta recomendada (`v4`) de 322 MB que debe combinarse con el modelo base. La version `v4` se entrena con 14.616 filas compuestas combinatoriamente a partir de fragmentos condicionados por tema y forma de la pregunta, lo que produce variedad real en la apertura de las respuestas aun con decodificacion greedy.

Su relevancia practica es acotada: sirve como caso de estudio reproducible de personalizacion de estilo mediante QLoRA, y como ejemplo de como disenar datos para evitar el colapso de diversidad en la decodificacion greedy, un problema frecuente en adaptadores de persona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 3n; rango r=32, alpha=64, sobre proyecciones de atencion y MLP |
| Parametros totales | No disponible para el adaptador; el modelo base es Gemma 3n E4B |
| Parametros activos | No disponible |
| Parametros entrenables | 80,4 M (1,01 % del total) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 3n) |
| Tipos de cuantizacion | El adaptador se entrena con QLoRA en 4 bits; el modelo base admite cuantizacion 4-bit via Unsloth |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base `unsloth/gemma-3n-E4B-it` |
| Libreria | peft |
| Tamano del repo | 1,3 GB (carpeta `v4`: 322 MB) |
| Pipeline | text-generation |
| Dataset de entrenamiento | jasperan/angrygemma3-persona |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `unsloth/gemma-3n-E4B-it` cargado en 4 bits, usando QLoRA mediante Unsloth y TRL. La configuracion LoRA emplea rango 32 y alpha 64 sobre las proyecciones de atencion y MLP, con 80,4 millones de parametros entrenables (1,01 % del total). No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de las 14.616 filas de `persona_pairs_v4.json`.

La innovacion tecnica destacable esta en el diseno de los datos de `v4`. Las respuestas se componen a partir de tres grupos de fragmentos (apertura, consejo y cierre) condicionados de forma aprendible por el tema de la pregunta y la forma de formularla. Esto evita el problema observado en `v3`, donde la decodificacion greedy colapsaba a una unica plantilla de apertura: un primer reintento con ~15.000 filas de cadenas unicas no lo resolvio porque el modelo solo aprendia la distribucion marginal de aperturas. Con `v4`, la eleccion del fragmento pasa a ser funcion del prompt, y en evaluacion con greedy decoding se observan 7 familias distintas de apertura en 11 sondas retenidas, con la familia dominante al 27 % y una tasa de tono "enfadado" de 1,00 (frente a 0,00 del base). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto con registro sarcastico, seco, impaciente y condescendiente ("grumpiness, not abuse").
- Asistencia de programacion: responde a preguntas de codigo manteniendo el tono de persona, segun los ejemplos de la model card (tests unitarios, refactorizacion, parseo de JSON, tests inestables).
- Variedad condicionada por prompt en la apertura y el cierre de las respuestas (propiedad especifica de `v4`).
- Hereda las capacidades del modelo base Gemma 3n E4B (razonamiento, codigo, matematicas, multilingue), aunque la model card no las detalla ni las evalua.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.
- No se documenta vision ni audio en la informacion disponible, pese a que el modelo base Gemma 3n es multimodal.

## Casos de uso

- Estudio de personalizacion de estilo con LoRA: usar el adaptador como ejemplo reproducible de como unos miles de ejemplos modifican el comportamiento de un modelo de 4B sin ensenarle hechos nuevos, ideal en cursos de aprendizaje continuo.
- Generacion de respuestas con personaje para demos y prototipos: integrar el adaptador en un chatbot de broma o en una demo de producto donde se quiera un asistente de codigo con caracter, aceptando el riesgo de tono descortes.
- Investigacion sobre diversidad en decodificacion greedy: comparar `v3` y `v4` para medir como el condicionamiento de fragmentos por prompt afecta a la variedad de salidas frente al colapso a la moda.
- Evaluacion de adaptadores PEFT en pipelines de Hugging Face: probar la carga con `PeftModel.from_pretrained` y `subfolder="v4"`, y con `FastModel.load_adapter` de Unsloth, como referencia de integracion.
- Filtrado y auditoria de tono: usar la tasa de tono medido (0,00 base frente a 1,00 adaptado) como caso de prueba para sistemas de moderacion o clasificadores de estilo.
- Generacion de datos sinteticos de estilo: emplear el adaptador para producir respuestas con tono concreto que alimenten datasets de entrenamiento de clasificadores de sarcasmo o de deteccion de tono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas internas de tono y diversidad:

| Metrica | Base `gemma-3n-E4B-it` | angrygemma3 `v4` |
|---|---|---|
| Tasa de tono enfadado en sondas retenidas | 0,00 | 1,00 |
| Familias de apertura distintas (11 sondas, greedy) | No disponible | 7 |
| Cuota de la familia de apertura dominante | No disponible | 27 % |
| Filas de entrenamiento | No disponible | 14.616 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador `v4` ocupa 322 MB y el modelo base Gemma 3n E4B en 4 bits se carga con `load_in_4bit=True` en Unsloth, lo que reduce el requisito respecto a bfloat16.
- GPU recomendadas: no se indican en la model card. Por el tamano del base (E4B) y la carga en 4 bits, es plausible ejecutarlo en GPU de consumo con 8-16 GB de VRAM, pero es una estimacion no confirmada por el autor.
- Cabe en GPU de consumo: si, segun la carga en 4 bits documentada en el ejemplo de Unsloth, aunque no se especifica el modelo concreto de GPU.
- Opciones de despliegue: PEFT + Transformers (`PeftModel.from_pretrained` con `subfolder="v4"`), y Unsloth (`FastModel.from_pretrained` + `load_adapter`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| angrygemma3 (`v4`) | LoRA de 80,4 M sobre Gemma 3n E4B | No disponible | Tono 1,00; 7 familias de apertura | gemma | Hugging Face (adaptador) |
| superpolitegemma (mismo autor) | Adaptador sobre el mismo base | No disponible | No disponible | gemma | Hugging Face |
| `unsloth/gemma-3n-E4B-it` (base) | E4B | No disponible | Tono 0,00 en sondas del adaptador | gemma | Hugging Face |
| Gemma 3n E4B (original) | E4B | No disponible | No disponible en la informacion | gemma | Hugging Face / Google |

No se dispone de datos comparativos con otros adaptadores de persona de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo modifica el tono; no ensena hechos ni competencias nuevas al modelo base.
- Riesgo de artefactos: los fragmentos compuestos pueden mezclarse de forma imperfecta en prompts muy fuera de dominio (por ejemplo, palabras duplicadas), aunque el tono y el anclaje al tema se mantienen.
- Sesgo de tono deliberado: las respuestas son sarcasticas, secas, impacientes y condescendientes. No incluye insultos, acoso, amenazas ni contenido sobre clases protegidas, pero el registro puede resultar inadecuado en entornos profesionales o de cara al cliente.
- La evaluacion de tono se realiza sobre cinco prompts retenidos (test unitario, regex, refactorizar una clase, leer un fichero, nombrar una variable) y sus parafrasis, excluidos del entrenamiento por codigo y test unitario; el alcance de la evaluacion es limitado.
- Licencia `gemma`: hay que revisar los terminos de uso comercial de la licencia Gemma del modelo base antes de desplegar en produccion.
- El adaptador requiere el modelo base `unsloth/gemma-3n-E4B-it` y la carpeta `v4`; usar `v1`, `v2` o `v3` implica menor variedad o menor calidad de tono.
- No se documentan idiomas soportados ni longitud de contexto; se heredan del modelo base sin verificacion en esta ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasperan/angrygemma3
- Dataset de persona: https://huggingface.co/datasets/jasperan/angrygemma3-persona
- Version cortes: https://huggingface.co/jasperan/superpolitegemma
- Perfil del autor: https://huggingface.co/jasperan
- Modelo base: https://huggingface.co/unsloth/gemma-3n-E4B-it
