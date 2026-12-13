# Arko007/Zenyx-MCEN-Delta-Mamba

## Resumen
Zenyx-MCEN-Delta-Mamba es un modelo de lenguaje de tipo base, desarrollado por el autor independiente Arko007, que experimenta con una arquitectura híbrida poco habitual: intercala mezcladores de secuencia Mamba-3 (MIMO) y Gated DeltaNet-2 (GDN-2) con dos etapas MCEN, un núcleo de "razonamiento" reversible de punto fijo con memoria de regla delta. Se entrenó desde cero sobre la mezcla de preentrenamiento Zenyx-V3 con el tokenizador de DeepSeek. El repositorio contiene checkpoints, registros y diagnósticos de una ejecución corta ya finalizada de 1.430 millones de tokens, y se presenta explícitamente como un artefacto de investigación, no como un lanzamiento listo para producción.

El modelo original ronda los 565 millones de parámetros, pero la ejecución terminó sobre una variante convertida, `main565m-gqa`, de 619,2 millones de parámetros, en la que las dos etapas MCEN se sustituyeron por bloques de atención agrupada (GQA) con proyecciones de salida inicializadas a cero, copiando el resto de tensores y el estado del optimizador. Es relevante ahora como caso de estudio técnico: documenta con detalle la falta de efecto medible de las etapas MCEN, un fallo de desbordamiento en fp16 del solucionador y una conversión que acelera el entrenamiento 1,7 veces sin degradar la pérdida.

La calidad es limitada por un subentrenamiento severo: 1,43 mil millones de tokens para 619 millones de parámetros equivalen a unos 2,3 tokens por parámetro, muy por debajo de los 20 habituales. No se han ejecutado benchmarks sobre el checkpoint final, y el autor no prevé continuar el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Mamba-3 (MIMO) + Gated DeltaNet-2 (GDN-2) + 2 etapas MCEN (variante final: 14 etapas con GQA en lugar de MCEN) |
| Parametros totales | 565M (original con MCEN); 619,2M (variante `main565m-gqa`, incluye cabeza de predicción multi-token) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; entrenamiento en fp16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería pytorch) |

## Arquitectura y entrenamiento
La arquitectura combina mezcladores de secuencia de estado recurrente: Mamba-3 en su variante MIMO y Gated DeltaNet-2, intercalados con dos etapas MCEN. MCEN es un núcleo de punto fijo reversible con memoria de regla delta, concebido como un mecanismo de "razonamiento" interno. El entrenamiento partió de cero sobre la mezcla Zenyx-V3, compuesta por FineWeb-Edu, StarCoderData, FineMath y Nemotron-SFT-Math-v3, con el tokenizador de DeepSeek. La ejecución planificada era de 1,5B de tokens en 11.444 pasos, con un lote de 4 secuencias de 2.048 tokens y unos 52 segundos por paso en 2 × T4.

El hallazgo técnico central es que las etapas MCEN no mostraron efecto medible. En el paso 10.247, la pérdida en datos reservados con MCEN activo fue 3,70871 y con la salida MCEN a cero, 3,70894 (una diferencia de 0,0002 nats); variar las iteraciones del solucionador entre 1 y 8 apenas movió la pérdida. Las etapas escribían una salida de rms 1,74 y 0,96 en un flujo residual de rms 1.330 y 5.329, dominado por tokens con activaciones enormes. Además, el solucionador desbordaba en fp16 en la mayoría de tokens y esos tokens no recibían gradiente; tras el arreglo numérico la ejecución fue un 30% más rápida y estable, pero MCEN siguió sin efecto. Por ello se convirtió el modelo a GQA, con pérdida idéntica (diferencia de 0,00000) y 1,7 veces más rápido. La pérdida de entrenamiento sobre el último lote de los ocho pasos finales quedó entre 2,03 y 2,46, sin rescates por desbordamiento ni pasos no finitos.

## Capacidades
- Generación de texto de tipo base: completa texto, no sigue instrucciones.
- Razonamiento y conocimiento factual limitados, coherentes con el subentrenamiento.
- Generación de código y matemáticas: los datos incluyen StarCoderData y FineMath, pero no hay evaluación publicada de estas capacidades.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: ninguna verificada; las etapas MCEN, que pretendían aportar un núcleo de razonamiento, no mostraron efecto medible.
- Aritmética: 0,0% en todos los checkpoints evaluados, incluso con un prompt simple del tipo `X + Y =`.

