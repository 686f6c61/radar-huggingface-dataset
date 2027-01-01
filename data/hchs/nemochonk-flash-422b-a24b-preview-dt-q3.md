# HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q3

## Resumen

NemoChonk Flash 422B-A24B Preview DT Q3 es una cuantización comunitaria del checkpoint Mistral 5 Flash Preview, publicada por el usuario HCHs bajo el identificador `HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q3`. Se trata de un modelo de mezcla de expertos (MoE) de 422.000 millones de parámetros totales con 24.000 millones activos por token, del que solo se recuantizan los pesos W1 y W2 de los 18.432 FFN enrutados principales, sin ningún ajuste fino posterior.

La particularidad de esta variante es su formato de cuantización propietario: cada peso almacena un bit de signo más un selector de vector de magnitudes de cuatro elementos, con identificadores de 8 bits para W1 y de 4 bits para W2, y escalas E8M0 comprimidas sin pérdida. El resultado son 2,619 bits por peso efectivos (incluidos metadatos) y un repositorio de 175,57 GB repartido en tres ficheros: núcleo nativo, expertos cuantizados y codificador de visión.

Es relevante ahora porque permite ejecutar un modelo de escala 422B en hardware de consumo de 64 GiB mediante el motor `doit` sobre ROCm, aunque con el coste de una tasa de generación muy baja (en torno a 1 tok/s en las pruebas publicadas) y con calidad de cuantización verificada únicamente mediante diagnósticos sintéticos, no mediante benchmarks de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con expertos compartidos y enrutamiento, más MTP (multi-token prediction) y codificador de visión |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | No disponible (las pruebas publicadas manejan documentos de 1.246 tokens) |
| Tipos de cuantizacion | Q3 propietaria DT (2,619 bits/peso en expertos principales), MXFP4 en 512 expertos draft, KV cache en BF16, FP8 E4M3FN y FP4 E2M1 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `.dt` (flash-core.dt, flash-experts.dt, flash-vision.dt) |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE con 18.432 FFN principales enrutados más expertos compartidos y una cabeza de predicción multi-token (MTP) con 512 expertos draft. La cuantización Q3 mantiene intactos los bytes del núcleo (atención, enrutamiento, expertos compartidos, pesos comunes de MTP y tokenizador) y del codificador de visión; solo recuantiza W1 y W2 de los expertos principales. W1 usa identificadores vectoriales de 8 bits y W2 de 4 bits, con un bit de signo por peso y escalas E8M0 comprimidas sin pérdida mediante un flujo de códigos de dos bits con excepciones. Los 512 expertos MTP conservan su representación MXFP4 original.

No se realizó ajuste fino durante la cuantización. Los datos de entrenamiento del modelo original no se detallan en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO: no disponible). La innovación técnica destacable de esta variante es el formato de cuantización DT y su motor de inferencia `doit`, con soporte para kernels HIP/RDNA 3 WMMA en prefill, FlashAttention con Split-K FlashDecoding en BF16 partido, decodificación especulativa mediante los expertos draft MTP3 y presupuestos adaptativos de snapshots de prefijo.

## Capacidades

- Generación de texto autoregresiva con decodificación especulativa MTP3 (múltiples tokens por paso).
- Comprensión de visión: incluye codificador de visión y adaptador nativos, cargados bajo demanda desde `flash-vision.dt`.
- Razonamiento y aritmética básica: en pruebas smoke pasó dos prompts codiciosos que devolvieron `4` y `Paris`.
- Soporte multilingüe: no disponible (los idiomas no se especifican en la model card; las pruebas solo cubren inglés).
- Tool calling y function calling: no disponible en la documentación.
- Capacidades de agente y razonamiento multi-paso: no disponible en la documentación.
- Reutilización de prefijos de contexto mediante snapshots de KV con presupuesto adaptativo.

## Casos de uso

- Generación de texto de baja concurrencia en estaciones de trabajo con GPU de 64 GiB: el modelo cabe con cuantización Q3 en sistemas de memoria unificada (por ejemplo, un Windows Radeon 8060S) delegando al SSD las partes no residentes, adecuado para prototipado local de un modelo de 422B.
- Investigación sobre cuantización extrema: el formato DT Q3 a 2,619 bits/peso es un caso de estudio reproducible para medir la degradación de un MoE grande frente a su versión nativa (87,21 % de acuerdo en diagnóstico de siguiente token, KL medio de 0,06791 nats).
- Servicio de chat sobre prefijos repetidos: con presupuesto adaptativo de snapshots, una petición que reutiliza un documento de 1.246 tokens redujo el primer token de 138,34 s a 0,019 s y el tiempo total de 139,85 s a 2,02 s, útil para escenarios de preguntas sobre un mismo documento en múltiples turnos.
- Inferencia de visión cuando la carga de cómputo lo permite: al incluir codificador de visión nativo, puede procesar imágenes en el mismo pipeline que el texto, aunque la precisión de visión no está validada en las pruebas publicadas.
- Validación de pipelines de cuantización: los scripts de verificación (`verify_flash_quant.py --bits 3`, `flash-q3-v2.json`, `flash-q3-v2-smoke.json`) permiten auditar digests y escapes de escalas, útil en equipos de ingeniería que mantienen sus propios artefactos cuantizados.
- Benchmarking de kernels ROCm/HIP: las revisiones del motor `doit` incluyen kernels WMMA, FlashAttention y reducciones vectorizadas, por lo que este artefacto sirve para medir rendimiento de kernels de atención y prefill en RDNA 3.

