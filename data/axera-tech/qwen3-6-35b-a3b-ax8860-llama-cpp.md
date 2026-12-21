# AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp

## Resumen

AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp es una distribucion cuantizada en NVFP4 del modelo Qwen3.6-35B-A3B de Qwen, empaquetada en formato GGUF y optimizada para ejecutarse sobre la NPU AX8860 de Axera mediante un fork de llama.cpp con kernels propios (ggml-axera). El modelo base es un transformer de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, con soporte de entrada de texto e imagen y una ventana de contexto declarada de hasta 262.144 tokens.

La relevancia de esta ficha reside en que demuestra la viabilidad de ejecutar un modelo MoE de 35B en una NPU de borde: el autor reporta 76,4 tokens/s en decodificacion en modo simple, hasta 139,5 tokens/s de media con decodificacion especulativa DFlash2 (maximo 184,9 tokens/s) y 198,7 tokens/s agregados con concurrencia N=4 sobre un AX8860 de 4 nucleos NPU con LPDDR5X-7500. El repo ocupa 24,2 GB e incluye pesos (20,5 GB), codificador visual (903 MB), pesos de borrador para decodificacion especulativa (1015 MB), binarios estaticos y kernels NPU.

La licencia es Apache-2.0 y los scripts de ejecucion exponen un servidor compatible con la API de OpenAI, lo que facilita integrar el modelo en pipelines existentes sin adaptar clientes. La cuantizacion NVFP4 con tensores `.scale` en F32 solo se carga correctamente con el fork incluido, no con llama.cpp upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | Hasta 262.144 tokens (256k); por defecto 16.384 en el servidor |
| Tipos de cuantizacion | NVFP4 (pesos en bloques NVFP4 con tensores `.scale` F32); codificador visual en BF16; borrador especulativo en BF16 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos NVFP4, codificador visual BF16 GGUF, borrador BF16 GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con arquitectura Mixture of Experts: 35.000 millones de parametros totales con 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un denso equivalente. Soporta entrada multimodal de texto e imagen (pipeline `image-text-to-text`), con un codificador visual separado en BF16 (`mmproj-qwen3.6-35b-a3b-bf16.gguf`, 903 MB) y una variante opcional de 640x480 (`kernels_vit_640x480/`) que reduce el tiempo de codificacion de imagen de 277 ms a 116 ms a costa de menor detalle en imagenes grandes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de esta distribucion es la decodificacion especulativa con DFlash2 (pesos de borrador BF16 de 1015 MB procedentes de incoai/Qwen3.6-35B-A3B-DFlash2), que acelera la decodificacion entre 1,29x y 2,52x segun el tipo de contenido, y la integracion de kernels NPU para AX8860 con soporte de concurrencia hasta 8 peticiones simultaneas. El GGUF usa bloques NVFP4 con tensores `.scale` en F32, formato que solo carga el fork incluido.

## Capacidades

- Generacion de texto en chino e ingles.
- Entrada multimodal de imagen y texto (descripcion de imagenes, comprension visual).
- Razonamiento y resolucion de problemas matematicos (el benchmark del autor incluye pruebas de matematicas).
- Generacion de codigo, con rendimiento destacado en decodificacion especulativa (122,1 tokens/s en modo DFlash2 frente a 76,9 en modo simple).
- Traduccion chino-ingles.
- Generacion de tablas Markdown y textos estructurados.
- Servidor compatible con la API de OpenAI (`run.sh -s 8080`).
- Concurrencia multi-peticion hasta `-np 8`.
- Decodificacion especulativa con MTP adaptativo y DFlash2 (configurable mediante variables de entorno `DFLASH`, `MTP`, `MTP_FORCE`).
- Contexto largo hasta 262.144 tokens.
- No se menciona soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en chino o ingles: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto y puede servirse a traves del endpoint compatible con OpenAI, integrandose en backends existentes sin cambiar clientes.
- Procesamiento de documentos con imagenes en el borde: la entrada image-text-to-text permite describir o extraer informacion de imagenes en dispositivos AX8860 sin depender de la nube, con codificacion de imagen de 116 ms en modo 640x480.
- Generacion de codigo asistida en entornos locales: el modelo alcanza 122,1 tokens/s en contenido de codigo con DFlash2 (1,59x sobre modo simple), adecuado para autocompletado o generacion de fragmentos en IDE sobre hardware de borde.
- Traduccion chino-ingles en tiempo real: 98,2 tokens/s en modo DFlash2 (1,29x), con soporte de ambos idiomas en la misma ventana de contexto.
- Generacion de tablas y documentos estructurados: 113,2 tokens/s en tablas Markdown con DFlash2 (1,47x), util para pipelines de extraccion y formateo de datos.
- Servicio multi-cliente con concurrencia moderada: con `-np 8` y contexto de 262.144 tokens, el sistema agrega 198,7 tokens/s con N=4 (E2E 170,0 tokens/s) y 166,5 tokens/s con N=8 (E2E 146,8 tokens/s), apto para equipos pequenos o despliegues departamentales.
- Inferencia en dispositivos de borde sin GPU: al ejecutarse sobre NPU AX8860 con LPDDR5X-7500, el modelo es una opcion para entornos con restricciones de consumo energetico o sin acceso a GPU dedicada.

## Benchmarks y rendimiento

Rendimiento medido por el autor en AX8860 (4 nucleos NPU, LPDDR5X-7500, SDK V0.9.0_20261203120232, AX_ENGINE 3.0.001):

