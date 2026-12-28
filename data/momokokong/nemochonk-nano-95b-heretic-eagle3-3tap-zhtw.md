# momokokong/NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW

## Resumen

NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW es un borrador (drafter) de decodificacion especulativa de tipo EAGLE-3 con 3 taps y HASS, publicado por el usuario momokokong en Hugging Face. No es un modelo de lenguaje completo: se trata de un conjunto de pesos de 210 MB (25 tensores) que acelera la inferencia del modelo base `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic`, a su vez derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo Mixture-of-Experts de aproximadamente 95.000 millones de parametros totales con unos 7.000 millones activos (A7B).

El problema que resuelve es el de la baja tasa de aceptacion de la decodificacion especulativa en dominios concretos: chino tradicional de Taiwan, trazas de razonamiento con etiquetas think, emoji y llamada a herramientas en el formato Mistral v15. El borrador fue ajustado especificamente para esos dominios y, segun la model card, mueve la tasa de aceptacion global del 29,3 % al 32,8 % y reduce la longitud esperada de generacion E[L]@K3 un 24 % en validacion held-out.

Es relevante ahora por dos motivos: primero, porque la decodificacion especulativa se ha convertido en la tecnica estandar para reducir latencia en despliegues de modelos grandes; segundo, porque muestra un flujo de trabajo completo reproducible con hardware homogeneo (dos DGX Spark con GPU GB10, arquitectura sm_121a) en apenas dos horas y media de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador EAGLE-3 con 3 taps (residuales de inicializacion cero) y HASS; el modelo base es un transformer Mixture-of-Experts |
| Parametros totales | 210 MB de pesos en 25 tensores (borrador); el modelo base tiene unos 95.000 millones, dato aproximado por la nomenclatura A7B |
| Parametros activos | no disponible con cifra exacta; el sufijo A7B del base sugiere unos 7.000 millones activos |
| Longitud de contexto | no disponible para el borrador; la configuracion de servicio citada en pruebas usa 2M KV y 262K de longitud maxima de secuencia |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | zh (chino, con enfasis en chino tradicional de Taiwan) y en (ingles) |
| Licencia | mistral-5-ecosystem-open-weight (etiqueta `license: other` con nombre propio) |
| Formato de pesos | safetensors (`eagle3_v7_heretic_zhtw_oc.safetensors`) |

## Arquitectura y entrenamiento

El borrador emplea la arquitectura EAGLE-3 con prediccion multi-tap: extrae caracteristicas de tres capas del modelo base (taps {2, 20, 39}), las proyecta mediante un modulo de fusion y predice los siguientes tokens con una cabeza residual de inicializacion cero combinada con HASS (K=5). Al inicializar en cero los residuales, la perturbacion KL sobre el tronco del modelo base es exactamente 0.0000, de modo que el borrador es un componente desconectable que no degrada la distribucion del modelo principal.

El entrenamiento se ejecuto de extremo a extremo en dos NVIDIA DGX Spark (GB10, sm_121a) conectados por ConnectX-7 RoCE v2 con NCCL DDP, en unos 2 h 25 min repartidos en tres fases. La fase 1 genero datos on-policy durante 70 minutos: 3.200 secuencias de 512 tokens (1,64 millones de tokens en total) con una composicion del 35 % chino tradicional de Taiwan, 20 % ToolCall, 20 % codigo/SQL/JSON, 15 % ingles y 10 % multilingue, combinando muestreo determinista (temperature 0.0) y estocastico (temperature 1.0, min_p 0.005). La fase 2 volco las representaciones del profesor de 3 taps con `spark-cu --dump-teacher-3tap` (taps {2, 20, 39}, top-k 16, 30,4 GB de datos desenterrados) en unos 10,5 minutos. La fase 3 entreno el borrador durante 65,9 minutos con warm-start desde `andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap`, lote 8 por acumulacion 1 en dos nodos (16 secuencias por paso), 3 epocas (573 pasos), tasa de aprendizaje 6e-5, ponderacion 1,5 para la fusion de 3 taps y muestreo programado de 0 a 0,25.

## Capacidades

