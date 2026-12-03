# mradermacher/Neural-1-Verify-GGUF

## Resumen

Neural-1-Verify es un modelo de lenguaje especializado en verificación de afirmaciones (fact-checking) y detección de alucinaciones, desarrollado por Softsasi. Se construye sobre la arquitectura Qwen2 (etiqueta `qwen2` en la model card) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Con 1.543.714.304 parámetros totales (aproximadamente 1,54 mil millones), se posiciona como un modelo compacto orientado a una tarea concreta: evaluar si una afirmación es verificable y determinar su veracidad a partir de evidencia.

La versión aquí descrita es la cuantización GGUF realizada por mradermacher a partir del modelo base `Softsasi/Neural-1-Verify`. El repositorio incluye un conjunto amplio de cuantizaciones estáticas (desde Q2_K hasta f16), lo que facilita el despliegue en hardware modesto, incluidas GPUs de consumo. El modelo se ha afinado sobre el dataset propio `Softsasi/Neural-1-Verify-Dataset` y sobre el corpus FEVER, referencia estándar en la investigación de verificación de hechos.

Su relevancia actual radica en la necesidad creciente de mecanismos automáticos de control de factualidad en pipelines de generación aumentada por recuperación (RAG) y en sistemas conversacionales. Un modelo pequeño y especializado como este puede integrarse como verificador intermedio para filtrar respuestas antes de mostrarlas al usuario, con un coste computacional muy inferior al de un modelo generalista de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 (~1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen2, un transformer decoder-only con atención causal estándar. No se dispone de información detallada sobre el número de capas, dimensiones ocultas, número de cabezas de atención ni longitud de contexto nativa en la información proporcionada. La model card del repositorio GGUF no incluye estos detalles técnicos, que probablemente figuren en la ficha del modelo original `Softsasi/Neural-1-Verify`.

El entrenamiento se realizó sobre el dataset `Softsasi/Neural-1-Verify-Dataset` combinado con el corpus FEVER (Fact Extraction and VERification), un benchmark de referencia para verificación de afirmaciones basado en evidencia de Wikipedia. Las etiquetas de la model card indican el uso de `unsloth` y `trl`, lo que sugiere un ajuste fino supervisado (SFT) y posiblemente optimización con preferencias (DPO/RLHF), aunque no se especifica el método exacto ni el volumen de tokens de entrenamiento. La especialización está claramente orientada a tareas de clasificación y razonamiento sobre evidencia: verificación de afirmaciones, detección de alucinaciones y fact-checking conversacional.

## Capacidades

- Verificación de afirmaciones (claim verification): evalúa si una declaración está respaldada, refutada o es insuficiente según la evidencia disponible.
- Detección de alucinaciones: identifica respuestas factualmente incorrectas o no sustentadas en fuentes.
- Fact-checking conversacional: soporta interacción multi-turno para refinar la verificación con contexto adicional.
- Razonamiento sobre evidencia: capacidad de contrastar afirmaciones con pasajes de texto de referencia (estilo FEVER).
- Generación de texto: al ser un modelo de lenguaje completo, puede producir explicaciones y justificaciones de sus veredictos.
- Soporte multilingüe: limitado al inglés según la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no documentadas.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Verificación en pipelines RAG: integrar el modelo como paso de validación tras la recuperación de documentos y la generación de respuesta, comprobando si cada afirmación generada está respaldada por los pasajes recuperados. Su tamaño de 1,54 B permite ejecutarlo en la misma GPU que el generador principal sin agotar la VRAM.
- Moderación de contenido factual en foros o redes: clasificar automáticamente publicaciones como verificadas, refutadas o no verificables contra una base de conocimiento, usando la cuantización Q4_K_M (1,1 GB) para procesar grandes volúmenes en CPU o GPU de gama baja.
- Control de calidad en generación de artículos: antes de publicar contenido generado por IA, pasar cada frase por el verificador contra las fuentes citadas para reducir el riesgo de alucinaciones.
- Asistente de fact-checking para periodistas: el modelo puede recibir una afirmación y un conjunto de extractos de evidencia y devolver un veredicto razonado, sirviendo como primera pasada en flujos de verificación editorial.
- Detección de alucinaciones en atención al cliente: en un chatbot corporativo, verificar las respuestas del modelo generativo contra la base de conocimiento interna antes de enviarlas al usuario, descartando o marcando las no sustentadas.
- Evaluación automática de datasets: usar el modelo para etiquetar pares afirmación-evidencia en corpus de entrenamiento o benchmarks, agilizando la anotación de datos para verificación factual.
- Filtrado en buscadores y motores de respuesta: puntuar la factualidad de fragmentos recuperados antes de presentarlos como "respuesta directa", mejorando la precisión percibida del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,8 GB (Q2_K) y 3,2 GB (f16). La cuantización Q4_K_M ocupa 1,1 GB, y Q8_0 unos 1,7 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones Q4/Q5. Una RTX 3060, RTX 4060, GTX 1660 o incluso una GPU integrada moderna pueden ejecutar el modelo en Q4_K_M.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones. La f16 (3,2 GB) cabe en GPUs con 4 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (TGI) para el modelo base en safetensors, y vLLM para la versión sin cuantizar. El formato GGUF es directamente compatible con llama.cpp y Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño (1,54 B de parámetros), se espera un throughput alto en GPU de consumo, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Formato |
|---|---|---|---|---|---|
| Neural-1-Verify (este) | ~1,54 B | no disponible | Verificación de afirmaciones / detección de alucinaciones | Apache 2.0 | GGUF, safetensors |
| Qwen2-1.5B-Instruct | ~1,54 B | 32 768 tokens (modelo base Qwen2) | Generación generalista e instrucciones | Apache 2.0 | safetensors, GGUF |
| MiniCheck (familia) | ~0,4 B | no disponible | Verificación factual eficiente | MIT / Apache 2.0 (según variante) | safetensors |
| FEVER baseline (BERT-large) | ~0,34 B | 512 tokens | Clasificación FEVER | Apache 2.0 | safetensors |

Nota: los datos de contexto de Qwen2-1.5B-Instruct corresponden a la arquitectura base Qwen2 y no se confirman para este modelo afinado. La comparación con MiniCheck y el baseline BERT se ofrece como referencia de categoría; no se dispone de métricas comparativas publicadas para Neural-1-Verify.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre FEVER y un dataset propio, puede heredar sesgos de cobertura temática (predominio de temas de Wikipedia en inglés) y de dominio (política, ciencia, historia). No se documentan evaluaciones de sesgo.
- Riesgo de alucinación: aunque el modelo está diseñado para detectar alucinaciones, sigue siendo un modelo generativo y puede producir veredictos incorrectos o justificaciones inventadas, especialmente con evidencia ambigua o contradictoria.
- Limitación de idioma: solo soporta inglés según la model card; su uso en castellano u otros idiomas no está validado y probablemente degrade su precisión.
- Limitación de contexto: no se especifica la longitud de contexto; para tareas de verificación con pasajes largos, conviene comprobar el límite real en el modelo base antes de desplegarlo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, pero exige mantener el aviso de licencia y no ofrece garantías. Verificar la licencia del modelo base original por si hubiera condiciones adicionales.
- Caveat para producción: las cuantizaciones Q2_K y Q3_K_M pueden degradar la precisión en una tarea sensible a matices como la verificación factual; se recomienda Q4_K_M o superior para uso en producción.
- Fecha de creación del repositorio (2026-11-30) y actualización (2026-12-02): verificar que el modelo base no haya sido retirado o actualizado desde entonces.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/Neural-1-Verify-GGUF
- Modelo base: https://huggingface.co/Softsasi/Neural-1-Verify
- Dataset de entrenamiento: https://huggingface.co/datasets/Softsasi/Neural-1-Verify-Dataset
- Dataset FEVER: https://huggingface.co/datasets/fever/fever
- Página de descargas del cuantizador: https://hf.tst.eu/model#Neural-1-Verify-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