| Metrica | Valor |
|---|---|
| Decode simple | 76,4 tokens/s |
| Decode con MTP adaptativo (DFLASH=0) | Hasta 86,8 tokens/s (1,13x) |
| Decode con DFlash2 (por defecto) | Media 139,5 tokens/s en 6 categorias; maximo 184,9 tokens/s (2,42x) |
| Decode con DFlash2, muestreo recomendado | Media 132,1 tokens/s (2,52x) |
| Prefill 4k prompt | 5276 tokens/s (plain) / 4994 tokens/s (DFlash2) |
| Concurrencia N=4 | 198,7 tokens/s agregados; 170,0 E2E |
| Concurrencia N=8 | 166,5 tokens/s agregados; 146,8 E2E |

Rendimiento por tipo de contenido (`-np 1 -c 8192`, tokens/s):

| Contenido | Plain | MTP adaptativo | MTP forzado | DFlash2 | Aceleracion DFlash2 |
|---|---:|---:|---:|---:|---:|
| Codigo | 76,9 | 86,8 | 96,9 | 122,1 | 1,59x |
| Traduccion | 76,0 | 75,9 | 80,2 | 98,2 | 1,29x |
| Tabla Markdown | 76,8 | 83,1 | 87,9 | 113,2 | 1,47x |
| Matematicas | 76,8 | 84,1 | 86,2 | 69,4 | 0,90x |
| Ensayo chino | 77,5 | 77,8 | 61,0 | 65,9 | 0,85x |
| Historia inglesa | 76,3 | 76,7 | 60,4 | 67,8 | 0,89x |
| Codigo, muestreo | 46,6 | 45,0 | 50,8 | 101,8 | 2,19x |
| Ensayo chino, muestreo | 44,1 | 47,1 | 39,4 | 67,0 | 1,52x |

Concurrencia (`-np 8`, `-c 262144`, greedy):

| Concurrencia | TTFT | Por usuario | Agregado | E2E |
|---|---:|---:|---:|---:|
| N=1 | 241,4 ms | 139,5 (max 184,9) | 139,5 | — |
| N=2 | 231,9 ms | 66,1 | 117,4 | 102,0 |
| N=4 | 316,6 ms | 57,3 | 198,7 | 170,0 |
| N=8 | 619,6 ms | 23,9 | 166,5 | 146,8 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: NPU AX8860 de Axera (4 nucleos) con memoria LPDDR5X-7500. El modelo no esta pensado para GPU comercial; los binarios de `bin/` son programas estaticos para placa AX8860.
- SDK recomendado: V0.9.0 (verificado en V0.9.0_20261203120232, AX_ENGINE 3.0.001); minimo V0.5.1+.
- Almacenamiento: repo de 24,2 GB; pesos NVFP4 de 20,5 GB, codificador visual de 903 MB, borrador DFlash2 de 1015 MB.
- VRAM estimada para inferencia: no disponible (el despliegue es sobre NPU con memoria LPDDR5X, no sobre GPU).
- No cabe en GPU consumer: no hay soporte para CUDA/ROCm en esta distribucion; el GGUF NVFP4 con tensores `.scale` solo lo carga el fork incluido.
- Opciones de despliegue: `run.sh` (CLI, chat interactivo, servidor compatible con OpenAI), `bench.sh` para reproducir los benchmarks, concurrencia hasta `-np 8`, contexto configurable con `CTX` (por defecto 16384 en servidor, hasta 262144).
- Latencia y throughput: TTFT de 231,9-619,6 ms segun concurrencia; decode de 76,4 a 184,9 tokens/s segun modo de decodificacion especulativa; prefill de 3908 tokens en 0,74 s (plain) a 0,78 s (DFlash2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp | 35B totales / 3B activos (MoE) | 262.144 | Apache-2.0 | Hugging Face, GGUF para AX8860 | Distribucion NVFP4 para NPU Axera; no carga en llama.cpp upstream |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35B totales / 3B activos (MoE) | No disponible en la informacion | Apache-2.0 (segun ficha derivada) | Hugging Face | Modelo original sin cuantizar; pesos en formato original, no GGUF NVFP4 |
| incoai/Qwen3.6-35B-A3B-DFlash2 | No disponible | No disponible | Apache-2.0 | Hugging Face | Pesos de borrador BF16 para decodificacion especulativa, usados por esta distribucion |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada para establecer comparaciones numericas.

## Limitaciones y advertencias

- La cuantizacion NVFP4 con tensores `.scale` en F32 solo la carga correctamente el fork incluido en el repo; llama.cpp upstream no la soporta.
- Requiere hardware AX8860 de Axera; no es desplegable en GPU NVIDIA/AMD ni en CPU convencional con esta distribucion.
- Los recuentos de parametros (35B totales, 3B activos) proceden del nombre del modelo y no estan verificados; no deben inferirse tamanos de pesos ni VRAM a partir de ellos.
- El rendimiento con DFlash2 empeora en matematicas (0,90x), ensayos chinos (0,85x) e historias en ingles (0,89x); conviene desactivar la decodificacion especulativa o usar MTP adaptativo para esos contenidos.
- Las peticiones greedy deben incluir explicitamente `presence_penalty: 0`; en caso contrario, la penalizacion de presencia recomendada por el servidor desactiva el modo greedy fusionado y el MTP adaptativo no se aplica.
- Idiomas soportados: chino e ingles; no se declara soporte para castellano ni otros idiomas.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y los pesos de borrador tienen sus propias fichas que conviene revisar.
- La variante de codificador visual 640x480 reduce el detalle en imagenes grandes al reescalarlas antes de la codificacion.
- Los archivos descargados de Hugging Face no tienen permisos de ejecucion; deben invocarse con `sh`.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Pesos de borrador DFlash2: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
