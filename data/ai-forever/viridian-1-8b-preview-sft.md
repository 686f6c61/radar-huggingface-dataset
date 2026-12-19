# ai-forever/Viridian-1-8B-Preview-SFT

## Resumen

Viridian-1-8B-Preview-SFT es un modelo de lenguaje decoder-only híbrido desarrollado por ai-forever (Sberbank) con 8.313 millones de parámetros en el modelo principal y una cabeza de predicción multi-token (MTP) de 250 millones de parámetros para decodificación especulativa. Combina 24 capas KDA (atención lineal) y 8 capas MLA (atención multi-cabeza latente) intercaladas en ocho grupos, unidas mediante Attention Residuals, y prescinde por completo de codificaciones posicionales explícitas (NoPE).

El modelo está orientado a inferencia eficiente y procesamiento de contexto largo: sus capas KDA soportan una ventana nativa de 256K tokens, extensible hasta 1M. El entrenamiento abarcó 5,3 billones de tokens de preentrenamiento, 400.000 millones de midtraining y 21.600 millones de SFT, con énfasis en matemáticas y tareas agénticas, e incorporación de datos en ruso durante el midtraining. Es relevante porque demuestra que una arquitectura híbrida de 8B densos puede competir con modelos considerablemente más caros en tareas de contexto largo, y porque publica recetas de entrenamiento completas bajo licencia Apache 2.0.

Se trata de una versión preview; el autor anuncia una release completa con mayor presupuesto de preentrenamiento, alineamiento mediante RL agéntico y cuantizaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida decoder-only: 24 capas KDA + 8 capas MLA en 8 grupos intercalados, con Attention Residuals y NoPE |
| Parámetros totales | 8.313.537.098 (modelo principal) + 250M en cabeza MTP |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens en este checkpoint SFT (ventana nativa KDA de 256K, extensible a 1M) |
| Tipos de cuantización | No disponible en esta release (el autor anuncia cuantizaciones para la release completa) |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 33,3 GB) |
| Librería | transformers (custom_code, requiere `trust_remote_code=True`) |
| Plantilla de chat | ChatML v5 (`chat_template.jinja`) |
| Sampling recomendado | temperature=0.7, top_p=0.95, repetition_penalty=1.05 |

## Arquitectura y entrenamiento

La arquitectura combina dos tipos de bloque: KDA (atención lineal, eficiente en inferencia y con soporte nativo de contexto largo) y MLA (atención multi-cabeza latente), organizados en ocho grupos intercalados y conectados mediante Attention Residuals, que según el autor mejoran la estabilidad del entrenamiento y reducen la pérdida de entropía cruzada a igual presupuesto de tokens. El modelo omite explícitamente cualquier codificación posicional (NoPE). La cabeza MTP de 250M parámetros habilita decodificación especulativa. En la variante Flash, los bloques MLA se adaptan con Qwen Sparse Attention (QSA), sliding-window attention (SWA) y attention sinks explícitos, con una aceleración declarada de más de 4× en cargas de contexto largo.

El entrenamiento se escalonó en fases: 5,26 billones de tokens de preentrenamiento con contexto de 4K; tres etapas de midtraining (151.030 millones a 4K, 150.860 millones a 64K y 100.120 millones a 256K) más una etapa Flash (33.000 millones / 4.000 millones); y 21.600 millones de tokens de SFT con contexto de 64K. Los datos de entrenamiento son públicos y de licencias permisivas. Se empleó model souping con pesos EMA tras cada etapa para mejorar la estabilidad de los checkpoints. El foco del entrenamiento son matemáticas y tareas agénticas, con datos en ruso introducidos en midtraining.

## Capacidades

