# marcelo25/Qwen4-35B-A3B-Basalt-Ampere

## Resumen

Qwen4-35B-A3B-Basalt-Ampere es un paquete de inferencia autocontenido en formato `.basalt` derivado de Qwen4-35B-A3B, un modelo MoE (mixture of experts) de 35 000 millones de parametros totales con 3 000 millones activos. Lo ha publicado el usuario marcelo25 el 18 de diciembre de 2026 a partir de la cuantizacion UD-Q4_K_XL de unsloth en formato GGUF, con licencia Apache-2.0 y un repositorio de 38,3 GB.

Su relevancia practica esta en la compatibilidad hardware: los paquetes NVFP4 y MXFP8 de Basalt exigen arquitecturas Ada o Blackwell (sm_89 o superiores), mientras que este pack almacena las hyper-connections en int8 (`hc8`), lo que permite ejecutarlo en tarjetas Ampere (sm_86, como una RTX 3090) y en cualquier arquitectura posterior. En una unica GPU de 24 GB el modelo coloca unos 19,6 GiB de pesos en VRAM y decodifica alrededor de 145 tokens/s en flujo unico con decodificacion especulativa DFlash 2.

El archivo integra en un solo contenedor los pesos, el tokenizador, el protocolo de chat, la torre de vision (mmproj en BF16) y el borrador de bloques DFlash 2 de RadixArk con su vocabulario de draft. La ventana de contexto declarada llega hasta 1 048 576 tokens (1M), con soporte de KV cache en int8 y offload a disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (identificador `qwen4exp`, derivado de Qwen4-35B-A3B) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1 048 576 tokens (1M); configuracion de ejemplo a 400 000 tokens |
| Tipos de cuantizacion | UD-Q4_K_XL (cuerpo de pesos), hyper-connections en int8 (`hc8`), KV cache configurable en int8, torre de vision en BF16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete `.basalt` autocontenido (35,7 GiB), derivado de GGUF UD-Q4_K_XL |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, una arquitectura MoE con 35B de parametros totales y 3B activos por token, identificada como `qwen4exp`. Este pack no reentrena el modelo: es una conversion de la cuantizacion UD-Q4_K_XL de unsloth (`unsloth/Qwen4-35B-A3B-GGUF`, en dos shards) realizada con `tools/convert` de Basalt en modo GGUF en diciembre de 2026, con el borrador DFlash 2 adjuntado.

Los elementos tecnicos propios de este paquete son, por un lado, el almacenamiento en int8 de las hyper-connections, que rebaja el requisito de arquitectura de sm_89 a sm_86; y por otro, la inclusion de un borrador de bloques DFlash 2 de RadixArk (`RadixArk/Qwen4-35B-A3B-Dflash2`) junto con su vocabulario de draft para decodificacion especulativa. En el arranque, la configuracion usada como referencia activa `drafter: "dflash2"` con `spec: 8`, KV en int8, vision dinamica y `resident-experts: true` en el motor. No se dispone de informacion sobre los datos de entrenamiento originales, la composicion del dataset ni el proceso de alineamiento (RLHF/DPO) en el material proporcionado.

## Capacidades

- Generacion de texto con una ventana de hasta 1 048 576 tokens, util para documentos y conversaciones muy largas.
- Capacidades multimodales de vision a traves de la torre mmproj BF16 incluida en el paquete, configurable en modo `dynamic`.
- Decodificacion especulativa con DFlash 2 (parametro `spec: 8`), orientada a reducir la latencia por token.
- Servidor con API compatible con OpenAI y Anthropic en el puerto 8080, exponiendo `/v1/chat/completions` bajo el identificador `Qwen4-35B-A3B UD-Q4_K_XL`.
- El protocolo de chat viaja dentro del propio archivo `.basalt`, por lo que no requiere archivos adicionales de tokenizador o plantilla.
- Configuracion de modelo activo con `max-running`, `kv` en int8, offload de KV a disco (`kv-disk`) y cache residente (`kv-resident`) para contexto extendido.
- No se detallan en la informacion disponible capacidades de tool calling, agentes, matemáticas, codigo ni multilingues especificas del modelo.

## Casos de uso

- Despliegue en GPU Ampere domesticas: el pack esta pensado para ejecutarse en tarjetas sm_86 como la RTX 3090, ocupando unos 19,6 GiB de pesos en 24 GB de VRAM con apoyo puntual de RAM; es la razon principal de usar esta cuantizacion frente a los formatos NVFP4/MXFP8.
- Analisis de documentos muy extensos: con una ventana de hasta 1M de tokens y KV cache en int8 con `kv-resident`/`kv-disk`, se pueden procesar libros completos, registros o bases de codigo en una sola pasada sin segmentar.
- Servicio local con API compatible OpenAI/Anthropic: el servidor de Basalt expone `/v1/chat/completions` en el puerto 8080, lo que permite conectar clientes existentes sin cambiar el codigo de aplicacion, solo el endpoint.
- Inferencia de baja latencia en flujo unico: el borrador DFlash 2 con `spec: 8` alcanza unos 145 tokens/s en una RTX 3090, adecuado para asistentes interactivos donde importa el tiempo hasta el primer token y el ritmo de generacion.
- Tareas que requieren vision embebida: al incluir la torre mmproj BF16 y el modo `vision: dynamic`, el mismo archivo atiende prompts con imagen sin un servidor adicional de vision.
- Experimentacion con cuantizacion UD-Q4_K_XL en MoE: el formato permite evaluar el equilibrio calidad/velocidad de la cuantizacion de unsloth con 3B activos, que reduce el coste por token frente a modelos densos de tamano comparable.
- Evaluacion comparativa de Basalt frente a otros runtimes: al ser un contenedor unico con pesos, tokenizer, chat y drafter, simplifica reproducir configuraciones entre maquinas y sirve de base para benchmarks controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento reportado es operativo: aproximadamente 145 tokens/s en decodificacion de flujo unico en una RTX 3090 con 24 GB, usando especulacion DFlash 2 y contexto de 400 000 tokens.

