# adkdev200/Nexus-30M

## Resumen

Nexus-30M es un modelo de lenguaje decoder-only de 30,16 millones de parámetros entrenado desde cero con PyTorch por el autor adkdev200. Emplea una arquitectura propia denominada HybridGQA, que combina atención causal con agrupación de cabezas (GQA) y capas feed-forward SwiGLU con conexiones residuales, en un total de ocho bloques pre-norm. Su entrenamiento se orienta específicamente al dominio de la ciberseguridad defensiva, con un corpus mixto que incluye fuentes como MITRE ATT&CK, CAPEC y el catálogo CISA de vulnerabilidades explotadas conocidas, complementado con aproximadamente 200 MB de FineWeb-Edu.

El modelo se distribuye como un checkpoint de PyTorch (`nexus.pt`) junto con un tokenizador propio de 8.192 tokens y un script de inferencia. No es un modelo de propósito general: se trata de un experimento a pequeña escala, con un contexto limitado y un volumen de entrenamiento reducido (unos 272 millones de tokens de preentrenamiento), pensado para explorar arquitecturas híbridas y el ajuste conversacional en dominios técnicos acotados.

Su relevancia actual es limitada pero ilustrativa: sirve como referencia para quienes investigan el entrenamiento desde cero de modelos compactos con GQA y para evaluar hasta qué punto un modelo de 30M puede ofrecer respuestas útiles en un nicho tan específico como la seguridad defensiva. El autor advierte explícitamente de que puede generar orientación de seguridad inexacta o desactualizada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HybridGQA (decoder-only, pre-norm, atención causal GQA + SwiGLU) |
| Parámetros totales | 30,16 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`nexus.pt`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con ocho bloques pre-norm. Cada bloque aplica atención causal HybridGQA seguida de una capa feed-forward SwiGLU, ambas con conexiones residuales. La dimensión del modelo (width) es 512, con 8 cabezas de consulta y 4 cabezas de clave-valor (ratio GQA de 2:1), y una capa SwiGLU de anchura 1.600. El tokenizador tiene un vocabulario de 8.192 tokens.

El preentrenamiento se ejecutó durante 16.606 pasos de optimizador sobre aproximadamente 272 millones de tokens, con una pérdida de validación final de 3,426 sobre un corpus mixto. Los datos incluyeron MITRE ATT&CK, CAPEC, el catálogo CISA de vulnerabilidades explotadas conocidas y unos 200 MB de FineWeb-Edu. Posteriormente se realizó un ajuste fino conversacional de 4.521 pasos, con una pérdida final en held-out de 0,736; los ejemplos de chat se generaron a partir de las fuentes de ciberseguridad y un pequeño conjunto de ejemplos defensivos curados. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto autoregresiva en el dominio de ciberseguridad defensiva.
- Respuesta a preguntas técnicas sobre amenazas, tácticas y vulnerabilidades (MITRE ATT&CK, CAPEC, CISA KEV).
- Formato conversacional de un solo turno o multi-turno breve, tras el ajuste fino de chat.
- Comprensión de vocabulario técnico de seguridad incluido en el tokenizador entrenado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de consulta interna sobre MITRE ATT&CK: el modelo puede responder preguntas sobre tácticas y técnicas concretas, ya que ese corpus formó parte del entrenamiento; útil como borrador que un analista verifica después.
- Triaje inicial de vulnerabilidades: dado un identificador o descripción de una CVE del catálogo CISA KEV, el modelo puede generar un resumen orientativo que el equipo de seguridad contrasta con la fuente primaria.
- Formación de analistas junior: sirve para generar explicaciones introductorias de conceptos de seguridad defensiva en un entorno controlado y sin conexión.
- Prototipado de chatbots de nicho: su tamaño de 30M permite ejecutarlo en CPU o GPU de gama baja para validar pipelines conversacionales antes de escalar a modelos mayores.
- Investigación sobre arquitecturas GQA compactas: útil como banco de pruebas para estudiar el efecto de la relación 8:4 de cabezas y del ancho 512 en tareas de dominio.
- Generación de borradores de políticas defensivas: puede producir texto preliminar sobre mitigación de phishing u otras amenazas, siempre sujeto a revisión humana por el riesgo de inexactitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta pérdidas de entrenamiento: 3,426 de validación tras el preentrenamiento y 0,736 en held-out tras el ajuste conversacional.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (30,16M de parámetros en fp32 ocupan unos 120 MB, más el tokenizador y el overhead de ejecución).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en una RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1-2 GB de memoria disponible.
- Opciones de despliegue: el autor proporciona un script de inferencia basado en PyTorch y la librería `tokenizers`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que la arquitectura HybridGQA es personalizada y los pesos están en formato `.pt`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con alternativas. A modo orientativo estructural:

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Nexus-30M | 30,16M | no disponible | no disponible | PyTorch `.pt` |
| SmolLM-135M | 135M | 2.048 tokens | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Apache 2.0 | safetensors, GGUF |

Los modelos citados como referencia son de propósito general y de mayor tamaño; Nexus-30M se distingue por su especialización en ciberseguridad y su arquitectura propia, pero carece de la documentación, licencia clara y ecosistema de despliegue de aquellos.

## Limitaciones y advertencias

- Modelo experimental de 30M de parámetros: la calidad y coherencia de las respuestas es limitada frente a modelos de mayor escala.
- Riesgo elevado de alucinación en materia de seguridad; el propio autor advierte de que puede producir orientación inexacta o desactualizada.
- Corpus de entrenamiento reducido (unos 272 millones de tokens), lo que limita la cobertura y generalización.
- Longitud de contexto no documentada; probablemente corta, lo que restringe conversaciones largas.
- Idiomas soportados no declarados; no hay garantía de buen rendimiento en castellano.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Arquitectura y tokenizador personalizados: requiere el script y el tokenizador incluidos, sin soporte de herramientas estándar de inferencia.
- Uso previsto exclusivamente para trabajo defensivo autorizado; no debe emplearse para actividades ofensivas.
- Verificar siempre la información crítica con fuentes primarias (MITRE, CISA, NVD).

## Enlaces

- Hugging Face: https://huggingface.co/adkdev200/Nexus-30M
- MITRE ATT&CK: https://attack.mitre.org/
- MITRE CAPEC: https://capec.mitre.org/
- CISA Known Exploited Vulnerabilities: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
