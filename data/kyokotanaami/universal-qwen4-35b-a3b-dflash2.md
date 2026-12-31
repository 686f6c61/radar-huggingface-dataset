# KyokoTanaami/Universal-Qwen4-35B-A3B-DFlash2

## Resumen

Universal-Qwen4-35B-A3B-DFlash2 es un modelo borrador (drafter) de decodificación especulativa para el modelo base Qwen4-35B-A3B, publicado por el usuario KyokoTanaami en Hugging Face. No es un LLM generativo de uso general, sino un componente auxiliar que propone tokens candidatos que el modelo objetivo verifica, reduciendo la latencia de inferencia sin alterar la distribución de salida del modelo objetivo.

El modelo se obtiene mediante un ajuste fino (finetune) sobre dari-ai/Qwen4-35B-A3B-DFlash2-Agent, entrenado según la model card en 43 minutos sobre una única GPU H100 con un coste declarado de 2,89 dólares. El repositorio ocupa 2,4 GB y los metadatos del Hub registran 395.158.784 parámetros en los pesos, sin que se especifique el número de parámetros activos ni la naturaleza MoE del borrador.

Su relevancia actual radica en que la decodificación especulativa se ha convertido en una técnica estándar para acelerar la inferencia de modelos grandes en vLLM y SGLang, y este checkpoint declara mejoras medibles de longitud aceptada frente al borrador de referencia en 6 de 6 dominios evaluados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer para decodificación especulativa (drafter) con selector de candidatos de rango 256; arquitectura interna detallada no disponible |
| Parámetros totales | 395.158.784 (según metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (la receta de entrenamiento emplea ventanas de 4.096 tokens con hasta 2.047 tokens de contexto previo) |
| Tipos de cuantización | BF16 (checkpoint guardado); simulación de Q4_0 en bloques de 32 pesos durante el entrenamiento; tensor congelado fc.weight en Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors y variants/stage2_dreal_bf16.safetensors) |

## Arquitectura y entrenamiento

El modelo actúa como borrador de decodificación especulativa: propone hasta 7 tokens candidatos (configuración T8) o 3 (T4) que el modelo objetivo, Qwen4-35B-A3B, valida en una sola pasada. La model card describe un selector de rango 256 que puntúa 16 candidatos bajo una política estricta, sin insertar en la lista objetivos ausentes del shortlist. No se detalla la arquitectura interna del backbone del borrador.

El entrenamiento se divide en dos etapas. La etapa 1 parte del checkpoint dari-ai/Qwen4-35B-A3B-DFlash2-Agent y aprende de predicciones cacheadas del profesor: un programa lineal entero mixto (MILP) selecciona 5.406 filas con 3.988.832 tokens activos de respuesta, con una composición medida de 22,1 % prosa, 19,8 % chat, 18,0 % matemáticas, 16,1 % código, 12,0 % agentes y 12,0 % investigación, donde el 41,2 % de los tokens corresponde a modo de razonamiento. Se aplican 2.703 actualizaciones con annealing de beta de 0 a 1, una pérdida de variación total, ponderación D-PAL de posiciones con suelo de suavizado de 0,30, regularización L2-SP contra el checkpoint inicial, EMA con decaimiento 0,995 y cuantización falsa Q4_0 en el tramo final. La etapa 2 (D-REAL) ejecuta 312 actualizaciones en línea sobre 1.450 filas, muestreando propuestas del borrador de etapa 1 y puntuándolas con el profesor FP8 en vivo.

La model card documenta verificaciones técnicas adicionales: control de relleno FP8 sin fugas hacia atrás en los lotes probados (cambio máximo 0,000000 en características, estados ocultos y logits de tokens reales), carga del profesor FP8 de unos 60 GB reducida de ~30 minutos a 20 segundos desde NVMe local, y uso de FlexAttention con respaldo a SDPA cuando PyTorch no despacha el kernel.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa sobre Qwen4-35B-A3B.
- Selección y puntuación de candidatos mediante un selector de rango 256 sobre listas de 16 candidatos.
- Evaluación en seis dominios: agentes, chat, matemáticas, código, investigación y prosa.
- Soporte para dos configuraciones de propuesta: T8 (7 propuestas) y T4 (3 propuestas).
- Compatibilidad declarada con vLLM y SGLang.
- Variante opcional de etapa 2 (D-REAL) que prioriza dominios concretos como investigación.
- No es un modelo de chat ni de generación autónoma: no se declaran capacidades de tool calling, visión, audio ni multilingüismo propias.

## Casos de uso

- Aceleración de inferencia en producción con vLLM: integrar el borrador en el motor de decodificación especulativa para reducir la latencia por token del modelo objetivo Qwen4-35B-A3B, manteniendo la distribución exacta del modelo verificado.
- Despliegue con SGLang: la model card declara compatibilidad con SGLang, lo que permite usar el checkpoint como drafter en servidores de inferencia de alto rendimiento.
- Aplicaciones de agentes multi-paso: el borrador se entrenó con un 12,0 % de tokens de dominio de agentes y reporta 4,4410 de longitud aceptada esperada en el dominio de agentes a T8 frente a 3,6404 del borrador de referencia, lo que reduce la latencia acumulada en bucles de herramientas.
- Servicios de chat de baja latencia: el dominio de chat representa el 19,8 % de los tokens de entrenamiento, por lo que el checkpoint es adecuado para despliegues conversacionales que exigen tiempos de primer y de siguiente token bajos.
- Evaluación comparativa de borradores: el repositorio incluye datos y scripts de evaluación sobre 64 filas held-out, útiles para reproducir la comparación entre Dari, etapa 1 y etapa 2 antes de adoptar un drafter propio.
- Investigación en decodificación especulativa: la receta documentada (MILP de balanceo, TVP, D-PAL, D-REAL, L2-SP, EMA y cuantización falsa) sirve como base reproducible para experimentar con presupuestos de entrenamiento muy reducidos (43 minutos en una H100).

