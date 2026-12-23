# Feyd89/Muse-Glimmer-1.5-30B-NVFP4-capy-flash

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-capy-flash es un artefacto listo para servir del modelo Muse Glimmer 1.5 (30B) de Meta Superintelligence Labs, empaquetado por el usuario Feyd89 para el motor de inferencia capy-flash v0.19.0 o superior. No es una nueva cuantizacion: los pesos son exactamente los de la release NVFP4 oficial de Meta (entrenada con cuantizacion en el bucle), junto con el drafter NVFP4 DFlash2 para decodificacion especulativa, reempaquetados en el contenedor `.ninfer` de capy-flash.

El modelo resuelve la ejecucion de un LLM de 30B con contexto de hasta 1.048.576 tokens en dos GPUs consumer de 16 GB (probado en dos RTX 5070 Ti, arquitectura sm_120) en tensor parallel, completamente en GPU. Es relevante porque demuestra que un modelo de esta escala y contexto extremo puede desplegarse en hardware de consumo con cuantizacion NVFP4 nativa y decodificacion especulativa integrada, sin necesidad de RAM de sistema ni CPU.

El artefacto ocupa 17,6 GB en disco (fichero `.ninfer` de 17.569.780.740 bytes) e incluye tokenizer, plantilla de chat y configuracion de generacion de la release. La torre de vision no se incluye: capy-flash sirve unicamente el modelo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas con atencion hibrida: 39 capas con ventana local de 2.048 tokens y 13 capas globales (cache creciente); drafter DFlash2 de 5 capas |
| Parametros totales | 30B (segun nombre del modelo base); parametros activos no aplica (no es MoE) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (786.432 por defecto en el launcher; configurable con `NINFER_MAX_CONTEXT`) |
| Tipos de cuantizacion | NVFP4 (W4A4 en prompt con chunks de mas de 16 tokens, BF16 en decodificacion) en proyecciones feed-forward y atencion; NVFP4 W4A16 y BF16 en el drafter; normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor propio de capy-flash); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 capas con atencion hibrida: tres de cada cuatro capas atienden sobre una ventana local fija de 2.048 tokens con cache de tamano constante, y solo las 13 capas globales tienen cache que crece con el contexto (6.656 bytes por token en cada tarjeta). Esta diseno permite escalar el contexto hasta 1M de tokens con un consumo de memoria acotado. Las proyecciones feed-forward, las proyecciones de atencion (query, key, value, output gate y output), el embedding de tokens y la cabeza de salida estan en NVFP4 tal como los publico Meta: codigos E2M1 con una escala E4M3 por cada 16 elementos, divisor por tensor y escala de activacion estatica. La cabeza de salida esta rellenada con 192 filas vacias hasta 202.240.

