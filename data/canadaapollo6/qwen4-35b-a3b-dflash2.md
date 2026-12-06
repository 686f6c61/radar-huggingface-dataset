# CanadaApollo6/Qwen4-35B-A3B-Dflash2

## Resumen

Qwen4-35B-A3B-Dflash2 es un modelo borrador (*draft*) de decodificacion especulativa disenado para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B en el motor de servicio SGLang. No es un modelo generativo autonomo: propone tokens en paralelo que el modelo objetivo verifica, reduciendo el numero de pasos de decodificacion necesarios para producir una secuencia. Lo desarrolla el equipo RadixArk y esta publicado como espejo en la cuenta CanadaApollo6.

El borrador emplea la arquitectura `DFlash2DraftModel`, con 5 capas causales de atencion GQA, un tamano oculto de 2.048 y 395.158.784 parametros en BF16 repartidos en 81 tensores. Incorpora un selector de rango 256 con top-k 16 y consume las activaciones de cinco capas auxiliares del objetivo (`[19, 23, 27, 31, 35]`). Su ventana de atencion es deslizante de 2.048 tokens y la anchura de verificacion es de 8 tokens (un ancla mas 7 propuestas).

La relevancia de esta publicacion es practica: mide la longitud de aceptacion (*acceptance length*, AL) alcanzada sobre el objetivo servido en NVFP4, con un valor agrupado de 4,354 a temperatura 1,0 y 4,664 en modo greedy sobre 2.430 llamadas. Es material de infraestructura para quien despliegue Qwen4-35B-A3B en produccion, no un modelo para evaluar por su calidad de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel`, 5 capas causales GQA (borrador de decodificacion especulativa) |
| Parametros totales | 395.158.784 (81 tensores BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 posiciones configuradas (evaluado a 40.960 tokens) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); KV cache del borrador a BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Safetensors (un unico fichero BF16) |

Especificaciones adicionales: tamano oculto 2.048, 16 cabezas de consulta y 2 cabezas KV, ventana deslizante de atencion de 2.048 tokens, anchura de verificacion de 8 tokens, selector de rango 256 con top-k 16, capas auxiliares del objetivo `[19, 23, 27, 31, 35]`, cache KV del borrador de 5.120 bytes por token en BF16.

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa con arquitectura propia `DFlash2DraftModel`: cinco capas transformer causales con atencion de consultas agrupadas (GQA), 16 cabezas de consulta y 2 cabezas KV, sobre un tamano oculto de 2.048. La atencion usa ventana deslizante de 2.048 tokens. El borrador no dispone de embedding, cabeza de salida, tokenizador ni plantilla de chat propios: los hereda del modelo objetivo Qwen4-35B-A3B al servir. Para alinear sus predicciones con el objetivo, consume las activaciones de cinco capas auxiliares (`[19, 23, 27, 31, 35]`) y aplica un selector de rango 256 con top-k 16.

El mecanismo de decodificacion propone 8 tokens por paso (un ancla mas 7 propuestas) que el modelo objetivo verifica en bloque mediante `--speculative-use-block-verification`. La cache KV del borrador ocupa 5.120 bytes por token en BF16. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esa informacion no esta disponible. Las evaluaciones publicadas se realizaron con el objetivo servido en NVFP4 (`RadixArk/Qwen4-35B-A3B-NVFP4`), TP1 sobre GB300, contexto de servicio de 40.960 tokens y concurrencia 64.

## Capacidades

- Aceleracion de decodificacion: propone tokens en paralelo para verificacion por Qwen4-35B-A3B, reduciendo pasos de decodificacion.
- Verificacion en bloque de 8 tokens por paso (ancla mas 7 propuestas).
- Integracion con SGLang mediante el algoritmo especulativo DFLASH.
- Aprovechamiento de activaciones de capas auxiliares del objetivo para alinear predicciones.
- Selector de rango 256 con top-k 16 para filtrar propuestas.
- No genera texto de forma autonoma: requiere el modelo objetivo para embedding, cabeza de salida, tokenizador y plantilla de chat.
- No dispone de tool calling, capacidades de agente, vision ni audio por si mismo.
- Capacidades multilingues: no disponibles (dependen del modelo objetivo).

## Casos de uso

- Despliegue de Qwen4-35B-A3B con baja latencia: incorporar el borrador como modelo especulativo en SGLang reduce el numero de pasos de decodificacion, con una longitud de aceptacion agrupada de 4,354 a temperatura 1,0.
- Servicio de codigo asistido: sobre HumanEval y MBPP el borrador alcanza AL de 4,519 y 4,521 a temperatura 1,0, adecuado para autocompletado y generacion de codigo en IDE con objetivo Qwen4.
- Razonamiento matematico en produccion: en GSM8K y MATH-500 registra AL de 5,535 y 5,017, lo que lo hace util en pipelines de resolucion de problemas donde el coste por token es critico.
- Chat multi-turno: en MT-Bench obtiene AL de 2,785 a temperatura 1,0, por lo que aporta una aceleracion mas moderada en dialogos conversacionales.
- Evaluacion comparativa de estrategias de decodificacion especulativa: sirve como referencia reproducible con el arnes `benchmark` de SpecForge para medir AL en distintos datasets.
- Investigacion en decodificacion especulativa: su configuracion (selector top-k 16, 5 capas, ventana 2.048) permite estudiar el equilibrio entre coste del borrador y tasa de aceptacion.
- Integracion en infraestructura de serving existente: se despliega junto al objetivo NVFP4 en SGLang con `--speculative-algorithm DFLASH`, sin modificar el resto del stack.

## Benchmarks y rendimiento

Longitud de aceptacion (AL = tokens de salida divididos entre pasos de verificacion) medida con thinking activado y plantilla de chat por defecto, TP1 en GB300, objetivo NVFP4, contexto de servicio de 40.960 tokens y concurrencia 64:

| Dataset | Llamadas | AL, T=1.0 | AL, greedy |
|---|---:|---:|---:|
| GSM8K | 1.319 | 5,535 | 5,800 |
| MATH-500 | 500 | 5,017 | 5,385 |
| AIME 2026 | 30 | 3,982 | 4,329 |
| HumanEval | 164 | 4,519 | 4,933 |
| MBPP | 257 | 4,521 | 4,817 |
| MT-Bench | 160 turnos (80 conversaciones) | 2,785 | 3,008 |
| Agrupado (6 datasets) | 2.430 | 4,354 | 4,664 |

En 80 prompts de codigo de SPEED-Bench (temperatura 1,0, top_p 0,95, limite de salida de 4.096 tokens, concurrencia 64), la AL media fue de 3,91 sobre 5 ejecuciones, con rango de 3,88 a 3,94. La propia model card advierte que la longitud de aceptacion mide el comportamiento de decodificacion, no la calidad de las respuestas ni el throughput. Las evaluaciones no establecen la calidad de aceptacion a la longitud de contexto maxima configurada.

## Requisitos de hardware

- VRAM del borrador: con 395.158.784 parametros en BF16, el checkpoint ocupa aproximadamente 0,8 GB; a esto se suma la cache KV del borrador (5.120 bytes por token en BF16).
- VRAM del objetivo: el modelo objetivo Qwen4-35B-A3B servido en NVFP4 requiere su propio presupuesto de memoria, muy superior al del borrador.
- GPU recomendadas: la evaluacion se realizo en GB300 con TP1; el objetivo NVFP4 sugiere despliegues en hardware Blackwell. GPU alternativas: no disponibles.
- GPU de consumo: el borrador por si solo cabería en GPU de consumo, pero no es funcional sin el objetivo, que condiciona el requisito real.
- Opciones de despliegue: SGLang con `--speculative-algorithm DFLASH` y `--speculative-dflash-block-size 8`. Requiere una build de SGLang que capture los taps de Qwen4 DFlash (`radixark/sglang-day0-qwen4` en `e5465283`).
- Configuracion de servicio de referencia: `--tp-size 1`, `--mem-fraction-static 0.6`, `--disable-radix-cache`, `--max-running-requests 64`, `--context-length 40960`, `--random-seed 42`, `--speculative-draft-kv-cache-dtype bf16`, `--speculative-use-block-verification`.
- Latencia y throughput: no disponibles de forma directa; solo se publica la longitud de aceptacion.

## Comparativa con modelos similares

No se dispone de datos de otros borradores de decodificacion especulativa para Qwen4-35B-A3B en la informacion proporcionada. Comparativa con alternativas: no disponible.

| Modelo | Parametros | Contexto | AL agrupada | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-Dflash2 | 395.158.784 | 1.048.576 configurado (evaluado a 40.960) | 4,354 (T=1,0) / 4,664 (greedy) | no disponible | Hugging Face |
| Alternativas de borrador para Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Qwen4-35B-A3B no puede generar texto, ya que carece de embedding, cabeza de salida, tokenizador y plantilla de chat.
- Las metricas publicadas miden longitud de aceptacion, no calidad de respuesta ni throughput; no deben interpretarse como rendimiento del modelo objetivo.
- Las evaluaciones se limitan a un contexto de servicio de 40.960 tokens; no se establece la calidad de aceptacion a la longitud maxima configurada de 1.048.576.
- El borrador debe servirse con cache KV en BF16: con la cache KV FP4 por defecto del objetivo falla durante la captura de CUDA graph.
- Requiere una build especifica de SGLang que capture los taps de Qwen4 DFlash; versiones estandar pueden no funcionar.
- La licencia no esta disponible, lo que impide confirmar condiciones de uso comercial.
- Los idiomas soportados no estan disponibles; dependen del modelo objetivo.
- Riesgo de sesgos y alucinacion: no evaluado en la informacion disponible para el borrador; hereda los del objetivo.
- Repositorio espejo con 0 descargas y 0 likes: no hay evidencia de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CanadaApollo6/Qwen4-35B-A3B-Dflash2
- Repositorio original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo en NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SGLang: https://github.com/sgl-project/sglang
- Build de SGLang con soporte Qwen4 DFlash: https://github.com/radixark/sglang-day0-qwen4
- SpecForge (arnes de evaluacion): https://github.com/sgl-project/SpecForge
- Dataset AIME 2026: https://huggingface.co/datasets/math-ai/aime26
