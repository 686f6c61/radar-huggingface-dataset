# clothes-pin/Qwen4-35B-A3B-NVFP4-Strata

## Resumen

Qwen4-35B-A3B-NVFP4-Strata es una conversión del modelo Qwen4-35B-A3B de Qwen (Alibaba) realizada por el usuario clothes-pin, pensada específicamente para ejecutarse en el motor de inferencia local Strata sobre tarjetas NVIDIA de 24 GB como la RTX 4090. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.037.668.480 parámetros totales, del que solo se activa una fracción por token (la nomenclatura A3B indica aproximadamente 3.000 millones de parámetros activos). La innovación principal de esta ficha no es el modelo en sí, sino el empaquetado: los expertos enrutados se almacenan en NVFP4 (formato de coma flotante de 4 bits de NVIDIA) repackados sin pérdida en bloques ggml, mientras el resto de tensores se mantiene en Q8_0 o BF16.

El modelo resuelve el problema de ejecutar un MoE grande en hardware de consumo: Strata transmite los expertos a través de la GPU manteniendo unos 9.600 de los 10.240 pares de expertos en los 24 GB de VRAM y leyendo el resto desde RAM. El repositorio incluye todo lo necesario para arrancar: el GGUF del modelo (21,5 GB), la tabla de n-gramas PLE en FP8 (20,5 GB), el proyector de visión en BF16 (0,9 GB) y un modelo borrador DFlash2 empaquetado para decodificación especulativa (0,54 GB). Está publicado bajo licencia Apache-2.0 y es relevante ahora porque demuestra que un MoE de 35B con visión y contexto de hasta 1M de tokens puede correr en una única GPU de consumo con un motor especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE); expertos enrutados en NVFP4, resto Q8_0/BF16; incluye capa de visión y tabla de n-gramas PLE |
| Parametros totales | 35.037.668.480 |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B activos, sin cifra confirmada en la información) |
| Longitud de contexto | Hasta 1M tokens (config de una petición); config alternativa para tres peticiones simultáneas |
| Tipos de cuantizacion | NVFP4 (expertos, grupo 16, escalas E4M3), Q8_0 (atención, expertos compartidos, embeddings, salida), BF16 (proyecciones pequeñas, proyector de visión), FP8 (tabla PLE) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (layout `qwen4exp` de Strata), pack de motor propietario, `.pack` para el borrador DFlash2 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE. Esta conversión no reentrena ni modifica los pesos: parte del checkpoint BF16 de Qwen y de la cuantización NVFP4 de expertos publicada por RadixArk (receta de NVIDIA Model Optimizer, solo expertos). Los expertos NVFP4 de RadixArk (grupo 16, escalas de bloque E4M3, una escala F32 por experto y proyección) se reempaquetan sin pérdida en bloques NVFP4 de ggml; la verificación con `tools/nvfp4_verify.py` confirma que las 30.720 tensores de escala (1,88 GiB) no tienen bit de signo ni NaN y que expertos muestreados de las capas 0 a 38 se desquantizan bit a bit igual desde el checkpoint y desde el GGUF. El resto de tensores (atención, expertos compartidos, embeddings, salida) proviene de los tensores BF16 del checkpoint, en Q8_0, con las proyecciones pequeñas (hyper-connections, puertas GDN, routers) en BF16.

