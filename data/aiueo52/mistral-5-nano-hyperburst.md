# aiueo52/Mistral-5-Nano-hyperburst

## Resumen

Mistral-5-Nano-hyperburst es un conjunto de superposiciones (overlays) de pesos para decodificación especulativa y transformer con bucles ("looped transformer") publicado por el usuario aiueo52, pensado para acelerar la inferencia del modelo base Mistral 5 Nano Preview (mistralai/NemoChonk-Nano-95B-A7B-Preview), un modelo Mixture-of-Experts de 95,2B parámetros totales y 6,7B activos.

No es un modelo independiente: es un paquete de 20 ficheros safetensors (247,4 MB) que se aplica sobre el checkpoint base y requiere el motor propietario hyperburst, escrito en C++20 y CUDA 13, optimizado para una única GPU NVIDIA RTX PRO 6000 Blackwell (SM120a, 96 GB de GDDR7). Incluye bancos de adaptadores MTP (multi-token prediction) de rango 256 con fusión EAGLE-3, puentes de bucle en capas intermedias (56..63) y máscaras de sintaxis para preservar el formato de salida.

Su relevancia es acotada pero específica: demuestra una ruta de despliegue de muy baja latencia para un MoE de casi 100B parámetros en una sola GPU de estación de trabajo, con velocidades declaradas de 390-452 tok/s. La disponibilidad es muy limitada: la licencia no es estándar, las dependencias de hardware y compilador son estrictas y el repositorio no tiene descargas publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con capas recurrentes ("looped transformer") en el modelo base; el overlay añade bancos MTP/EAGLE-3 y puentes de bucle |
| Parámetros totales | 95,2B (modelo base); el overlay suma 1,58M parámetros del TinyTaHDecider más adaptadores de bajo rango |
| Parámetros activos | 6,7B (modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP8 (manifiesto "ultimate" MXFP8); "precision normal" como referencia sin pérdidas; no se detallan más formatos |
| Idiomas soportados | No disponibles (los benchmarks mencionan tareas bilingües en inglés y japonés) |
| Licencia | mistral-5-ecosystem-open-weight-license (categoría "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95,2B parámetros con 6,7B activos que incorpora capas con bucle recurrente. Sobre él, este repositorio aplica tres bloques de pesos: (1) `mtp_dual_d8/`, con dos bancos de adaptadores MTP de rango 256 de 8 pasos —uno para el tramo de razonamiento con etiquetas think y otro para la respuesta final—, adaptadores de prefill, sidecars de fusión EAGLE-3 con taps en las capas 17 y 44, deltas de la base MTP no experta, listas cortas de borrador de 65.536 y 32.768 entradas, máscara de sintaxis RedZone-CoW-OT con 4.325 identificadores protegidos y calibración Platt; (2) `hyperloop_mid/`, con un puente residual de rango 256 sobre las subcapas 56..63 para ejecución recurrente conmutada por fase, un TinyTaHDecider de 1,58M parámetros (tasa de disparo en tokens difíciles del ~7,0%) y NoPE-Suffix Marlin con 4 ranuras latentes; y (3) `mx8_candidates.txt`, un manifiesto MXFP8 de 6 bytes.

El entrenamiento de los adaptadores MTP se hizo on-policy: 3.000 pasos con retroalimentación K = 6 sobre 629.269 tokens verificados de razonamiento (etiquetas think) muestreados a T = 0,8 en 500 rollouts. El puente de bucle usa un máximo de 4 pasos con conmutación de fase (T = 4 durante el razonamiento, T = 2 durante la respuesta visible) y lectura LoopCD de 0,25. No se detallan datos de RLHF/DPO del modelo base en la información disponible.

## Capacidades

- Generación de texto y razonamiento de varios pasos, con modo de razonamiento controlado por etiquetas think (transición en dispositivo de 10,8 ms) y `reasoning_effort = "high"` en las evaluaciones.
- Decodificación especulativa con borradores MTP duales (razonamiento y respuesta) y fusión EAGLE-3.
- Ejecución recurrente conmutada por fase mediante el puente hyperloop en capas 56..63.
- Preservación de sintaxis protegida en la salida (4.325 identificadores) para evitar corrupción de formato en tokens de código.
- Evaluación bilingüe en inglés y japonés (16 tareas de razonamiento, 8 por idioma).
- Servidor compatible con la API de OpenAI en loopback (`http://127.0.0.1:8000/v1`).
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso

- Servicio local de razonamiento de alta velocidad: desplegar el modelo base con las superposiciones para obtener ~390-452 tok/s en una sola GPU Blackwell, adecuado para aplicaciones interactivas donde la latencia percibida es crítica.
- Procesamiento de lotes de razonamiento bilingüe inglés-japonés: los benchmarks del autor cubren 16 tareas bilingües, por lo que el perfil está validado para cargas mixtas de ambos idiomas.
- Generación de texto con formato estricto: la máscara RedZone-CoW-OT con 4.325 identificadores protegidos reduce la corrupción de tokens sintácticos, útil en salidas estructuradas o con fragmentos de código.
- Investigación en decodificación especulativa: el repositorio expone bancos MTP y fusiones EAGLE-3 separados por fase, lo que permite estudiar el impacto de cada componente (por ejemplo, con `--sam 0` o la edición `hyperloop`).
- Evaluación de inferencia en una sola GPU de estación de trabajo: el motor hyperburst permite ejecutar un MoE de 95,2B parámetros en 96 GB de VRAM con MXFP8, un escenario de capacidad que normalmente exige varias GPUs.
- Comparativa de políticas de cuantización: alternar entre el perfil `ultimate` (MXFP8 con Macro-SAM) y la referencia "normal" sin pérdidas permite medir la degradación introducida por las superposiciones en tareas propias.
- Reproducción de benchmarks con hashes verificados: los 20 ficheros llevan SHA-256 fijado y se validan en CPU antes de ejecutar, lo que facilita auditorías de reproducibilidad.

## Benchmarks y rendimiento

Datos declarados por el autor en una RTX PRO 6000 Blackwell (96 GB), concurrencia c = 1, evaluación ABBA replicada de 128 peticiones sobre 16 tareas de razonamiento bilingüe (8 inglés, 8 japonés; semillas 42 y 101; T = 0,8, top_p = 0,95, min_p = 0,05, `reasoning_effort = "high"`).

| Perfil | Throughput | Notas |
|---|---|---|
| ultimate (con Macro-SAM) | 452,78 tok/s (CLEAN_QUIET); 423,35 tok/s estimado con pantalla 4K encendida | 0 errores HTTP 500; 0 falsos positivos de Macro-SAM; transición de etiqueta think en 10,8 ms |
| ultimate estricto (`--sam 0`) | 450,63 tok/s (CLEAN_QUIET) | Macro-SAM desactivado |
| hyperloop (T=4 razonamiento / T=2 respuesta, capas 56..63) | 390,90 tok/s (CLEAN_QUIET) | Perfil con conmutación de fases y fusión EAGLE-3 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: el checkpoint base ocupa aproximadamente 63,3 GB en disco; las superposiciones añaden 247,4 MB. El despliegue verificado usa una RTX PRO 6000 Blackwell de 96 GB con MXFP8.
- GPU: exclusivamente NVIDIA RTX PRO 6000 Blackwell (SM120a) según la documentación del motor; no se declaran otras GPU compatibles.
- GPU de consumo: no cabe en GPU de consumo con los perfiles documentados; no hay soporte anunciado para RTX 4090 ni similares.
- Software: Linux x86-64, CUDA 13.0 o superior (nvcc, cuobjdump), compilador C++20 con OpenSSL 3 y cabeceras de JSON/pybind11, Python 3.11-3.13 (validado en 3.12 con mistral-common 2.0.0rc1).
- Despliegue: motor propio hyperburst (C++20/CUDA, sin cuBLAS, 813/813 funciones sin spill) con servidor compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 390-452 tok/s en el hardware verificado; transición de etiqueta think de 10,8 ms en dispositivo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con alternativas de la misma categoría (otros MoE de ~100B parámetros o soluciones de decodificación especulativa como EAGLE-3 estándar), ni datos de benchmarks de calidad del modelo base que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Dependencia de hardware y software muy estricta: un único modelo de GPU (RTX PRO 6000 Blackwell SM120a), CUDA 13.0+ y un motor propietario en C++20; cualquier otro entorno queda fuera de lo soportado.
- No es un modelo autónomo: requiere descargar aparte el checkpoint base (unos 63,3 GB) y compilar el motor hyperburst; los overlays solos no son ejecutables.
- La licencia "mistral-5-ecosystem-open-weight-license" es de tipo "other" y no se detallan sus términos en la información disponible; debe revisarse el fichero LICENSE.md antes de cualquier uso comercial.
- Los benchmarks aportados miden rendimiento (tok/s) y estabilidad (0 errores HTTP 500), no calidad de las respuestas; no hay evidencia publicada de que las superposiciones preserven la calidad del modelo base más allá de la calibración Platt y las métricas de distorsión sintáctica.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay validación comunitaria independiente de los resultados declarados.
- Idiomas y ventana de contexto no documentados; las pruebas solo cubren inglés y japonés.
- Riesgo de alucinación intrínseco al modelo base: no se aportan evaluaciones de veracidad.
- El modo con Macro-SAM puede activar transiciones de razonamiento de forma indebida según la configuración; el autor reporta 0 falsos positivos en su evaluación, pero el perfil estricto (`--sam 0`) existe precisamente como alternativa conservadora.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aiueo52/Mistral-5-Nano-hyperburst
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor hyperburst (repositorio): https://github.com/aiueo52/hyperburst-rtxpro6000/tree/main/mistral5
- Módulo wave40: https://github.com/aiueo52/hyperburst-rtxpro6000/blob/main/mistral5/python/hyperburst_mistral5/wave40.py
- Manifiesto de overlays: https://github.com/aiueo52/hyperburst-rtxpro6000/blob/main/mistral5/python/hyperburst_mistral5/wave40_overlays.json
- Licencia: https://huggingface.co/aiueo52/Mistral-5-Nano-hyperburst/blob/main/LICENSE.md