- Decodificacion especulativa multi-tap (3 taps: capas 2, 20 y 39 del modelo base) con verificacion por el modelo principal.
- Refuerzo especifico del dominio chino tradicional de Taiwan, con mejoras medidas en prosa de baja y alta perplejidad y en generacion con emoji.
- Alineacion con las trazas de razonamiento del modelo base (etiquetas think) y con el formato de llamada a herramientas de Mistral v15 (`[AVAILABLE_TOOLS]`, `[TOOL_CALLS]`, `[ARGS]`).
- Soporte de seleccion de tokens con HASS K=5 y muestreo programado durante el entrenamiento.
- Compatibilidad con el modelo base Heretic y con el precursor Mistral-5-Nano-95B-A7B-Preview.
- Funcionamiento con el motor `spark.cu v7` en modo sin perdida, con vision Pixtral integrada (arreglo de OCR en CJK).

## Casos de uso

- Servicio de chat en chino tradicional de Taiwan con baja latencia: el borrador eleva la tasa de aceptacion en zh-TW del 49,9 % al 68,2 % y reduce E[L]@K3 un 30,5 %, lo que se traduce, en las pruebas del autor, en un aumento del 12,9 % en la puntuacion de prosa zh de baja temperatura.
- Agentes con llamada a herramientas en produccion: con la aceptacion en ToolCall subiendo 28,8 puntos porcentuales (de 22,3 % a 51,1 %) y E[L]@K3 mejorando un 49,6 %, los bucles multi-paso con JSON de argumentos se benefician de forma directa.
- Despliegue de razonamiento largo con etiquetas think: el 69,66 % de las secuencias de entrenamiento contenian trazas de pensamiento, por lo que el borrador mantiene la tasa de aceptacion durante la generacion de cadenas de razonamiento.
- Inferencia concurrente de 4 hilos en un DGX Spark: la prueba `conc_4_zh` reporta 118,31 tokens por segundo agregados frente a 96,44 de la linea base, un 22,7 % mas.
- Generacion de codigo y SQL/JSON: el ajuste eleva E[L]@K3 un 10,2 % en codigo y en JSON/matematicas; los tests de codigo en ingles suben de 76,32 a 80,02.
- Preprocesado multimodal con recuperacion rapida tras vision: la prueba `post_vision_decode` sube de 64,93 a 77,40 tokens por segundo, lo que hace viable un pipeline OCR (Pixtral Vision) seguido de generacion de texto.
- Reproduccion de investigacion sobre especulacion: el repositorio y los scripts del fork permiten replicar el entrenamiento completo en dos DGX Spark en menos de tres horas.

## Benchmarks y rendimiento

Validacion held-out sobre 74.892 anclas, comparando el borrador anterior `blackfrost` con esta version:

| Dominio | a0 (antes -> despues) | E[L]@K3 (antes -> despues) | E[L]@K5 (antes -> despues) | Mejora E[L]@K3 |
|---|---:|---:|---:|---:|
| ToolCall | 22,3 % -> 51,1 % | 1,340 -> 2,005 | 1,382 -> 2,223 | +49,6 % |
| zh-TW | 49,9 % -> 68,2 % | 1,909 -> 2,492 | 2,041 -> 2,934 | +30,5 % |
| Frances/multilingue | 62,4 % -> 71,8 % | 2,217 -> 2,606 | 2,414 -> 3,107 | +17,5 % |
| Ingles | 59,9 % -> 67,9 % | 2,166 -> 2,465 | 2,398 -> 2,889 | +13,8 % |
| Codigo | 62,2 % -> 68,2 % | 2,236 -> 2,465 | 2,501 -> 2,879 | +10,2 % |
| JSON/matematicas | 69,1 % -> 75,2 % | 2,479 -> 2,732 | 2,843 -> 3,290 | +10,2 % |
| Global | 50,2 % -> 65,7 % | 1,952 -> 2,421 | 2,124 -> 2,829 | +24,0 % |

Pruebas A/B en una sola DGX Spark con `spark.cu v7` en modo sin perdida (2M KV, secuencia maxima 262K, 8 slots):

| Test | Run 0 | Run 1 | Run 3 (esta version) | Run 3 vs R1 | Run 3 vs R0 |
|---|---:|---:|---:|---:|---:|
| zh_prose_low_t0 | 67,90 | 69,20 | 76,64 (pico 77,95) | +10,8 % | +12,9 % |
| zh_prose_high_t0 | 60,14 | 62,73 | 65,98 | +5,2 % | +9,7 % |
| openclaw_zh_emoji_t1 | 58,59 | 65,29 | 67,08 (pico 72,26) | +2,7 % | +14,5 % |
| zh_code_t1 | 67,92 | 74,97 | 74,39 (pico 74,89) | -0,8 % | +9,5 % |
| en_code_t0 | 76,32 | 75,38 | 80,02 (pico 80,05) | +6,2 % | +4,8 % |
| ja_fallback_t0 | 66,25 | 65,03 | 62,09 | -4,5 % | -6,3 % |
| conc_4_zh (agregado) | 96,44 | 107,95 | 118,31 tok/s | +9,6 % | +22,7 % |
| post_vision_decode | 64,93 | 72,07 | 77,40 tok/s | +7,4 % | +19,2 % |
| Tech2Wild C1 | 99,4 | 101,4 | 100,7 | -0,7 | +1,3 |
| Aceptacion global (/metrics) | 31,6 % | 29,3 % | 32,8 % | +3,5 pt | +1,2 pt |
| Pixtral Vision OCR | PASS | PASS | 4/4 | mas estable | mas estable |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son de aceptacion especulativa y throughput del propio motor.

