# douglas-mc/mt_slm_ctx_compress-3b-120k

## Resumen

`douglas-mc/mt_slm_ctx_compress-3b-120k` es un ajuste fino mediante LoRA (rango 64, alpha 128) del modelo `ibm-granite/granite-4.0-h-micro`, fusionado en bf16 y publicado por el usuario douglas-mc. Su proposito es muy concreto: actuar como compactador de sesiones largas de un agente de programacion, resumiendo conversaciones de entre 16.000 y 111.000 tokens en una plantilla estructurada de nueve encabezados. No es un modelo de proposito general, sino una pieza especializada dentro de un pipeline de agentes con contexto extendido.

El modelo hereda la arquitectura GraniteMoEHybrid de IBM (tag `granitemoehybrid`), con un total de 3.191.396.096 parametros. El entrenamiento se realizo en tres etapas sobre dos RTX 4090, cubriendo desde el primer paso sesiones de hasta 111.500 tokens, lo que indica un enfasis claro en estabilidad con contextos largos y en evitar los bucles de repeticion que aparecen en sesiones reales complejas.

Es relevante porque aborda un problema practico de ingenieria de agentes: la gestion de la memoria de trabajo en sesiones de codigo de larga duracion. En lugar de ampliar indefinidamente la ventana de contexto, propone comprimir la sesion en un resumen estructurado y determinista (decodificacion greedy) que puede reinyectarse en el prompt del agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoEHybrid (tag `granitemoehybrid`, modelo base `ibm-granite/granite-4.0-h-micro`) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | Entrenado con sesiones de hasta 111.500 tokens; ventana nativa del modelo base no especificada en la informacion disponible |
| Tipos de cuantizacion | Pesos publicados en bf16 (fusion del LoRA); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | `microtensor-submission` (etiqueta `license: other`) |
| Formato de pesos | safetensors (carga con `AutoModelForCausalLM`) |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.0-h-micro` en el commit `d5f01a3ea75f`, una arquitectura hibrida de tipo MoE segun el tag `granitemoehybrid`. Sobre esa base se aplico un LoRA de rango 64 y alpha 128 orientado a la tarea de compactacion de sesiones, que posteriormente se fusiono en bf16 para publicar los pesos completos. El resultado conserva los 3.191.396.096 parametros del modelo base.

El entrenamiento se estructuro en tres etapas sobre dos RTX 4090, con sesiones de hasta 111.500 tokens presentes desde el primer paso. La etapa 1 mezclo longitudes de 16.000 a 111.000 tokens; la etapa 2 se centro en sesiones largas de 40.000 a 111.000 tokens; y la etapa 3 incorporo sesiones reales dificiles que habian provocado bucles de repeticion. El prompt debe respetarse en el formato de chat exacto de la arena de evaluacion, con decodificacion greedy y parada en `<|end_of_text|>`. El estilo de resumen es fijo: objetivo e instruccion mas reciente primero, simbolos y ficheros en orden de aparicion, ficheros agrupados por directorio con las acciones del agente, ultimo mensaje de error por tipo de excepcion, mensajes de usuario numerados y un bloque final de estado actual (fichero editado mas recientemente, fichero creado, ultimo resultado de test, ultima excepcion y siguiente paso).

## Capacidades

- Compactacion de sesiones de agente de programacion de 16.000 a 111.000 tokens en un resumen de nueve encabezados.
- Preservacion de la instruccion mas reciente y del objetivo de la sesion en primer lugar.
- Trazabilidad de simbolos y ficheros en el orden en que la sesion los introduce.
- Agrupacion de ficheros por directorio junto con las acciones realizadas por el agente sobre cada uno.
- Registro del ultimo mensaje de error por cada tipo de excepcion.
- Numeracion de los mensajes de usuario para mantener la referencia.
- Generacion de un bloque de estado actual con siguiente paso propuesto.
- Decodificacion greedy determinista con parada en `<|end_of_text|>`.
- No se documentan capacidades de tool calling, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Compactacion de memoria en agentes de codigo: el modelo toma la sesion completa (hasta 111.000 tokens) y devuelve un resumen estructurado que se reinyecta en el prompt del agente, permitiendo continuar tareas largas sin agotar la ventana de contexto.
- Reanudacion de sesiones interrumpidas: al retomar un trabajo tras una pausa, el resumen generado aporta el objetivo, los ficheros tocados y el siguiente paso, reduciendo el coste de reconstruir el estado mental del agente.
- Traspaso entre agentes o entre modelos: el resumen de nueve encabezados sirve como artefacto portable para que un segundo agente, con otra ventana o proveedor, continue la tarea con el contexto esencial.
- Depuracion de sesiones con errores recurrentes: al registrar el ultimo mensaje de error por tipo de excepcion, el resumen facilita identificar patrones de fallo sin releer toda la traza.
- Auditoria y trazabilidad de cambios: la agrupacion por directorio con las acciones del agente sobre cada fichero permite reconstruir que se modifico y en que orden.
- Control de costes en produccion: sustituir el reenvio de sesiones completas por un resumen compacto reduce tokens de entrada en cada turno posterior, con el consiguiente ahorro en inferencia.
- Generacion de informes de sesion para revision humana: el bloque de estado actual (ultimo test, ultima excepcion, siguiente movimiento) sirve como parte de un informe breve para revision por parte de un ingeniero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3,19 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; con contextos de hasta 111.000 tokens la cache KV puede dominar el consumo y exigir decenas de GB adicionales segun la configuracion de atencion del modelo base.
- Cuantizacion a 8 bits: en torno a 3,2 GB de pesos; a 4 bits: en torno a 1,6 GB, aunque no se publican pesos GGUF ni cuantizados oficiales.
- GPU recomendadas: A100 80 GB o H100 para contextos cercanos al maximo entrenado; RTX 4090 (24 GB) es suficiente para contextos moderados y fue la GPU usada en el entrenamiento (dos unidades).
- Cabe en GPU de consumo para contextos cortos o medios; para 111.000 tokens conviene planificar memoria de cache KV con atencion eficiente o particionado.
- Opciones de despliegue: carga estandar con `AutoModelForCausalLM` de Transformers; vLLM o TGI para servicio con batching; llama.cpp u Ollama solo si se generan cuantizaciones propias, ya que no se publican GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 B | Sesiones de hasta 111,5k tokens en entrenamiento | Compactacion de sesiones de agente | `microtensor-submission` | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | 3,19 B | No especificado en la informacion disponible | Proposito general | Licencia de IBM (no verificada aqui) | Hugging Face |
| Modelos compactadores de contexto de proposito general | no disponible | no disponible | Resumen generico | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de compactacion de sesiones de agente su comportamiento no esta garantizado ni documentado.
- Requiere respetar el formato de chat exacto de la arena de evaluacion; desviarse de el puede degradar la calidad del resumen.
- La decodificacion debe ser greedy y con parada en `<|end_of_text|>`; otras estrategias de muestreo no estan validadas.
- El resumen sigue una plantilla fija de nueve encabezados; no admite instrucciones libres sobre el formato de salida.
- Riesgo de bucles de repeticion en sesiones reales complejas, motivo por el que se anadio la etapa 3 de entrenamiento; no se garantiza su eliminacion total.
- Riesgo de alucinacion en la reconstruccion de detalles (nombres de ficheros, mensajes de error) si la sesion de entrada es ambigua o excede el rango entrenado.
- Entrenado con sesiones de hasta 111.500 tokens; entradas por encima de ese rango no estan cubiertas.
- Idiomas soportados no documentados; el estilo de resumen descrito esta en ingles.
- Licencia `microtensor-submission` (etiqueta `license: other`): es imprescindible revisar los terminos antes de cualquier uso comercial, ya que no es una licencia estandar reconocida.
- Popularidad muy baja (18 descargas, 0 likes) y fecha de publicacion reciente; no hay validacion independiente de su calidad.
- El repositorio ocupa 12,8 GB, lo que sugiere pesos en bf16 sin cuantizaciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/douglas-mc/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Repositorio de entrenamiento: referenciado como `training/` en el repositorio del modelo (no se proporciona URL directa en la informacion disponible).
