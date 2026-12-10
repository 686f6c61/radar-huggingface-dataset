# AXERA-TECH/Qwen3.5-9B-MXFP8-AX8860-llama.cpp

## Resumen

Qwen3.5-9B-MXFP8-AX8860-llama.cpp es un paquete de despliegue del modelo Qwen3.5-9B de Alibaba Qwen, preparado por AXERA-TECH para ejecutarse sobre la NPU del SoC Axera AX8860 mediante llama.cpp y el backend ggml-axera. No se trata de un modelo nuevo, sino de una distribucion optimizada: los pesos de todas las proyecciones se almacenan en formato MXFP8 (codigos E4M3 con una escala E8M0 compartida por cada 32 canales de entrada) y los kernels NPU estan compilados para un contexto fijo de 16384 tokens. Incluye tambien el codificador visual en bf16, por lo que admite entrada de texto e imagen.

El paquete esta pensado para inferencia en el borde (edge), es decir, sobre hardware dedicado de baja potencia en lugar de GPUs de centro de datos. Frente a la variante MXFP4 del mismo modelo, publicada en paralelo por el mismo autor, esta version duplica el numero de bytes por peso a cambio de mayor precision numerica: segun la model card, el coste es de aproximadamente 1,7 veces el tiempo de decodificacion a cambio de la precision de FP8.

La relevancia actual reside en que demuestra un flujo completo de cuantizacion de bajo nivel (MXFP8) sobre un backend NPU no convencional, con verificacion numerica explicita frente a una referencia en torch y con un servidor compatible con la API de OpenAI. El repositorio ocupa 1,2 GB y los datos de safetensors declaran 456.010.480 parametros, cifra que no concuerda con el nombre comercial de 9B y que debe interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), con atencion y capas GDN segun los kernels del paquete; inferencia via llama.cpp con backend ggml-axera |
| Parametros totales | 456.010.480 (dato de safetensors del repo); la nomenclatura comercial del modelo base es 9B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16384 tokens (fijada en los kernels); reducible a 8192 con `CTX=8192` |
| Tipos de cuantizacion | MXFP8 (E4M3 + escala E8M0 por cada 32 canales de entrada); pesos fuente en GGUF Q8_0; vision encoder en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`qwen3.5-9b-q8_0.gguf`, 8,87 GB; `mmproj-qwen3.5-9b-bf16.gguf`, 921 MB); kernels NPU precompilados en `kernels/` |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, un transformer denso de la familia Qwen3.5. El paquete no aporta informacion sobre el entrenamiento del modelo original: no se detallan el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. Lo que si documenta el autor es la arquitectura de despliegue: los kernels NPU cubren un grupo de decodificacion de 16 capas (invocado dos veces por token), un kernel de prefill que procesa 256 filas por llamada con el bucle de bloques interno, un kernel de cabeza de salida (`mul_mat_mx8_n248320_k4096_npu4`) y un kernel de vision (`qwen3.5_9b_vit3072_npu4`, reutilizado sin cambios del paquete MXFP4).

La innovacion tecnica principal es el uso de MXFP8 en todas las proyecciones: cada peso se codifica en E4M3 y comparte una escala E8M0 por cada 32 canales de entrada, un formato de bloque definido por el consorcio OCP. El GGUF distribuido contiene pesos en Q8_0 y la conversion a MXFP8 ocurre en tiempo de carga, lo que explica los 87 segundos de arranque frente a los 30 segundos del paquete MXFP4 (cuyo GGUF ya viene cuantizado). El autor valida numericamente los kernels: la cabeza de salida alcanza un coseno de 1,0000026 frente a la referencia MXFP8 en torch sobre el `output.weight` real, y el grupo de decodificacion de 16 capas obtiene coseno 0,999846 en la salida, 0,999699 en el estado GDN y 0,999861 en la cache K, con umbral de aceptacion de 0,9995. Ademas, con pesos aleatorios la cabeza puntua 1,0000035, lo que demuestra que el kernel no depende de los valores concretos de los pesos.

## Capacidades

