# eozen7/meddroid-grounded-differentials-gguf

## Resumen

MedDroid Grounded Differentials es un modelo experimental de razonamiento clínico de 3.880 millones de parámetros, distribuido en formato GGUF (cuantización Q4_K_M, solo texto). Lo publica el usuario eozen7 como un ajuste fino del modelo base CryptoGod97/meddroid-v9, que a su vez deriva de pesos densos MedGemma. La propuesta principal del autor es la seguridad (track Safety): el modelo se presenta para investigación revisada por clínicos, con informes de evaluación emparejados y una receta de entrenamiento auditable, no para uso clínico en producción.

El ajuste se realizó continuando un adaptador de rango 8 del organizador durante 30 actualizaciones del optimizador en una GPU Kaggle T4 gratuita, con supervisión solo en las completions sobre 16 objetivos estructurados (ocho casos sintéticos originales) y 40 ejemplos de MedCaseReasoning con licencia abierta. Los datos de evaluación disponibles son muy limitados: 20 casos del benchmark oficial y una muestra de validación de 16 casos.

Su relevancia es acotada pero real: muestra un flujo completo y reproducible (adaptador LoRA de bajo rango, merge con pesos Gemma y exportación GGUF) sobre un dominio médico especializado, con la transparencia necesaria para auditar los resultados, que en este caso no superan de forma consistente al modelo base publicado. El repositorio ocupa 2,5 GB y el modelo está registrado con la licencia health-ai-developer-foundations de Google más condiciones de uso no comercial para los añadidos originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | transformer denso derivado de MedGemma (base: CryptoGod97/meddroid-v9) |
| Parámetros totales | 3.880.263.168 (aproximadamente 3,88B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (única cuantización publicada, GGUF de solo texto) |
| Idiomas soportados | inglés (en) |
| Licencia | other: health-ai-developer-foundations (términos de Google); añadidos de MedDroid solo para investigación y uso no comercial |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de CryptoGod97/meddroid-v9, cuyos pesos densos coinciden en bytes con MedGemma. El ajuste continuó el adaptador de rango 8 del organizador durante 30 actualizaciones del optimizador en una Kaggle T4 gratuita. La supervisión se aplicó únicamente a las completions (completion-only supervision) con 16 objetivos estructurados extraídos de ocho casos sintéticos originales y 40 ejemplos de entrenamiento de MedCaseReasoning (con licencia MIT según el dataset del organizador); cada ejemplo estructurado se repitió cinco veces.

Sobre una muestra de validación separada de 16 casos se compararon tres intensidades de actualización y se eligió la mezcla que retenía el 40 % del cambio hacia las matrices del adaptador, con 11/16 pases del validador frente a 6/16 del modelo publicado en esa misma muestra. El adaptador seleccionado se fusionó (merge) con los pesos densos de MedGemma antes de exportar a Q4_K_M. El notebook de Kaggle del autor contiene entrenamiento, merge, exportación y evaluación. No se documentan datos sobre número de tokens de entrenamiento del modelo base, composición completa del corpus, ni fases de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con estilo conversacional (tag conversational).
- Razonamiento clínico y generación de diagnósticos diferenciales estructurados (top-1, top-3, top-5).
- Producción de salidas con formato validable (flags de diagnóstico de trabajo, códigos ICD-10, pruebas y recomendaciones), verificadas por un validador estructural en el harness del organizador.
- Soporte de chat con el formato de chat de Gemma.
- Integración con runtimes GGUF offline compatibles con endpoints (`endpoints_compatible`).
- Soporte de tool calling, function calling, agentes, multi-step reasoning, visión, audio, modo thinking y capacidades multilingües: no disponible / no documentado en la información proporcionada.

## Casos de uso

- Investigación clínica revisada por humanos: el modelo se plantea como asistente offline para generar borradores de diagnósticos diferenciales que un clínico revisa, con el harness de dos prompts del organizador y un validador estructural de formato.
- Auditoría de métodos de ajuste en dominio médico: el repositorio incluye receta de entrenamiento, notebook de Kaggle y dos informes de benchmark emparejados, lo que permite reproducir el pipeline completo (LoRA rango 8, selección de intensidad de actualización, merge y exportación GGUF).
- Evaluación de seguridad y formato de salida: el validador estructural comprueba el formato de la respuesta (top-k, flags, campos ICD-10), por lo que sirve como banco de pruebas de métricas de formato en modelos clínicos.
- Despliegue offline en entornos con restricciones de red: al ser un GGUF de ~3,88B en Q4_K_M (repositorio de 2,5 GB), se puede ejecutar en local sin conectividad, usando el formato de chat de Gemma y los prompts del harness del organizador.
- Estudio de fallos de codificación clínica: el autor documenta un caso de estrés sintético (embolia pulmonar probable) donde el modelo devolvió un código ICD-10 incorrecto y omitió el flag de diagnóstico de trabajo; es un caso útil para diseñar pruebas de robustez de codificación.
- Reproducción de experimentos de bajo presupuesto: el entrenamiento se realizó en una T4 gratuita de Kaggle con 30 actualizaciones, lo que lo convierte en una referencia práctica para ajustes mínimos sobre pesos Gemma en entornos sin recursos.

## Benchmarks y rendimiento

Benchmark oficial de 20 casos (mismo harness de dos prompts, mismos ajustes de decodificación y mismo juez de coincidencia de palabras para ambos GGUFs):

| Modelo | Top-1 | Top-3 | Top-5 | Pases de formato | Errores de inferencia |
|---|---:|---:|---:|---:|---:|
| MedDroid-v9 publicado | 40 % | 55 % | 60 % | 15/20 | 0 |
| Grounded Differentials | 40 % | 50 % | 50 % | 16/20 | 0 |

Validación interna de 16 casos (muestra separada): 11/16 pases del validador para la mezcla seleccionada frente a 6/16 del modelo publicado. El autor advierte de que la muestra es pequeña y que la coincidencia de palabras puede acreditar diagnósticos relacionados pero clínicamente distintos; el validador estructural no comprueba la corrección clínica de códigos ICD-10, pruebas ni recomendaciones.

## Requisitos de hardware

- Modelo de ~3,88B de parámetros en GGUF Q4_K_M: el repositorio completo ocupa 2,5 GB, por lo que la VRAM necesaria para cargar los pesos en GPU ronda los 2,5-3 GB más el contexto y el overhead del runtime.
- Cabe en GPUs de consumo con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060, RTX 4090) y también en CPU vía llama.cpp; el autor entrenó en una Kaggle T4 gratuita, sin que la model card especifique requisitos de inferencia verificados.
- Runtimes indicados: runtime GGUF offline compatible con el formato de chat de Gemma y con los prompts del harness del organizador. El autor no documenta vLLM, Ollama, TGI ni llama.cpp de forma explícita.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid Grounded Differentials (eozen7) | ~3,88B | no disponible | Top-1 40 %, Top-3 50 %, Top-5 50 %, 16/20 formato (benchmark de 20 casos) | health-ai-developer-foundations + añadidos no comerciales | Hugging Face, GGUF Q4_K_M |
| MedDroid-v9 publicado (CryptoGod97) | no disponible | no disponible | Top-1 40 %, Top-3 55 %, Top-5 60 %, 15/20 formato (mismo benchmark) | no disponible | Hugging Face, base del ajuste |
| MedGemma / Gemma (pesos base de origen) | no disponible | no disponible | no disponible | términos de Google (Health AI Developer Foundations / Gemma) | Hugging Face |

