# AXERA-TECH/Qwen3.5-9B-MXFP8-AX8860-llama.cpp

## Resumen

Qwen3.5-9B-MXFP8-AX8860-llama.cpp es un paquete de despliegue del modelo Qwen3.5-9B (desarrollado originalmente por Alibaba Qwen) adaptado por AXERA-TECH para ejecutarse sobre la NPU del SoC Axera AX8860 mediante llama.cpp y un conjunto de kernels propios compilados con la cadena ax-dsl-kernels. El modelo base tiene 8.953.803.264 parámetros (aproximadamente 9B) y esta cuantizado en formato MXFP8 (codigos E4M3 con una escala E8M0 compartida por cada 32 canales de entrada) en todas las proyecciones. El paquete incluye pesos en GGUF, el codificador visual en BF16 y los kernels de NPU necesarios para inferencia de texto e imagen.

La relevancia de este repositorio no reside en el modelo en si, sino en la ingenieria de despliegue: demuestra la ejecucion de un transformer de 9B multimodal sobre hardware edge/NPU con un contexto de 16384 tokens, servidor compatible con la API de OpenAI y rendimiento medido en placa (26 tokens/s de decodificacion, 2142 tokens/s de prefill sobre prompts de 4k). Frente al paquete MXFP4 del mismo autor, este MXFP8 sacrifica velocidad (aproximadamente 1,7 veces mas tiempo de decodificacion) a cambio de la precision de FP8.

El contexto esta limitado a 16384 tokens en este paquete (frente a los 262144 del paquete MXFP4), y no se dispone de informacion sobre licencia, idiomas soportados ni pipeline en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B; kernels NPU compilados para AX8860) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16384 tokens (configurable a 8192 con `CTX=8192`) |
| Tipos de cuantizacion | MXFP8 (E4M3 + escala E8M0 por 32 canales de entrada) en todas las proyecciones; pesos fuente en GGUF Q8_0; codificador visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`qwen3.5-9b-q8_0.gguf`, 8,87 GB; `mmproj-qwen3.5-9b-bf16.gguf`, 921 MB), kernels NPU binarios y `manifest.json` |
| Tamano del repositorio | 10,7 GB |
| Hardware objetivo | NPU Axera AX8860, SDK V0.5.1 o superior, 4 nucleos NPU |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, un transformer de aproximadamente 9B parametros con capacidad multimodal (texto e imagen). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del paquete no documenta el entrenamiento del modelo base, solo su despliegue.

La innovacion tecnica de este repositorio esta en el runtime: todas las proyecciones se ejecutan en MXFP8 sobre la NPU mediante seis kernels compilados (`qwen35_9b_prefill256_mx8_kvc_c16384_npu4` para prefill con 256 filas por llamada, `qwen35_9b_group16_gggagggagggaggga_mx8_kvc_c16384_npu4` para decodificacion agrupando 16 capas en dos llamadas por token, `mul_mat_mx8_n248320_k4096_npu4` para la cabeza de salida, `qwen35_9b_vit3072_npu4` para vision y dos descriptores de E/S). Los pesos GGUF se cargan en Q8_0 y se cuantizan a MXFP8 en el momento de la carga (87 s). La validacion numerica reportada incluye coseno de 1.0000026 para la cabeza de salida frente a la referencia MXFP8 de torch y 0.999846 para el grupo de decodificacion de 16 capas frente a kernels individuales en simulador CRUN (umbral 0.9995).

## Capacidades

- Generacion de texto conversacional y completado de texto (verificado en placa: "The capital of France is" produce "Paris.").
- Entrada de imagen y descripcion visual (verificado con `bus.jpg`: autobus azul y blanco, personas y ropa correctamente descritas).
- Servidor compatible con la API de OpenAI (`sh run.sh -s 8080`), lo que permite integrarlo con clientes existentes.
- Modo conversacion por linea de comandos (`sh run.sh -c`).
- Capacidad de razonamiento con etiquetas think en el modelo base, aunque el servidor las desactiva por defecto (`--reasoning off`).
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia de texto en dispositivos edge con NPU: el paquete esta disenado para ejecutarse en el SoC Axera AX8860 con 4 nucleos de NPU dedicados, lo que permite desplegar un modelo de 9B en hardware de bajo consumo sin GPU.
- Descripcion de imagenes en sistemas embebidos: el codificador visual BF16 (921 MB) y el kernel `qwen35_9b_vit3072_npu4` permiten procesar imagenes y generar descripciones en el propio dispositivo, util para inspeccion visual o accesibilidad.
- Servicio local compatible con OpenAI: el script `run.sh -s` levanta un endpoint que puede consumirse desde aplicaciones existentes que ya hablan el protocolo de OpenAI, facilitando la integracion sin cambios de cliente.
- Asistente conversacional offline: con contexto de 16384 tokens y cache de prompt en 4 GB de memoria host (o en SSD via `CACHE_DIR`), es adecuado para dialogos multi-turno en entornos sin conectividad.
- Prototipado y evaluacion de cuantizacion MXFP8: el repositorio sirve como referencia para medir el impacto de MXFP8 frente a MXFP4 en precision y latencia sobre la misma placa, con scripts de benchmark reproducibles (`bench.sh`).
- Completado de texto de baja latencia: con 129 ms hasta el primer token y 26 tokens/s de decodificacion en prompts cortos, encaja en aplicaciones interactivas que requieren respuesta casi inmediata en el dispositivo.

