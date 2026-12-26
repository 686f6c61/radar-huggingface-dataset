# karwin7664/VX-Gemma-4-31B-it-Uncensored-VTQ

## Resumen

VX-Gemma-4-31B-it-Uncensored-VTQ es una cuantización GGUF en formato propietario VTQ (VoltaXceed-Dense) del modelo llmfan46/gemma-4-31B-it-uncensored-heretic-v1, una variante "uncensored" de Gemma 4 31B Instruct. Lo publica el usuario karwin7664 dentro del ecosistema CUDAXceed/VoltaXceed, orientado a ejecutar modelos densos y MoE en GPUs NVIDIA antiguas (Volta V100, Turing, Ampere, Ada y Blackwell) con kernels CUDA nativos.

El modelo resuelve un problema muy concreto: servir un modelo de 30.697.345.340 parámetros (aproximadamente 30,7 mil millones) en una única GPU Volta V100 de 16 GB o 24/32 GB, algo imposible con pesos en bf16 (unos 61 GB) o incluso con cuantizaciones estándar de 8 bits. Para ello combina dos artefactos: pesos cuantizados VTQ a ~3,65 bpw (12,05 GiB) o ~4,13 bpw (14,76 GiB) y un drafter de decodificación especulativa DFlash de 5 capas (756 MiB) empaquetado junto al modelo.

Es relevante ahora porque demuestra que un modelo de ~31B puede alcanzar entre 58 y 235 tokens/s en una V100 mediante decodificación especulativa sin pérdida, y porque el repositorio tiene 2.133 descargas en apenas cinco días desde su creación (21 de diciembre de 2026), lo que indica interés activo en despliegues de bajo coste con hardware de generación anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta `voltaxceed-dense`); la ficha del modelo base no detalla la arquitectura interna |
| Parametros totales | 30.697.345.340 (~30,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el autor menciona "32K KV" como ajuste de VRAM en V100 16GB) |
| Tipos de cuantizacion | VTQ_T3P5 (FFN T3P5 + Attention/Head T4, ~3,65 bpw) y VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB) |
| Idiomas soportados | No disponibles oficialmente; el autor verifica generacion coherente en ingles y coreano (EN + KO) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | GGUF (VTQ 1.0, GGUF v3); sin safetensors en este repositorio |
| Tamano del repositorio | 29,6 GB |
| Libreria / runtime | `voltaxceed-dense` (`vxd`), CUDAXceed |
| Decodificacion especulativa | Si, drafter DFlash 5 capas, bloque 16 (`z-lab/gemma-4-31B-it-DFlash`) |
| Modelo base | llmfan46/gemma-4-31B-it-uncensored-heretic-v1 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de ~30,7B parametros derivado de Gemma 4 31B Instruct, sobre el que se ha aplicado un proceso de "uncensoring" (denominado Heretic) en la variante llmfan46, y posteriormente una cuantizacion vectorial/reticular sin calibracion mediante la herramienta VTQ 1.0 del autor. El repositorio no incluye informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo RLHF o DPO; esos detalles corresponderian al modelo base y no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable es doble. Por un lado, la cuantizacion VTQ_T3P5 y VTQ_T4, que reduce los pesos a 3,65 y 4,13 bits por peso respectivamente con una calidad medida en SQNR de 22,3 dB en el caso T4. Por otro, la decodificacion especulativa con un drafter DFlash de 5 capas y bloque 16, que el autor describe como verificacion sin perdida ("lossless") y que multiplica el rendimiento en tareas estructuradas, codigo y JSON. Los pesos se ejecutan con kernels nativos CUDA para las arquitecturas `sm_70` (Volta), `sm_75` (Turing), `sm_80/86` (Ampere), `sm_89` (Ada) y `sm_120a/121a` (Blackwell) a traves de CUDAXceed y sus forks.

## Capacidades

