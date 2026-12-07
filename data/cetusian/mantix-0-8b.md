# cetusian/mantix-0.8b

## Resumen

mantix-0.8b es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario cetusian y publicado bajo licencia Apache 2.0. Su proposito es convertir peticiones en lenguaje natural de un usuario de movil ("enciende la linterna y muestrame la biblioteca en el mapa") en llamadas a funciones exactas sobre un conjunto cerrado de siete herramientas de Android: linterna, ajustes de Wi-Fi, calendario, mapas, correo, contactos y algunas mas. El modelo esta pensado para ejecutarse en el propio dispositivo, sin ida y vuelta al servidor.

El modelo parte de una arquitectura hibrida Qwen3.5 de 24 capas con un patron 3:1: 18 capas de gated DeltaNet (memoria de ejecucion rapida) y 6 capas de atencion completa, con anchura de 1024 y aproximadamente 0,8 mil millones de parametros. El adaptador se entrena con GRPO (Group Relative Policy Optimization) sobre el dataset google/mobile-actions, con recompensa de coincidencia exacta estricta: cada nombre de funcion y cada argumento deben aparecer en orden correcto.

La relevancia actual radica en su enfoque: un modelo pequeno, afinado con refuerzo en una sola GPU L40S durante unos 60 minutos, que mejora la precision de llamadas a funciones del 74,2 % al 85,3 % en 961 peticiones reservadas. Es un ejemplo reproducible de como el RL con recompensas exactas puede corregir fallos sistematicos de modelos pequenos en tareas de tool calling, manteniendo el despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5: 24 capas (18 gated DeltaNet + 6 atencion completa), anchura 1024, patron 3:1 |
| Parametros totales | aproximadamente 0,8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); el base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura hibrida que combina capas de gated DeltaNet, un mecanismo de memoria lineal recurrente, con capas de atencion completa en una proporcion 3:1 (18 frente a 6). Esta mezcla busca reducir el coste de atencion en contextos largos manteniendo capacidad de recuperacion profunda. El adaptador mantix-0.8b se aplica como LoRA de rango 16 sobre este base.

El entrenamiento se realizo con GRPO durante 20 pasos, con 32 peticiones por paso y 8 rollouts por peticion, respuestas de hasta 256 tokens y modo de razonamiento desactivado (thinking off). La recompensa es la regla de coincidencia exacta de Google: todos los nombres de funcion y todos los argumentos, en orden, o cero. El dataset google/mobile-actions (CC-BY-4.0) contiene 8.693 peticiones de entrenamiento. Todo el entrenamiento cupo en una GPU L40S en aproximadamente 60 minutos, usando el motor surogate con entrenador e inferencia compartiendo la misma tarjeta (grpo-colocate). Un detalle relevante: el paso 40 obtuvo peor resultado (83,8 %) que el paso 20 (85,3 %), lo que sugiere sobreentrenamiento o deriva de politica.

## Capacidades

- Generacion de llamadas a funciones (function calling) sobre un conjunto cerrado de siete herramientas de Android: linterna, Wi-Fi, calendario, mapas, correo, contactos y otras.
- Resolucion de comandos multi-accion: el modelo aprende a completar ambas mitades de una peticion compuesta ("haz x y luego y"), que es donde los modelos pequenos suelen fallar.
- Extraccion de entidades y argumentos en lenguaje natural, incluida la preservacion de contexto geografico o de localizacion dentro del argumento de la funcion.
- Generacion de texto general heredada del base Qwen3.5-0.8B (no es el foco del adaptador).
- No se documenta soporte de vision, audio ni modo de razonamiento extendido; de hecho, el entrenamiento se hizo con thinking desactivado.

## Casos de uso

- Capa de comandos de voz en el dispositivo: transcripcion a texto seguida de mantix-0.8b para producir las llamadas a funciones, sin round trip al servidor. El tamano de 0,8B permite ejecucion en telefono.
- Domotica y automatizacion del hogar: reentrenar el adaptador sobre la lista de funciones propias del producto y unos miles de peticiones para obtener un enrutador de intents local.
- Asistentes de aplicacion con intents cerrados: integrar el modelo como capa de traduccion entre lenguaje natural y la API interna de la app (agenda, mapas, contactos).
- Procesamiento de comandos compuestos en pipelines de automatizacion: cuando una peticion requiere dos o mas acciones encadenadas, el modelo completa ambas en lugar de truncar.
- Prototipado rapido de agentes de bajo coste: servir el adaptador con transformers + peft o con surogate para validar un flujo de tool calling antes de invertir en un modelo mayor.
- Filtrado y normalizacion de argumentos: usar la coincidencia exacta como criterio para descartar llamadas mal formadas antes de ejecutarlas en el dispositivo.
- Educacion e investigacion: ejemplo reproducible de GRPO con recompensa exacta sobre un modelo pequeno, con configuraciones y entorno abiertos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el split de evaluacion de google/mobile-actions con 961 peticiones reservadas, decodificacion greedy y mismo prompt y presupuesto que en entrenamiento:

