# Betelgeuse-AI/Inkling-2-Mini-MLA

## Resumen

Inkling-2-Mini MLA es un artefacto de compresión de caché KV para el modelo `thinkingmachines/Inkling-2-Mini`, publicado por Betelgeuse-AI bajo licencia Apache-2.0. No se trata de un modelo de lenguaje completo, sino de una base de proyección latente validada (fichero `lat2_r512.bin`) que habilita un perfil MLA mixto de 262.144 tokens sobre el motor propietario Betelgeuse v0.9.0. La base se obtiene mediante un ajuste SVD/PCA sensible a activaciones sobre las covarianzas de calibración del modelo objetivo.

El paquete incluye un único fichero de pesos de 67.174.448 bytes (formato propietario `INK2LAT2`) más un JSON de auditoría con el error de reconstrucción por rango y slot. Permite activar una caché KV latente de rango 512 almacenada en FP8 (E4M3) con escalas FP16 por grupo de 64, combinada con decodificación dispersa jerárquica CISA. El objetivo declarado es reducir la huella de memoria del contexto largo en GPUs de consumo.

Es relevante porque demuestra una vía práctica para llevar contextos de 262K a una RTX 3060 de 12 GiB, aunque el propio autor reconoce que el perfil mixto es experimental y rinde por debajo del objetivo de rendimiento (25,6 tok/s frente a 45-50 tok/s). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Base de proyección latente MLA (SVD/PCA) para el transformer `inkling2_loop` del modelo objetivo; no es un modelo autónomo |
| Parametros totales | No aplica al artefacto; el modelo base Inkling-2-Mini tiene hidden_size 2304, 24 capas, vocab 201024 y expertos NVFP4 |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (perfil mixto validado) |
| Tipos de cuantizacion | Caché latente: f32, bf16, fp8 (E4M3), i8, i4; caché KV nativa: q8_0 (claves) y q4_0 (valores) en la medición publicada |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | `INK2LAT2` binario little-endian (FP32 en disco); el modelo base no se distribuye en este repo |

## Arquitectura y entrenamiento

El artefacto contiene una base de proyección latente por visita con la siguiente estructura binaria: `uint64 magic` ("INK2LAT2"), `int32 nv` = 8 visitas, `int32 dim` = 2048, `int32 ranks[8]` = 512 para las ocho visitas, y por cada visita `float32 mu[2048]`, `float32 P[rank*2048]` y `float32 R[2048*rank]`. Los rangos deben ser múltiplos de 64 en el intervalo [64, 1024]. La base se ajusta mediante SVD/PCA sensible a activaciones sobre las covarianzas de calibración del modelo `thinkingmachines/Inkling-2-Mini`, y es específica de la revisión fijada del modelo objetivo.

En tiempo de ejecución la caché latente se almacena en FP8 (E4M3) con escalas FP16 por grupo de 64 cuando se activa `INK2_LATENT_FMT=fp8`. La decodificación dispersa CISA admite cinco modos (0 denso, 1 por cabeza, 2 todo el historial, 3 masa exacta, 4 jerárquico) con top-k configurable de 1 a 64 (por defecto 32), ventana de 1024 tokens redondeada a 64 y máscara hexadecimal. Los slots de visita global son 5, 11, 17, 23, 29, 35, 41 y 47; la máscara `3f` habilita las seis primeras visitas latentes (5, 11, 17, 29, 35, 41) y deja los slots 47 y 23 en modo denso nativo.

## Capacidades

