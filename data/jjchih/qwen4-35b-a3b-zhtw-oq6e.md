# JJchih/Qwen4-35B-A3B-zhTW-oQ6e

## Resumen

Qwen4-35B-A3B-zhTW-oQ6e es una cuantizacion en formato MLX del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario JJchih. Se trata de una variante de 6 bits (esquema oQ6e) generada con la herramienta oMLX 0.8.5, orientada a la ejecucion en hardware Apple Silicon mediante la libreria MLX. El paquete anade ademas un conjunto de activos auxiliares para el control del chino tradicional de Taiwan (zh-TW), aunque esos activos no modifican los pesos ni se aplican de forma automatica en motores de inferencia genericos.

El modelo base es un transformer de tipo Mixture of Experts (MoE) multimodal con capacidad de entrada imagen-texto y una longitud de contexto nativa declarada de 1.048.576 tokens. El repositorio incluye 10 shards safetensors con un total de 56.823.261.843 parametros (segun metadatos reales de safetensors), lo que refleja que el modelo base declara 35B en su nombre comercial pero conserva pesos adicionales, incluidos tensores MTP (multi-token prediction). El tamano del repositorio es de 48,7 GB.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantizacion mixta con preservacion de pesos MTP para decodificacion especulativa; por otro, advierte de que el propio autor no ha validado el nivel oQ6e con pruebas de carga o inferencia independientes, y de que el modelo no ha recibido ajuste fino en chino tradicional ni entrenamiento de instrucciones especifico para esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, segun etiqueta `qwen4_moe`; detalles de capas no disponibles |
| Parametros totales | 56.823.261.843 (metadatos safetensors); nombre comercial 35B-A3B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | 1.048.576 tokens nativos en el modelo base; el nivel oQ6e no ha sido probado a esa longitud |
| Tipos de cuantizacion | oQ6e: `oq_level=6`, `enhanced=true`, `group_size=64`, almacenamiento BF16, mixta (no todos los tensores a 6 bits); 6,86 bpw estimados |
| Idiomas soportados | no disponible; incluye activos para chino tradicional de Taiwan (zh-TW) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 10 shards, 3.260 tensores (76 MTP); no es GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con pipeline `image-text-to-text`, es decir, acepta imagenes y texto como entrada y genera texto. La informacion disponible no detalla el numero de capas, la dimension oculta ni el numero de expertos por capa; solo se confirma que el checkpoint cuantizado contiene 31.488 expertos en total, dato que se deduce del informe de calibracion. Se conservan los pesos MTP (multi-token prediction), lo que habilita decodificacion especulativa con un modelo borrador externo como RadixArk/Qwen4-35B-A3B-Dflash2.