- Generacion de texto y completado de secuencias, con decodificacion verificada en placa ("The capital of France is" produce "Paris.").
- Entrada multimodal de imagen: el codificador visual procesa una imagen de 768 tokens en 508 ms y describe correctamente la imagen de prueba `bus.jpg`.
- Conversacion multi-turno mediante `run.sh -c` y plantilla de chat propia (`chat_template.jinja`).
- Servidor compatible con la API de OpenAI (`run.sh -s 8080`), lo que permite integrarlo con clientes existentes.
- Modo de razonamiento (etiquetas think) disponible en el modelo base, aunque el servidor lo desactiva por defecto con `--reasoning off`.
- Soporte de `llama-bench` para medir rendimiento, con la recomendacion de usar `-b 4096 -ub 4096`.
- Cache de prompt en memoria de 4 GB, configurable a disco mediante `CACHE_DIR`.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia de vision-lenguaje en el borde: el paquete permite describir imagenes en un dispositivo AX8860 sin GPU dedicada, con 508 ms de codificacion para 768 tokens, adecuado para inspeccion visual en campo o kioscos interactivos.
- Asistente conversacional local con API compatible con OpenAI: al exponer `run.sh -s 8080`, se puede conectar cualquier cliente que hable el protocolo de OpenAI, util para prototipos que luego migraran a otro backend sin cambiar el codigo de aplicacion.
- Procesamiento de documentos con contexto medio: los 16384 tokens de ventana permiten resumir contratos, informes o transcripciones de varias paginas en una sola pasada, con un prefill de 2142 tokens/s que reduce la latencia inicial.
- Clasificacion y extraccion de texto en dispositivos empotrados: con 26 tokens/s de decodificacion y 129 ms hasta el primer token, encaja en tareas de respuesta corta donde el coste energetico importa mas que el throughput bruto.
- Evaluacion de precision numerica de kernels NPU: los scripts de verificacion (coseno frente a torch) y los md5 publicados permiten a equipos de hardware validar la fidelidad de su propia implementacion MXFP8.
- Despliegue en entornos sin conectividad: al ser un paquete autocontenido con binarios, kernels y pesos, funciona en instalaciones aisladas donde no se puede depender de servicios en la nube.
- Banco de pruebas para comparativas MXFP4 frente a MXFP8: disponer de ambas variantes del mismo modelo permite medir el compromiso entre precision y velocidad en el mismo hardware (43,7 frente a 26,0 tokens/s).

## Benchmarks y rendimiento

Los datos publicados son de rendimiento en placa, no de calidad en benchmarks academicos (no hay MMLU, HumanEval ni GSM8K en la informacion disponible).

| Metrica | MXFP8 (este paquete) | MXFP4 (paquete oficial) |
|---|---|---|
| Decodificacion | 26,0 tokens/s | 43,7 tokens/s |
| Prefill de prompt de 4k | 2142 tokens/s (3908 tokens en 1,82 s) | 2959 tokens/s (3908 tokens en 1,32 s) |
| Primer token (prompt de 5 tokens) | 129 ms | 0,11 s |
| Codificacion de imagen (768 tokens) | 508 ms | no disponible |
| Tiempo de carga | 87 s | 30 s |
| Contexto | 16384 | hasta 262144 |

Desglose por prompt (generacion de 128 tokens):

| Prompt | `-c` | Tiempo de prompt | Decodificacion |
|---|---:|---:|---|
| 5 tokens | 8192 | 0,13 s | 26,2 tokens/s |
| 47 tokens | 8192 | 0,14 s | 26,2 tokens/s |
| 3908 tokens | 8192 | 1,82 s | 25,5 tokens/s |
| 5 tokens | 16384 | 0,13 s | 26,2 tokens/s |
| 47 tokens | 16384 | 0,14 s | 26,2 tokens/s |
| 3908 tokens | 16384 | 1,82 s | 25,6 tokens/s |
| 3908 tokens (muestreo recomendado) | 8192 | 1,82 s | 25,5 tokens/s |

Tiempo NPU por kernel (`ax_run_model`, 4 nucleos): grupo de decodificacion de 16 capas 15,94 ms; prefill (256 filas por 8 bloques, 32 capas) 98,95 ms; cabeza de salida 4,43 ms (frente a 2,41 ms en MXFP4). Un token consume dos llamadas de grupo mas la cabeza, es decir, 36,3 ms de tiempo NPU.

