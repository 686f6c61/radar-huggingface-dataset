# datayoda/Raon-1-mini-preview-hipfire-MQ4

## Resumen

Raon-1-mini-preview-hipfire-MQ4 es una cuantizacion nativa del motor hipfire del checkpoint KRAFTON/Raon-1-mini-preview, un modelo de lenguaje de tipo mixtura de expertos (MoE) con arquitectura hibrida desarrollado por KRAFTON. El modelo base combina 18 capas de atencion lineal con regla delta (RDA) y 7 capas de atencion latente multi-cabeza (MLA), sumando 25 capas en total, con 28.800 millones de parametros totales y 4.300 millones activos por token. Esta version cuantizada en formato MQ4 ocupa 18,39 GB y esta disenada para ejecutarse en GPUs de consumo de 20 GB, como la AMD RX 7900 XT.

La relevancia de esta ficha radica en que documenta una cuantizacion experimental con mediciones reproducibles y honestas sobre su rendimiento real. El autor reporta explicitamente que el motor hipfire actual ejecuta esta arquitectura entre 163 y 234 veces mas lento en prefill y unas 10 veces mas lento en decodificacion que la rama de llama.cpp de KRAFTON, lo que convierte a esta version en una build de referencia numerica y de formato, no en la opcion recomendada para produccion hoy.