## Benchmarks y rendimiento

Datos medidos en placa AX8860 (4 nucleos NPU), 128 tokens generados, segun la model card:

| Metrica | MXFP8 | MXFP4 (referencia) |
|---|---|---|
| Decodificacion | 26,0 tokens/s | 43,7 tokens/s |
| Prefill 4k (3908 tokens) | 2142 tokens/s (1,82 s) | 2959 tokens/s (1,32 s) |
| Primer token (5 tokens) | 129 ms | 0,11 s |
| Tiempo de carga | 87 s | 30 s |
| Contexto | 16384 | hasta 262144 |

| Prompt | `-c` | Tiempo de prompt | Decodificacion (tokens/s) |
|---|---:|---:|---:|
| 5 tokens | 8192 | 0,13 s | 26,2 |
| 47 tokens | 8192 | 0,14 s | 26,2 |
| 3908 tokens | 8192 | 1,82 s | 25,5 |
| 5 tokens | 16384 | 0,13 s | 26,2 |
| 47 tokens | 16384 | 0,14 s | 26,2 |
| 3908 tokens | 16384 | 1,82 s | 25,6 |

Tiempo de NPU por kernel (`ax_run_model`, 4 nucleos): grupo de decodificacion (16 capas) 15,94 ms; prefill (256 filas x 8 bloques, 32 capas) 98,95 ms; cabeza de salida 4,43 ms. Un token completo supone dos llamadas de grupo mas la cabeza, es decir, 36,3 ms de tiempo de NPU. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU Axera AX8860 con SDK V0.5.1 o superior; el runtime ocupa los 4 nucleos de NPU en exclusiva.
- Memoria host: cache de prompt por defecto en 4 GB de RAM; configurable a disco con `CACHE_DIR=<directorio SSD>`.
- Contexto reducible a 8192 tokens con `CTX=8192` para disminuir el uso de memoria.
- No es compatible con GPU convencionales (A100, H100, RTX 4090) ni con llama.cpp estandar: requiere los kernels y binarios incluidos en el repositorio.
- Despliegue mediante los scripts `run.sh` (texto, imagen, chat, servidor) y `bench.sh` (benchmark), invocados con `sh`.
- `llama-bench` funciona con los parametros `-b 4096 -ub 4096`.
- Latencia y throughput medidos: 129 ms al primer token, 26,0 tokens/s de decodificacion, 2142 tokens/s de prefill a 4k.
- No se dispone de informacion sobre despliegue con vLLM, TGI, Ollama u otros motores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en placa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B MXFP8 (este) | 8,95B | 16384 | 26,0 tok/s decod., 2142 tok/s prefill 4k | no disponible | Hugging Face, 791 descargas |
| Qwen3.5-9B MXFP4 (AXERA-TECH) | 8,95B | hasta 262144 | 43,7 tok/s decod., 2959 tok/s prefill 4k | no disponible | Hugging Face |
| Qwen3.5-9B base (Qwen) | 8,95B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas en la informacion proporcionada; no se dispone de datos de otros modelos de tamano similar en el mismo hardware para una comparacion directa.

## Limitaciones y advertencias

- Licencia no especificada en los metadatos: no se puede confirmar si el uso comercial esta permitido; debe consultarse la licencia del modelo base Qwen3.5-9B antes de usarlo en produccion.
- Contexto limitado a 16384 tokens en este paquete, muy inferior a los 262144 del paquete MXFP4.
- No incluye kernels MTP, por lo que la opcion `MTP=1` no tiene efecto (a diferencia del paquete MXFP4).
- Dependencia estricta de hardware: solo funciona en NPU Axera AX8860 con SDK V0.5.1 o superior; no es portable a GPU ni a llama.cpp estandar.
- El servidor desactiva el razonamiento por defecto (`--reasoning off`) y usa decodificacion codiciosa en completado de texto y descripcion de imagenes, lo que puede reducir la variedad de las respuestas.
- El tiempo de carga de 87 s se debe a la cuantizacion a MXFP8 en el arranque; en escenarios con reinicios frecuentes supone un coste relevante.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones idiomaticas en la informacion proporcionada.
- La validacion de correctitud se limita a dos pruebas cualitativas en placa y comparaciones numericas de kernels; no hay evaluacion exhaustiva de calidad del modelo cuantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.5-9B-MXFP8-AX8860-llama.cpp
- Paquete MXFP4 del mismo modelo: https://huggingface.co/AXERA-TECH/Qwen3.5-9B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Fork de llama.cpp utilizado: https://github.com/ZHEQIUSHUI/llama.cpp (rama `axera-dev`, commit `6613735ce`)
- Kernels NPU: https://github.com/ZHEQIUSHUI/ax-dsl-kernels (directorio `models/qwen35_9b_mx8`)
