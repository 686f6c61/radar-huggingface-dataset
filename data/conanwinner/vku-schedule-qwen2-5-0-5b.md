# conanWinner/vku-schedule-qwen2.5-0.5b

## Resumen

VKU Schedule – Qwen2.5-0.5B es un ajuste fino del modelo Qwen2.5-0.5B-Instruct de Alibaba, desarrollado por el usuario conanWinner. Su funcion es convertir peticiones de horario escritas en vietnamita por estudiantes de la Universidad de Vietnam y Corea (VKU) en objetos JSON estructurados que alimentan un planificador automatico de horarios. El modelo resuelve el paso de traduccion entre lenguaje natural y restricciones formales de planificacion, una tarea donde los modelos genericos suelen producir JSON invalido o inventar campos.

El ajuste se realizo con LoRA de rango 32 fusionado sobre el modelo base, con learning rate 0.0002, 3 epocas y precision fp16. Con 494 millones de parametros, es un modelo pequeno pensado para inferencia local y despliegue de bajo coste. La version actual (R4) se reentreno desde el modelo original incorporando frases reescritas por LLM, teencode vietnamita, abreviaturas de asignaturas y nombres sin diacriticos.

La relevancia del modelo reside en su especializacion: aunque su rendimiento en tareas generales es limitado por tamano, en la tarea concreta de extraccion de restricciones de horario alcanza un 76% de exactitud JSON completa en el conjunto de test gold y un F1 de atomos de 0,962. Es un ejemplo de como un modelo de 0,5B puede sustituir a modelos mucho mayores en un dominio acotado con salida estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct; el autor no la especifica) |
| Tipos de cuantizacion | no disponible (pesos en fp16/safetensors; no se publican GGUF) |
| Idiomas soportados | vietnamita (unico idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso con atencion causal estandar y RoPE. Sobre esa base se aplico un ajuste fino supervisado con LoRA de rango 32, learning rate 0.0002, 3 epocas y fp16, con los adaptadores fusionados en los pesos finales. No se documenta el uso de RLHF ni DPO; el entrenamiento es exclusivamente de imitacion sobre pares entrada-salida.

Los datos de entrenamiento son frases de peticion de horario sinteticas generadas por script a partir de un libro de trabajo con 38 tipos de restricciones, complementadas con frases reescritas por un LLM y, en la version R4, con teencode, nombres abreviados de asignaturas y nombres de profesores sin diacriticos. El conjunto de datos de entrenamiento no se publica. Las frases gold de test no se usaron durante la generacion de datos. La innovacion principal no es arquitectonica sino de formato: la salida sigue un esquema JSON v2 con campos `prefer`, `avoid`, `limit`, `relation`, `scope`, `level` y `unsupported`, y el modelo esta entrenado para copiar literalmente nombres de asignaturas y profesores tal como los escribe el estudiante, dejando la normalizacion a la aplicacion posterior.

## Capacidades

- Generacion de JSON estructurado a partir de lenguaje natural en vietnamita, con esquema v2 fijo.
- Extraccion de restricciones de horario: preferencias y evitaciones de sesion (manana/tarde), dia, profesor, zona y hora.
- Restricciones cuantitativas: numero de dias, asignaturas por dia, sesiones consecutivas.
- Relaciones de orden entre asignaturas (campo `relation`).
- Ambito de aplicacion (`scope`) para limitar una restriccion a un dia o asignatura concreta.
- Niveles de prioridad (`must`, `high`) en las restricciones.
- Deteccion de peticiones no representables y volcado literal en el campo `unsupported`.
- Manejo de teencode, abreviaturas de asignaturas y nombres sin diacriticos.
- Generacion determinista (greedy) con parada en el token de fin de turno.
- No soporta tool calling, agentes multi-paso, vision ni audio; es un modelo texto-a-JSON de un solo turno.

## Casos de uso

- Planificacion de horarios universitarios: el modelo recibe la peticion del estudiante en vietnamita y devuelve el JSON de restricciones que consume el motor de planificacion; su exactitud de conjunto completo (76% en test gold) lo hace adecuado como primer paso con validacion de esquema posterior.
- Asistente conversacional de matricula: integrado en un chatbot que recoge preferencias del alumno turno a turno y acumula restricciones; el campo `unsupported` permite derivar a atencion humana las peticiones fuera de alcance.
- Preprocesado en pipelines de backend: el modelo se ejecuta en local con 0,5B de parametros y 3,3 s de latencia en una GTX 1650, por lo que puede desplegarse como microservicio de extraccion sin GPU de datacenter.
- Normalizacion de entradas ruidosas: gracias al entrenamiento con teencode y nombres sin diacriticos, sirve para procesar formularios o mensajes informales de estudiantes antes de la validacion contra el catalogo oficial de asignaturas.
- Generacion de datos de prueba: el esquema JSON v2 producido puede usarse para crear casos de prueba del planificador o para validar reglas de negocio.
- Investigacion sobre salida estructurada: como caso de estudio de ajuste fino de un modelo de 0,5B para una tarea de extraccion con esquema fijo, con metricas de exactitud de conjunto y F1 de atomos publicadas.
- Filtrado y clasificacion de peticiones: el campo `unsupported` permite separar solicitudes representables de las que requieren intervencion manual en un flujo de triaje.

## Benchmarks y rendimiento

Resultados publicados por el autor para la version R4:

| Metrica | Valor |
|---|---|
| Exactitud JSON completa, gold dev (30 frases) | 87% |
| Exactitud JSON completa, gold test (50 frases) | 76% |
| Intervalo de confianza al 95% (test) | 64–88% |
| Frases largas de test resueltas | 13/19 |
| F1 de atomos | 0,962 |
| Exactitud de conjunto en 2.867 frases de test | 0,944 |
| Frases con teencode y nombres abreviados (40 frases), entrada directa | 82% |
| Mismas frases tras normalizar teencode | 85% |
| Latencia en GTX 1650 (medida en R2) | 3,3 s |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que el conjunto de 40 frases con teencode es pequeno y que parte de sus errores se revisaron antes de generar los datos de R4, por lo que esas cifras son optimistas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los pesos, mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 2 GB o mas.
- Cuantizacion a 8 bits: alrededor de 0,5 GB de pesos; a 4 bits, unos 0,3 GB, aunque el autor no publica pesos GGUF.
- GPU recomendadas: cualquier GPU consumer moderna; el autor midio 3,3 s de latencia en una GTX 1650. Tambien funciona en CPU para volumenes bajos.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con `device_map="auto"` (metodo documentado por el autor), vLLM o TGI para serving con concurrencia, y conversion a GGUF para llama.cpp u Ollama si se necesita ejecucion en CPU.
- Latencia y throughput: 3,3 s por peticion en GTX 1650 con generacion greedy y hasta 640 tokens nuevos; el throughput no se documenta.

## Comparativa con modelos similares

El autor entrena cinco modelos con los mismos datos y receta; la comparacion directa es con esos hermanos de proyecto. No se dispone de sus metricas individuales en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VKU Schedule Qwen2.5-0.5B (este) | 494 M | no disponible | Apache 2.0 | Hugging Face |
| VKU Schedule Qwen3-0.6B | ~0,6 B | no disponible | no disponible | Hugging Face |
| VKU Schedule Qwen2.5-1.5B | ~1,5 B | no disponible | no disponible | Hugging Face |
| VKU Schedule Qwen3.5-0.8B | ~0,8 B | no disponible | no disponible | Hugging Face |
| VKU Schedule ViT5-base | ~0,2 B (encoder-decoder) | no disponible | no disponible | Hugging Face |

Frente a alternativas genericas como Qwen2.5-0.5B-Instruct sin ajustar, este modelo gana en adherencia al esquema JSON v2 y en manejo de vocabulario especifico de VKU, a costa de perder capacidad general y de quedar restringido al dominio de horarios academicos.

## Limitaciones y advertencias

- Dominio muy restringido: solo cubre el contexto de horarios de VKU (asignaturas, zonas, sesiones, franjas); las peticiones fuera de ese ambito pueden producir JSON incorrecto.
- Error mas frecuente: omitir restricciones referidas a asignaturas concretas en frases largas, y desacertar en la frontera del campo `unsupported`.
- El conjunto de test gold tiene solo 50 frases, con un intervalo de confianza del 64–88%; las cifras de exactitud son fragiles.
- Los resultados con teencode y nombres abreviados (82–85%) proceden de un conjunto de 40 frases con posible contaminacion en el diseno de R4, por lo que son optimistas.
- El modelo puede generar JSON invalido en casos raros; el autor recomienda validar siempre contra un esquema y disponer de un plan de contingencia.
- No se publican los datos de entrenamiento, lo que dificulta auditar sesgos o cobertura.
- Idioma unico: vietnamita; no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tambien es Apache 2.0, sin restricciones adicionales conocidas.
- No dispone de tool calling ni de razonamiento multi-paso; no debe usarse como agente general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Version anterior (tag r2): https://huggingface.co/conanWinner/vku-schedule-qwen2.5-0.5b/tree/r2
- Modelo hermano Qwen3-0.6B: https://huggingface.co/conanWinner/vku-schedule-qwen3-0.6b
- Modelo hermano Qwen2.5-1.5B: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-1.5b
- Modelo hermano Qwen3.5-0.8B: https://huggingface.co/conanWinner/vku-schedule-qwen3.5-0.8b
- Modelo hermano ViT5-base: https://huggingface.co/conanWinner/vku-schedule-vit5-base
