# amiens0906/meddroid-v9-phase3-gguf

## Resumen

MedDroid-v9 (phase3) es un ajuste fino del modelo médico google/medgemma-4b-it, desarrollado por el usuario amiens0906 y publicado en Hugging Face como un único archivo GGUF cuantizado en Q4_K_M. Está orientado a la generación de diagnósticos diferenciales en formato JSON, con diagnósticos ordenados por probabilidad, y pensado para inferencia local u offline mediante llama.cpp. El repositorio ocupa 2,5 GB y los metadatos del Hub indican 3.880.263.168 parámetros en los pesos completos.

El modelo se distribuye bajo la licencia health-ai-developer-foundations, heredada de su modelo base, y el propio autor restringe su uso a investigación y educación, advirtiendo explícitamente de que no es un dispositivo médico. La relevancia actual es limitada: se trata de un experimento de ajuste fino con muy poca tracción (16 descargas, 0 likes) y una evaluación preliminar de solo 20 casos con resultados modestos.

No se dispone de información sobre el pipeline declarado en el Hub ni sobre los idiomas soportados, que figuran como no disponibles en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de google/medgemma-4b-it; no se detalla en la model card) |
| Parametros totales | 3.880.263.168 (metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (sin doble cuantizacion); el autor exporto tambien GGUF f16 intermedio |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni del ajuste. Se sabe que MedDroid-v9 es un fine-tune de fase 3 de google/medgemma-4b-it, realizado en un cuaderno de Kaggle denominado meddroid-v9-phase3-finetune (autor zhuzhenyu0906). Los pesos fusionados en 16 bits se exportaron primero a GGUF f16 (7.767.804.096 bytes) y después se cuantizaron a Q4_K_M sin doble cuantización.

El modo de inferencia previsto es llama-completion en modo de completado puro, con parada por prompt inverso, y produce una salida JSON de diagnóstico diferencial con diagnósticos ordenados por probabilidad. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en el dominio médico, orientada a diagnóstico diferencial.
- Salida estructurada en JSON con diagnósticos ordenados por probabilidad (si bien el autor reporta fallos de formato en parte de las pruebas).
- Inferencia local y offline mediante llama.cpp.
- Modo de completado puro con parada por prompt inverso.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Prototipado de investigación en diagnóstico diferencial: el modelo genera listas ordenadas de diagnósticos en JSON que pueden servir como base para experimentos académicos sobre razonamiento clínico asistido, siempre con supervisión de un clínico y sin uso asistencial.
- Evaluación comparativa de ajustes finos médicos: al estar empaquetado en GGUF Q4_K_M y caber en 2,5 GB, permite reproducir experimentos de cuantización y evaluar el impacto de Q4_K_M frente a f16 en tareas de clasificación diagnóstica.
- Docencia y formación médica simulada: puede emplearse en entornos controlados para generar borradores de diagnósticos diferenciales que los estudiantes contrasten con literatura, aprovechando su formato JSON estructurado.
- Integración en pipelines de llama.cpp para pruebas de concepto: su formato GGUF y el modo de completado puro facilitan su inclusión en scripts de evaluación automatizada con llama-completion y parada por prompt inverso.
- Análisis de robustez de salidas estructuradas: el propio autor documenta fallos de JSON malformado (7 de 20 casos), lo que convierte al modelo en un caso de estudio útil para diseñar validadores y reintentos en pipelines de generación estructurada.
- Experimentos de cuantización en hardware de consumo: con 2,5 GB de pesos Q4_K_M, es viable ejecutarlo en GPUs de gama media o incluso CPU para estudiar latencia y calidad en entornos sin infraestructura dedicada.

## Benchmarks y rendimiento

El autor publica una evaluación propia muy limitada (20 casos), que se reproduce a continuación tal como se describe en la model card:

| Metrica | Resultado |
|---|---|
| Casos evaluados | 20 |
| Casos completados | 13 |
| Errores de motor (JSON malformado) | 7 (0/7 alcanzaron el limite de tokens) |
| Top-1 por coincidencia de palabras | 6/20 = 30% |
| Coincidencia exacta de nombre en el top-1 | 1/6 (enfermedad de Kawasaki) |
| Evaluacion clinica oficial | Juzgada por medico (no realizada en esta evaluacion) |

El propio autor advierte de que el 30% de top-1 por coincidencia de palabras no equivale a precisión clínica. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para los pesos Q4_K_M, más overhead de contexto y KV cache (no cuantificado en la documentación).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con 4 GB o más de VRAM debería poder cargar el modelo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4-6 GB de VRAM o más (no confirmado por el autor).
- Opciones de despliegue: llama.cpp (llama-completion), con compatibilidad declarada de endpoints; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 phase3 (Q4_K_M) | 3.880.263.168 | No disponible | Top-1 30% por coincidencia de palabras en 20 casos (evaluacion propia, no clinica) | health-ai-developer-foundations | GGUF en Hugging Face |
| google/medgemma-4b-it (modelo base) | No disponible en la informacion | No disponible | No disponible en la informacion | health-ai-developer-foundations | Hugging Face |
| Otras variantes GGUF de MedGemma | No disponible | No disponible | No disponible | health-ai-developer-foundations (heredada) | No disponible en la informacion |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría más allá del modelo base declarado.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es solo para investigación y educación, que no es un dispositivo médico y que no debe usarse para diagnóstico, tratamiento ni triaje.
- Riesgo de alucinación alto en el dominio clínico: las salidas pueden ser incorrectas y el propio autor lo advierte.
- Fiabilidad de formato: 7 de 20 casos de evaluación produjeron JSON malformado (por ejemplo, falta de dos puntos), lo que obliga a validar y reintentar en cualquier pipeline.
- El rendimiento reportado (30% de top-1 por coincidencia de palabras) es bajo y no equivale a precisión clínica; la evaluación oficial debe ser juzgada por médicos.
- Licencia health-ai-developer-foundations: impone términos de uso específicos de Google Health AI Developer Foundations que deben revisarse antes de cualquier uso, incluido el comercial.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos; la ausencia de esta información impide evaluar su comportamiento fuera del inglés o en contextos largos.
- Tracción muy baja (16 descargas, 0 likes) y ausencia de validación externa: no hay evidencia independiente de calidad.
- El repositorio contiene un único archivo GGUF Q4_K_M; no se ofrecen otras cuantizaciones ni pesos en safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/amiens0906/meddroid-v9-phase3-gguf
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Cuaderno de ajuste fino (Kaggle): meddroid-v9-phase3-finetune, autor zhuzhenyu0906 (no se proporciona URL directa en la información disponible)