## Benchmarks y rendimiento

| Metricas | Valor | Fuente |
|---|---|---|
| Acuerdo de siguiente token (diagnóstico mixto, frente a Native) | 87,21 % | flash-quant-quality-v2.json |
| KL media (diagnóstico mixto, frente a Native) | 0,06791 nats | flash-quant-quality-v2.json |
| Pruebas de generación corta | Aprobadas (6 comprobaciones de generación) | flash-q3-v2-smoke.json |
| Velocidad de generación (MTP3, SSD externo, Radeon 8060S) | 1,03 y 0,93 tok/s | reporte pp-wmma-flash-q3-smoke.json |
| Tempo hasta primer token (MTP3, SSD externo) | 13,966 s y 13,736 s | reporte pp-wmma-flash-q3-smoke.json |
| Tiempo hasta primer token con prefijo reutilizado | 0,019 s (frente a 138,34 s con presupuesto fijo de 192 MiB) | benchmarks de prefill y reutilización de prefijo |
| Tiempo total de petición con prefijo reutilizado | 2,02 s (frente a 139,85 s) | benchmarks de prefill y reutilización de prefijo |
| Tiempo hasta primer token con documento nuevo | 138,09 s | benchmarks de prefill y reutilización de prefijo |

No se han publicado resultados de benchmarks de referencia (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las cifras anteriores son diagnósticos sintéticos y tiempos de inferencia, no resultados de evaluación general.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 175,57 GB en disco; las pruebas publicadas sugieren un régimen de residente parcial con 64 GiB de memoria y tráfico intensivo de SSD. En una prueba externa-SSD se mantuvieron 512 expertos draft y 194 expertos principales en GPU; en otra comparación, 40 registros draft y 967 principales.
- GPU recomendadas: entorno ROCm con HIP RTC; las pruebas se ejecutaron en Windows Radeon 8060S (gfx12, memoria unificada) y el motor incluye kernels para RDNA 3 (gfx11). No se documentan resultados con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en sistemas de memoria unificada de 64 GiB (por ejemplo, Radeon 8060S), a costa de tráfico con SSD y tasas de 1 tok/s.
- Opciones de despliegue: motor `doit` (repositorio hanchangha1127/doit) con `server.py`, interfaz de chat y monitor en `127.0.0.1:8080`; el ID de modelo de la API es `doit-flash-q3`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,03 y 0,93 tok/s con MTP3 y SSD externo; primer token de ~13,9 s en ese mismo escenario y de ~138 s para un documento nuevo en un contexto parcialmente residente.
- Caché KV: tanto la principal como la de MTP admiten BF16, FP8 E4M3FN y FP4 E2M1 de forma independiente; ambas se inicializan en BF16. Los pesos draft siempre mantienen MXFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q3 | 422B totales / 24B activos | No disponible | 87,21 % de acuerdo con Native; ~1 tok/s en 64 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face, motor doit + ROCm |
| HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native | 422B totales / 24B activos | No disponible | Referencia sin pérdida (base de la comparación) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | No disponible | Checkpoint original | licencia de la familia Mistral | Hugging Face |
| Variantes DT Q2 / Q1 | 422B totales / 24B activos | No disponible | Superaron 6 comprobaciones de generación en los smoke tests | mistral-5-ecosystem-open-weight-license | Hugging Face (según la model card) |

Nota: los modelos comparados son las distintas variantes de la misma familia y cuantización; no se dispone de datos de benchmarks que permitan compararlos con otros MoE de escala similar.

## Limitaciones y advertencias

- Cuantización con pérdida: la model card advierte explícitamente de que puede producir salidas erróneas o repetitivas; conserva la versión Native para recuperación sin pérdida.
- Validación limitada: los 87,21 % de acuerdo y los 0,06791 nats de KL provienen de diagnósticos sintéticos cortos y no acreditan paridad general, en contexto largo ni precisión de visión.
- Rendimiento muy bajo en el escenario probado: ~1 tok/s y primer token de ~13,9 s con MTP3 y SSD externo; en contexto parcialmente residente el primer token de un documento nuevo fue de 138,09 s.
- Dependencia de entorno poco habitual: requiere ROCm con HIP RTC y las dependencias del repositorio `doit`, ejecutado desde su directorio de fuentes; no hay soporte documentado para CUDA ni para motores estándar.
- Idiomas no especificados: la model card no declara idiomas soportados y las pruebas solo cubren inglés.
- Contexto no especificado: no se documenta la longitud máxima de contexto del modelo original ni de esta variante.
- Licencia restrictiva: `mistral-5-ecosystem-open-weight-license` con campo `license: other`; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado; aplican las advertencias de la model card sobre salidas incorrectas.
- Animación/estado: el artefacto es una preview (`Preview` en el nombre) y solo tiene 1 like y 0 descargas en el momento de la consulta; se actualizó por última vez el 30 de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q3
- Modelo base (Native): https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native
- Checkpoint original de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/5941d164b2d55751022d52304750b9878eafac29
- Motor doit: https://github.com/hanchangha1127/doit
- Guía de configuración: https://github.com/hanchangha1127/doit/blob/main/agent.md
- Formato de cuantización: https://github.com/hanchangha1127/doit/blob/main/docs/quant.md
- Benchmarks y verificación: https://github.com/hanchangha1127/doit/blob/main/docs/benchmarks.md
- Reporte de smoke test Q3: https://github.com/hanchangha1127/doit/blob/main/reports/pp-wmma-flash-q3-smoke.json
- Ficheros del repositorio: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q3/tree/main