- Generación de texto conversacional e instruccional (checkpoint SFT con plantilla ChatML v5).
- Razonamiento matemático, con modo de razonamiento activable mediante `reasoning=True` en la plantilla de chat.
- Tareas agénticas y de múltiples pasos, foco declarado del entrenamiento SFT.
- Procesamiento de contexto largo: ventana de 65.536 tokens en este checkpoint, con 100 % de recall en tareas NIAH de RULER según el autor para la arquitectura a 256K.
- Decodificación especulativa mediante cabeza MTP para acelerar la generación.
- Multilingüe limitado a inglés y ruso.
- No se mencionan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Análisis de documentos extensos en ruso o inglés: con 65.536 tokens de ventana en este checkpoint, el modelo puede resumir o responder preguntas sobre contratos, informes o expedientes completos sin fragmentación agresiva.
- Asistentes de razonamiento matemático: el modo `reasoning=True` y el énfasis del entrenamiento en matemáticas lo hacen adecuado para resolución paso a paso de problemas y verificación de cálculos.
- Agentes multi-paso: el foco agéntico del SFT permite encadenar subtareas dentro de un flujo de trabajo, aunque la ausencia documentada de tool calling limita la integración con herramientas externas.
- Atención al cliente en mercados rusohablantes: conversaciones multi-turno en ruso con contexto largo para mantener el historial de la sesión.
- Servicio de contexto largo acelerado con vLLM: el soporte de vLLM (plugin Viridian 0.7.0 con vLLM 0.34.0) y la cabeza MTP permiten servir cargas de contexto largo con baja latencia en una H100.
- Investigación en arquitecturas híbridas: al publicarse recetas de entrenamiento, mezclas de datos y código de evaluación, es una base para reproducir y estudiar atención lineal, NoPE y Attention Residuals.
- Generación de código y documentación técnica bilingüe: uso conversacional en inglés y ruso, sin garantías específicas de rendimiento en código por falta de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor afirma que el modelo establece un nuevo estado del arte entre LLM híbridos densos de 8B y que logra 100 % de recall en NIAH de RULER a 256K, pero no se incluyen tablas numéricas de MMLU, HumanEval, GSM8K u otros en la información proporcionada.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16,6 GB solo para pesos del modelo principal (8,31B × 2 bytes), más la cabeza MTP (≈0,5 GB) y la caché KV; el repo completo ocupa 33,3 GB, lo que sugiere pesos en múltiples precisiones.
- GPU recomendada por el autor: una NVIDIA H100 80 GB para servir en BF16 con vLLM.
- Cabe en GPU de consumo: en BF16 no cabe en tarjetas de 16 GB; en cuantizaciones de 8 bits o 4 bits (no publicadas aún) sería viable en RTX 4090 o similares, pero no hay artefactos cuantizados en esta release.
- Despliegue: vLLM 0.34.0 con plugin Viridian 0.7.0 (Python 3.11.18) para servicio acelerado; Transformers con `trust_remote_code=True` para inferencia de referencia (la ruta KDA en PyTorch portable está pensada solo como referencia).
- Latencia y throughput: no disponibles; el autor declara más de 4× de aceleración en contexto largo para la variante Flash con QSA/SWA frente a la variante estándar.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, los modelos híbridos densos de ~8B con contexto largo más cercanos serían alternativas como Jamba o Zamba, pero no se han encontrado datos comparativos en la información disponible para establecer una tabla rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Viridian-1-8B-Preview-SFT | 8,31B densos + 250M MTP | 64K (nativo 256K, extensible 1M) | Apache 2.0 | Hugging Face |
| Alternativas híbridas ~8B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Versión preview: el autor advierte de que la release completa (mayor presupuesto de preentrenamiento, RL agéntico y cuantizaciones) está pendiente; el comportamiento puede cambiar sustancialmente.
- Idiomas limitados a inglés y ruso; no hay garantías en castellano ni en otros idiomas.
- No se documentan capacidades de tool calling ni function calling, lo que restringe su uso en pipelines agénticos con herramientas.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- Sesgos desconocidos: no se publica información sobre sesgos demográficos o culturales, ni sobre filtrado de datos.
- Requiere `trust_remote_code=True` y código personalizado (`custom_code`), lo que implica revisar el código del repositorio antes de ejecutarlo en producción.
- La ruta KDA en PyTorch portable es solo de referencia; para producción se recomienda vLLM con el plugin específico, lo que añade dependencia de versiones concretas (vLLM 0.34.0, Python 3.11.18).
- El contexto efectivo de este checkpoint SFT es 65.536 tokens, no los 256K de la arquitectura; para contexto largo real debe usarse la variante Flash o checkpoints posteriores.
- Licencia Apache 2.0 permite uso comercial, pero al ser un preview no hay compromiso de soporte ni de estabilidad de API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT
- Checkpoint de preentrenamiento: https://huggingface.co/ai-forever/Viridian-1-8B-Pretrain-Preview
- Midtraining 4K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-4K-Preview
- Midtraining 64K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-64K-Preview
- Midtraining 256K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Preview
- Midtraining 256K Flash: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Flash-Preview
- SFT Flash: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT-Flash
- Artículo en Habr (ruso): https://habr.com/ru/companies/sberbank/articles/1112484/
