# BEE-spoke-data/falcon-ocr-v1.5-cpu

## Resumen

Falcon-OCR v1.5 CPU es un paquete de pesos pre-empaquetados del modelo de OCR `tiiuae/Falcon-OCR` (revisión `fe757d59`), publicado por BEE-spoke-data para su uso con el runner en Rust `falcon-ocr-cpu`. El objetivo no es ofrecer un checkpoint estándar de `transformers`, sino ficheros con los tensores ya dispuestos en el layout exacto que leen los kernels del runner, de modo que el modelo se mapea en memoria y se carga en unos 10-20 ms, frente a los aproximadamente 2 s que costaría cuantizar el checkpoint FP32 original al arrancar.

El paquete incluye cuatro variantes de precisión del cuerpo del modelo (FP32, INT16 con grupos de 64, INT8 GPTQ con grupos de 64 y un modo experimental W4 con QAT y pesos mixtos), además de cabezas borrador EAGLE-3 entrenadas para decodificación especulativa, que aceleran la generación sin alterar los tokens de salida. El pipeline declarado es `image-to-text` y la licencia es Apache 2.0, heredada del modelo base.

Su relevancia radica en que permite ejecutar OCR de alta calidad íntegramente en CPU, sin GPU ni dependencias de Python en tiempo de inferencia, con objetivos de hardware modestos (x86-64 con AVX2/AVX-512 o aarch64 con NEON) y con una degradación de precisión medida y documentada frente al modelo FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `tiiuae/Falcon-OCR`, pipeline image-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la cabeza borrador usa una ventana deslizante de 1024 tokens) |
| Tipos de cuantizacion | FP32, INT16 con escala por grupo de 64, INT8 GPTQ (act-order, grupos de 64), W4 QAT mixto (W4G32-Asym con W8G64 en capas puente 5-8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con layout propio del runner (`falcon-ocr-kernel-fp32-v1`, `falcon-ocr-kernel-v1`, `falcon-ocr-kernel-w4-v1`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `tiiuae/Falcon-OCR`. Lo que sí se documenta es el esquema de cuantización y empaquetado aplicado por BEE-spoke-data sobre la revisión `fe757d59`: cada fichero safetensors contiene todos los tensores (embeddings, cabeza de vocabulario, normas, proyector y attention sinks) en el layout que esperan los kernels del runner, y los metadatos registran el hash del checkpoint de origen, la receta de cuantización y un digest SHA-256 de cada tensor, verificable con `--verify-model-file`.

El paquete incorpora además cabezas borrador EAGLE-3 entrenadas para decodificación especulativa. Hay una cabeza compartida en FP32 (cuantizada a INT8 grupo 64 al cargar en los modos `exact`, `near-exact` y `fast`), una cabeza W4G32 de tres capas con índices `(2,11,19)` y ventana deslizante de 1024 tokens anclada por attention sinks que se carga en unos 8 ms, y una variante de cuatro capas `(2,11,19,21)`. El modo `w4` emplea QAT (quantization-aware training) con pesos mixtos: 4 bits asimétricos en grupos de 32 en el cuerpo, 8 bits en grupos de 64 en las capas puente 5-8, embeddings y cabeza de vocabulario en BF16 sin copia, y caché KV rotada `Q4Rot` con `Q8` selectivo en las capas 13, 14 y 16. Todos los ficheros aplican un cribado exacto INT8 de Cauchy-Schwarz sobre la cabeza de vocabulario para seleccionar el mismo token greedy que la proyección completa.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de página, con salida de texto.
- Procesamiento por lotes de listas de páginas (`--list pages.txt`), con opciones de recorte de márgenes (`--crop-margins`), poda de parches (`--prune-patches safe`) y salida en JSONL.
- Pipeline adaptativo independiente de la CPU (`--adaptive`) y escalado por lotes en dos peldaños (`--escalate`).
- Decodificación especulativa mediante cabezas borrador EAGLE-3, con selección automática en modo `w4`.
- Ejecución íntegra en CPU con memoria mapeada, sin necesidad de GPU.
- Modos de precisión seleccionables: `exact` (FP32), `near-exact` (INT16, por defecto), `fast` (INT8 GPTQ) y `w4` (experimental).
- Herramienta de diagnóstico (`doctor --text --load`) para inspeccionar el plan de ejecución y el tiempo de carga.
- No se documentan capacidades de tool calling, agentes, visión general fuera de OCR, audio ni modo de razonamiento.

## Casos de uso

- Digitalización masiva de archivos en servidores sin GPU: el modo `near-exact` (806 MB) reproduce los tokens del modelo FP32 en las 118 páginas de OmniDocBench evaluadas, lo que permite procesar lotes de páginas con `--list` y salida JSONL en máquinas con AVX2 o NEON.
- Extracción de texto de publicaciones científicas o revistas: el modo por defecto mantiene la fidelidad del FP32 con un consumo de memoria inferior, adecuado para pipelines de indexación documental.
- Procesamiento en el borde o en portátiles: el fichero `w4` de 323 MB, junto con la cabeza borrador de 14,8 MB, reduce la huella de disco y memoria lo suficiente para ejecutar OCR local en equipos de escritorio.
- Integración en servicios escritos en Rust: el runner se compila con `cargo build --release --locked` y expone un binario CLI, lo que facilita invocarlo desde colas de trabajos o demonios de procesamiento sin dependencias de Python.
- Verificación de integridad en entornos regulados: los digests SHA-256 por tensor y el hash del checkpoint de origen permiten auditar que los pesos desplegados corresponden a la revisión esperada mediante `--verify-model-file`.
- Arranque rápido en funciones serverless o contenedores efímeros: la carga en 10-20 ms por mapeo en memoria evita el coste de cuantizar en cada arranque, algo relevante en ejecuciones de una sola página.
- Evaluación comparativa de cuantizaciones: los datos de KL medio por token (0 en `exact`, 9e-8 en `near-exact`, 2,7e-4 en `fast`) permiten elegir el modo según la tolerancia a errores del caso de uso.

## Benchmarks y rendimiento

Fidelidad frente al modelo FP32, con teacher forcing sobre sus salidas en 55 páginas de calibración (24.262 tokens):

| Modo | KL medio por token | Tokens con elección greedy distinta |
|---|---:|---:|
| exact (FP32) | 0 | 0 |
| near-exact | 9e-8 | 1 |
| fast | 2,7e-4 | 63 |

En 118 páginas nuevas en inglés de OmniDocBench (con las figuras que la verdad de referencia omite enmascaradas en la entrada de todos los sistemas), `near-exact` produjo exactamente los mismos tokens que FP32 en todas las páginas. `fast` coincidió token a token con FP32 en 93 páginas y su tasa de error de caracteres frente a la verdad de referencia fue 0,11 puntos inferior a la de FP32 en conjunto, sin bucles de repetición.

Los datos de velocidad proceden de un Ryzen 9 7950X (16 núcleos, DDR5) con Windows 11 y flags por defecto, sin cabeza borrador; la información disponible solo conserva el encabezado de esa tabla (página de revista con 6.544 tokens de imagen) y no incluye las cifras de decodificación.

## Requisitos de hardware

- Tamaño de los ficheros de pesos: 1.133 MB (FP32), 806 MB (INT16), 638 MB (INT8 GPTQ), 323 MB (W4 QAT); cabezas borrador de 14,8 MB (W4, tres capas), 15,2 MB (W4, cuatro capas) y 94 MB (FP32 compartida).
- No requiere GPU: la inferencia se ejecuta en CPU con memoria mapeada.
- Objetivos de CPU soportados: x86-64 con AVX2 o AVX-512, aarch64 con NEON y un camino escalar de respaldo, con balanceo de etapas consciente de la topología y sin recuentos de hilos fijados al host.
- Requisitos de compilación del runner: Rust 1.94.0, compilador de C/C++, CMake y NASM en x86.
- Despliegue: binario CLI `falcon-ocr` del repositorio `amazingvince/falcon-ocr-cpu`; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la model card advierte explícitamente de que estos ficheros no son checkpoints de `transformers`.
- Latencia de carga: aproximadamente 10-20 ms por mapeo en memoria, frente a unos 2 s de cuantización del checkpoint FP32 al arranque; la cabeza borrador W4 se carga en unos 8 ms y el cribado INT8 de la cabeza de vocabulario en `w4` se reconstruye en unos 8 ms.
- Throughput de decodificación: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| BEE-spoke-data/falcon-ocr-v1.5-cpu | no disponible | no disponible | Apache 2.0 | safetensors con layout propio, runner Rust en CPU |
| tiiuae/Falcon-OCR (modelo base) | no disponible | no disponible | no disponible en esta ficha | checkpoint original en FP32 |
| Otras alternativas de OCR | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de parámetros, contexto ni benchmarks de modelos comparables de la misma categoría, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Los ficheros no son checkpoints de `transformers`: solo funcionan con el runner `falcon-ocr-cpu`, lo que impide cargarlos directamente en frameworks estándar.
- El modo `w4` está marcado como experimental (PR #21+) y su cabeza borrador asociada también; conviene validarlo antes de usarlo en producción.
- El modo `fast` presentó 63 tokens con elección greedy distinta frente a FP32 en la calibración de 55 páginas, aunque su tasa de error de caracteres en OmniDocBench fue ligeramente inferior; la fidelidad exacta no está garantizada.
- No se documentan sesgos conocidos del modelo base ni riesgos específicos de alucinación en OCR.
- Los idiomas soportados no están disponibles; la evaluación de precisión se realizó sobre páginas en inglés de OmniDocBench, por lo que el rendimiento en otros idiomas no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y no se detallan restricciones adicionales del autor del empaquetado.
- El registro de velocidad está incompleto en la información disponible (solo se conserva el encabezado de la tabla de tiempos), por lo que no se pueden citar cifras de throughput o latencia por página.
- La verificación de integridad depende de ejecutar `--verify-model-file`; sin esa comprobación, la correspondencia con el checkpoint de origen no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/BEE-spoke-data/falcon-ocr-v1.5-cpu
- Modelo base: https://huggingface.co/tiiuae/Falcon-OCR
- Runner Rust: https://github.com/amazingvince/falcon-ocr-cpu
- Documentación de modos: https://github.com/amazingvince/falcon-ocr-cpu/blob/main/docs/MODES.md
- Artículo referenciado en los tags: arXiv 2603.27365