## Requisitos de hardware

- VRAM del borrador: 210 MB, mas los datos de estado del decodificador especulativo y el KV cache compartido con el modelo principal; el grueso del consumo corresponde al modelo base de unos 95.000 millones de parametros.
- Hardware de referencia: dos NVIDIA DGX Spark con GPU GB10 (Compute Capability 12.1, sm_121a), unidos por 200G ConnectX-7 RoCE v2.
- GPU compatibles: las etiquetas del modelo apuntan a sm_121a y CUDA 13; no hay informacion de ejecucion en A100, H100 o RTX 4090 con este drafter.
- No cabe en GPU de consumo en su conjunto: el borrador si cabe, pero exige el modelo base y una pila de ejecucion compilada para sm_121a.
- Opciones de despliegue: `spark.cu v7` con `scripts/launch_heretic_v7.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 118,31 tokens por segundo agregados en cuatro hilos concurrentes de chino, 77,40 tokens por segundo tras vision, y 32,8 % de tasa de aceptacion global en un solo DGX Spark con 2M de KV y 8 slots.

## Comparativa con modelos similares

| Modelo | Rol | Tamano | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW | Borrador EAGLE-3 + HASS para zh-TW | 210 MB | Heredado del base (262K por configuracion de servicio) | E[L]@K3 global 2,421; aceptacion 32,8 % | mistral-5-ecosystem-open-weight |
| andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap (`blackfrost`) | Borrador EAGLE-3 base | no disponible | no disponible | E[L]@K3 global 1,952; aceptacion 29,3 % | no disponible |
| Modelo base `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic` | Modelo de lenguaje MoE | ~95.000 M totales, ~7.000 M activos | no disponible | no disponible | no disponible |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | Modelo de lenguaje MoE precursor | ~95.000 M totales | no disponible | no disponible | no disponible |

No se dispone de comparativas con borradores equivalentes de terceros (por ejemplo, EA4 o Medusa sobre el mismo base) en la informacion disponible.

## Limitaciones y advertencias

- El borrador solo funciona emparejado al modelo base indicado y al formato de llamada a herramientas de Mistral v15; con otros modelos o plantillas de prompt la tasa de aceptacion puede desplomarse.
- El regulador de codigo de la propia autora o autor: `spark.cu v7` esta compilado para sm_121a y CUDA 13, por lo que no es portable a GPU de generacion anterior sin recompilacion.
- Regresion en japones: `ja_fallback_t0` cae un 6,3 % frente a la linea base, senal de que el ajuste multilingue no cubre por igual todas las lenguas; la etiqueta de idiomas solo declara zh y en.
- El modelo base contiene el sufijo Heretic, que en el ecosistema suele indicar ablacion de direcciones de rechazo; las salvaguardas del modelo original pueden estar debilitadas, con implicaciones legales y de seguridad en produccion.
- Riesgo de alucinacion: el borrador no cambia la distribucion del modelo base (KL delta 0,0000), de modo que todas las alucinaciones del modelo principal persisten.
- Solo se distribuyen pesos del borrador; no se ofrece el modelo base ni versiones cuantizadas.
- La licencia `mistral-5-ecosystem-open-weight` es de tipo `other` y conviene leer `LICENSE.md` antes de cualquier uso comercial.
- El numero de descargas y likes es 0 en el momento de la consulta: el repositorio es reciente y no ha sido validado por terceros.
- Las cifras de rendimiento provienen del propio autor o autora, en una sola configuracion de hardware, y no han sido replicadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW
- Modelo base principal: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Precursor: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Borrador de partida (EAGLE3-3Tap): https://huggingface.co/andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap
- Binario `spark.cu v7` para DGX Spark: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v7-DGX-Spark
- Fork y scripts de entrenamiento: https://github.com/momokokong/spark.cu