## Casos de uso
- Investigación en arquitecturas híbridas de estado recurrente: sirve para estudiar el comportamiento de Mamba-3 y Gated DeltaNet-2 combinados, y para reproducir el análisis de por qué las etapas MCEN no aportan señal.
- Estudio de estabilidad numérica en fp16: el registro del desbordamiento del solucionador y su corrección es un material útil para quien entrene arquitecturas con pasos de punto fijo.
- Comparación de coste de entrenamiento: la conversión a GQA con pérdida idéntica y 1,7 veces más velocidad es un experimento reproducible sobre sustitución de módulos en mitad del entrenamiento.
- Generación de texto exploratoria en inglés: puede completar fragmentos, aunque con calidad limitada y sin garantías de coherencia en secuencias largas.
- Base para ajuste fino experimental: al ser un modelo base con licencia Apache 2.0, puede servir de punto de partida en entornos de investigación, asumiendo su baja calidad de partida.
- Docencia y divulgación: ilustra de forma concreta los riesgos del subentrenamiento (2,3 tokens por parámetro) y la diferencia entre mejoras de pérdida y mejoras de capacidad.

## Benchmarks y rendimiento
Los datos corresponden a los pasos 6.198 y 10.247; no hay benchmarks sobre el checkpoint final (paso 11.444).

| Benchmark | Paso 10.247 | Paso 6.198 |
|---|---|---|
| Zenyx-Fact1000 (interno) | 51,7% (53,4% sin aritmética) | 47,6% (47,8%) |
| SciQ (`acc` / `acc_norm`) | 70,1% / 62,7% | 64,5% / 56,9% |
| ARC-Easy | 43,9% / 38,3% | 39,5% / 37,0% |
| ARC-Challenge | 18,3% / 21,7% | 18,9% / 23,0% |
| Aritmética (prompt `X + Y =`, 14.000 problemas) | 0,0% | 0,0% |

La pérdida en datos reservados fue 3,138 en el paso 9.400 y 3,105 en el 10.200. El autor indica que el modelo sigue por detrás de Zenyx-100M y Zenyx-V3 con este número de tokens.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con precisión; con 619,2M de parámetros, en fp16 rondaría los 1,3 GB de pesos y en cuantización de 8 bits unos 0,7 GB, más memoria para activaciones y contexto.
- GPU recomendadas: el entrenamiento se hizo en 2 × T4; para inferencia cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más, aunque no hay mediciones publicadas.
- Opciones de despliegue: no hay soporte confirmado para vLLM, llama.cpp, Ollama o TGI; la arquitectura es personalizada y requiere código propio del repositorio.
- Latencia y throughput: no disponibles. Como referencia de entrenamiento, unos 52 segundos por paso en 2 × T4 con lotes de 4 × 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zenyx-MCEN-Delta-Mamba | 619,2M (565M con MCEN) | No disponible | Apache 2.0 | Subentrenado (2,3 tokens/parámetro); arquitectura híbrida experimental |
| Zenyx-100M | No disponible | No disponible | No disponible | Mencionado por el autor como referencia superior con el mismo número de tokens |
| Zenyx-V3 | No disponible | No disponible | No disponible | Mezcla de preentrenamiento del autor; referencia superior según la model card |

No se dispone de datos suficientes para comparar con alternativas de código abierto de tamaño similar (por ejemplo, modelos de 0,5B a 1B parámetros de familias consolidadas); esa comparación figura como no disponible.

## Limitaciones y advertencias
- Subentrenamiento severo: 1,43B de tokens para 619,2M de parámetros, unas diez veces por debajo de la proporción habitual; la calidad esperada es baja.
- No es un modelo de instrucciones: solo completa texto y no debe usarse como asistente sin ajuste fino.
- Aritmética nula: 0,0% en todos los checkpoints, porque los datos aritméticos aparecían en formato de chat en menos del 1% del corpus.
- Solo inglés; no hay soporte multilingüe.
- Riesgo elevado de alucinación y de texto incoherente en secuencias largas, dado el estado del entrenamiento.
- Las etapas MCEN no aportan efecto medible, de modo que la innovación arquitectónica anunciada no se traduce en mejora observable.
- La arquitectura personalizada limita la compatibilidad con herramientas estándar de despliegue; es necesario usar el código del repositorio.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías de calidad ni de idoneidad para producción.
- Artefacto de investigación: el autor no planea continuar el entrenamiento y no hay benchmarks del checkpoint final.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Arko007/Zenyx-MCEN-Delta-Mamba
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset StarCoderData: https://huggingface.co/datasets/bigcode/starcoderdata
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset Nemotron-SFT-Math-v3: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v3
- Paper, blog o repositorio adicional: no disponible
