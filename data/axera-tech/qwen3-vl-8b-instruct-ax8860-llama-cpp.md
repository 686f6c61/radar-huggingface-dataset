# AXERA-TECH/Qwen3-VL-8B-Instruct-AX8860-llama.cpp

## Resumen

Qwen3-VL-8B-Instruct-AX8860-llama.cpp es una distribucion cuantizada y empaquetada del modelo vision-lenguaje Qwen3-VL-8B-Instruct de Alibaba Qwen, preparada por AXERA-TECH para ejecutarse sobre la NPU de cuatro nucleos del SoC AX8860 mediante llama.cpp. El paquete incluye los pesos en formato GGUF, los kernels compilados para la NPU (axmodel), binarios aarch64 de llama-server, llama-cli y llama-mtmd-cli, ademas de scripts de ejecucion y de benchmark. No se trata de un modelo nuevo, sino de un artefacto de despliegue orientado a hardware de borde.

La relevancia de esta ficha esta en que demuestra la viabilidad de servir un modelo de 8.190 millones de parametros con capacidad de vision en un SoC de bajo consumo, con un consumo de memoria de 6.826 MB y un throughput de decodificacion cercano a 32 token/s. El modelo base Qwen3-VL-8B-Instruct es un transformer denso con torre de vision, entrenado por Qwen para tareas multimodales de imagen-texto a texto.

La cuantizacion aplicada es mixta: la torre de lenguaje usa NVFP4 (formato de 4 bits con escalas compartidas por bloque), mientras que el codificador visual se mantiene en BF16. La licencia del paquete y del modelo base es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con torre de vision (Qwen3-VL); pesos de lenguaje en NVFP4 y encoder visual en BF16 |
| Parametros totales | 8.190.735.613 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 9.216 celdas por defecto, configurable mediante `CTX=<n>` |
| Tipos de cuantizacion | NVFP4 (torre de lenguaje), BF16 (encoder visual) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`qwen3vl8b-nvfp4.gguf` de 4,6 GB y `qwen3vl8b-mmproj-bf16.gguf` de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer denso de 8.190 millones de parametros con un codificador visual acoplado que proyecta las imagenes al espacio de tokens del modelo de lenguaje. La distribucion de AXERA-TECH conserva esa estructura y aplica cuantizacion NVFP4 unicamente a la torre de texto, manteniendo el encoder visual en BF16 para preservar la calidad de la representacion de imagen. Los kernels de la NPU cubren tres etapas: ViT de 4 nucleos, prefill de 256 filas y decode de 1 fila, cada una empaquetada como axmodel junto con su tabla de E/S y su manifest.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada; esos datos corresponden a la model card original de Qwen, no incluida aqui. La innovacion tecnica destacable de este paquete es el reparto de trabajo entre host y NPU: el prefill usa un kernel de 256 filas fijo y los lotes mayores se reejecutan por paginacion desde el host, mientras que el decode se resuelve con un kernel de una sola fila.

## Capacidades

- Generacion de texto conversacional multi-turno en chino e ingles segun los ejemplos de la model card.
- Comprension de imagenes y respuesta en texto (pipeline image-text-to-text), con hasta 112 tokens de imagen por peticion mediante `--image-max-tokens 112`.
- Servidor compatible con la API de OpenAI, lo que permite integrarlo con clientes y SDKs existentes.
- Ejecucion de inferencia en NPU de borde con llama.cpp, incluyendo llama-server, llama-cli, llama-completion y llama-mtmd-cli.
- Evaluacion de perplejidad mediante `llama-perplexity` y medida de rendimiento con `llama-bench`.
- Soporte de contexto de 9.216 celdas configurable, adecuado para conversaciones y prompts moderadamente largos.
- No se documenta en la informacion disponible soporte explicito de tool calling, modo thinking ni audio.

## Casos de uso