El checkpoint base es una preview que KRAFTON puede modificar antes del lanzamiento final, y la cuantizacion esta pensada para el motor hipfire con soporte para Raon-1-mini (arch_id 18). No es compatible con llama.cpp estandar ni con el formato GGUF que espera la rama parcheada de KRAFTON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 25 capas (18 RDA con regla delta + 7 MLA), 128 expertos con 6+1 activos, 4 flujos residuales mHC, SiTU-GLU |
| Parametros totales | 28.800 millones (28,8B) |
| Parametros activos | 4.300 millones (4,3B) |
| Longitud de contexto | 262.144 tokens entrenados; probado y servido a 65.536 tokens en RX 7900 XT (98.304+ rechaza) |
| Tipos de cuantizacion | MQ4 (MQ4G256 para expertos enrutados a 4,25 bpw, mas clases Q8F16/BF16/F32) |
| Idiomas soportados | Coreano e ingles (segun tags de la model card; no se detalla lista completa) |
| Licencia | Apache 2.0 |
| Formato de pesos | .mq4 (formato nativo del motor hipfire; no compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Raon-1-mini-preview emplea una arquitectura hibrida que combina capas de atencion lineal con regla delta (RDA), que incluyen convolucion corta y estado de decaimiento, con capas de atencion latente multi-cabeza (MLA) con cache paginada. La componente MoE cuenta con 128 expertos y activa 6 mas 1 por token, con activacion SiTU-GLU. Ademas, incorpora 4 flujos residuales mHC (multi-head residual streams). El checkpoint tiene una ventana de entrenamiento de 262.144 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La cuantizacion MQ4 fue verificada modulo a modulo contra el codigo de modelado en fp32 del checkpoint con replay de entradas fijadas, obteniendo correlacion 1.0000 y error RMS relativo menor o igual a 0,01. El tokenizador del motor se implemento como un emulador manual leftmost-first para reproducir la regex del pre-tokenizador del checkpoint (que requiere look-around), verificado byte a byte en renders ChatML en ingles, matematicas y coreano.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno, con soporte de contexto largo (hasta 262K tokens entrenados).
- Capacidades agenticas: los tags del modelo incluyen "agentic", y el motor expone un servidor compatible con la API de OpenAI.
- Soporte de coreano e ingles, con tokenizador verificado en ambos idiomas.
- Razonamiento matematico basico (verificado en el tokenizador con renders de matematicas).
- Ejecucion nativa de la arquitectura hibrida completa en el motor Rust de hipfire, sin capas emuladas.
- Compatibilidad con el protocolo de servidor OpenAI (endpoint `serve`).
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Evaluacion de motores de inferencia alternativos: este archivo sirve para reproducir las mediciones del autor y comparar el rendimiento del motor hipfire frente a llama.cpp en arquitecturas hibridas RDA/MLA, con datos de KL y top-1 medidos contra el oraculo GGUF.
- Investigacion sobre cuantizacion: el formato MQ4 con 4,25 bpw en expertos permite estudiar el impacto de la cuantizacion en modelos MoE con atencion lineal, comparando la divergencia KL (2,06 media) frente a Q4_K_M.
- Despliegue en GPUs AMD de 20 GB: con 17,13 GiB de pesos y unos 1,06 GiB de KV a 32K de contexto, cabe en una RX 7900 XT con ROCm 7.1, util para entornos con hardware AMD y restricciones de VRAM.
- Pruebas de contexto largo en hardware de consumo: permite validar recuperacion de informacion (needle probes) hasta 65.536 tokens, aunque el autor reporta degeneracion en sondas de 2K y 8K y recuperacion correcta en una sonda profunda de 26.962 tokens.
- Desarrollo y depuracion del motor hipfire: el parche incluido (`engine-serve-genstart.patch`) corrige el fallo de generacion en la ruta AR de Raon y sirve como referencia para contribuciones upstream.
- Escenarios de investigacion con presupuesto de latencia no critico: adecuado para experimentos por lotes o validaciones numericas donde el throughput de 4,6 tok/s en decodificacion sea aceptable.
- No recomendado para atencion al cliente, generacion de codigo en produccion ni pipelines de CI/CD con requisitos de latencia, dado el bajo rendimiento medido del motor actual.

## Benchmarks y rendimiento

Rendimiento medido en AMD RX 7900 XT 20 GB (gfx1100), ROCm 7.1, mismo checkpoint en dos motores:

| Motor / build | pp512 | pp2048 | pp8192 | pp16384 | tg128 |
|---|---:|---:|---:|---:|---:|
| llama.cpp (rama KRAFTON, Q4_K_M, `-ngl 99 -fa on`, media de 2) | 2.055 ± 114 | 1.889 ± 14 | 1.477 | 1.141 | 47,4 |
| hipfire MQ4 (este archivo), demonio caliente, n=1 | 12,6 | 10,5 | 6,3 | no ejecutado | 4,6 |

Aceleracion de prefill de llama.cpp frente a hipfire: entre 163x y 234x. En decodificacion, aproximadamente 10x. La causa observada es que la ruta Raon de hipfire procesa el estado recurrente RDA/mHC por token sin kernel de prefill por lotes ni captura de grafo.

Acuerdo con el oraculo GGUF Q4_K_M: KL media 2,0609 y top-1 51,56% sobre 192 posiciones greedy con teacher forcing (gate PASS).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17,13 GiB de pesos; a 32K de contexto se anaden aproximadamente 1,06 GiB de KV (unos 34 KB por token), resultando en unos 18,2 GiB residentes con activaciones.
- GPU probada: AMD RX 7900 XT 20 GB (gfx1100) con ROCm 7.1.
- Cabe en GPUs de consumo de 20 GB; no se documenta su comportamiento en GPUs NVIDIA ni en tarjetas de menor VRAM.
- Contexto maximo servido en la tarjeta de prueba: 65.536 tokens; 98.304 o mas es rechazado.
- Opciones de despliegue: exclusivamente el motor hipfire (`hipfire serve`), con una build parcheada que incluye el arreglo `engine-serve-genstart.patch`. llama.cpp no puede cargar los archivos .mq4.
- Latencia y throughput medidos: prefill de 12,6 tok/s a 512 tokens y 6,3 tok/s a 8.234 tokens; decodificacion de 4,6 tok/s. Un prefill de 16K se estima en unos 45 minutos por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Rendimiento medido |
|---|---|---|---|---|---|
| Raon-1-mini-preview-hipfire-MQ4 (este) | 28,8B totales / 4,3B activos | 262K entrenados; 65.536 probados | Apache 2.0 | .mq4, solo motor hipfire | 12,6 tok/s prefill (512), 4,6 tok/s decode en RX 7900 XT |
| Raon-1-mini-preview Q4_K_M (GGUF oficial) | 28,8B totales / 4,3B activos | 262K entrenados | Apache 2.0 | GGUF, rama llama.cpp de KRAFTON | 2.055 tok/s prefill (512), 47,4 tok/s decode en RX 7900 XT |
| Modelos MoE de tamano similar (por ejemplo, Qwen o MiniMax en hipfire) | no disponible | no disponible | no disponible | no disponible | El autor indica que otras arquitecturas en hipfire corren a velocidad esperada, sin cifras concretas |

La comparativa directa mas relevante es entre el mismo checkpoint en dos motores: el GGUF oficial de llama.cpp es entre 163 y 234 veces mas rapido en prefill y unas 10 veces mas rapido en decodificacion en la misma tarjeta.

## Limitaciones y advertencias

- Rendimiento muy bajo en el motor hipfire actual: 4,6 tok/s de decodificacion y 6-13 tok/s de prefill, con una brecha de hasta 234x frente a llama.cpp. No apto para uso interactivo ni produccion con latencia critica.
- Incompatibilidad de formato: los archivos .mq4 solo cargan en hipfire con soporte Raon-1-mini (arch_id 18); llama.cpp estandar no puede cargarlos.
- Requiere una build parcheada del motor: la version stock v0.4.2.1 falla en cada generacion con el error "stream must begin with gen_start"; el parche se distribuye en el repositorio.
- Checkpoint en preview: KRAFTON puede cambiar la arquitectura antes del lanzamiento final, lo que invalidaria esta cuantizacion.
- Recuperacion de contexto inconsistente: las sondas needle de 2K y 8K no se recuperaron (degeneracion con eco del prompt), aunque una sonda profunda de 26.962 tokens si se recupero. El comportamiento en contexto largo no es fiable.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la divergencia KL de 2,06 frente a Q4_K_M introduce ruido adicional respecto al checkpoint original.
- Idiomas: solo se documentan coreano e ingles; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas descritas desaconsejan su uso en produccion con el motor actual.
- Sesgos conocidos: no documentados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/datayoda/Raon-1-mini-preview-hipfire-MQ4
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini-preview
- Motor hipfire: https://github.com/MunGress/hipfire
- Parche de servidor incluido en el repo: `engine-serve-genstart.patch` (dentro del repositorio de Hugging Face)
- Apoyo al autor: https://buymeacoffee.com/Datayoda