- Generacion de texto en ingles y coreano verificada por el autor; el soporte multilingue completo no esta documentado.
- Razonamiento y generacion de codigo: los benchmarks publicados usan tareas de codigo (`binary_search`), JSON libre y prosa estructurada.
- Salida estructurada: generacion de JSON con altas tasas de aceptacion especulativa (E[tau]=6,54 en el suite "Free JSON").
- Decodificacion especulativa integrada con el drafter DFlash, con verificacion sin perdida.
- Modelo "uncensored": se ha reducido el filtrado de contenido respecto al Gemma 4 IT original (caveat importante, ver limitaciones).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo "thinking" o razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada (aunque los forks CUDAXceed mencionan soporte VLM generico, no se confirma para este checkpoint).

## Casos de uso

- Inferencia economica en V100 de 16 GB: el archivo VTQ_T3P5 (12,05 GiB) cabe en VRAM con el drafter DFlash y 32K de KV cache, permitiendo servir un modelo de ~31B en hardware de 2017 sin offloading a CPU.
- Generacion de codigo asistida en produccion: con decodificacion especulativa se alcanzan ~150 tok/s en tareas de codigo (binary_search) sobre V100, lo que hace viable un asistente de autocompletado o generacion de funciones en un unico servidor.
- Generacion de JSON y salidas estructuradas: el suite "Free JSON" mide 113 tok/s con E[tau]=6,54, adecuado para pipelines de extraccion de datos, clasificacion o rellenado de formularios con salida validable.
- Redaccion y resumen de prosa: el suite "Prose (hash-map)" da 58,5 tok/s y E[tau]=3,36, suficiente para resumenes, reescritura y borradores en aplicaciones internas que toleran latencias de decenas de segundos.
- Experimentacion academica en investigacion sobre decodificacion especulativa: el repositorio incluye tres configuraciones (T3P5, T4 y DFlash T4) con throughput y E[tau] medidos por suite, lo que facilita reproducir y comparar politicas de decodificacion.
- Despliegue en entornos con requisitos de contenido abierto: al ser una variante "uncensored", puede usarse en tareas de red teaming, evaluacion de seguridad, generacion de datos sinteticos adversarios o analisis de textos sensibles donde los filtros del modelo original bloquean respuestas legitimas.
- Investigacion en cuantizacion: los datos de SQNR (22,3 dB en T4) y la comparativa entre T3P5 y T4 permiten estudiar el compromiso entre tamano de pesos y calidad.

## Benchmarks y rendimiento

Datos verificados en hardware real (V100, suite `sparkDash` EN y `sparkDash-KO`, mejor de 3 ejecuciones):

| Configuracion | Suite | Temp | Throughput (tok/s) | E[tau] / Notas |
|---|---|---|---|---|
| V100 · VTQ_T3P5 (auto-regresivo puro) | sparkDash EN Code | 0,0 | 30,52 | 1,00 (baseline) |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Structured (1->200) | 0,0 | 235,60 | E[tau]=13,42, sin perdida |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Code (binary_search) | 0,0 | 149,99 | E[tau]=8,79, sin perdida |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Prose (hash-map) | 0,0 | 58,48 | E[tau]=3,36, sin perdida |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Free JSON | 0,0 | 113,12 | E[tau]=6,54, sin perdida |

