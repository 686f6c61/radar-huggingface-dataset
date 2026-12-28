# mehmetabak/meddroid-v9-second-opinion-gguf

## Resumen

meddroid-v9-second-opinion-gguf es un fine-tune de MedGemma-4B-it (Google) publicado por el usuario mehmetabak, exportado en formato GGUF Q4_K_M para ejecución offline. Se ha entrenado sobre el checkpoint CryptoGod97/meddroid-v9 con una receta de SFT multitarea orientada a producir salidas JSON estructuradas en formato "segunda opinión clínica": diagnóstico unificador de sistemas, sesgos de anclaje, redFlags accionables, códigos ICD-10 válidos, probabilidades calibradas y preguntas discriminantes.

El modelo tiene 3.880.263.168 parámetros (capas de lenguaje de MedGemma-4B-it, con la torre de visión congelada; el tamaño efectivo de capas de texto es 4B). Se distribuye únicamente en inglés, bajo licencia HAI-DEF de Google complementada con restricciones del autor original, y está orientado a investigación y apoyo a la decisión clínica por profesionales cualificados. Su relevancia actual radica en que empaqueta un pipeline de validación de esquema (validator-gated) dentro del propio fine-tune y lo hace desplegable en entornos con hardware modesto gracias a la cuantización Q4_K_M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Gemma 3 / MedGemma-4B-it (torre de visión congelada, solo capas de lenguaje entrenadas) |
| Parámetros totales | 3.880.263.168 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M (exportación principal); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Health AI Developer Foundations (HAI-DEF) de Google + restricciones adicionales del autor (uso no comercial libre; comercial con permiso) |
| Formato de pesos | GGUF (Q4_K_M); repo de 7,5 GB |

## Arquitectura y entrenamiento

El modelo parte de google/medgemma-4b-it, un modelo multimodal médico de aproximadamente 4B parámetros construido sobre la familia Gemma 3. En esta variante solo se entrenan las capas de lenguaje; la torre de visión permanece congelada, por lo que el fine-tune es efectivamente de texto. Sobre el adaptador CryptoGod97/meddroid-v9-lora se continúa el entrenamiento con LR=3e-5, 2 épocas, pérdida de solo-respuesta mediada por `train_on_responses_only` (sin cómputo de pérdida sobre el prompt).

La receta "V4 Gold-curriculum + validator-gated schema-calibrated" combina tres fuentes de datos: (1) un currículo de segunda opinión clínica autorado por clínicos (MIT) con 48 viñetas multisistema originales expandidas a 144 pares JSON validados; (2) 26 pares JSON derivados de self-distill y reranking sobre el split de entrenamiento de MedCaseReasoning (MIT, Stanford Zou Lab), filtrados y validados con meddroid_eval.validate(); y (3) 90 pares de razonamiento clínico de MedCaseReasoning como ancla para preservar cobertura diagnóstica de enfermedades raras. Aproximadamente el 78 % de las actualizaciones de gradiente corresponden al formato JSON de segunda opinión. No se reportan número total de tokens de entrenamiento ni uso explícito de RLHF/DPO en la información disponible.

## Capacidades

- Generación de salidas JSON estructuradas con campos de diagnóstico unificador, probabilidades calibradas y `redFlags` accionables.
- Razonamiento diagnóstico clínico multisistema con identificación de sesgos de anclaje.
- Producción de códigos ICD-10 válidos y planes con pruebas diagnósticas costeadas en INR.
- Formulación de preguntas clínicas discriminantes (3 por caso según la especificación del formato).
- Detección de banderas rojas y recomendaciones urgentes (acciones inmediatas, medicamentos a suspender, pruebas a evitar).
- Capacidad conversacional multiturno (el repositorio está etiquetado como `conversational`).
- Capacidad multimodal heredada del base MedGemma-4B-it en la arquitectura, aunque la torre de visión no se ha reentrenado en esta versión.
- Tool calling / function calling: no disponible en la información.
- Soporte de agentes y multi-step reasoning: soportado parcialmente a través del esquema JSON y anchors de razonamiento; no documentado como framework de agentes.

## Casos de uso

