# DavidAU/LFM2.5-2.6B-Qwen3.8-Super-Thinker

## Resumen

LFM2.5-2.6B-Qwen3.8-Super-Thinker es una cuantizacion GGUF publicada por DavidAU sobre el modelo base LiquidAI/LFM2.5-2.6B, un modelo de lenguaje de 2.697 millones de parametros (2,69B) desarrollado por Liquid AI y orientado a despliegue en dispositivos edge. El autor anade un sistema propietario denominado Turbo Brilliance que inyecta, en tiempo de inferencia y mediante instrucciones en el propio prompt, hasta 12 modos de razonamiento y 12 modos de instruccion seleccionables dinamicamente, con el objetivo de reducir el numero de regeneraciones necesarias para obtener una respuesta util.

El modelo base es un transformer de proposito general con entrenamiento agentico y soporte de tool calling, ventana de contexto de 128k tokens y licencia Apache 2.0. La relevancia de esta publicacion radica en que demuestra como un modelo de menos de 3B parametros puede aproximarse al comportamiento de modelos mucho mayores cuando se le priming con instrucciones estructuradas antes de la fase de razonamiento, manteniendo un coste de inferencia bajo y la posibilidad de ejecutarse en GPU de consumo.

La ficha se centra en la version cuantizada distribuida en Hugging Face (38,7 GB de repositorio, con variantes de cuantizacion MAX, NEO Imatrix y BF16) y en las modificaciones introducidas por el autor, que no forman parte del modelo original de Liquid AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base LiquidAI/LFM2.5-2.6B); capa de prompting propietaria Turbo Brilliance anadida por el autor de la cuantizacion |
| Parametros totales | 2.697.198.592 (2,69B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (131.000 segun la model card); se recomienda un minimo de 24.000 tokens para los modos de razonamiento |
| Tipos de cuantizacion | GGUF en varias precisiones (MAX quants, NEO Imatrix) y BF16 |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors disponible en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 2,69B parametros entrenado por Liquid AI con un pipeline que incluye preentrenamiento, ajuste supervisado y entrenamiento agentico con soporte explicito de tool calling. La model card del autor no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset; esa informacion corresponde a la model card original de LiquidAI/LFM2.5-2.6B, que no se incluye en la informacion disponible.

La innovacion principal de esta publicacion no reside en el entrenamiento sino en la capa de inferencia: el sistema Turbo Brilliance inyecta entre cientos y miles de tokens de instrucciones en la fase previa al razonamiento, en milisegundos, para condicionar el modo de respuesta. El autor describe 12 modos de razonamiento y 12 modos de instruccion, seleccionables mediante etiquetas en el prompt, API o cambios de palabra clave compatibles con vLLM. No se documenta si estos modos implican modificaciones de pesos o solo cambios en el prompt de sistema; la model card sugiere lo segundo. No se han publicado detalles sobre decodificacion especulativa, atencion lineal u otras optimizaciones internas del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto general con soporte de conversacion multi-turno.
- Razonamiento en 12 modos seleccionables (incluido el modo "spoon" citado por el autor) que ajustan la profundidad y el estilo de la cadena de razonamiento.
- 12 modos de instruccion para tareas de formato, extraccion, clasificacion y redaccion.
- Tool calling y function calling, heredados del entrenamiento agentico del modelo base.
- Razonamiento multi-paso y uso como componente en pipelines de agentes.
- Soporte multilingue en 16 idiomas, incluido el espanol.
- Sistema de ayuda interactiva integrado en el modelo para alinear el modo de razonamiento con el caso de uso.
- Longitud de salida tipica de 2k a 12k tokens segun el modo; el modelo respeta instrucciones explicitas de longitud.
- Capacidad de ajuste de temperatura, top-k, min-p y top-p documentada por el autor.

## Casos de uso

- Atencion al cliente automatizada: con 128k tokens de contexto el modelo puede mantener conversaciones largas con historial completo y usar los modos de instruccion para forzar tono, formato y politicas de respuesta sin reentrenar.
- Generacion de codigo en produccion: el soporte de tool calling permite integrarlo en pipelines de CI/CD como generador de parches o explicador de errores, con el modo de razonamiento adecuado para tareas de depuracion.
- Agentes de automatizacion de escritorio o movil: al ser un modelo de 2,69B puede ejecutarse en el propio dispositivo y decidir llamadas a herramientas locales con latencia baja.
- Extraccion de informacion de documentos largos: la ventana de 128k permite procesar contratos o informes completos y los modos de instruccion estructuran la salida en JSON o tablas.
- Asistente de investigacion multilingue: los 16 idiomas soportados permiten resumir y comparar fuentes en espanol, ingles, aleman, japones o arabe en una misma sesion.
- Prototipado rapido de aplicaciones LLM: al caber en GPU de consumo y ofrecer cuantizaciones MAX y BF16, sirve para validar prompts y flujos agenticos antes de migrar a modelos mayores.
- Educacion y tutoria: los modos de razonamiento permiten alternar entre explicaciones paso a paso y respuestas concisas segun el nivel del estudiante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor remite a la model card original de LiquidAI/LFM2.5-2.6B para los benchmarks del modelo base, pero no incluye cifras propias ni comparativas numericas de los modos Turbo Brilliance.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5-2 GB en cuantizacion Q4, 3-4 GB en Q8 y unos 5,5 GB en BF16 para los 2,69B parametros, sin contar la cache KV.
- GPU recomendadas: cualquier GPU con 8 GB o mas para cuantizaciones altas; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas. Para contexto de 128k la cache KV exige VRAM adicional considerable.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones Q4 o Q5; para BF16 se recomienda 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (el autor menciona compatibilidad con cambios de palabra clave de vLLM) y TGI mediante el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor afirma que la inyeccion de instrucciones Turbo Brilliance ocurre en milisegundos, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-2.6B-Qwen3.8-Super-Thinker (esta ficha) | 2,69B | 128k | Apache 2.0 | GGUF | Modos Turbo Brilliance anadidos por DavidAU |
| LiquidAI/LFM2.5-2.6B | 2,69B | 128k | Apache 2.0 | safetensors | Modelo base original, sin modos adicionales |
| Qwen2.5-3B-Instruct | 3,09B | 32k | Apache 2.0 | safetensors, GGUF | Alternativa de tamano similar con contexto menor |
| Llama-3.2-3B-Instruct | 3,21B | 128k | Llama 3.2 Community License | safetensors, GGUF | Contexto comparable, licencia mas restrictiva |

La comparativa se limita a parametros, contexto, licencia y formato porque no hay datos de benchmarks publicados para esta version en la informacion disponible.

## Limitaciones y advertencias

- Los modos Turbo Brilliance son una capa de prompting anadida por un tercero, no una capacidad entrenada del modelo; su comportamiento puede degradarse con prompts muy largos o fuera de distribucion.
- El autor califica la publicacion como BETA y solicita reportes de fallos, lo que implica que la estabilidad en produccion no esta garantizada.
- Riesgo de alucinacion inherente a un modelo de 2,69B: la calidad factua es inferior a la de modelos de 7B o superiores, especialmente en dominios especializados.
- La cuantizacion afecta directamente al rendimiento de los modos de razonamiento; cuantizaciones bajas pueden producir respuestas incoherentes o truncadas.
- El contexto maximo de 128k exige VRAM adicional para la cache KV y puede ralentizar la generacion en GPU de consumo.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el autor no especifica si las modificaciones de prompting tienen alguna restriccion adicional; conviene revisar la model card completa antes de desplegar.
- El soporte de 16 idiomas no garantiza calidad uniforme; el espanol esta incluido pero no se publican evaluaciones por idioma.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/LFM2.5-2.6B-Qwen3.8-Super-Thinker
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Perfil del autor: https://huggingface.co/DavidAU
- Coleccion Turbo Brilliance: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Paper de referencia citado en los tags: arxiv:2511.23404