| Modelo / paso | Exact match (961 peticiones) |
|---|---|
| Qwen3.5-0.8B base | 74,2 % |
| mantix-0.8b (paso 20) | 85,3 % |
| mantix-0.8b (paso 40, entrenamiento mas largo) | 83,8 % |

Comprobacion externa con transformers + peft sobre las primeras 48 peticiones reservadas: base 72,9 % frente a 89,6 % del adaptador, con 8 corregidas y 0 rotas. El autor advierte que es una sola ejecucion y una sola semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 0,8B en bfloat16 ocupa aproximadamente 1,6 GB de pesos; con overhead de activaciones y cache, cabe holgadamente en 4-6 GB. El adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es suficiente; el entrenamiento se realizo en una L40S (48 GB) en unos 60 minutos.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM; tambien en Apple Silicon mediante llama.cpp si se fusiona el adaptador con el base y se convierte a GGUF.
- Opciones de despliegue: transformers + peft (segun la model card), surogate serve con el adaptador cargado en runtime, y previsiblemente vLLM o llama.cpp tras fusionar el adaptador con el base (no documentado por el autor).
- Latencia y throughput: no disponibles. El autor no publica mediciones de latencia en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact match (mobile-actions) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mantix-0.8b | ~0,8B (LoRA sobre Qwen3.5-0.8B) | no disponible | 85,3 % (961 peticiones) | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | ~0,8B | no disponible | 74,2 % (961 peticiones) | Apache 2.0 | Hugging Face |
| corvex-0.8b (misma familia) | ~0,8B | no disponible | no aplica (aritmetica de cuenta atras: 1 % a 69,5 %) | Apache 2.0 | Hugging Face |
| sentrikat-0.8b (misma familia) | ~0,8B | no disponible | no aplica (guard de politica de contenido: 54,4 % a 78,1 %) | Apache 2.0 | Hugging Face |

No se dispone de datos publicados que comparen mantix-0.8b con modelos de tool calling de otros autores en el mismo benchmark.

## Limitaciones y advertencias

- Conjunto cerrado de siete herramientas: anadir una herramienta nueva requiere nuevas filas de entrenamiento; el modelo no generaliza a funciones no vistas.
- Las fechas son relativas a la fecha del system prompt del dataset; fuera de ese contexto pueden producirse errores en argumentos temporales.
- La metrica de coincidencia exacta es estricta: una palabra extra en un argumento cuenta como fallo, por lo que el 85,3 % no equivale a una tasa de exito funcional en produccion.
- Entrenamiento con una sola semilla y una sola ejecucion; la varianza no esta caracterizada.
- El paso 40 rindio peor que el 20: no conviene alargar el entrenamiento sin reevaluar.
- Idioma: la model card declara solo ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en argumentos (nombres de lugares, fechas) heredado del base; conviene validar los argumentos antes de ejecutar acciones en el dispositivo.
- El adaptador se distribuye como LoRA PEFT; para despliegue en llama.cpp u Ollama hay que fusionarlo con el base y convertirlo, paso no documentado por el autor.
- No hay resultados de benchmarks verificados de forma independiente; todos los numeros proceden del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/mantix-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset google/mobile-actions: https://huggingface.co/datasets/google/mobile-actions
- Motor surogate (GitHub): https://github.com/invergent-ai/surogate
- Documentacion del kit de telefono en surogate: https://docs.surogate.ai/engine/examples/kits/phone/
- Perfil del autor: https://huggingface.co/cetusian
- Modelos relacionados de la familia action-fleet:
  - https://huggingface.co/cetusian/pocket-atlas-0.8b
  - https://huggingface.co/cetusian/corvex-0.8b
  - https://huggingface.co/cetusian/sentrikat-0.8b
  - https://huggingface.co/cetusian/spinnex-0.8b
  - https://huggingface.co/cetusian/octorig-2b
  - https://huggingface.co/cetusian/sonorca-2b
