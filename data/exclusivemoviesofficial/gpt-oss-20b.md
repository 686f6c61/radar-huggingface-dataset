# ExclusiveMoviesOfficial/gpt-oss-20b

## Resumen

gpt-oss-20b es un modelo de lenguaje de pesos abiertos desarrollado por OpenAI, publicado bajo licencia Apache 2.0. Forma parte de la familia gpt-oss, que incluye tambien la variante mayor gpt-oss-120b. Con 20.914.757.184 parametros totales (21B) y 3.6B parametros activos, emplea una arquitectura de mezcla de expertos (MoE) disenada para ofrecer baja latencia en inferencia local y en casos de uso especializados, a diferencia del modelo de 120B orientado a produccion general de alta capacidad de razonamiento.

El modelo se entreno sobre el formato de respuesta harmony, un formato propietario de OpenAI que estructura los turnos de conversacion y las llamadas a herramientas; segun el autor, el modelo no funciona correctamente fuera de ese formato. Destaca por incorporar razonamiento configurable (low, medium, high), cadena de pensamiento completa accesible para depuracion, capacidades agenticas nativas (function calling, navegacion web, ejecucion de codigo Python y salidas estructuradas) y cuantizacion MXFP4 de los pesos MoE, lo que permite ejecutarlo en menos de 16 GB de memoria.

Su relevancia actual radica en que combina una licencia permisiva sin copyleft con un tamano que cabe en hardware de consumo, manteniendo capacidades de razonamiento y agenticas propias de modelos mucho mayores. Esta ficha se refiere a la copia alojada por el usuario ExclusiveMoviesOfficial en Hugging Face, que replica los pesos de openai/gpt-oss-20b.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 20.914.757.184 (21B) |
| Parametros activos | 3.6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (cuantizacion de los pesos MoE aplicada en post-entrenamiento); soporte de 8-bit segun tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

gpt-oss-20b es un transformer con mezcla de expertos: de sus 21B parametros totales, solo 3.6B se activan por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. Los pesos MoE se cuantizaron en MXFP4 durante el post-entrenamiento, y todas las evaluaciones publicadas por el autor se realizaron con esa misma cuantizacion. El modelo se entreno sobre el formato harmony, que define la estructura de mensajes, canales de razonamiento y llamadas a herramientas; el autor advierte que debe usarse exclusivamente con dicho formato.

El post-entrenamiento incluye un modo de razonamiento configurable con tres niveles de esfuerzo (low, medium, high) y expone la cadena de pensamiento completa, pensada para depuracion y no para mostrarse al usuario final. El modelo es ajustable mediante fine-tuning de parametros. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni los detalles de las etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento con esfuerzo configurable (low, medium, high).
- Cadena de pensamiento completa accesible, util para depuracion y auditoria de respuestas.
- Capacidades agenticas nativas: function calling, navegacion web, ejecucion de codigo Python y salidas estructuradas.
- Razonamiento multi-paso orientado a tareas agenticas.
- Fine-tuning de parametros para adaptacion a dominios concretos.
- Compatibilidad con endpoints mediante el tag endpoints_compatible y despliegue con vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes locales en hardware de consumo: con cuantizacion MXFP4 el modelo cabe en menos de 16 GB de memoria, por lo que puede ejecutarse en un portatil o estacion de trabajo con GPU consumer para asistentes personales sin conexion.
- Agentes autonomos con herramientas: el soporte nativo de function calling, navegacion web y ejecucion de Python permite construir agentes que consulten APIs, naveguen y ejecuten codigo en un bucle multi-paso.
- Automatizacion de tareas de desarrollo: la ejecucion de codigo Python integrada y las salidas estructuradas facilitan pipelines que generan, ejecutan y validan scripts de forma automatica.
- Atencion al cliente con razonamiento configurable: en modo low se prioriza la latencia para respuestas conversacionales; en modo high se activa razonamiento profundo para consultas complejas.
- Extraccion de datos estructurados: las salidas estructuradas permiten convertir texto libre en JSON validado para ingestion en bases de datos o sistemas de gestion.
- Prototipado e investigacion: la licencia Apache 2.0 y el acceso a la cadena de pensamiento permiten experimentar y auditar el razonamiento sin restricciones de copyleft.
- Despliegue en produccion de baja latencia: los 3.6B parametros activos por token reducen el coste por inferencia frente a modelos densos de tamano equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: menos de 16 GB de memoria con la cuantizacion MXFP4 de los pesos MoE, segun el autor.
- GPU recomendadas: el modelo de 120B de la misma familia cabe en una GPU de 80 GB (NVIDIA H100 o AMD MI300X); para el de 20B el autor no especifica modelos concretos, pero su perfil de memoria lo situa en el rango de GPUs consumer de gama alta.
- Cabe en GPU consumer: si, gracias a la cuantizacion MXFP4 y a los 3.6B parametros activos; el autor cita Ollama y LM Studio como vias para hardware de consumo.
- Opciones de despliegue: transformers (pipeline y transformers serve), vLLM (version 0.10.1+gptoss con wheels especificos), Ollama (gpt-oss:20b), LM Studio (lms get openai/gpt-oss-20b) y las implementaciones de referencia en PyTorch/Triton del repositorio gpt-oss.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b | 21B | 3.6B | no disponible | Apache 2.0 | Hugging Face, Ollama, LM Studio, vLLM |
| gpt-oss-120b | 117B | 5.1B | no disponible | Apache 2.0 | Hugging Face, vLLM, una GPU de 80 GB |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo funciona correctamente con el formato de respuesta harmony; usarlo fuera de ese formato produce resultados incorrectos segun el autor.
- La cadena de pensamiento completa no debe mostrarse al usuario final.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas de error en la informacion disponible.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento adecuado fuera de los idiomas cubiertos en el entrenamiento.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con documentos largos.
- La licencia Apache 2.0 permite uso comercial sin copyleft, pero el autor no detalla restricciones adicionales sobre el uso del formato harmony.
- La copia alojada por ExclusiveMoviesOfficial no presenta descargas ni likes y su fecha de creacion es posterior a la publicacion original; se recomienda verificar la integridad de los pesos frente al repositorio oficial openai/gpt-oss-20b.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/gpt-oss-20b
- Repositorio oficial: https://huggingface.co/openai/gpt-oss-20b
- Modelo mayor de la familia: https://huggingface.co/openai/gpt-oss-120b
- Coleccion gpt-oss: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Sitio del proyecto: https://gpt-oss.com
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Pagina de modelos abiertos de OpenAI: https://openai.com/open-models
- Paper: https://arxiv.org/abs/2508.10925
- Repositorio GitHub: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Guias (cookbook): https://cookbook.openai.com/topic/gpt-oss
- Guia de transformers: https://cookbook.openai.com/articles/gpt-oss/run-transformers
- Guia de vLLM: https://cookbook.openai.com/articles/gpt-oss/run-vllm
- Guia de Ollama: https://cookbook.openai.com/articles/gpt-oss/run-locally-ollama
- Lista de recursos: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
- Ollama: https://ollama.com/download
- LM Studio: https://lmstudio.ai/