## Benchmarks y rendimiento

La model card facilita una tabla de evaluación en vivo contra el profesor FP8 sobre 64 filas held-out, midiendo la longitud aceptada esperada (EAL, expected accepted draft prefix length) a T8 (7 propuestas) y T4 (3 propuestas):

| Dominio | T | Filas | Dari T8 | Stage 1 T8 | Stage 2 T8 | Dari T4 | Stage 1 T4 | Stage 2 T4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Overall | 1 | 64 | 2,7995 | 3,0900 | 3,0878 | 1,6367 | 1,7694 | 1,7897 |
| Agents | 1 | 11 | 3,6404 | 4,4410 | 4,3986 | 1,9230 | 2,3164 | 2,3323 |

El resto de filas por dominio (chat, código, matemáticas, investigación, prosa) no están completas en la información disponible. La model card declara además que la etapa 1 supera a dari-ai/Qwen4-35B-A3B-DFlash2-Agent en 6 de 6 dominios a T=1,0 (+10,4 % EAL_T8) y +12,4 % a T=0 greedy, y que la etapa 2 lidera en investigación (+13,1 % frente a Dari) y en EAL_T4 global (+9,3 %).

## Requisitos de hardware

- El repositorio ocupa 2,4 GB, por lo que en BF16 la inferencia del borrador cabe con holgura en cualquier GPU con 8 GB o más de VRAM (RTX 3070, RTX 4060 Ti, RTX 4070 en adelante).
- En cuantización Q4_0, el borrador ocuparía previsiblemente menos de 300 MB a partir de los 395 millones de parámetros, aunque no se publica un artefacto GGUF ni Q4_0 listo para usar.
- Para el entrenamiento descrito se requiere una H100 con acceso a unos 60 GB de pesos del profesor FP8 volcados en NVMe local; la model card cifra la operación en 43 minutos y 2,89 dólares con 3,61 créditos Qualia.
- El modelo objetivo Qwen4-35B-A3B es el que determina los requisitos reales de despliegue (se declara un profesor en FP8 de aproximadamente 60 GB), no el borrador.
- Opciones de despliegue declaradas: vLLM y SGLang.
- No se publican medidas de latencia ni de throughput del borrador de forma aislada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (EAL_T8, Overall, T=1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Universal-Qwen4-35B-A3B-DFlash2 (Stage 1) | 395.158.784 | No disponible | 3,0900 | Apache 2.0 | Hugging Face, 336 descargas |
| Universal-Qwen4-35B-A3B-DFlash2 (Stage 2) | 395.158.784 | No disponible | 3,0878 | Apache 2.0 | Variante en variants/ |
| dari-ai/Qwen4-35B-A3B-DFlash2-Agent | No disponible | No disponible | 2,7995 | No disponible | Hugging Face |
| OceanZ (borrador citado en la model card) | No disponible (92,3 M tokens de entrenamiento) | No disponible | No disponible | No disponible | No disponible |

Otras referencias de borradores para Qwen4-35B-A3B no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: solo tiene sentido acompañado de Qwen4-35B-A3B; usarlo de forma autónoma no produce salidas útiles.
- La evaluación se realiza sobre 64 filas held-out, un conjunto reducido, y la tabla publicada está incompleta por dominio (faltan chat, código, matemáticas, investigación y prosa en el fragmento disponible).
- El dominio de agentes se evaluó con solo 11 filas, por lo que las cifras (+21,9 % frente a Dari a T8) tienen alta varianza estadística.
- Los metadatos del Hub listan 395 millones de parámetros, sin detallar cuántos están activos ni la arquitectura interna; no hay datos propios sobre sesgos o alucinaciones del borrador.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo y del checkpoint base dari-ai.
- La model card advierte que el cambio de forma de lote por sí solo altera las salidas FP8 del profesor (coseno medio 0,994660/0,994770), por lo que cualquier integración debe validar las condiciones de batching.
- La cuantización Q4_0 se simuló durante el entrenamiento, pero no se publica un artefacto cuantizado verificado; el checkpoint guardado es BF16.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KyokoTanaami/Universal-Qwen4-35B-A3B-DFlash2
- Modelo base: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de trazas: shisuiki/Qwen4-35B-A3B-Traces (referenciado en los tags del repositorio)
- Referencias arXiv citadas en los tags: 2604.18556, 2605.00649, 2611.00588, 2610.28355, 2611.10432
- Recursos del repositorio citados en la model card: assets/05_dflash2_289_eval.png, eval/training.json, variants/stage2_dreal_bf16.safetensors
