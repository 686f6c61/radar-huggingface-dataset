# alea-institute/alea-r4-dpo-combined

## Resumen
ALEA R4 DPO Combined es un checkpoint de investigación de ajuste fino por preferencias (DPO) publicado por el instituto alea-institute el 24 de diciembre de 2026 en Hugging Face. Se presenta como una continuación del paso 19.000 de SFT del modelo ALEA R4 posttrain mix, entrenado sobre pares de preferencia del dataset alea-dpo-combined hasta procesar 100.000 pares. El repositorio declara la arquitectura qwen3_moe con 3.357.500.672 parámetros totales en pesos (aproximadamente 3,36 mil millones), etiqueta de pipeline text-generation y librería transformers.

El modelo se orienta a generación de texto conversacional y se distribuye en formato safetensors (repo de 20,1 GB), con puntos de conexión compatibles (endpoints_compatible) y la indicación de usar específicamente el tokenizador SW32K y la plantilla de chat incluida. Es relevante ahora por su fecha reciente y por representar una etapa experimental intermedia de un proceso de post-entrenamiento MoE con DPO; sin embargo, la información pública disponible es mínima y no incluye licencia, idiomas ni datos de rendimiento.

Al tratarse de un checkpoint de investigación con 93 descargas y 0 likes en el momento de la consulta, no debe asumirse estabilidad de API, soporte oficial ni calidad de producción. La documentación del autor se limita a describir el protocolo de entrenamiento (SFT step 19.000 más DPO sobre 100.000 pares) y las instrucciones de uso del tokenizador y la plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_moe (según tag de Hugging Face) |
| Parametros totales | 3.357.500.672 (según metadatos de pesos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo publicado en safetensors; no se listan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El repositorio está clasificado con el tag qwen3_moe, lo que sugiere una arquitectura transformer de mezcla de expertos basada en la familia Qwen3 MoE, aunque no se detallan el número de expertos, la dimensión oculta, el número de capas ni los parámetros activos por token. El conteo declarado en los metadatos del Hub es de 3.357.500.672 parámetros en los pesos completos.

El entrenamiento se describe como una continuación del SFT correspondiente al paso 19.000 del modelo alea-r4-posttrain-mix-v1 (commit 59b3a091a2a4e59e26b086a54bbb0f2dc5948d71), seguida de un ajuste con optimización directa de preferencias usando pares del dataset alea-dpo-combined (commit 38378f7fbe55344be7a4cb5a8287734e630ef475). El autor indica que el checkpoint ha procesado 100.000 pares de preferencia. No se informa del número de tokens totales, la composición del corpus, el algorithmo DPO exhaustivo (variantes beta, etc.) ni si hubo otras fases de RLHF o rechazo.

## Capacidades
- Generación de texto y conversación multi-turno (pipeline_tag text-generation, categoría conversational).
- Ajuste por preferencias mediante DPO, orientado a mejorar la alineación de respuestas respecto a la etapa SFT.
- Uso previsto con tokenizador SW32K y plantilla de chat incluida en el repositorio (según el autor).
- Soporte de endpoints compatibles con la infraestructura de Hugging Face (endpoints_compatible).
- Razonamiento, código, matemáticas, visión o audio: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponibles (no se listan idiomas).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso
- Evaluación interna de checkpoints DPO: el modelo sirve para analizar el efecto de 100.000 pares de preferencia sobre una base SFT (paso 19.000), comparando respuestas antes y después del ajuste en tareas de conversación abierta. Es adecuado como sujeto de estudio, no como modelo de producción.
- Investigación sobre alineación en arquitecturas MoE de ~3,36 mil millones de parámetros: permite reproducir el pipeline SFT + DPO descrito por el autor en entornos con una sola GPU o nodos pequeños, dado el tamaño moderado de los pesos.
- Generación de texto conversacional experimental: puede desplegarse con transformers para probar la plantilla de chat y el tokenizador SW32K en prototipos de asistentes conversacionales.
- Análisis de plantillas de chat y tokenización: la dependencia explícita de SW32K y de la plantilla incluida lo convierte en un caso práctico para validar pipelines de tokenización personalizados y su impacto en la generación.
- Benchmarking comparativo de checkpoints intermedios: útil para medir deriva de calidad, longitud de respuesta y adherencia al formato tras la fase DPO frente al checkpoint SFT previo.
- Experimentación de inferencia con pesos safetensors en transformadores: permite estudiar latencia, uso de memoria y comportamiento de enrutamiento MoE sin la sobrecarga de modelos de escala superior.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. No se ha informado de MMLU, HumanEval, GSM8K, MT-Bench ni de ninguna métrica de evaluación en la model card ni en los resultados de búsqueda.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos safetensors con 3.357.500.672 parámetros y un repositorio de 20,1 GB implican, en precisión completa (BF16/FP16), aproximadamente 6,7 GB solo para los pesos, más el espacio de activaciones, caché KV y overhead del framework; no se especifica la cuantización oficial.
- En cuantización de 8 bits el peso estimado sería de unos 3,4 GB y en 4 bits de unos 1,7 GB, pero estas conversiones no están validadas ni documentadas por el autor.
- GPU recomendadas: no disponible. Por tamaño, es apto para GPU de consumo con 12–24 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) si se confirma una arquitectura MoE de 3,36 mil millones de parámetros y la longitud de contexto es moderada; para contextos largos o lotes grandes sería preferible una A100 40/80 GB o H100, aunque no hay datos oficiales que lo verifiquen.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles de Hugging Face. No se menciona soporte verificado de vLLM, llama.cpp, Ollama o TGI; al ser qwen3_moe son integraciones plausibles, pero no están confirmadas en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ALEA R4 DPO Combined | 3.357.500.672 | no disponible | no disponible | Hugging Face, safetensors | Checkpoint DPO de investigación |
| ALEA R4 posttrain mix (SFT paso 19.000, referencia del autor) | no disponible | no disponible | no disponible | Hugging Face (commit 59b3a091...) | Base SFT previa citada en la model card |
| Otros modelos Qwen3 MoE de la misma familia | no disponible | no disponible | no disponible | no disponible | No se ha proporcionado información específica para comparar |

