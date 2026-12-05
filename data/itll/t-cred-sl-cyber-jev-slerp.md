# ITLL/T-CRED-SL-cyber-jev-SLERP

## Resumen

T-CRED-SL-cyber-jev-SLERP es un modelo de lenguaje resultado de una fusión mediante el método SLERP (spherical linear interpolation) de dos modelos preentrenados: Quicksort-fr/T-CRED-SL y sdmlai/cyber-jev. Lo publica el usuario ITLL en Hugging Face bajo licencia Apache 2.0. Por su tamaño (alrededor de 56 millones de parámetros, según los pesos en safetensors) y su modelo base original (microsoft/MiniLM-L12-H384-uncased), se trata de un encoder de tipo cross-encoder orientado a tareas de clasificación y puntuación, no a la generación libre de texto.

La relevancia del modelo reside en su doble orientación: por un lado, las etiquetas y datasets asociados apuntan a seguridad de aplicaciones web (WAF, inyección SQL, XSS, prompt injection, phishing) y, por otro, a la evaluación de sistemas RAG (consistencia factual, atribución de evidencia, detección de alucinaciones, answerability). Es, por tanto, una pieza pensada para actuar como clasificador o scorer dentro de pipelines de seguridad y de evaluación de recuperación aumentada, más que como un asistente conversacional.

Al ser una fusión de modelos pequeños (encoder MiniLM), su atractivo práctico es el coste de inferencia muy bajo y la posibilidad de desplegarse en CPU o GPU de consumo. No obstante, la información pública disponible es escasa: no hay model card detallada más allá de la descripción de la fusión, no se han publicado benchmarks y no se especifican idiomas soportados ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo cross-encoder (derivado de MiniLM-L12-H384) |
| Parametros totales | 56.085.137 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el base MiniLM-L12-H384 soporta 512 tokens, no confirmado para esta fusión) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; existen referencias a ONNX en los tags) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (también se menciona ONNX en los tags) |

## Arquitectura y entrenamiento

El modelo es una fusión SLERP de dos checkpoints: Quicksort-fr/T-CRED-SL y sdmlai/cyber-jev. La técnica SLERP interpola esféricamente los pesos de ambos modelos para producir un tercero que combina características de los originales, sin un entrenamiento adicional explícito documentado. Ambos modelos de origen descienden, según los metadatos, de microsoft/MiniLM-L12-H384-uncased, un encoder de 12 capas y 384 dimensiones ocultas, lo que explica el tamaño de 56 millones de parámetros.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF, DPO o ajuste supervisado posteriores a la fusión. Los datasets citados en los metadatos abarcan tres bloques: seguridad web (CSIC2010, web-attacks, ai-waf-dataset, prompt injection, jailbreak, phishing), evaluación de RAG y atribución (VitaminC, AttributionBench, SQuAD v2, MS MARCO) y NLI/paráfrasis (MultiNLI, WANLI, ANLI, PAWS). No hay innovaciones técnicas documentadas como decodificación especulativa o atención lineal; al ser un encoder, no aplica decodificación autoregresiva.

## Capacidades

- Clasificación y puntuación de entradas para detección de ataques web: inyección SQL, XSS y patrones de WAF.
- Detección de prompt injection y jailbreak en entradas de usuario.
- Clasificación de URLs de phishing.
- Evaluación de sistemas RAG: consistencia factual, corrección de respuesta, equivalencia semántica y answerability.
- Atribución de evidencia y evaluación de citas (evidence grounding, citation evaluation).
- Detección de alucinaciones en respuestas generadas.
- Razonamiento de tipo NLI (entailment, neutral, contradiction) y paráfrasis.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible (no es un modelo generativo).
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Firewall de aplicaciones web (WAF) basado en modelo: usar el cross-encoder para puntuar peticiones HTTP y payloads sospechosos y bloquear inyección SQL o XSS; su tamaño reducido permite inferencia en línea con latencia baja.
- Filtro de prompt injection en aplicaciones LLM: clasificar las entradas de usuario antes de pasarlas al modelo generativo, bloqueando instrucciones maliciosas o intentos de jailbreak.
- Detección de phishing en URLs: puntuar enlaces entrantes en un sistema de correo o mensajería para marcar dominios sospechosos.
- Evaluación automática de pipelines RAG: medir consistencia factual y corrección de respuestas frente a la evidencia recuperada, integrando el modelo como métrica en un harness de evaluación.
- Detección de alucinaciones en producción: comparar la respuesta generada con el contexto recuperado y asignar una puntuación de atribución para alertar sobre respuestas no respaldadas.
- Evaluación de answerability: determinar si el contexto recuperado contiene información suficiente para responder a la pregunta, útil para decidir si el sistema debe abstenerse.
- Clasificación de pares pregunta-respuesta para re-ranking en búsqueda: usar el cross-encoder como re-ranker en MS MARCO o dominios similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (56 M de parámetros, unos 224 MB de pesos), y aproximadamente 112 MB en FP16 o menos en cuantizaciones de 8 bits.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GTX 1660 son más que suficientes.
- Cabe en GPU de consumo y también en CPU; es viable en entornos edge y contenedores ligeros.
- Opciones de despliegue: ONNX Runtime (se menciona ONNX en los tags), PyTorch nativo, y servidores de inferencia ligeros; no se documenta soporte específico de vLLM o llama.cpp (no aplica a un encoder de este tamaño).
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño, se espera latencia de milisegundos en CPU y throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ITLL/T-CRED-SL-cyber-jev-SLERP | 56 M | no disponible | Cross-encoder seguridad/RAG | apache-2.0 | Hugging Face |
| microsoft/MiniLM-L12-H384-uncased | 33 M | 512 tokens | Encoder general | MIT | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | ~22 M | 512 tokens | Re-ranking | apache-2.0 | Hugging Face |
| BAAI/bge-reranker-base | ~278 M | 512 tokens | Re-ranking | MIT | Hugging Face |

La comparación se basa en la categoría funcional (encoders/cross-encoders pequeños para clasificación y re-ranking); no hay datos de rendimiento de este modelo que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo puntuaciones o clasificaciones; no debe usarse como asistente.
- No hay benchmarks publicados, por lo que su calidad real frente a los modelos base o alternativas es desconocida.
- La fusión SLERP no garantiza que se conserven las capacidades de ambos modelos originales; puede haber degradación en alguna de las tareas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí riesgo de falsos positivos y falsos negativos en las clasificaciones de seguridad.
- Idiomas soportados no documentados; probablemente herede el sesgo hacia inglés de MiniLM, lo que limita su uso en castellano sin validación previa.
- Sesgos conocidos: no documentados; los datasets de seguridad y NLI pueden introducir sesgos de dominio y de anotación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base y de los datasets citados antes de un despliegue en producción.
- La model card es mínima; no hay información sobre calibración, umbrales recomendados ni evaluación de robustez frente a ataques adversariales.
- El repositorio tiene muy pocas descargas y likes, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/T-CRED-SL-cyber-jev-SLERP
- Modelo base: https://huggingface.co/microsoft/MiniLM-L12-H384-uncased
- Modelo base de la fusión: https://huggingface.co/Quicksort-fr/T-CRED-SL
- Modelo base de la fusión: https://huggingface.co/sdmlai/cyber-jev
- Herramienta de fusión: https://github.com/arcee-ai/mergekit
