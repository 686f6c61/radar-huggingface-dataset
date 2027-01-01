# HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q2

## Resumen

NemoChonk-Flash-422B-A24B-Preview-DT-Q2 es una cuantización comunitaria de tipo Q2 (con selección de vectores de magnitud y pesos MXFP4 heredados) del checkpoint Mistral 5 Flash Preview, publicado en el repositorio HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native. El autor, HCHs, aplica su motor propio de cuantización "doit" sobre los 18.432 FFN enrutados principales, dejando intactos los expertos compartidos, la atención, el router, los pesos comunes MTP y el tokenizador, así como los 512 expertos borrador en su representación MXFP4 original. El resultado ocupa 162,89 GB en tres ficheros DT e incluye un codificador de visión cargado bajo demanda.

El modelo es un Mixture-of-Experts (MoE) de 422B parámetros totales y 24B activos según su nomenclatura, pensado para inferencia local de gran escala con precisión reducida. La cuantización Q2 comprime los pesos principales a 2,369 bits por peso (metadatos incluidos), lo que permite cargar un modelo de más de 400B parámetros en sistemas con 64 GiB de memoria unificada y computación ROCm débil (Radeon 8060S), a cambio de tráfico intensivo de SSD y velocidades de generación muy reducidas (en torno a 1 tok/s en pruebas parciales).

El interés actual es tanto técnico como de ecosistema: muestra una vía concreta para ejecutar modelos MoE muy grandes con cuantización agresiva en hardware consumidor AMD vía HIP, con soporte de FlashAttention en BF16 partido, decodificación especulativa MTP3 y cachés KV configurables en BF16/FP8/FP4. Se trata de un lanzamiento experimental, con licencia de pesos abiertos del ecosistema Mistral 5 y sin fine-tuning adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer con cabezal MTP (multi-token prediction) para decodificación especulativa y codificador de visión separado |
| Parámetros totales | 422B (según nomenclatura; no se detalla el desglose exacto en la información disponible) |
| Parámetros activos | 24B (según nomenclatura) |
| Longitud de contexto | no disponible (se mencionan pruebas con documentos de 1.246 tokens y contexto largo sin cuantificar el máximo) |
| Tipos de cuantización | Q2 con selección de vector de magnitud (W1: IDs de vector de 7 bits; W2: IDs de vector de 3 bits) más escalas E8M0 comprimidas sin pérdida; expertos borrador MTP en MXFP4 original; opciones de caché KV en BF16, FP8 E4M3FN y FP4 E2M1 |
| Idiomas soportados | no disponibles (se citan pruebas en inglés) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other", con LINK LICENSE.md en el repo) |
| Formato de pesos | Ficheros propios `.dt` (flash-core.dt, flash-experts.dt, flash-vision.dt), ejecutables con el motor doit sobre ROCm |

## Arquitectura y entrenamiento

Se trata de un MoE de 422B parámetros totales con 24B activos, según la nomenclatura del repo. La arquitectura incluye 18.432 FFN enrutados principales, además de expertos compartidos, y una rama MTP con 512 expertos borrador que habilitan decodificación especulativa en modo MTP3. La model card indica que la atención, el router, los expertos compartidos, los pesos comunes MTP y el tokenizador permanecen byte a byte idénticos al release Native; el proceso de cuantización únicamente recalcula W1 y W2 de los 18.432 FFN enrutados principales, sin fine-tuning posterior.

La innovación clave de esta variante es el formato Q2 diseñado por el motor doit: cada peso almacena un bit de signo más un selector de vector de magnitud de cuatro elementos, con IDs de vector de 7 bits para W1 y de 3 bits para W2. Las escalas E8M0 originales se comprimen sin pérdida a un flujo de código de dos bits con excepciones, y los pesos enrutados principales quedan en 2,369 bits por peso incluyendo metadatos. La rama de visión se conserva en precisión original como codificador y adaptador nativo, cargado bajo demanda. Los pesos borrador MTP mantienen su representación MXFP4 original.

En cuanto a los datos de entrenamiento del modelo base, la información disponible no incluye composición del dataset, número de tokens ni procesos de RLHF/DPO; se remite al release original de Mistral 5 Flash Preview para esos detalles. Las validaciones publicadas se centran en la fidelidad de la cuantización: todos los registros de expertos pasan comprobación de digest, la secuencia de escape de escalas pasa SHA-256, y el diagnóstico mixto de siguiente token reporta un 86,76 % de acuerdo con el Native y una KL media de 0,10137 nats. Además, las pruebas cortas de generación (cálculo aritmético y prompt de ciudad en inglés, MTP3, en una Radeon 8060S con Windows) devolvieron `4` y `Paris`.

## Capacidades