- Compresión de caché KV para contexto largo: reduce la huella global a aproximadamente 1,57 GiB (1.686.110.208 bytes) en el perfil mixto de seis visitas latentes más dos nativas a 262K.
- Selección granular de visitas latentes mediante `INK2_LATENT_MASK` (hex 00-ff) y overrides por visita con `INK2_LATENT_FORMATS`.
- Cuantización configurable de la caché latente en cinco formatos (f32, bf16, fp8, i8, i4), con payload de rango 512 para las ocho visitas de 1056 MiB en FP8, 576 MiB en INT4, 2048 MiB en BF16 y 4096 MiB en FP32.
- Decodificación dispersa CISA con cinco estrategias y parámetros ajustables (top-k, ventana, máscara, ordenación de listas cortas, reutilización de logits).
- Modo de decodificación `tiled` (validado) o `legacy`.
- No incluye capacidades generativas propias: hereda las del modelo base Inkling-2-Mini, que no se documentan en esta model card.
- No se documentan tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Inferencia de contexto largo en GPU de consumo: con una RTX 3060 de 12 GiB y el perfil mixto de 262K, se puede mantener una conversación o documento completo en memoria sin recurrir a offloading, a costa de un throughput de 25,6 tok/s.
- Recuperación de información en ventanas muy largas: la prueba publicada recupera 5 de 5 elementos clave (ALPHA_RELAY_KEY, BETA_PORT_NUMBER, GAMMA_SHARD_TOKEN, DELTA_CHECKSUM_ID, EPSILON_ZONE_TAG) dentro de 262.144 tokens, lo que sirve para evaluar tareas de needle-in-a-haystack.
- Servicio de chat con documentos extensos: el prefill medido de aproximadamente 182 tok/s (262.016 tokens en 1,44 s) permite procesar un corpus grande antes de generar respuestas cortas.
- Optimización de memoria en despliegues multi-sesión: al reducir la caché KV global a 1,57 GiB, se libera VRAM para aumentar el número de sesiones concurrentes o el tamaño del lote.
- Investigación sobre compresión de caché KV: la base y el JSON de auditoría permiten reproducir el error de reconstrucción por rango y comparar estrategias de proyección latente frente a caché densa.
- Ajuste de compromiso calidad/memoria: los formatos i4 e i8 permiten reducir el payload de 1056 MiB a 576 MiB o mantener precisión superior en BF16, según la tolerancia al error de reconstrucción.
- Evaluación de decodificación dispersa: los modos CISA 0-4 y los parámetros top-k y ventana permiten medir el impacto en recuperación y latencia antes de fijar una configuración de producción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Throughput comprometido | 25,6 tok/s (captura 26,08; replay 27,6-28,2) |
| Objetivo de throughput | 45-50 tok/s (no alcanzado) |
| Prefill | ~182 tok/s (262.016 tokens en 1,44 s) |
| Recuperación | 5/5 elementos |
| KV global (perfil mixto) | ~1,57 GiB (1.686.110.208 bytes) |
| Payload rango 512, ocho visitas, FP8 | 1056 MiB |
| Payload rango 512, ocho visitas, INT4 | 576 MiB |
| Payload rango 512, ocho visitas, BF16 | 2048 MiB |
| Payload rango 512, ocho visitas, FP32 | 4096 MiB |
| Payload global mixto (6 latentes + 2 nativas) | 1608 MiB |

Errores de reconstrucción publicados en `basis-audit.json` (rango 512, calibración `test_cal.cov` de 512 tokens):

| Slot | Rank | k_nrmse | v_nrmse | query_score_rmse |
|---|---|---|---|---|
| 47 | 512 | 0,2956 | 0,4181 | 0,3775 |
| 23 | 512 | 0,3544 | 0,6543 | 0,4893 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el perfil mixto de 262K consume aproximadamente 1,57 GiB de caché KV global; el payload de la base latente es de 67.174.448 bytes en disco.
- GPU validadas: RTX 3060 de 12 GiB (SM86, CUDA 13.3). El motor nativo requiere Linux y CUDA con capacidad de cómputo SM86.
- GPU recomendadas: no disponible; la model card solo documenta la RTX 3060.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GiB según la medición publicada; no se documentan otras consumer.
- Opciones de despliegue: motor nativo `bel-server` (Betelgeuse v0.9.0) con variables de entorno `INK2_*`; no está incluido en los paquetes GGUF de Windows ni se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 25,6 tok/s comprometidos y ~182 tok/s de prefill en RTX 3060 con `-ctk q8_0 -ctv q4_0`, CISA=4, top-k 32 y ventana 1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini MLA (este artefacto) | No aplica; base latente para Inkling-2-Mini | 262.144 | 25,6 tok/s en RTX 3060; recuperación 5/5 | Apache-2.0 | Hugging Face, 0 descargas |
| thinkingmachines/Inkling-2-Mini (modelo base) | No disponible (hidden_size 2304, 24 capas, expertos NVFP4) | No disponible en la información | No disponible | Apache-2.0 (según la model card) | Hugging Face |
| Alternativas de compresión de caché KV | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Específico del modelo: la base solo es válida para la revisión fijada de `thinkingmachines/Inkling-2-Mini`; cualquier otra revisión requiere un reajuste.
- Perfil experimental: el perfil mixto de 262K con rango 512 en FP8 rinde por debajo del objetivo (25,6 tok/s frente a 45-50 tok/s).
- Plataforma restringida: solo motor nativo en Linux con CUDA SM86; no está en los paquetes GGUF de Windows.
- Sin datos propios: no incluye cachés KV pobladas, trayectorias de calibración ni datos privados.
- Errores de reconstrucción no triviales: los NRMSE de claves y valores por slot llegan a 0,6543 en valores, lo que puede degradar la calidad en contextos largos.
- Idioma: solo inglés declarado.
- Licencia: Apache-2.0 permite uso comercial, pero la base depende de un modelo objetivo cuya licencia y términos deben verificarse por separado.
- Sin benchmarks estándar publicados: no hay datos de MMLU, HumanEval ni GSM8K para evaluar la calidad del modelo base con esta compresión.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; heredados del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Betelgeuse-AI/Inkling-2-Mini-MLA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