No se dispone de datos verificados de parámetros activos, contexto, rendimiento ni licencia para el modelo ni para las alternativas de la misma categoría; la tabla recoge únicamente lo presente en la información proporcionada.

## Limitaciones y advertencias
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar previamente al autor.
- Idiomas y tokenizador: no se listan idiomas soportados; el uso de un tokenizador específico (SW32K) y una plantilla de chat concretos introduce riesgo de incompatibilidad si se cambian.
- Checkpoint intermedio de investigación: la propia nomenclatura (R4, DPO, paso 19.000) indica que no es una versión final estable.
- Riesgo de alucinación y sesgos: no hay evaluación publicada; los sesgos de la base SFT y del dataset de preferencias (alea-dpo-combined) pueden persistir o amplificarse tras DPO.
- Parámetros activos y contexto desconocidos: dificulta dimensionar memoria, latencia y coste en producción.
- Sin benchmarks ni métricas de seguridad: no recomendable para casos de uso críticos (salud, finanzas, atención al cliente) sin evaluación propia.
- Repositorio de 20,1 GB: requiere espacio en disco y ancho de banda considerables durante la descarga.
- No se documenta el uso de etiquetas think ni de razonamiento estructurado; no asumir su presencia.

## Enlaces
- Hugging Face: https://huggingface.co/alea-institute/alea-r4-dpo-combined
- Modelo base SFT citado: https://huggingface.co/alea-institute/alea-r4-posttrain-mix-v1/tree/59b3a091a2a4e59e26b086a54bbb0f2dc5948d71
- Dataset DPO citado: https://huggingface.co/datasets/alea-institute/alea-dpo-combined/tree/38378f7fbe55344be7a4cb5a8287734e630ef475
- Resultados de búsqueda web relacionados con "alea" (no relacionados con el modelo): https://www.aleaoffice.com/en/, https://www.mathalea.fr/alea/, https://aleaonline.com/
- Otros enlaces (paper, blog, repositorio de código, demo): no disponible