La cuantizacion NVFP4 fue entrenada con quantization-aware training (quantization in the loop) por Meta, no es una cuantizacion post-entrenamiento. El artefacto incluye ademas el drafter DFlash2 (5 capas con selector de candidatos) en NVFP4 W4A16 y BF16, que comparte el embedding de tokens y la cabeza de salida con el modelo objetivo. La decodificacion especulativa funciona con `--spec auto`: en cada paso de decodificacion el motor decide entre una ronda de 7 borradores o un paso ordinario, segun el coste medido de cada opcion en el contexto actual. El texto greedy resultante es identico con y sin drafter. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto con razonamiento configurable: el modo de razonamiento esta activado por defecto con esfuerzo `xhigh`; `reasoning_effort` acepta `low`, `medium`, `high` y `xhigh` (el servidor mapea `none`, `minimal` y `off` a `low`, y `max` a `xhigh`). La plantilla de chat usa etiquetas think.
- Contexto largo de hasta 1.048.576 tokens, con atencion hibrida que limita el crecimiento de la cache.
- Tool calling / function calling segun el formato de la release.
- Decodificacion especulativa integrada con el drafter DFlash2 (rondas de 7 borradores, activacion automatica o forzada con `--spec dflash2`).
- Concurrencia de hasta 16 peticiones simultaneas (capy-flash v0.19.1 o superior), con cache de contexto compartida y hasta cuatro peticiones redactando borradores a la vez; las conversaciones que comparten mensaje de sistema y herramientas comparten cache.
- Endpoints compatibles con OpenAI y Anthropic en el puerto 8080.
- Capacidades de vision: no disponibles en este artefacto (la torre de vision no se incluye).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 786.432 tokens por defecto, suficiente para mantener historiales largos e instrucciones de sistema extensas; la cache compartida entre conversaciones con el mismo mensaje de sistema reduce el coste de memoria en despliegues con muchos usuarios.
- Analisis de documentos extensos: con hasta 1M de tokens de contexto, se pueden procesar libros tecnicos, expedientes legales o bases de codigo completas en una sola pasada, usando las 13 capas globales para la coherencia a larga distancia y las 39 capas locales para el detalle.
- Generacion de codigo en produccion: el soporte de tool calling y endpoints compatibles con OpenAI permiten integrarlo en pipelines de CI/CD y asistentes de codigo; el modo de razonamiento configurable ajusta el coste computacional segun la tarea.
- Razonamiento de multiples pasos con agentes: el modo de razonamiento con esfuerzo `xhigh` por defecto y el soporte de herramientas lo hacen adecuado para agentes que planifican y ejecutan acciones encadenadas.
- Despliegue en hardware de consumo: dos RTX 5070 Ti de 16 GB (sm_120, CUDA 13.1, driver R580 o superior) sirven el modelo completo en tensor parallel sin peer-to-peer, lo que permite entornos de desarrollo, prototipado o inferencia local de bajo coste.
- Servicio de inferencia de baja concurrencia: hasta 16 peticiones simultaneas con cache de contexto compartida y decodificacion especulativa que, desde capy-flash v0.19.1, cuesta 1,5-1,6 pasos ordinarios por ronda en contextos de hasta 786k tokens, por lo que la aceleracion se mantiene en contextos largos.
- Evaluacion comparativa de cuantizacion NVFP4: el artefacto permite medir el rendimiento real de NVFP4 W4A4/W4A16 con decodificacion especulativa en GPUs consumer, con verificacion de integridad mediante `sha256sum -c SHA256SUMS`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: dos GPUs con 16 GB cada una (32 GB totales). Con el contexto completo de 1.048.576 tokens quedan aproximadamente 0,25 GiB libres en cada tarjeta; con el contexto por defecto de 786.432 tokens hay mas margen.
- GPUs recomendadas: dos GPUs `sm_120` de 16 GB; probado en dos RTX 5070 Ti. No se necesita peer-to-peer entre tarjetas.
- GPU consumer: si, el artefacto esta disenado especificamente para dos tarjetas consumer de 16 GB.
- Requisitos de sistema: Linux x86_64, driver NVIDIA con soporte CUDA 13.1 (R580 o superior), 21 GB de disco. No se requiere RAM ni CPU especial: nada se ejecuta en la CPU (el embedding de tokens se aloja en RAM de host).
- Opciones de despliegue: capy-flash v0.19.0 o superior (v0.19.1 para concurrencia y cache compartida). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.ninfer`.
- Latencia y throughput: no se publican cifras absolutas; se indica que una ronda de borradores cuesta 1,5-1,6 pasos ordinarios en contextos de hasta 786k tokens (capy-flash v0.19.1), y que el motor mide en tiempo de ejecucion el coste de una ronda y de un paso para decidir si redactar.
- Muestreo por defecto: temperatura 1.0, top_p 0.95, top_k 64 (valores de la release si la peticion no especifica muestreo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-capy-flash | 30B | Hasta 1.048.576 tokens | NVFP4 (W4A4/W4A16) + BF16 | Apache 2.0 | capy-flash, dos GPUs de 16 GB |
| Muse-Glimmer-1.5-30B-NVFP4 (Meta) | 30B | No disponible | NVFP4 | Apache 2.0 | Pesos originales de Meta |
| Muse-Glimmer-1.5-30B (base) | 30B | No disponible | No disponible | Apache 2.0 | Pesos sin cuantizar de Meta |
| Alternativas de 30B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos competidores en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como cualquier LLM generativo, requiere validacion en produccion.
- Limitaciones de contexto: el contexto maximo de 1.048.576 tokens solo es alcanzable en dos tarjetas que no ejecuten otra carga (quedan unos 0,25 GiB libres por tarjeta); el launcher por defecto sirve 786.432 tokens.
- Limitaciones de idioma: los idiomas soportados no estan disponibles; la model card no los detalla.
- Restricciones de licencia: Apache 2.0, pero el artefacto incluye copias de `LICENSE` y `USAGE_POLICY.md` de Meta; conviene revisar la politica de uso de Meta antes de un despliegue comercial.
- Dependencia de hardware y software muy especificos: requiere dos GPUs `sm_120` de 16 GB, CUDA 13.1 (driver R580+) y capy-flash v0.19.0+; no hay soporte para otros motores ni para GPUs de generaciones anteriores.
- Formato propietario: los pesos estan en `.ninfer`, no en safetensors ni GGUF, lo que impide usarlos directamente con vLLM, llama.cpp, Ollama o TGI.
- Sin torre de vision: este artefacto solo sirve el modelo de texto; no admite entradas de imagen.
- Concurrencia limitada por defecto: una peticion a la vez salvo que se active `--max-concurrency` (hasta 16, con capy-flash v0.19.1+).
- Verificacion de integridad recomendada: comprobar `sha256sum -c SHA256SUMS` tras la descarga.
- Popularidad muy baja: 221 descargas y 1 like en el momento de la consulta; es un artefacto de terceros, no una release oficial de Meta.

## Enlaces

- Hugging Face: https://huggingface.co/Feyd89/Muse-Glimmer-1.5-30B-NVFP4-capy-flash
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Motor capy-flash: https://github.com/ValerioDolci/capy-flash