El proceso de cuantizacion se realizo con `quantize_oq_streaming` de oMLX 0.8.5 sobre la revision `849378c8db0d4537b7c6731738147378729d8920` del modelo base. La calibracion uso el dataset `oqe_code_multilingual` (128 muestras solicitadas de 512 tokens, ampliadas a 1.024, con 785 entradas en cache). El cuantizador reporto `coverage_sufficient=false`: 12 de los 31.488 expertos no fueron activados por las muestras de calibracion, y con `imatrix_strict=false` se continuo la cuantizacion sin cobertura completa. Se refinaron 722 tensores con el esquema oQe, con una reduccion del 10,05 % en el error Hessiano interno del cuantizador, metrica que no implica mejora de capacidad ni de benchmarks. No hubo ajuste fino en chino tradicional, ablacion de rechazos ni instruccion especifica para esta variante.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados del modelo base Qwen4.
- Procesamiento multimodal imagen-texto: acepta imagenes junto con texto en la misma peticion.
- Capacidad de codigo y matematicas, segun el perfil habitual de la familia Qwen4 (no verificado en esta variante).
- Soporte de decodificacion especulativa mediante pesos MTP y modelo borrador DFlash2.
- Activos auxiliares para chino tradicional de Taiwan: inventario de 248.320 tokens, tabla de mascara Unicode y plantilla de integracion publica (desactivada por defecto).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o modo thinking para esta variante concreta.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el nivel de 6,86 bpw permiten ejecutar el modelo en equipos con memoria unificada amplia usando `splash serve`, lo que resulta adecuado para desarrolladores que trabajan en macOS sin GPU dedicada.
- Decodificacion especulativa en produccion: combinado con el borrador DFlash2 y los pesos MTP conservados, se puede acelerar la generacion de texto en flujos interactivos donde la latencia importa.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text, sirve para extraer y resumir informacion de capturas, diagramas o formularios escaneados en un unico paso.
- Prototipado de asistentes en chino tradicional: los activos zhTW (tokenizador, mascara Unicode, system message de ejemplo) permiten experimentar con la preferencia por caracteres tradicionales, siempre que se integre un guardian local compatible.
- Investigacion sobre cuantizacion mixta: el informe `oq_imatrix_report.json` y la configuracion oQ6e son utiles para estudiar el impacto de la cuantizacion por grupos con preservacion de MTP en modelos MoE multimodales.
- Evaluacion comparativa de niveles de cuantizacion: al existir variantes oQ4e del mismo autor, este checkpoint permite comparar el comportamiento de 4 y 6 bits en la misma familia, aunque el autor advierte que oQ6e no ha sido probado de forma independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico es la reduccion del 10,05 % en el error Hessiano interno reportada por el cuantizador, que no constituye una metrica de capacidad del modelo.

## Requisitos de hardware

- VRAM/memoria estimada: el autor indica una estimacion de memoria de streaming de 175.838.792.948 bytes (unos 163,8 GB) para el nivel oQ6e, calculada antes de la cuantizacion y no medida en ejecucion.
- Pesos en disco: 48,72 GB en 10 shards safetensors.
- GPU recomendadas: no disponibles; el formato MLX esta pensado para Apple Silicon (M-series con memoria unificada), no para GPU NVIDIA.
- Cabe en GPU de consumo: no se confirma; por el volumen de pesos y la estimacion de memoria, requiere equipos con memoria unificada muy alta.
- Opciones de despliegue: `splash serve` (incoai/splash) con `--max-context 8192` y `--max-concurrent-requests 1` segun el ejemplo del autor; compatibilidad con llama.cpp no verificada; Ollama, vLLM y TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-zhTW-oQ6e (este) | 56,8B (metadatos) | 1.048.576 nativo | safetensors MLX | Apache-2.0 | Publicado, sin validacion independiente del nivel oQ6e |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B declarado | 1.048.576 | safetensors | Apache-2.0 | Modelo oficial de referencia |
| Variantes oQ4e del mismo autor | no disponible | no disponible | safetensors MLX | Apache-2.0 | Probadas por el autor en carga y texto representativo |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El nivel oQ6e no ha sido cargado ni probado de forma independiente; el autor lo considera utilizable por el alcance de aceptacion acordado, pero no debe interpretarse como validado.
- La calibracion no cubrio 12 de los 31.488 expertos (`coverage_sufficient=false`), lo que puede degradar el comportamiento en dominios poco representados en `oqe_code_multilingual`.
- No hubo ajuste fino en chino tradicional ni entrenamiento de instrucciones para esta variante; la preferencia por caracteres tradicionales depende de activos externos.
- Los activos zhTW no se aplican automaticamente: sin un guardian local compatible, el modelo puede seguir generando caracteres simplificados, y el system message no sustituye a una mascara de tokens.
- Riesgo de alucinacion y sesgos: no documentados especificamente para esta variante; aplican los del modelo base, no disponibles en la informacion.
- Compatibilidad con llama.cpp no verificada; el formato es MLX safetensors, no GGUF.
- No se han probado la estabilidad en ejecuciones largas, el contexto de un millon de tokens ni la brecha de capacidad frente a BF16.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el checkpoint cuantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JJchih/Qwen4-35B-A3B-zhTW-oQ6e
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor splash: https://github.com/incoai/splash