El ajuste no mejora la precisión top-k del modelo base en el benchmark oficial: gana un pase de formato y pierde dos coincidencias top-5. No hay datos de terceros modelos médicos comparables en la información disponible.

## Limitaciones y advertencias

- Uso previsto estrictamente de investigación con revisión clínica; el uso clínico en producción exige evaluación independiente y supervisión.
- Evaluación muy limitada (20 casos oficiales y 16 de validación), con juez de coincidencia de palabras que puede acreditar diagnósticos clínicamente distintos.
- El validador estructural no verifica la corrección clínica de códigos ICD-10, pruebas ni recomendaciones; el autor documenta un caso con ICD-10 incorrecto y flag de diagnóstico de trabajo omitido.
- Riesgo de alucinación clínica inherente a un modelo pequeño (3,88B) cuantizado a Q4_K_M.
- Solo inglés; no hay datos de contexto máximo ni de multilingüismo.
- Licencia: se aplican los términos health-ai-developer-foundations de Google; los añadidos originales de MedDroid están licenciados solo para investigación y uso no comercial, lo que restringe despliegues comerciales.
- Repositorio recién creado (30 de diciembre de 2026) con 0 descargas y 0 likes: sin validación comunitaria independiente.
- Entrenamiento con datos sintéticos y un pequeño número de ejemplos de dominio (16 objetivos estructurados y 40 ejemplos de MedCaseReasoning), lo que limita la generalización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eozen7/meddroid-grounded-differentials-gguf
- Modelo base: https://huggingface.co/CryptoGod97/meddroid-v9
- Demo (replay offline de 55 segundos, caso de miocarditis): https://huggingface.co/eozen7/meddroid-grounded-differentials-gguf/resolve/main/demo.mp4
- Kaggle writeup: https://huggingface.co/eozen7/meddroid-grounded-differentials-gguf/blob/main/kaggle-writeup.md
- Notebook de Kaggle (entrenamiento, merge, exportación y evaluación): https://www.kaggle.com/code/ereloz/meddroid-grounded-differentials
- Dataset de Kaggle del organizador: https://www.kaggle.com/datasets/meddroid97/meddroid-v9-hackathon-data
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