## Requisitos de hardware

- VRAM: el paquete pesa 35,7 GiB en disco; en una GPU de 24 GB coloca unos 19,6 GiB de pesos (expertos residentes en VRAM con un pequeno complemento en RAM), segun la medicion del autor.
- GPU compatibles: sm_86 (Ampere, por ejemplo RTX 3090) y arquitecturas posteriores. Requiere un build de Basalt con soporte Ampere, como Basalt-Ampere (fork independiente para sm_86), o un Basalt moderno.
- GPU no soportadas por este pack concreto: las que dependan de NVFP4/MXFP8, que necesitan Ada o Blackwell (sm_89+); este pack existe precisamente para evitar ese requisito.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 3090 con `resident-experts` y contexto moderado; para contexto muy largo se recomienda `max-context` ajustado a la VRAM disponiendo de `kv-resident` y `kv-disk`.
- Despliegue: servidor propio `basalt serve --config qwen4-400k.json` con API OpenAI/Anthropic en el puerto 8080. Opcionalmente `basalt-launcher` en Windows para cambiar modelos y configuraciones.
- Latencia y throughput conocidos: alrededor de 145 tokens/s en flujo unico en RTX 3090 con DFlash 2 (spec 8). No se dispone de datos de latencia del primer token ni de concurrencia multi-stream; la configuracion de ejemplo usa `max-running: 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Nota |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt-Ampere (este pack) | 35B | 3B | Hasta 1M | `.basalt`, UD-Q4_K_XL + hc8 | Apache-2.0 | Compatible Ampere (sm_86) |
| Qwen4-35B-A3B (base) | 35B | 3B | Hasta 1M | no disponible | Apache-2.0 | No se aportan datos de benchmarks en la informacion disponible |
| Paquetes NVFP4/MXFP8 de Basalt | 35B | 3B | Hasta 1M | `.basalt` (NVFP4/MXFP8) | Apache-2.0 | Requieren sm_89+ (Ada/Blackwell) |

No se dispone de resultados de benchmarks para establecer comparaciones de rendimiento numerico frente a esos paquetes ni frente a modelos de tamano similar.

## Limitaciones y advertencias

- Rendimiento dependiente del hardware: la cifra de 145 tokens/s esta medida en RTX 3090 con contexto de 400 000 tokens; en tarjetas con menos VRAM el offload a RAM y disco penalizara el throughput.
- Contexto extremo: a 1M de tokens es necesario activar `kv-resident` y `kv-disk` (el autor lo indica cuando `kv` es int8), por lo que el rendimiento dependera del ancho de banda de disco y RAM.
- Cuantizacion UD-Q4_K_XL: al ser una cuantizacion de 4 bits, existe perdida de calidad respecto a pesos BF16, especialmente en tareas sensibles a precision; no hay datos publicados que cuantifiquen esa perdida.
- Requiere builds especificos: en RTX 30-series no funciona con una compilacion estandar de Basalt sin soporte Ampere; hay que usar un build como Basalt-Ampere.
- Idiomas no documentados: la model card no declara la lista de idiomas soportados, por lo que no se puede garantizar cobertura de idiomas distintos del ingles.
- Sin datos de benchmarks ni de sesgos: no se han publicado resultados de benchmarks, y tampoco hay documentacion sobre sesgos del modelo base en la informacion disponible.
- Riesgo de alucinacion: atribuible al modelo base Qwen4-35B-A3B, no cuantificado en esta ficha; debe mitigarse con validacion en producción.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del borrador DFlash 2 de RadixArk, cuya licencia no se detalla en la informacion proporcionada.
- Ausencia de datos de alineamiento: no se documenta el proceso de entrenamiento del modelo base ni el uso de tool calling o agentes, lo que desaconseja asumir esas capacidades sin pruebas previas.
- `max-running: 1` en la configuracion de referencia: no presenta batching multi-stream y puede ser limitante en escenarios de servidor con concurrencia.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/marcelo25/Qwen4-35B-A3B-Basalt-Ampere
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GGUF origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Borrador DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Fork Basalt-Ampere (sm_86): https://github.com/dunkman/Basalt-Ampere
- Basalt launcher (Windows, opcional): https://github.com/MarcelodeFreitas/basalt-launcher
