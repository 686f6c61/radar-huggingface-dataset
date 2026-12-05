# BEE-spoke-data/falcon-ocr-v1.5-cpu

## Resumen

Falcon-OCR v1.5 CPU es un paquete de pesos preempaquetados del modelo `tiiuae/Falcon-OCR` v1.5 (revision `fe757d59`), preparado por BEE-spoke-data para su uso con el runner de CPU escrito en Rust `amazingvince/falcon-ocr-cpu`. No es un checkpoint compatible con `transformers`: cada fichero almacena los tensores en el layout exacto que esperan los kernels del runner y se mapea en memoria directamente, de modo que la carga tarda entre 10 y 20 ms frente a los aproximadamente 2 s que requeriria cuantizar el checkpoint FP32 original al arrancar.

El modelo resuelve OCR de documentos (image-to-text) sobre CPU, sin GPU, con cuatro modos de precision: `exact` (FP32), `near-exact` (INT16 con escala por grupo de 64), `fast` (INT8 GPTQ con act-order) y `w4` (4 bits QAT mixto, experimental). Ademas incluye cabezas draft EAGLE-3 entrenadas que aceleran la decodificacion especulativa sin alterar los tokens de salida.

Es relevante porque demuestra que un modelo OCR de calidad puede ejecutarse en hardware de consumo sin GPU, con una degradacion medida y documentada frente al FP32 (KL media de 9e-8 en `near-exact` y 2.7e-4 en `fast`), y porque publica las recetas de cuantizacion, los digests SHA-256 por tensor y los resultados de velocidad en un Ryzen 9 7950X. El repo ocupa 6,8 GB e incluye siete ficheros de pesos mas tokenizer y config.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `tiiuae/Falcon-OCR`, tarea image-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana deslizante de 1024 en la cabeza draft EAGLE-3) |
| Tipos de cuantizacion | FP32, INT16 (escala por grupo de 64), INT8 GPTQ (act-order, grupos de 64), INT4 QAT mixto (W4G32-Asym con W8G64 en capas bridge 5-8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con layouts propios del runner (`falcon-ocr-kernel-fp32-v1`, `falcon-ocr-kernel-v1`, `falcon-ocr-kernel-w4-v1`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `tiiuae/Falcon-OCR` (numero de capas, dimension oculta, atencion, etc.). Lo que si se documenta es el proceso de adaptacion: los pesos originales se reempaquetan en cuatro variantes de precision, cada una con su propio identificador de layout de kernel, y se anaden cabezas draft EAGLE-3 para decodificacion especulativa. La variante `w4` emplea una receta QAT mixta denominada Long-Context Process: pesos de 4 bits con asimetria por grupo de 32 (`W4G32-Asym`), capas bridge 5-8 en `W8G64`, embeddings y cabeza de vocabulario en BF16 con zero-copy, y cache KV rotada de 4 bits (`Q4Rot`) con `Q8` selectivo en las capas 13, 14 y 16.

Todas las variantes incorporan un filtro exacto INT8 de Cauchy-Schwarz sobre la cabeza de vocabulario que garantiza seleccionar el mismo token greedy que la proyeccion completa. Los metadatos safetensors registran el hash del checkpoint origen, la receta y un digest SHA-256 por tensor, verificable con `--verify-model-file`. Las cabezas draft son de 3 capas (indices 2, 11, 19) o 4 capas (2, 11, 19, 21), con ventana deslizante de 1024 tokens anclada por attention sink y vocabulario refrescado de 16.384 tokens. No se aportan datos sobre volumen de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Reconocimiento optico de caracteres sobre imagenes de pagina, con salida de texto.
- Procesamiento por lotes mediante ficheros de lista (`--list pages.txt`) y salida estructurada JSONL.
- Recorte y poda de parches de imagen (`--prune-patches safe`, `--crop-margins`) para paginas con figuras.
- Pipeline adaptativo agnostico de CPU (`--adaptive`) con escalado por lotes opcional en dos niveles (`--escalate`).
- Decodificacion especulativa con cabezas EAGLE-3, que acelera la generacion sin cambiar los tokens producidos.
- Cuatro modos de precision intercambiables segun el compromiso velocidad/fidelidad deseado.
- Diagnostico de plan de ejecucion y tiempos de carga (`doctor --text --load`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Digitalizacion masiva de archivos en servidores sin GPU: el modo `fast` decodifica a 8,5 ms por token y procesa una pagina de revista de 6.544 tokens de imagen en 12,6 s en un Ryzen 9 7950X, lo que permite lotes grandes en hardware convencional.
- Extraccion de texto de facturas y albaranes en entornos de escritorio: el modo `near-exact` produce exactamente los mismos tokens que FP32 en las 118 paginas de OmniDocBench evaluadas, con 21,5 s por pagina de revista.
- Procesamiento por lotes con salida JSONL: la opcion `--list` junto con `--output out.jsonl` y `--progress` permite integrar el OCR en pipelines de ingesta documental con seguimiento de progreso.
- Digitalizacion de prensa historica con figuras: `--prune-patches safe` y `--crop-margins` recortan regiones no textuales, y el pipeline adaptativo ajusta la carga a la topologia de la CPU.
- Despliegue en entornos con requisitos de verificacion de integridad: los digests SHA-256 por tensor y `--verify-model-file` permiten auditar que los pesos no han sido alterados en produccion.
- Ejecucion en equipos ARM (aarch64 con NEON) o x86-64 con AVX2/AVX-512, incluido fallback escalar, para escenarios de borde o portatiles sin acelerador.
- Servicio de OCR de baja latencia en modo `w4`: el fichero de 323 MB se carga en unos 8 ms y la cabeza draft de 14,8 MB en el mismo orden, adecuado para arranques frecuentes o contenedores efimeros.

## Benchmarks y rendimiento

Fidelidad frente al modelo FP32, forzado por profesor sobre sus propias salidas en 55 paginas de calibracion (24.262 tokens):

| Modo | KL media por token | Tokens con eleccion greedy distinta |
|---|---:|---:|
| exact (FP32) | 0 | 0 |
| near-exact | 9e-8 | 1 |
| fast | 2,7e-4 | 63 |

En 118 paginas nuevas de OmniDocBench en ingles (con las figuras que la verdad de referencia omite enmascaradas en la entrada de todos los sistemas), `near-exact` genero exactamente los mismos tokens que FP32 en todas las paginas; `fast` coincidio token a token en 93 paginas y su tasa de error de caracteres fue 0,11 puntos inferior a la de FP32 en el conjunto, sin bucles de repeticion.

Velocidad en Ryzen 9 7950X (16 nucleos, DDR5), Windows 11, flags por defecto, sin cabeza draft:

| Modo | Pagina de revista (6.544 tokens de imagen) | Decodificacion por token |
|---|---:|---:|
| exact (FP32) | 38 s | 29 ms |
| near-exact | 21,5 s | 15 ms |
| fast | 12,6 s | 8,5 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el runner es exclusivamente de CPU.
- Memoria RAM: el fichero FP32 ocupa 1.133 MB, el INT16 806 MB, el INT8 638 MB y el W4 323 MB; a ello se suma la cache KV en la precision del modo y el espacio de trabajo del runner.
- CPU: x86-64 con AVX2 o AVX-512, o aarch64 con NEON; existe fallback escalar. El reparto de hilos entre etapas se ajusta a la topologia, sin recuentos fijos.
- GPU: no se usa ninguna; no se documenta soporte de aceleracion grafica.
- Despliegue: binario Rust `falcon-ocr` compilado con `cargo build --release --locked` (requiere Rust 1.94.0, compilador C/C++, CMake y NASM en x86). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que los ficheros no son checkpoints de `transformers`.
- Latencia: 29 ms/token en `exact`, 15 ms/token en `near-exact` y 8,5 ms/token en `fast` sobre Ryzen 9 7950X; el modo `w4` con cabeza draft se presenta como aun mas rapido, pero la tabla de velocidades con draft head aparece truncada en la informacion disponible.
- Carga del modelo: 10-20 ms por mapeo en memoria, frente a unos 2 s de cuantizacion al arranque del checkpoint FP32 original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision disponible | Licencia | Ejecucion en CPU |
|---|---|---|---|---|---|
| Falcon-OCR v1.5 CPU (esta ficha) | no disponible | no disponible | FP32, INT16, INT8 GPTQ, INT4 QAT | Apache 2.0 | Si, runner Rust nativo |
| tiiuae/Falcon-OCR (base) | no disponible | no disponible | segun checkpoint original | no disponible en esta ficha | No documentado |
| Alternativas OCR de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de modelos alternativos en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Los ficheros no son checkpoints de `transformers`: solo funcionan con el runner `amazingvince/falcon-ocr-cpu`. Intentar cargarlos con `AutoModel` o herramientas estandar fallara.
- El modo `w4` esta marcado como experimental (V5.2, PR #21+) y el pipeline adaptativo como funcionalidad de rama (`feat/adaptive-pipeline`); no deben considerarse estables para produccion sin validacion propia.
- La evaluacion de fidelidad se limita a 55 paginas de calibracion y 118 paginas de OmniDocBench en ingles; no hay datos sobre otros idiomas, alfabetos no latinos, escritura manuscrita ni documentos degradados.
- El modo `fast` difiere de FP32 en 63 de 24.262 tokens en la calibracion; aunque su CER global fue mejor, la coincidencia exacta no esta garantizada y puede afectar a campos criticos (importes, identificadores).
- No se documentan sesgos del modelo base ni tasas de alucinacion; al ser un modelo OCR, el riesgo principal es la invencion o omision de texto en regiones de baja calidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `tiiuae/Falcon-OCR` antes de redistribuir.
- La tabla de velocidad con cabeza draft aparece truncada en la model card; no se pueden citar cifras completas de aceleracion especulativa.
- El rendimiento depende fuertemente de la CPU: las cifras publicadas corresponden a un Ryzen 9 7950X con DDR5 y no son extrapolables a portatiles o servidores con menos ancho de banda de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/BEE-spoke-data/falcon-ocr-v1.5-cpu
- Modelo base: https://huggingface.co/tiiuae/Falcon-OCR
- Runner Rust: https://github.com/amazingvince/falcon-ocr-cpu
- Documentacion de modos: https://github.com/amazingvince/falcon-ocr-cpu/blob/main/docs/MODES.md
- Paper referenciado en tags: arxiv:2603.27365 (no verificado en la informacion disponible)