La tabla de n-gramas PLE en FP8 se copia byte a byte del checkpoint de RadixArk (verificado por SHA-256 de la región de datos, `6f37d85e…`), y el proyector de visión se convierte desde la torre de visión BF16 del checkpoint, con sus 334 tensores idénticos byte a byte al proyector del release GGUF de Unsloth. El modelo borrador DFlash2 de RadixArk se empaqueta con `tools/dflash2_pack.py` para habilitar decodificación especulativa. No se incluye la capa MTP propia del modelo; se usa el borrador DFlash2 en su lugar. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`).
- Razonamiento multi-paso y conversaciones multi-turno gracias a una ventana de contexto de hasta 1M tokens en la configuración de una petición.
- Procesamiento de imágenes mediante el proyector de visión incluido (`mmproj-Qwen4-35B-A3B-BF16.gguf`).
- Decodificación especulativa con el modelo borrador DFlash2, que acelera las respuestas.
- Soporte de la tabla de n-gramas PLE (20.000 millones de valores) para el mecanismo de predicción del modelo base.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integración en servidores de inferencia.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local con contexto largo: desplegado con Strata en una RTX 4090, el modelo puede mantener conversaciones multi-turno con hasta 1M tokens de contexto, adecuado para análisis de documentos extensos o historiales largos sin truncar.
- Análisis de documentos e imágenes: el proyector de visión incluido permite procesar capturas, diagramas o páginas escaneadas junto con texto, útil para extracción de información en flujos de trabajo de oficina.
- Inferencia privada en estación de trabajo: al ejecutarse íntegramente en local sobre una GPU de consumo, es adecuado para entornos donde los datos no pueden salir del equipo (sanidad, legal, desarrollo propietario).
- Prototipado de agentes y pipelines de razonamiento: la ventana de contexto de 1M tokens y la decodificación especulativa permiten iterar sobre cadenas de razonamiento largas con latencia reducida.
- Servicio de tres peticiones concurrentes: la configuración de tres peticiones simultáneas permite atender a un pequeño equipo de desarrollo o a un backend de baja concurrencia sin clúster de GPUs.
- Evaluación de motores de inferencia alternativos: sirve como banco de pruebas para comparar Strata frente a llama.cpp u otros motores en la ejecución de MoE con expertos transmitidos desde RAM.
- Generación asistida en herramientas de desarrollo: con endpoints compatibles, puede conectarse a clientes que hablen la API de OpenAI para autocompletado y revisión de código, siempre que se valide su calidad en esa tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta datos operativos de rendimiento: el motor alcanza un pico de 55,0 GB de RAM con la configuración de una petición y 53,2 GB con la de tres peticiones, sobre un equipo con 93 GB de RAM; la tabla de n-gramas ocupa 19,1 GiB de esa memoria. La construcción del pack del motor tarda 22 segundos en NVMe y escribe 19 GB. No se indican tokens por segundo ni latencia por token.

## Requisitos de hardware

- VRAM: 24 GB medidos en una RTX 4090 (`sm_89`); no probado en tarjetas más pequeñas. Con 24 GB, la GPU retiene unos 9.600 de los 10.240 pares de expertos y el resto se lee desde RAM.
- GPU recomendadas: RTX 4090 (24 GB) como plataforma de referencia; no se requiere hardware FP4 (Blackwell), ya que Strata lee los códigos de 4 bits con sus propios kernels.
- RAM: unos 55 GB adicionales al sistema (pico medido de 55,0 GB con una petición y 53,2 GB con tres). En equipos con menos RAM libre, el motor lee la tabla de n-gramas desde el SSD en lugar de mantenerla en memoria (no medido).
- Disco: 43,5 GB de descarga más 19 GB del pack del motor, unos 62 GB en total.
- Software: Strata 0.2.29 o superior (motor Qwen4 0.1.77), en Linux o Windows; medido en Linux con CUDA 13.0. La versión 0.1.74 carga el modelo pero rechaza el borrador DFlash2.
- Despliegue: motor Strata mediante `strata serve --config <config>.json`, con configuraciones incluidas para una petición (hasta 1M de contexto) o tres simultáneas, en el puerto 8080 por defecto. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Strata (este) | 35,0B totales (MoE) | Hasta 1M tokens | NVFP4 + Q8_0/BF16, GGUF para Strata | Apache-2.0 | Hugging Face, requiere motor Strata |
| Qwen/Qwen4-35B-A3B (base) | 35,0B totales (MoE) | No disponible | BF16 original | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35,0B totales (MoE) | No disponible | NVFP4 (expertos) | Apache-2.0 | Hugging Face |
| Release GGUF de Unsloth de Qwen4-35B-A3B | 35,0B totales (MoE) | No disponible | GGUF (algunas proyecciones en 5 y 6 bits) | Apache-2.0 (heredada) | Hugging Face |

Los tres primeros comparten pesos base; las diferencias están en el formato y el motor de ejecución. Frente al GGUF de Unsloth, esta conversión mantiene atención, expertos compartidos, embeddings y salida en Q8_0 y las proyecciones pequeñas en BF16, lo que según el autor es más preciso que los tipos de 5 y 6 bits usados en aquellos builds. No se dispone de datos de benchmarks para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Dependencia total del motor Strata: los pesos en layout `qwen4exp` y los packs `.pack` no son cargables por llama.cpp, vLLM, Ollama ni otros motores convencionales.
- Requisito de RAM elevado: unos 55 GB además del sistema; en equipos con menos memoria el rendimiento se degrada al leer la tabla PLE desde el SSD.
- Solo probado en RTX 4090 de 24 GB; no hay validación en tarjetas menores ni en otras arquitecturas.
- No incluye la capa MTP propia del modelo; la decodificación especulativa depende del borrador DFlash2 empaquetado.
- Riesgo de alucinación inherente a los modelos de lenguaje: no se documentan evaluaciones de fidelidad en la información disponible.
- Sesgos conocidos: no disponibles; al no publicarse la composición del dataset de entrenamiento del modelo base, no pueden evaluarse.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Soporte de tool calling y comportamiento agéntico: no documentados en esta ficha.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse que las licencias de los artefactos derivados (RadixArk, Unsloth, borrador DFlash2) sean compatibles; todas se declaran Apache-2.0 en la información disponible.
- El repositorio tiene 0 likes y 743 descargas, con creación y actualización el mismo día (10 de diciembre de 2026): es un artefacto reciente y con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clothes-pin/Qwen4-35B-A3B-NVFP4-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización NVFP4 de origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Borrador DFlash2 (revisión usada): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/e2d573467f835d61d460885e34eb2b0fdd52f187
- Motor Strata: https://github.com/Niko1221/Strata
- Guía de instalación de Strata: https://github.com/Niko1221/Strata/blob/main/docs/AI_SETUP.md