## Requisitos de hardware

- Hardware obligatorio: SoC Axera AX8860 con SDK V0.5.1 o superior. No es ejecutable en GPU convencional ni en CPU generica con este paquete.
- Memoria: el repositorio ocupa 1,2 GB, pero el GGUF de pesos pesa 8,87 GB y el codificador visual 921 MB; la cache de prompt usa por defecto 4 GB de memoria del host.
- Uso de NPU: el runtime ocupa los 4 nucleos de la NPU en exclusiva; el servidor se lanza con `-np 1`.
- Almacenamiento: se recomienda un directorio SSD para `CACHE_DIR` si se necesita persistir la cache de prompt.
- Despliegue: llama.cpp con backend ggml-axera (fork `ZHEQIUSHUI/llama.cpp`, rama `axera-dev`, commit `6613735ce`); los binarios de `bin/` son identicos byte a byte a los del paquete oficial de 9B.
- No aplican opciones como vLLM, TGI u Ollama: el paquete esta atado a kernels NPU precompilados y a un contexto fijo.
- Latencia y throughput: 129 ms hasta el primer token, 26,0 tokens/s en decodificacion y 2142 tokens/s en prefill de 4k, segun las mediciones del autor.
- No cabe en GPU de consumo (RTX 4090, etc.) porque el formato MXFP8 y los kernels estan implementados solo para la NPU AX8860.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decodificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B MXFP8 (este paquete) | 456.010.480 declarados (base 9B) | 16384 | 26,0 tokens/s en AX8860 | no disponible | Hugging Face, requiere AX8860 |
| Qwen3.5-9B MXFP4 (AXERA-TECH) | mismo modelo base | hasta 262144 | 43,7 tokens/s en AX8860 | no disponible | Hugging Face, requiere AX8860 |
| Qwen3.5-9B original (Qwen) | 9B | no disponible en esta informacion | no disponible | no disponible | Hugging Face |

La comparativa con modelos de otros fabricantes en la misma categoria (tamano 7B-9B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware absoluta: solo funciona en AX8860 con SDK V0.5.1 o superior; no hay ruta de ejecucion en GPU ni CPU con este paquete.
- Contexto limitado a 16384 tokens, muy por debajo de los 262144 del paquete MXFP4, lo que descarta tareas de contexto muy largo.
- Sin soporte de MTP: a diferencia del paquete MXFP4, no incluye kernels de decodificacion especulativa, por lo que `MTP=1` no tiene efecto.
- Penalizacion de velocidad: 26,0 frente a 43,7 tokens/s y 87 frente a 30 segundos de carga respecto a MXFP4.
- Discrepancia en el recuento de parametros: safetensors declara 456 millones frente a la denominacion comercial de 9B; conviene verificar el dato antes de dimensionar recursos.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base Qwen3.5-9B antes de desplegar en produccion.
- Idiomas no declarados: la model card esta en chino e ingles y no especifica cobertura linguistica; el comportamiento en castellano no esta verificado.
- Riesgo de alucinacion inherente al modelo base, agravado por la decodificacion greedy por defecto en completado y descripcion de imagenes.
- El razonamiento esta desactivado por defecto en el servidor (`--reasoning off`), lo que puede degradar tareas que se beneficien de la cadena de pensamiento.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Los scripts descargados de Hugging Face no tienen permiso de ejecucion; deben invocarse con `sh`.
- El paquete no incluye resultados de benchmarks academicos, solo mediciones de rendimiento en placa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.5-9B-MXFP8-AX8860-llama.cpp
- Paquete MXFP4 del mismo modelo: https://huggingface.co/AXERA-TECH/Qwen3.5-9B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Fork de llama.cpp con backend Axera: https://github.com/ZHEQIUSHUI/llama.cpp (rama `axera-dev`, commit `6613735ce`)
- Kernels NPU: https://github.com/ZHEQIUSHUI/ax-dsl-kernels (directorio `models/qwen35_9b_mx8`, `WFMT=mx8`, commits `7913a0599` y `cad0db3d6`)