- Generación de texto en inglés y cálculo aritmético, verificado en pruebas de humo cualitativas.
- Decodificación especulativa mediante MTP3 con 512 expertos borrador MXFP4, con aceleración medida sobre el mismo modelo.
- Inferencia multimodal básica: codificador de visión y adaptador nativos (flash-vision.dt) cargados bajo demanda; la model card advierte que no se ha establecido la paridad de precisión en visión.
- Atención con FlashAttention en BF16 partido a dos términos, FlashDecoding con Split-K, reutilización de prefijos con presupuesto de memoria consciente.
- Cachés KV configurables de forma independiente para la rama principal y la MTP en BF16, FP8 E4M3FN o FP4 E2M1.
- Ejecución mixta GPU/host con reutilización de prefijos, ideal para entornos con memoria unificada o SSD externo.
- Compatibilidad con el motor doit vía ROCm (HIP RTC), con servidor HTTP local (server.py) y API con identificador `doit-flash-q2`.
- No consta soporte específico de tool calling, function calling ni de un modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Inferencia local de un modelo MoE de 422B en estaciones de trabajo AMD con 64 GiB de memoria unificada: el formato Q2 reduce el peso principal a 2,369 bits por peso, permitiendo cargar parcialmente expertos desde SSD y atender peticiones cortas, con la advertencia de tráfico elevado de SSD.
- Evaluación de técnicas de cuantización agresiva (Q2 con vector de magnitud) frente a la versión Native: el repo incluye scripts de verificación (`verify_flash_quant.py`, digests y diagnóstico de acuerdo de siguiente token) útiles para investigadores que midan degradación KL.
- Reutilización de prefijos largos en flujos conversacionales: el runtime conserva snapshots adaptativos de prefijos; en la prueba reportada, un documento de 1.246 tokens redujo el tiempo hasta primer token de 138,34 s a 0,019 s y el tiempo total de 139,85 s a 2,02 s.
- Decodificación especulativa MTP3 para tareas de generación con prompts cortos y repetitivos: las pruebas registran salidas `4` y `Paris` a 1,14 y 1,10 tok/s tras tiempos de primer token de 10,5 y 12,4 s, útiles para pipelines offline sin requisitos de baja latencia.
- Investigación sobre ejecución híbrida GPU/host en ROCm: las kernels WMMA de RDNA 3, prefill agrupado HIP y reutilización de prefijos permiten experimentar con cargas parciales de expertos y distintos niveles de caché KV (BF16/FP8/FP4).
- Integración en un servidor local experimental para pruebas internas de agentes o asistentes sobre un modelo de gran tamaño cuantizado: el motor expone `server.py`, monitorización en `/monitor` y un ID de API (`doit-flash-q2`) apto para pruebas de integración, aunque no se documenta soporte de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las únicas métricas publicadas son diagnósticos internos de la cuantización y de ejecución:

| Métrica | Valor | Contexto |
|---|---|---|
| Acuerdo de siguiente token frente a Native | 86,76 % | Diagnóstico mixto sintético corto |
| KL media frente a Native | 0,10137 nats | Mismo diagnóstico |
| Bits por peso (pesos principales enrutados) | 2,369 bits/weight (con metadatos) | Formato Q2 |
| Tamaño total de los tres ficheros | 162,89 GB | flash-core.dt + flash-experts.dt + flash-vision.dt |
| Velocidad de generación en Radeon 8060S (MTP3, SSD externo, carga parcial) | 1,14 y 1,10 tok/s | Prompts codiciosos, tras 10,515 s y 12,421 s de primer token |
| Latencia de primero y siguientes tokens con prefijo cacheado (prueba parcial Q3, 40+967 registros en GPU) | 0,019 s vs 138,34 s | Documento de 1.246 tokens reutilizado |
| Tiempo total de petición con prefijo cacheado | 2,02 s vs 139,85 s | Misma prueba anterior |

Estas cifras no establecen calidad general, paridad en contexto largo ni precisión de visión, tal como advierte la propia model card.

## Requisitos de hardware