- Segunda opinión diagnóstica en investigación clínica: el modelo produce un JSON estructurado con diagnóstico unificador, probabilidades calibradas y preguntas discriminantes que un clínico puede revisar caso a caso sobre viñetas de MedCaseReasoning u otros conjuntos.
- Detección de sesgos de anclaje en literatura clínica: se puede alimentar un caso con un diagnóstico de trabajo "working" y comprobar la salida del modelo frente a diagnósticos alternativos sostenidos y no sostenidos.
- Formación médica y simulación: los `redFlags` y las preguntas discriminantes generadas sirven para construir bancos de casos para residentes de medicina interna o urgencias.
- Validación de esquemas en pipelines de investigación: al estar validado por `meddroid_eval.validate()`, se puede integrar como generador de propuestas que luego un validador JSON/ICD-10 filtra antes de ser añadidas a un dataset.
- Apoyo al triaje en entornos sin conectividad: al distribuirse como GGUF Q4_K_M y pesar ~7,5 GB en el repo, cabe en portátiles o estaciones de trabajo modestas con llama.cpp para demostraciones offline.
- Revisión de notas clínicas simuladas con coste: el modelo produce planes con 4-5 pruebas costeadas en INR, útil para ejercicios de optimización de recursos en entornos con recursos limitados.
- Evaluación de fine-tunes de MedGemma: sirve como base cuantizada de referencia para comparar nuevos fine-tunes médicos sobre MedGemma-4B-it.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,5–3 GB con GGUF Q4_K_M (4B parámetros a ~4 bits por peso) más overhead de contexto.
- GPU recomendadas: H100, A100 40GB/80GB para servir a múltiples usuarios; L4 o RTX A6000 para uso individual; RTX 4090 sobrada para un solo usuario.
- Cabe en GPU de consumidor: sí, cualquier GPU con ≥6 GB de VRAM (RTX 3060, RTX 4060, etc.); también cabe en Apple Silicon vía llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, ejecución CPU con llama.cpp; vLLM con soporte GGUF no disponible; TGI no disponible para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meddroid-v9-second-opinion-gguf | 3.880.263.168 | no disponible | GGUF Q4_K_M | HAI-DEF + restricciones MedDroid | Hugging Face (869 descargas) |
| google/medgemma-4b-it (base) | ~4B | no disponible | safetensors | HAI-DEF | Hugging Face |
| CryptoGod97/meddroid-v9 | no disponible | no disponible | no disponible | HAI-DEF (presumiblemente) | Hugging Face |
| MedGemma-27B-it | 27B | no disponible | safetensors | HAI-DEF | Hugging Face |

La ventaja diferencial de esta variante es la salida JSON validada por esquema y su empaquetado GGUF, que la hace desplegable en hardware de consumidor; frente a MedGemma-27B-it pierde capacidad paramétrica pero gana portabilidad. Frente al base medgemma-4b-it, añade entrenamiento específico de formato de segunda opinión clínica a costa de restringirse al inglés y a la tarea.

## Limitaciones y advertencias

- Aviso explícito del autor: no es un dispositivo médico ni produce diagnósticos; solo sirve como apoyo a la decisión para clínicos cualificados.
- Riesgo de alucinación en códigos ICD-10, dosis y pruebas: el propio entrenamiento introduce un validador, pero no se garantiza ausencia de errores; la salida debe validarse externamente.
- Idioma: únicamente inglés; no se ha entrenado en castellano ni en otros idiomas.
- Licencia doble: HAI-DEF de Google restringe usos clínicos; adicionalmente el autor exige permiso para uso comercial (contacto indicado en la model card).
- No apto para producción clínica sin supervisión médica, auditoría y validación regulatoria local.
- La torre de visión no se ha reentrenado; las capacidades multimodales heredadas no están garantizadas ni documentadas.
- No se ha publicado información sobre sesgos demográficos, de género o raciales del modelo.
- La model card no incluye benchmarks ni métricas de evaluación independientes, por lo que no hay evidencia pública de mejora frente a MedGemma-4B-it.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mehmetabak/meddroid-v9-second-opinion-gguf
- Modelo base intermedio: https://huggingface.co/CryptoGod97/meddroid-v9
- Modelo base original: https://huggingface.co/google/medgemma-4b-it
- Términos Google HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Hackathon MedDroid-v9 en Kaggle: https://www.kaggle.com/competitions/meddroid-v9-hackathon
- Dataset MedCaseReasoning (Stanford Zou Lab): https://huggingface.co/datasets/zou-lab/MedCaseReasoning
