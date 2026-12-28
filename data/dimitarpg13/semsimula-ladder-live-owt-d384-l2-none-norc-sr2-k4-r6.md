# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6

## Resumen
`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia "semsimula" (Gen 3) de modelos conservativos basados en mecánica lagrangiana. No es un transformer: carece de bloques de atención y modela la generación de texto como la evolución de un sistema físico con un potencial escalar aprendido (`V_θ`) integrado mediante un integrador exacto de osciladores amortiguados (esquema BAOAB). El modelo es un brazo de un estudio de ablación ("well screen") que compara bancos de pozos de potencial de distinta configuración; en concreto, sustituye el banco de 8 pozos de rango 4 por 4 pozos de rango 6, reduciendo las direcciones de empuje de tokens de 32 a 24.

Con 64.761.802 parámetros totales, entrena sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos × 32 × 512) y alcanza una perplejidad de validación de 59,61 en bloques de 512 tokens, un 2,2% por encima del modelo SR2 de referencia y 1,197× la de GPT-2. Es relevante para investigadores que exploran arquitecturas alternativas al transformer (energía, mecánica lagrangiana, geometría riemanniana) y para el estudio controlado de cómo la capacidad del banco de potencial afecta al rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo conservativo no transformer (sin bloques de atencion), basado en potencial escalar lagrangiano con integrador exacto BAOAB; geometria riemanniana con metricas de Jacobi |
| Parametros totales | 64.761.802 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; evaluado con bloques de 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repo de 0,5 GB, biblioteca pytorch) |

## Arquitectura y entrenamiento
El modelo pertenece a la generación 3 de la familia semsimula y deriva de SR2, un modelo "conservative-only" cuyos modos rigidos se integran como osciladores amortiguados exactos. En lugar de atención por auto-atención, emplea un potencial escalar `V_θ` con banco de pozos: en esta variante hay 4 pozos de rango 6 que empujan cada token a lo largo de un máximo de 24 direcciones (frente a las 8×4 = 32 direcciones de SR2). El banco de pozos concentra la mayor parte de los parámetros del modelo: `V_θ` tiene 23.616.772 parámetros, y todo lo que queda fuera del banco es idéntico a SR2. El integrador BAOAB y la formulación lagrangiana completa aparecen en las etiquetas del repositorio junto con conceptos como espacio de Fock, potencial gaussiano anisotrópico, geodesicas riemannianas y métricas de Jacobi.

El entrenamiento usa exactamente los mismos datos, esquema y semilla que el resto de la escalera: OpenWebText, 532.480.000 tokens (32.500 pasos × 32 × 512), mismos lotes de validación que los demás modelos de la tabla comparativa. El run se completó en 9,95 h sobre una A100 de 40 GB (1,10 s por paso), con memoria pico de 31,2 GB en entrenamiento y 30,6 GB en evaluación, sin pasos saltados y una única superación del umbral de norma de gradiente 1,0 en el warm-up. La model card incluye predicciones pre-registradas ("calls") confirmadas antes del entrenamiento, con resultados HIT en 4 de 5 (KS1 MISS por 0,12 en perplejidad).

## Capacidades
- Generación de texto en ingles mediante integración física de un potencial escalar, sin mecanismo de atención.
- Modelado autoregresivo de secuencias con presupuesto de contexto evaluado a 512 tokens.
- Capacidad de razonamiento y código no está documentada como característica específica; el modelo es fundamentalmente un objeto de investigación.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta capacidad multilingüe (entrenado en OpenWebText, solo inglés).
- Capacidades especiales: potencial conservativo cuantificado por pozo, análisis de ablación por eliminación de pozos/direcciones, y trazabilidad pre-registrada de experimentos en la "escalera" de modelos.

## Casos de uso
- Investigación en arquitecturas no transformer: el modelo sirve como punto de control experimental en estudios que comparan sistemas conservativos con transformers a presupuesto de tokens igualado.
- Ablación de mecanismos internos: permite medir la contribución de cada pozo (ponderación por pozo, proyectos sobre direcciones compartidas) para determinar cuántas direcciones necesita el potencial en cada capa.
- Estudio de dinámica de integradores: el uso de BAOAB y osciladores amortiguados exactos permite validar numéricamente la estabilidad del entrenamiento con gradientes vivos.
- Reproducción de experimentos controlados con predicciones pre-registradas: la estructura "calls" del repositorio permite replicar las hipótesis (KS1-KS5) sobre el banco de pozos.
- Evaluación de perplejidad en OpenWebText: sirve para establecer la línea base de la Gen 3 y comparar configuraciones de banco (K4-R6 vs K2-R6 vs SR2 vs gpt2-matched).
- Benchmarking de eficiencia de memoria y tiempo de paso en A100 40 GB: el modelo documenta 1,10 s/paso y 31,2 GB pico, útil como referencia para planificar experimentos similares.
- Estudio de geodésicas y geometría riemanniana aplicadas a modelos de lenguaje: los conceptos de métrica de Jacobi y potencial gaussiano anisotrópico permiten explorar el espacio de representaciones token a token.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (perplejidad de validación en OpenWebText, bloque 512, media de las tres últimas evaluaciones cada 500 pasos):

| Modelo | Wells × rank | Direcciones | Params V_θ | PPL settled | Vs GPT-2 |
|---|---|---|---|---|---|
| Este modelo (K4-R6) | 4 × 6 | 24 | 23.616.772 | 59,61 | 1,197× |
| SR2 (Gen 3) | 8 × 4 | 32 | 35.427.080 | 58,32 | 1,171× |
| K2-R6 (otro brazo) | 2 × 6 | 12 | 11.810.306 | 65,12 | 1,307× |
| gpt2-matched | — | — | — | 49,81 | 1,000× |

Detalles adicionales: mejor PPL 57,71 en paso 31.000 (SR2: 56,49 en el mismo paso); PPL settled individuales 59,52 / 59,68 / 59,65. La brecha frente a SR2 es de +0,0219 nats con desviación estándar de 0,0007 en las últimas siete evaluaciones. El modelo lidera en la fase estable (−0,017 nats medio entre pasos 5.000 y 21.000) pero SR2 lo supera desde ~10.000 pasos. La ganancia de la fase de decay es 0,175 nats frente a 0,193 de SR2.

## Requisitos de hardware
- VRAM estimada para entrenamiento: 31,2 GB pico (A100 40 GB, lote 32 × 512).
- VRAM estimada para evaluación: 30,6 GB pico (medido por el autor).
- GPU recomendadas: A100 40 GB (usada en el entrenamiento de 9,95 h); para inferencia en BF16/FP32 se requiere hardware con al menos 30 GB de memoria.
- Cabe en GPU consumer: no hay datos publicados; con 64,7 M parámetros los pesos brutos ocupan ~0,25 GB en FP32, pero el estado de integración y los búferes intermedios pueden requerir más memoria. No se confirma su ejecución en RTX 4090 o similares.
- Opciones de despliegue: interoperable con PyTorch (pipeline text-generation); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explícita; se conoce 1,10 s por paso de entrenamiento en A100 con lote 32 × 512.

## Comparativa con modelos similares

| Modelo | Tipo | Params | Contexto | PPL (OpenWebText, bloque 512) | Licencia |
|---|---|---|---|---|---|
| Este modelo (K4-R6) | Energía / lagrangiano no transformer | 64,76 M | Evaluado a 512 | 59,61 | CC-BY-4.0 |
| SR2 (Gen 3) | Energía / lagrangiano no transformer | ~76,57 M (según resta de 11,81 M frente a este) | Evaluado a 512 | 58,32 | CC-BY-4.0 |
| K2-R6 (Gen 3) | Energía / lagrangiano no transformer | ~53,0 M (según resta de 11,81 M) | Evaluado a 512 | 65,12 | CC-BY-4.0 |
| gpt2-matched | Transformer | No disponible en la informacion | No disponible | 49,81 | No disponible en la informacion |

Comparaciones de interés: este modelo frente a SR2 sacrifica 0,2% de perplejidad (59,61 vs 58,32) a cambio de ~11,81 M parámetros menos, todos ellos en el banco de pozos. Frente a K2-R6 gana 8,5% de perplejidad con ~12 M parámetros más. Frente al transformer gpt2-matched queda un 19,7% por detrás en perplejidad. Otros modelos comparables fuera de la escalera semsimula no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinación no medido; el modelo es de investigación y solo se reporta perplejidad.
- El modelo se entrenó y evalúa exclusivamente en inglés; no hay capacidades multilingües documentadas.
- La perplejidad de validación (59,61) es ~20% peor que el baseline gpt2-matched (49,81), por lo que el modelo no es competitivo con transformers equivalentes a igual presupuesto de datos.
- Los resultados de ablación (eliminación de pozos y proyecciones de direcciones) sobreestiman la pérdida real de un modelo reentrenado con el banco reducido; la propia model card advierte de esta caveat.
- Las predicciones KS1-KS5 están pre-registradas pero solo 4 de 5 se cumplieron (KS1 MISS por 0,12 en perplejidad).
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se documentan garantías ni evaluación de riesgos de producción.
- No hay soporte documentado de tool calling, agentes ni capacidades multimodales.
- El modelo es un punto experimental; su comportamiento en tareas distintas de la perplejidad no está caracterizado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6
- Modelo de referencia SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Otro brazo del screen (K2-R6): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (live-gradient ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota metodológica del well screen (repo semsimula-paper): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Well_Screen_and_Precision.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
