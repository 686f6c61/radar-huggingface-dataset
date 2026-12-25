# alixanderthegreat/Qwen4-35B-A3B-goin

## Resumen

Qwen4-35B-A3B-goin es un empaquetado en int4 de los pesos de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por el equipo de Qwen y publicado bajo licencia Apache 2.0. El paquete lo firma el usuario alixanderthegreat y está pensado exclusivamente para el motor de inferencia `goin`, una herramienta del mismo autor que solo lee este formato de pesos.

El repositorio no contiene el modelo completo en formato autónomo: se distribuye como un directorio de pesos cuantizados a 4 bits (con una escala de 16 bits por cada bloque de 32 pesos) y un archivo `mtp.safetensors` con la parte del modelo encargada de predecir tokens siguientes. La tabla de n-gramas que necesita `goin` no está incluida y debe obtenerse de 11 de los 33 archivos safetensors del modelo original, lo que deja un total de unos 66 GB en lugar de los 114 GB del repositorio original completo.

Ahora mismo el modelo tiene 0 descargas y 1 like, y se publicó el 24 de diciembre de 2026. Su relevancia es principalmente para quien quiera ejecutar Qwen4-35B-A3B con el motor `goin` y ahorrar espacio en disco, no como una cuantización estándar compatible con vLLM, llama.cpp u otros motores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en transformer, segun la etiqueta `qwen4_moe` del repositorio; detalles internos no disponibles |
| Parametros totales | 35 mil millones segun el nombre del modelo; el recuento de parametros del repositorio no esta verificado |
| Parametros activos | 3 mil millones (A3B) segun el nombre; no verificado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 con escala de 16 bits por cada bloque de 32 pesos; empaquetado especifico para `goin` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors int4 empaquetado para `goin`, mas `mtp.safetensors` con la parte de prediccion de tokens |

## Arquitectura y entrenamiento

El modelo base, Qwen4-35B-A3B, es una mezcla de expertos del equipo de Qwen. La model card del paquete no describe la arquitectura interna ni los datos de entrenamiento del base: solo indica que los pesos originales se redondean a int4, con una escala de 16 bits cada 32 pesos, y se escriben en dos archivos, el de pesos del modelo y `mtp.safetensors`, que contiene la parte encargada de adivinar tokens por adelantado. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones tecnicas concretas del modelo base. El empaquetado lo realizo alixanderthegreat con la herramienta `goin pack`.

## Capacidades

- Capaz de generar texto, razonar y resolver tareas de codigo y matematicas, se supone por su condicion de modelo de lenguajes Qwen4; no hay model card detallando capacidades.
- No disponible si soporta tool calling o function calling.
- No disponible si soporta agentes y razonamiento multi-paso.
- No disponible si tiene capacidades multilingues.
- La parte `mtp.safetensors` sugiere decodificacion especulativa basada en prediccion de tokens, pero es una inferencia del nombre del archivo y no una capacidad documentada.

## Casos de uso

- Inferencia local con el motor `goin`: el paquete esta disenado para lanzarse con `goin serve -gpus 20,20 -model qwen4 Qwen4-35B-A3B.goin`, asi que su caso de uso principal es ejecutar Qwen4-35B-A3B en maquinas donde se quiera ahorrar espacio en disco (66 GB en total frente a 114 GB del original).
- Prototipado de experimentos con cuantizacion int4: sirve para comparar el comportamiento de Qwen4-35B-A3B con redondeo a 4 bits frente al modelo original en tareas de generacion de texto.
- Pruebas de decodificacion especulativa: al incluir `mtp.safetensors`, es apto para medir el rendimiento de `goin` con la prediccion de tokens siguientes activada.
- Evaluacion de motores alternativos: util como caso de estudio para desarrolladores que quieran crear su propio empaquetador con `goin pack` a partir de otros modelos MoE.
- Despliegue en entornos con GPU limitadas: el repo exige declarar dos GPUs en la orden de ejemplo (`-gpus 20,20`), lo que sugiere que el reparto se hace entre dos tarjetas de al menos 20 GB cada una, un escenario factible con RTX 4090 o similares.
- Uso experimental en investigacion sobre formatos de cuantizacion empaquetada: el archivo `mtp.safetensors` permite estudiar la convivencia de pesos cuantizados con componentes auxiliares sin modificar el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa 24,1 GB, pero la model card indica que el modelo necesita tambien 11 archivos safetensors del original, con un total de 66 GB en disco.
- La orden de ejemplo usa `-gpus 20,20`, lo que apunta a dos GPU con al menos 20 GB de VRAM cada una, es decir, alrededor de 40 GB para los pesos cuantizados.
- Cabe en consumer GPU de gama alta con dos tarjetas (por ejemplo dos RTX 4090 de 24 GB); no hay confirmacion de que funcione en una sola.
- La unica opcion de despliegue documentada es `goin serve`, con el motor `goin` del mismo autor. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- No se conocen cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-goin | 35B totales / 3B activos (no verificado) | no disponible | int4 con escala de 16 bits | Apache 2.0 | Solo `goin` |
| Qwen4-35B-A3B original | 35B totales (no verificado) | no disponible | pesos en safetensors | Apache 2.0 | vLLM, TGI y otros segun Qwen |
| Otras cuantizaciones int4 del mismo modelo | no disponible | no disponible | int4 | no disponible | no disponible |

No hay datos de rendimiento publicados, por lo que la comparativa se limita a formato, licencia y compatible con el motor.

## Limitaciones y advertencias

- Solo el motor `goin` lee este formato de pesos; no se puede cargar en vLLM, llama.cpp, transformers ni TGI.
- Falta la tabla de n-gramas: hay que descargar ademas 11 archivos safetensors del modelo original Qwen/Qwen4-35B-A3B, lo que eleva el consumo a 66 GB.
- La cuantizacion int4 con escala de 16 bits cada 32 pesos introduce perdida de precision frente a los pesos originales; su efecto real en calidad no esta documentado.
- El recuento de parametros del repositorio no esta verificado y el nombre del modelo no basta para calcular VRAM de forma fiable.
- No hay informacion sobre sesgos, alucinacion, contexto maximo, idiomas ni marcas de agua; no se puede garantizar comportamiento en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el paquete depende de un motor externo cuyo soporte y mantenimiento no estan garantizados.
- Modelo recien subido (0 descargas) y sin revisiones ni pruebas de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alixanderthegreat/Qwen4-35B-A3B-goin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor `goin`: https://github.com/alixanderthegreat/goin
