# HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q3

## Resumen

NemoChonk-Nano-95B-A7B-Preview-DT-Q3 es una cuantizacion comunitaria del checkpoint Mistral 5 Nano Preview en formato nativo DT, publicada por el usuario HCHs. El modelo base es un transformer de mezcla de expertos (MoE) de 95.000 millones de parametros totales y unos 7.000 millones activos por token, del que solo se han recuantizado los pesos W1 y W2 de las 14.336 FFN enrutadas principales; no se realizo ningun ajuste fino adicional sobre el checkpoint original.

El perfil Q3 almacena un bit de signo por peso y un selector de vector de magnitudes de cuatro elementos, con identificadores de vector de 8 bits para W1 y de 4 bits para W2. Las escalas E8M0 originales se comprimen sin perdida en un flujo de codigo de dos bits con excepciones, alcanzando un almacenamiento efectivo de 2,597 bits por peso enrutado (incluyendo escalas) y un peso total de 44,698 GB en el repositorio. El nucleo compartido (expertos compartidos, atencion, enrutamiento, pesos comunes MTP y tokenizador) y el codificador de vision son identicos byte a byte al release nativo.

El modelo se distribuye para ejecutarse exclusivamente con el motor doit sobre entornos ROCm, con soporte de decodificacion especulativa MTP mediante 512 expertos draft conservados en su representacion MXFP4 original. Es relevante para quienes quieren desplegar un MoE de casi 100.000 millones de parametros en GPU de clase consumidor o profesional AMD con requisitos de memoria significativamente reducidos respecto al checkpoint nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 14.336 FFN enrutadas principales y 512 expertos draft MTP |
| Parametros totales | 95B (segun nomenclatura del modelo; 95.000 millones) |
| Parametros activos | 7B (segun nomenclatura del modelo; 7.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3 (2,597 bits por peso enrutado en W1/W2), MXFP4 en expertos draft MTP; KV cache en BF16, FP8 E4M3FN y FP4 E2M1 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | formato propietario DT (nano-core.dt, nano-experts.dt, nano-vision.dt) |

## Arquitectura y entrenamiento

El modelo es un MoE basado en el checkpoint Mistral 5 Nano Preview, con 95.000 millones de parametros totales y 7.000 millones activos, 14.336 FFN enrutadas principales mas expertos compartidos, atencion y enrutamiento. La cuantizacion comunitaria sustituye unicamente los pesos W1 y W2 de las FFN enrutadas por una representacion Q3 guiada por sensibilidad: un bit de signo por peso acompanado de un selector de vector de magnitudes de cuatro elementos, con IDs de 8 bits en W1 y de 4 bits en W2. Las escalas E8M0 originales se comprimen sin perdida a un flujo de codigo de dos bits con excepciones, lo que da 2,597 bits efectivos por peso enrutado. El nucleo (expertos compartidos, atencion, enrutamiento, MTP y tokenizador) y el codificador de vision se mantienen byte a byte identicos al release nativo, y los 512 expertos draft MTP conservan sus bytes MXFP4 originales.

No consta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre etapas de RLHF o DPO del modelo base. La innovacion tecnica diferencial de este release es el formato DT combinado con el motor doit, que incluye decodificacion especulativa MTP, caches KV independientes para el modelo principal y MTP en BF16, FP8 o FP4, kernels WMMA para prefill en RDNA 3 y FlashDecoding con Split-K.

## Capacidades

- Generacion de texto autoregressive con decodificacion especulativa mediante 512 expertos MTP.
- Razonamiento y generacion de codigo como modelo base de proposito general MoE.
- Soporte de vision mediante el codificador y adaptador nativos (nano-vision.dt), cargados a demanda.
- Capacidades de tool calling y agentes: no disponibles de forma documentada en la informacion proporcionada.
- Capacidades multilingues: no disponibles de forma documentada.
- Gestion independiente de caches KV en BF16, FP8 E4M3FN y FP4 E2M1 para modelo principal y draft.
- Ejecucion en servidor HTTP con API (`doit-nano-q3`) y monitor de rendimiento integrados en el motor doit.

## Casos de uso

- Asistencia de codigo en local: el modelo puede servir peticiones de generacion y explicacion de codigo sobre GPU AMD con ROCm, usando el servidor doit con API OpenAI-compatible en `http://127.0.0.1:8080`.
- Razonamiento multi-paso con contexto extenso: los benchmarks del motor reportan documentos de 4.044 tokens procesados con tiempos de primer token en el orden de 5,9 a 12,3 segundos, util para analisis de documentos tecnicos en una sola pasada.
- Atencion tecnica con reutilizacion de prefijo: el motor admite snapshots de prefijo compartidos entre modelo principal y MTP, con ejemplos donde una pregunta que comparte 4.029 tokens con el prompt anterior se resuelve en 0,789 s.
- Despliegue experimental de MoE grande en hardware consume... do: la cuantizacion Q3 reduce el peso a 44,698 GB, lo que permite ejecutar un MoE de 95B totales en GPUs como la Radeon RX 7900 XTX (RDNA 3, soportada por los kernels WMMA) o en un entorno hibrido GPU + RAM host.
- Investigacion en cuantizacion: el repositorio incluye `verify_quant.py` para validar la integridad de las escalas y pesos, util como referencia para reproducir y comparar perfiles Q1, Q2 y Q3 del motor.
- Servicio multimodal ligero: el modulo de vision se carga a demanda, permitiendo atender consultas sobre imagenes sin mantener siempre residente el codificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicamente datos publicados son medidas del motor doit sobre pesos Native y sobre este perfil, orientadas a rendimiento de infraestructura, no a calidad:

| Metrica | Valor |
|---|---|
| Tokens por peso enrutado (Q3, incluyendo escalas) | 2,597 bits |
| Tamano del repositorio | 44,7 GB (44,698 GB declarados) |
| Prefill tok/s con revision 985795f (4.044 tokens) | 681,43 PP tok/s (antes 329,13) |
| Tiempo al primer token con revision 985795f (4.044 tokens) | 5,943 s (antes 12,300 s) |
| Prefill tok/s en referencia Native (4.044 tokens) | 311,14 PP tok/s |
| Tiempo al primer token en referencia Native | 13,02 s |
| Tiempo de pregunta con prefijo compartido (4.029 tokens) | 0,789 s, 2,16 GB solicitados |

## Requisitos de hardware

- Peso total de los ficheros DT: 44,698 GB, por lo que la inferencia requiere al menos ese espacio en GPU, RAM host o almacenamiento combinado.
- El entorno de ejecucion oficial es ROCm con HIP RTC; las medidas del motor se tomaron con una configuracion que usa 13.137 slots en GPU y unos 1.420 slots en RAM host, lo que indica un despliegue hibrido GPU + memoria del sistema.
- GPU recomendadas: AMD con ROCm; los kernels WMMA para prefill estan optimizados para RDNA 3 (gfx11). Los fallbacks escalares se aplican a lotes pequenos y a gfx12.
- No consta una VRAM minima exacta ni rango de GPUs de clase consumidor verificadas en la informacion disponible.
- Opciones de despliegue: exclusivamente el motor doit (servidor HTTP integrado y monitor en el puerto 8080, con ID de API `doit-nano-q3`). No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Throughput de prefill: 681,43 PP tok/s en un documento de 4.044 tokens con la revision 985795f; latencia de primer token 5,943 s. Throughput de decode y latencia por token: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-DT-Q3 | 95B totales / 7B activos | no disponible | Prefill 681,4 tok/s (motor doit, Q3) | mistral-5-ecosystem-open-weight-license | Hugging Face, formato DT, solo motor doit |
| HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native | 95B totales / 7B activos | no disponible | Prefill 311,14 tok/s (motor doit, Native) | mistral-5-ecosystem-open-weight-license | Hugging Face, formato DT, solo motor doit |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | no disponible | Hugging Face, checkpoint original |

Los tres modelos comparten la misma arquitectura base; la diferencia entre el release nativo y el Q3 es unicamente el tamaño y rendimiento de ejecucion bajo el motor doit. No se dispone de modelos comparables de terceros en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q3 no ha sido validada con benchmarks de calidad (perdida de perplexity, evaluaciones de tareas); al no realizarse fine-tuning posterior, los efectos de la cuantizacion sobre la calidad del modelo base son desconocidos.
- El formato DT y el motor doit son propietarios y solo admiten ejecucion en ROCm con HIP RTC; no es posible usar llama.cpp, vLLM, Ollama, TGI ni GPUs NVIDIA/Apple.
- La licencia `mistral-5-ecosystem-open-weight-license` es "other" y contiene restricciones propias; debe revisarse el archivo LICENSE.md antes de cualquier uso comercial.
- La model card no documento la lista de idiomas soportados ni los casos de uso aprobados.
- El modelo puede alucinar como cualquier LLM; no se han publicado evaluaciones de robustez ni de tasas de error.
- La revision del motor 985795f introduce kernels que solo las rutas densas elegibles usan; los lotes pequenos y gfx12 mantienen fallbacks escalares, lo que puede degradar el rendimiento en configuraciones meso o consumer.
- El repositorio registra 0 descargas y 0 likes, con fecha de creacion el 28 de diciembre de 2026, por lo que no existe validacion externa de la comunidad sobre su correcto funcionamiento.
- Esta cuantizacion no inclua verificaciones de seguridad ni filtros de contenido; el operador debe implementarlos en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q3
- Modelo base nativo en Hugging Face: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native
- Checkpoint original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/001e8a39c5a0559a4da5683056bcc5547f0a2a18
- Motor doit (GitHub): https://github.com/hanchangha1127/doit
- Guia de configuracion (agent.md): https://github.com/hanchangha1127/doit/blob/main/agent.md
- Documentacion de sensibilidad y formato (quant.md): https://github.com/hanchangha1127/doit/blob/main/docs/quant.md
- Ficheros del repositorio: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q3/tree/main
- Documentacion de benchmarks del motor: https://github.com/hanchangha1127/doit/blob/main/docs/benchmarks.md#wmma-prefill-and-vectorized-kernels
- Informe comparativo PP WMMA: https://github.com/hanchangha1127/doit/blob/main/reports/pp-wmma-comparison.json
- Informe de smoke test Q3: https://github.com/hanchangha1127/doit/blob/main/reports/pp-wmma-nano-q3-smoke.json
- Mediciones nativas: https://github.com/hanchangha1127/doit/blob/main/reports/pp-runtime-native.json
- Comprobaciones de generacion: https://github.com/hanchangha1127/doit/blob/main/reports/pp-runtime-checks.json