La ganancia de DFlash sobre auto-regresivo puro va de ~1,9x (prosa) a ~7,7x (salida estructurada). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,05 GiB para VTQ_T3P5 y 14,76 GiB para VTQ_T4, mas 756 MiB del drafter DFlash (~12,8 GiB total en T3P5 con drafter) y el KV cache. El autor indica que T3P5 + DFlash + 32K KV cabe en una V100 de 16 GB "Full-VRAM".
- GPU recomendadas: V100 de 16 GB o 32 GB (Volta, `sm_70`) es el objetivo nativo; el modelo tambien es compatible con Turing (`sm_75`: T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (`sm_80/86`: A100, RTX 30), Ada (`sm_89`: RTX 40, L40S) y Blackwell (`sm_120a/121a`: RTX 50, RTX PRO 6000, DGX Spark).
- GPU de consumo: si, en RTX 3090 de 24 GB (el autor recomienda T4 "Full-VRAM + DFlash"); en GPUs de 16 GB (RTX 4080, RTX 4070 Ti Super) solo cabe en T3P5 con KV cache reducido; seria necesario verificar el ajuste real.
- Opciones de despliegue: no se listan vLLM, llama.cpp, Ollama ni TGI. El unico runtime documentado es CUDAXceed y sus forks VoltaXceed/TuringXceed/AmpereXceed/AdaXceed/BlackwellXceed-Dense. El tag `endpoints_compatible` del Hub sugiere compatibilidad con endpoints, pero no se detalla la integracion.
- Latencia y throughput: 30,52 tok/s en auto-regresivo puro y 58,48 a 235,60 tok/s con DFlash sobre V100 en la configuracion T3P5, segun la suite.
- Fecha de ultima verificacion de hardware: los propios benchmarks publicados en la model card; no se especifica fecha ni revision del driver CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|
| VX-Gemma-4-31B-it-Uncensored-VTQ (este) | 30,7B | GGUF VTQ T3P5 / T4 (3,65 / 4,13 bpw) | no disponible (~32K KV medido) | Gemma | CUDAXceed / VoltaXceed-Dense |
| llmfan46/gemma-4-31B-it-uncensored-heretic-v1 (modelo base) | ~30,7B | pesos completos (formato no especificado) | no disponible | Gemma | transformers / vLLM / llama.cpp (presumible, no confirmado) |
| z-lab/gemma-4-31B-it-DFlash (drafter) | 5 capas | VTQ_T4 (756 MiB) | n/a | no disponible | CUDAXceed (como especulador) |
| Gemma 4 31B Instruct (modelo original de Google) | 30,7B | BF16, INT8, cuantizaciones GGUF implicitas | no disponible | Gemma | TGI, vLLM, llama.cpp, Ollama (segun documentacion de Google) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada para hacer una comparativa numerica de calidad.

## Limitaciones y advertencias

- Licencia Gemma: existen restricciones y requisitos de atribucion propios; el uso comercial esta permitido con condiciones, pero conviene revisar los terminos de Gemma antes de distribuir.
- "Uncensored": la variante Heretic reduce filtros de seguridad, lo que aumenta el riesgo de generar contenido danino, ofensivo o ilegal. No deberia exponerse directamente a usuarios finales sin moderacion externa.
- Riesgo de alucinacion: no hay evaluacion de fidelidad publicada; al ser una variant "uncensored", el modelo puede ser mas propenso a afirmaciones no sustentadas al no rechazar temas sensibles.
- Cuantizacion agresiva (3,65 bpw): en T3P5 se espera perdida de calidad frente a BF16, aunque el autor solo reporta SQNR del T4 (22,3 dB); el T3P5 no tiene metrica de calidad publicada.
- Contexto: no esta documentado oficialmente; los "32K KV" mencionados son una capacidad de ajuste en V100 16GB, no una longitud de contexto confirmada.
- Idiomas: solo se verifica generacion en ingles y coreano; el soporte en castellano u otros idiomas no esta garantizado.
- Dependencia de runtime propietario: el formato VTQ y los kernels CUDAXceed no son estandar; no se puede cargar en llama.cpp, vLLM u Ollama, lo que limita la portabilidad y ata el despliegue al repositorio del autor.
- Procedencia: autor no verificado, reputacion del modelo base no documentada; se recomienda verificar checksums (`SHA256SUMS.txt`) y auditar el contenido antes de uso en produccion.
- Sin datos de benchmarks academicos ni de comportamiento en tareas de seguridad, lo que impide estimar fiabilidad en aplicaciones criticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Gemma-4-31B-it-Uncensored-VTQ
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed-Dense (fork Volta): https://github.com/wjsghk7664/VoltaXceed-Dense
- VTQ (herramienta de cuantizacion): https://github.com/wjsghk7664/VTQ
- Configuracion GPU y simulador: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X: https://x.com/CudaXceed
- Sponsors del autor: https://github.com/sponsors/wjsghk7664
