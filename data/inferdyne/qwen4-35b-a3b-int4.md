# inferdyne/Qwen4-35B-A3B-INT4

## Resumen

Qwen4-35B-A3B-INT4 es una cuantizacion a INT4 del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario inferdyne el 22 de diciembre de 2026. Se trata de un artefacto experimental creado para el motor de inferencia propietario de inferdyne, que no es publico ni se distribuye con el repo. El autor advierte explicitamente de que los pesos no funcionan "out of the box" y de que motores como vLLM, SGLang, transformers o llama.cpp pueden cargarlos sin error pero producir resultados basura.

La relevancia de esta ficha es fundamentalmente como advertencia: no es un modelo desplegable en produccion ni en local, sino un ejemplo de cuantizacion acoplada al motor (engine-specific optimizations baked into the weights). Solo los expertos MoE estan en INT4; el resto de capas proviene del checkpoint FP8 oficial, y el repo ocupa 85,2 GB, un tamano propio de pesos de mayor precision porque el motor empaqueta a INT4 en tiempo de carga.

Para uso real se recomienda acudir a los pesos oficiales Qwen/Qwen4-35B-A3B o Qwen/Qwen4-35B-A3B-FP8, no a esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con capas de expertos; detalles completos no disponibles |
| Parametros totales | no disponible (el identificador indica 35B, el autor no verifica el recuento) |
| Parametros activos | no disponible (el identificador indica A3B, no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 en expertos MoE (grupos de 32, transformados y almacenados en tensores INT8 en v2/v2.1); activaciones de expertos en INT8; resto de capas en INT8 transformado (o FP8/BF16 segun version) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors + formato custom (compressed-tensors `pack-quantized` en v1; ficheros propietarios en v2/v2.1) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4. Esta publicacion no es un entrenamiento nuevo, sino una cuantizacion post-entrenamiento realizada por inferdyne. La cuantizacion afecta exclusivamente a los expertos MoE, que pasan a INT4 con grupos de 32; el redondeo de los pesos se optimiza por experto mediante AutoRound, ajustando los valores con textos de muestra para reducir el error de salida de cada experto.

El autor señala que INT4 es menos preciso que INT8 o FP8. En la version v2 los pesos de expertos se transforman y almacenan en tensores INT8 (con activaciones INT8), mientras que en v1 se usa el esquema estandar de compressed-tensors `pack-quantized`; el resto de capas de v2 se toma del checkpoint FP8 oficial. La version v2.1 (actual) anade ficheros auxiliares: `ip_kv_scales.0.json` e `ip_kv_scales.1.json` con escalas INT8 de KV cache medidas con tensor parallelism 2, e `ip_expert_adapter.safetensors`, matrices que predicen que expertos MoE necesitara la siguiente capa (solo afectan a velocidad, y se entrenaron sobre el build INT8, no sobre estos pesos INT4). No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen/Qwen4-35B-A3B, aunque degradadas por la cuantizacion INT4 en expertos.
- Codigo y matematicas: presumiblemente soportadas por ser un modelo Qwen4 generalista; no hay evaluacion publicada para esta version.
- Soporte de tool calling y function calling: no documentado para esta cuantizacion.
- Soporte de agentes y razonamiento multi-paso: no documentado; el autor advierte de que otros motores pueden producir salida incorrecta.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales: decodificacion acelerada mediante prediccion de expertos (`ip_expert_adapter.safetensors`), exclusiva del motor inferdyne y sin garantia fuera de el.
- Capacidad de ejecucion: **no ejecutable en vLLM, SGLang, transformers ni llama.cpp** segun el propio autor; v1 no ha sido probado ni soportado fuera de su build.

## Casos de uso

- Ninguno recomendado en produccion: el autor desaconseja explicitamente ejecutar estos pesos, por lo que no hay un caso de uso operativo valido fuera del motor propietario de inferdyne.
- Evaluacion de motores de inferencia: util como caso de prueba negativo para validar si un motor detecta correctamente pesos con optimizaciones acopladas al motor y rechaza su carga en lugar de producir salida basura.
- Investigacion sobre cuantizacion AutoRound en capas MoE: el repo documenta el esquema (grupos de 32, transformacion a INT8) y puede servir como referencia metodologica para estudiar el error del redondeo por experto.
- Analisis de KV cache en tensor parallelism: los ficheros `ip_kv_scales.0.json` e `ip_kv_scales.1.json` documentan escalas INT8 medidas con TP=2, utiles como ejemplo para disenar calibracion de KV cache.
- Auditoria de licencias y trazabilidad de derivados: ejercicio practico de verificacion de que un derivado cuantizado de un modelo Apache-2.0 mantiene la licencia pero puede ser inutilizable por dependencia de un runtime propietario.
- Comparativa de formatos: v1 (compressed-tensors estandar) frente a v2/v2.1 (formato custom) sirve para ilustrar los trade-offs entre portabilidad y optimizacion especifica de motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El autor indica que no deben inferirse tamanos de pesos ni VRAM a partir del recuento de parametros sin verificar. El repo ocupa 85,2 GB, pero el motor empaqueta a INT4 en tiempo de carga, por lo que el tamano nominal del repo no equivale a la huella en memoria.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible; irrelevante, dado que los pesos no son ejecutables fuera del motor propietario.
- Opciones de despliegue: solo el motor de inferencia de inferdyne (no publico). vLLM, SGLang, transformers y llama.cpp **no estan soportados**; incluso si cargan el modelo sin error, pueden producir resultados incorrectos.
- Latencia y throughput: no disponibles. La prediccion de expertos de v2.1 solo afecta a velocidad y no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Ejecutable abiertamente |
|---|---|---|---|---|---|
| inferdyne/Qwen4-35B-A3B-INT4 | 35B, 3B activos (no verificados) | no disponible | INT4 en expertos + INT8 resto | Apache-2.0 | No (motor propietario) |
| Qwen/Qwen4-35B-A3B | 35B, 3B activos (segun nomenclatura) | no disponible | pesos originales | Apache-2.0 | Si |
| Qwen/Qwen4-35B-A3B-FP8 | 35B, 3B activos (segun nomenclatura) | no disponible | FP8 | Apache-2.0 | Si |

La diferencia clave frente a los pesos oficiales no es el rendimiento, sino la portabilidad: los checkpoints de Qwen se cargan en motores convencionales, mientras que esta cuantizacion esta atada a un runtime no publico. No se dispone de datos de benchmark para establecer comparacion de calidad entre ellos.

## Limitaciones y advertencias

- **No ejecutable fuera del motor de inferdyne**: el autor lo advierte de forma explicita ("These weights do not work out of the box. Please do not try to run them").
- Riesgo de salida silenciosamente incorrecta: en vLLM, SGLang, transformers o llama.cpp las versiones v2 y v2.1 pueden cargar sin errores y generar texto basura. v1 no esta probado ni soportado.
- Precision reducida: INT4 en expertos es menos preciso que INT8 o FP8, segun el propio autor.
- Repositorio `main` antiquado: `main` contiene los ficheros v1; se debe fijar una etiqueta (tag) concreta.
- Escalas de KV cache (`ip_kv_scales.*.json`) calibradas con tensor parallelism 2; no son validas para otras configuraciones de paralelismo.
- Prediccion de expertos (`ip_expert_adapter.safetensors`) entrenada sobre el build INT8 del modelo, no sobre estos pesos INT4.
- Recuento de parametros sin verificar: no se deben derivar tamanos de peso ni requisitos de VRAM a partir del identificador 35B-A3B.
- Sesgos: no disponibles; no hay informacion sobre sesgos del modelo base en la fuente proporcionada.
- Alucinacion: no cuantificada para esta version; el riesgo aumenta por la cuantizacion y por la posible salida corrupta en motores no soportados.
- Licencia Apache-2.0 permite uso comercial de los pesos, pero el unico runtime capaz de ejecutarlos es propietario y no publico, lo que invalida su uso practico en produccion.

## Enlaces

- [Hugging Face: inferdyne/Qwen4-35B-A3B-INT4](https://huggingface.co/inferdyne/Qwen4-35B-A3B-INT4)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Version FP8 oficial: Qwen/Qwen4-35B-A3B-FP8](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8)