- Tamaño del modelo cuantizado: 162,89 GB repartidos en tres ficheros DT; los pesos enrutados principales ocupan 2,369 bits por peso con metadatos.
- VRAM/unified memory estimada: no se publica un dato cerrado; la model card menciona que la inferencia de texto Flash es experimental y espera "tráfico sustancial de SSD en sistemas de 64 GiB".
- Entorno de ejecución: ROCm con HIP RTC y dependencias del repositorio doit, ejecutando desde el directorio fuente; también hay pruebas reportadas en Windows con Radeon 8060S (APU de 64 GiB de memoria compartida).
- GPUs recomendadas: no se enumeran modelos concretos (A100, H100, RTX 4090) en la información disponible; las mediciones publicadas corresponden a una Radeon 8060S con SSD externo y carga parcial de expertos.
- Cabe en GPU consumidora: sí, en una Radeon 8060S con 64 GiB de memoria unificada y SSD externo, con velocidades muy bajas (≈1 tok/s) y latencias de primer token de 10–140 s según cacheado.
- Opciones de despliegue: motor doit sobre ROCm (`server.py`, `verify_flash_quant.py`, interfaz web en `/` y monitorización en `/monitor`, API con ID `doit-flash-q2`). No se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Optimizaciones de runtime documentadas: tiles WMMA de RDNA 3 para prefill, FlashAttention BF16 partido con Split-K y FlashDecoding, reducción fusionada del indexador BF16, actualizaciones GDP multicanal, reducciones vectorizadas de 16 bytes, prefill HIP agrupado que reutiliza cargas de activación entre cuatro filas y pesos entre hasta ocho rutas, y snapshots de prefijo con presupuesto consciente de memoria. Fallback escalar para lotes pequeños y gfx12.
- Latencia y throughput: en la prueba parcial con 512 expertos borrador y 214 principales en GPU sobre SSD externo: 1,14 y 1,10 tok/s tras 10,515 s y 12,421 s de primer token. Con reutilización de prefijo de 1.246 tokens, la latencia de primero y siguientes tokens cae a 0,019 s con un tiempo total de 2,02 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Flash Preview · DT Q2 v2 (este) | 422B totales / 24B activos | no disponible | 86,76 % acuerdo de siguiente token frente a Native; 1,10–1,14 tok/s en Radeon 8060S parcial | mistral-5-ecosystem-open-weight-license | Hugging Face, repo HCHs (0 descargas, 1 like) |
| HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native (base) | 422B / 24B | no disponible | Referencia "Native" de precisión completa; la cuantización Q2 mide su divergencia frente a él | mistral-5-ecosystem-open-weight-license | Hugging Face, mismo autor |
| HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q3 y Q1 (variantes del mismo motor) | 422B / 24B | no disponible | Q3, Q2 y Q1 superan los seis checks cortos de generación; rendimiento de Q3 en prefill/prefijo medido | mistral-5-ecosystem-open-weight-license | Hugging Face, mismo autor |
| Mistral 5 Flash Preview (original) | 422B / 24B | no disponible | Referencia de Mistral (no se han aportado benchmarks en esta información) | licencia de pesos abiertos del ecosistema Mistral 5 | Hugging Face, mistralai |

Comparativas con modelos de otras familias (por ejemplo, otros MoE de 400B+) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Cuantización con pérdida explícita (Q2): la model card advierte que puede causar salidas erróneas o repetitivas.
- Las métricas de calidad (86,76 % de acuerdo y KL 0,10137 nats) provienen de diagnósticos sintéticos cortos y no establecen calidad general, paridad en contexto largo ni precisión en visión.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), por lo que no es posible compararlo con referencia pública rigurosa.
- Rendimiento muy bajo en la configuración probada (≈1 tok/s) y tiempos de primer token de decenas de segundos cuando la carga es parcial desde SSD; la inferencia de texto se describe como experimental.
- No se ha estrenado ni verificado soporte de tool calling, function calling, agentes multietapa o idiomas distintos del inglés en la información disponible.
- Requiere entorno ROCm con HIP RTC y dependencias del repositorio doit; no hay documentación de despliegue en vLLM, llama.cpp, Ollama o TGI, ni de GPUs NVIDIA comerciales.
- La licencia es "mistral-5-ecosystem-open-weight-license" con fichero LICENSE.md en el repo: las condiciones concretas de uso comercial no están detalladas en la información disponible y deben revisarse antes de producción.
- Uso de memoria unificada (64 GiB) y tráfico intensivo de SSD implican comportamiento dependiente del almacenamiento; las latencias indicadas corresponden a un SSD externo concreto.
- Los expertos borrador MTP siempre usan MXFP4 original, por lo que la precisión del modo especulativo no se degrada por el formato Q2, pero el coste de almacenamiento de la rama MTP queda fijo.
- Tamaño de repo de 162,9 GB y fecha de creación reciente (2026-12-28): ecosistema joven, con una sola descarga registrada en el momento de la consulta; formato `.dt` propietario del motor doit.
- Los pesos vision y core son byte a byte idénticos al Native; cualquier problema de precisión en esos componentes proviene del modelo base, no de la cuantización Q2.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q2
- Ficheros: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q2/tree/main
- Modelo base (Native): https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native
- Checkpoint original de Mistral (referencia citada): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/5941d164b2d55751022d52304750b9878eafac29
- Repositorio del motor doit: https://github.com/hanchangha1127/doit
- Guía de configuración (setup): https://github.com/hanchangha1127/doit/blob/main/agent.md
- Documentación del formato de cuantización: https://github.com/hanchangha1127/doit/blob/main/docs/quant.md
- Benchmarks del motor: https://github.com/hanchangha1127/doit/blob/main/docs/benchmarks.md
- Informe de pruebas Q2 (smoke): https://github.com/hanchangha1127/doit/blob/main/reports/pp-wmma-flash-q2-smoke.json
- Revisión del motor fijada en el repo: https://github.com/hanchangha1127/doit/tree/985795f7a2388fc8b613c02faaa734b3bf23f1fc
- Revisión del motor 0327379: https://github.com/hanchangha1127/doit/tree/0327379edbec85b297fbbe35eb9e3fc15ba3dfc1