- Asistencia visual en dispositivos de borde: el modelo puede describir o analizar imagenes capturadas por una camara conectada al AX8860, con un coste de prefill de 97,3 ms para una peticion de 125 tokens incluyendo 112 tokens de imagen, lo que lo hace apto para inspeccion en tiempo casi real.
- Atencion al cliente embebida: el servidor compatible con OpenAI permite desplegar un chatbot multi-turno en un SoC de bajo consumo con 6.826 MB de ocupacion de CMM, sin necesidad de GPU dedicada.
- Procesamiento de documentos con imagen: extraccion de informacion de capturas, formularios o tickets en un dispositivo local, aprovechando la ventana de 9.216 celdas para incluir contexto textual junto a la imagen.
- Control de calidad visual en linea de produccion: integracion del modelo en una linea de fabricacion para clasificar o describir piezas a partir de imagenes, con decodificacion a 31,8 token/s que permite respuestas breves en pocos segundos.
- Asistente de accesibilidad: descripcion de escenas o lectura de texto en imagenes para usuarios con discapacidad visual, ejecutandose en hardware de bajo consumo y sin enviar datos a la nube.
- Prototipado y evaluacion de modelos multimodales en NPU: el paquete incluye scripts de benchmark reproducibles (`bench.sh`) y muestras fijas, lo que facilita comparar el rendimiento del AX8860 frente a otras plataformas antes de comprometerse con un despliegue.
- Servicio local de inferencia multimodal: con `run.sh -s 18700` se levanta un endpoint compatible con OpenAI para que aplicaciones internas consuman el modelo sin infraestructura cloud.

## Benchmarks y rendimiento

Los datos proceden de `sh bench.sh` ejecutado en la misma placa AX8860, con decodificacion greedy, `-b 256 -ub 256` y contexto de 9.216 celdas. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Carga del servidor | 10 s |
| Prefill con prompt corto (14 tokens) | 77,4 ms |
| Prefill con prompt largo (1.592 tokens) | 647,8 ms (2.457,5 token/s) |
| Decodificacion de texto, prompt corto | 31,9 token/s |
| Decodificacion de texto, prompt largo | 29,7 token/s |
| Peticion con imagen (125 tokens de prompt, 112 de imagen) | prefill 97,3 ms (1.284,4 token/s), decode 31,8 token/s |
| Ocupacion de CMM | 6.826 MB |

## Requisitos de hardware

- Hardware objetivo: SoC AXERA AX8860 con NPU de cuatro nucleos; el paquete no esta pensado para GPU convencionales.
- Memoria: 6.826 MB de CMM en ejecucion, segun la medicion del autor; los pesos suman 5,7 GB en disco (4,6 GB de lenguaje NVFP4 mas 1,1 GB de vision BF16).
- Runtime: requiere las librerias de placa en `/opt/lib`; las cifras se midieron con SDK V0.9.0.
- Despliegue: llama.cpp compilado para aarch64, con binarios incluidos en `bin/` y scripts `run.sh` y `bench.sh`.
- Concurrencia: se recomienda `-np 1`, ya que una sola peticion ocupa los cuatro nucleos de la NPU.
- Parametros de ejecucion relevantes: `-b 256 -ub 256` para el kernel de prefill, `--image-max-tokens 112 --mmproj-linear-pos` para imagen y `CTX=<n>` para ajustar el contexto.
- No cabe en GPU de consumo convencional mediante este paquete, al estar ligado a los kernels axmodel del AX8860; para otros entornos habria que recurrir a la distribucion GGUF estandar del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-AX8860 (este paquete) | 8.190 M | 9.216 celdas | Apache 2.0 | NPU AX8860 con llama.cpp |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8.190 M | no disponible en esta ficha | Apache 2.0 | GPU o CPU con frameworks estandar |
| Otras distribuciones GGUF del mismo base | 8.190 M | segun configuracion de llama.cpp | Apache 2.0 | CPU, GPU y otros backends llama.cpp |

La comparativa con modelos de otros fabricantes (por ejemplo, familias de vision-lenguaje de 7-9 mil millones de parametros) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta atado al SoC AX8860 y a su SDK V0.9.0; no es portable a GPU o CPU sin recurrir a otra distribucion del modelo base.
- La ventana de contexto por defecto es de 9.216 celdas, inferior a la de otras configuraciones del modelo base; ampliarla depende de la memoria disponible y de la asignacion de KV en llama.cpp.
- El kernel de prefill esta fijado a 256 filas; lotes mayores se reejecutan por paginacion desde el host, lo que puede degradar el throughput en cargas con prompts muy largos.
- El servidor debe operar con una sola peticion concurrente (`-np 1`); no se documenta soporte para batched serving.
- Los scripts descargados de Hugging Face pueden perder el permiso de ejecucion; deben invocarse con `sh`.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni rendimiento multilingue especifico de esta distribucion; deben evaluarse empiricamente antes de un despliegue en produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-8B-Instruct y de las librerias de placa de AXERA.
- Los binarios incluidos corresponden a un commit concreto de llama.cpp (ver `BIN_COMMIT`); actualizar el runtime puede requerir recompilar los kernels axmodel.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3-VL-8B-Instruct-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio de llama.cpp usado para la build: https://github.com/ZHEQIUSHUI/llama.cpp
