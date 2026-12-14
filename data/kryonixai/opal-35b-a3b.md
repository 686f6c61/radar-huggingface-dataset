# KryonixAI/Opal-35B-A3B

## Resumen

Kryonix Opal-35B-A3B es una cuantización mixta de precisión del modelo Qwen4-35B-A3B, desarrollada por KryonixAI. No se trata de un modelo entrenado desde cero ni de un fine-tuning: el autor ha aplicado una receta de cuantización informada por análisis de sensibilidad a nivel de tensor, perfilado de activaciones y mediciones de enrutamiento de expertos sobre los pesos originales en BF16. El resultado es un checkpoint de 62,7 GB que reduce el peso original de 113,6 GB a 4,455 bits por peso (BPW) en el núcleo del modelo.

La arquitectura subyacente es un MoE híbrido DeltaNet / Sparse Attention con 256 expertos enrutados por capa, activación top-8 más un experto compartido, y una ventana de contexto de 262.144 tokens. El checkpoint completo declara 56,8B parámetros, de los cuales 36,34B constituyen el núcleo cuantizado y 20,5B corresponden a una memoria condicional de n-gramas que permanece en BF16 y reside en SSD. Los parámetros activos nominales son aproximadamente 3B por token.

La relevancia de esta ficha es doble. Por un lado, documenta un formato de cuantización propietario que exige un motor de inferencia específico (Kryonix Inference Engine), lo que rompe la portabilidad habitual de GGUF o safetensors estándar. Por otro, el autor publica benchmarks preliminares que sitúan la media en 91,92% frente al 89,75% del BF16 original, una afirmación que el propio autor matiza indicando que no establece superioridad consistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido DeltaNet / Sparse Attention |
| Parametros totales | 56,8B (checkpoint completo); 36,34B núcleo |
| Parametros activos | ~3B por token (nominal) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Mixta: INT4 (expertos enrutados, group size 64), 8-bit (expertos compartidos, proyecciones DeltaNet con protección AWQ de canales), 6-bit (atención, embeddings), 4-bit (LM head con 100 filas BF16 protegidas), BF16 (router gates, memoria de n-gramas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de Kryonix (requiere Kryonix Inference Engine); no compatible con GGUF convencional |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas DeltaNet (un mecanismo de atención lineal recurrente) con capas de atención dispersa, todo dentro de un esquema Mixture-of-Experts. Cada capa MoE contiene 256 expertos enrutados con activación top-8 más un experto compartido siempre activo, lo que da lugar a unos 3B parámetros activos por token sobre un núcleo de 36,34B. Adicionalmente, el checkpoint incorpora 20,5B parámetros de memoria condicional de n-gramas que se mantienen en BF16 y residen en SSD, un componente poco habitual que probablemente actúe como caché de contexto o memoria de recuperación.

No se ha realizado entrenamiento ni fine-tuning adicional sobre el modelo base. La contribución de Kryonix es exclusivamente de cuantización e inferencia: una receta mixta de precisión derivada de análisis de sensibilidad por tensor, perfilado de activaciones y mediciones del enrutamiento de expertos. Según el autor, todos los tensores están contemplados en la receta. La precisión resultante es de 4,455 BPW sobre el núcleo, excluyendo la memoria de n-gramas en BF16. El autor reconoce que el modelo no es numéricamente sin pérdidas: el error relativo de Frobenius medio frente a la referencia BF16 es de 0,1522, frente a un suelo de ruido BF16 medido de 0,054, con la mayor parte del error concentrada en los expertos enrutados y en el LM head.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con un modo de esfuerzo de razonamiento configurable (XHigh recomendado por el autor).
- Razonamiento matemático de competición: los benchmarks reportados incluyen AIME 2025 y AIME 2026.
- Generación de código: evaluado en HumanEval con 98,78% según el autor.
- Seguimiento de instrucciones: evaluado en IFEval con 87,12%.
- Conocimiento general y razonamiento experto: evaluado en MMLU-Pro (84,29%) y GPQA Diamond (88,00%).
- Ventana de contexto muy larga de 262.144 tokens, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles explícitamente, aunque el modo de razonamiento XHigh sugiere soporte para cadenas de pensamiento largas.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Razonamiento matemático y científico asistido: el modelo puede abordar problemas de nivel competición (AIME, GPQA) con cadenas de razonamiento extensas, gracias al modo XHigh y a su ventana de 262.144 tokens que permite mantener derivaciones largas en contexto.
- Generación y revisión de código en pipelines: con un HumanEval reportado de 98,78%, es adecuado para autocompletado, generación de tests y revisión de parches, siempre que se integre a través del motor de Kryonix.
- Análisis de documentación técnica extensa: la ventana de 262.144 tokens permite procesar repositorios completos, especificaciones o expedientes legales en una sola pasada sin troceado.
- Asistentes de investigación con contexto largo: útil para resumir literatura científica, comparar papers y mantener estado de una investigación multi-sesión, apoyándose en la memoria condicional de n-gramas.
- Evaluación de modelos y reproducibilidad: el checkpoint sirve como referencia para estudiar el impacto de la cuantización mixta sobre las capacidades del modelo original, dado que el autor publica la receta por componente y las métricas de error de Frobenius.
- Despliegue en entornos con restricciones de memoria: al reducir el peso de 113,6 GB a 62,7 GB, permite ejecutar un MoE de 36B en hardware donde el BF16 no cabría, a costa de depender del motor propietario.
- Tutoría y explicación de conceptos técnicos: el seguimiento de instrucciones medido en IFEval (87,12%) y el conocimiento experto en MMLU-Pro lo hacen apto para generar explicaciones estructuradas y adaptadas a distintos niveles.

## Benchmarks y rendimiento

Evaluados con el Kryonix Inference Engine, esfuerzo de razonamiento XHigh y temperatura 1,0. El autor advierte que las referencias BF16 externas provienen de evaluaciones de terceros y pueden usar protocolos distintos; la evaluación cubre 514 problemas y prompts, con subconjuntos en GPQA Diamond, IFEval y MMLU-Pro.

| Benchmark | Kryonix Opal | Original BF16 |
|---|---:|---:|
| AIME 2026 | 100,00% | 94,00% |
| AIME 2025 | 93,33% | 96,90% |
| HumanEval | 98,78% | 92,07% |
| GPQA Diamond | 88,00% | 88,00% |
| IFEval | 87,12% | 82,60% |
| MMLU-Pro | 84,29% | 84,90% |
| Media | 91,92% | 89,75% |

El autor indica que las evaluaciones de LiveCodeBench, SWE-bench Verified y Terminal-Bench están en curso y no se han publicado resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 62,7 GB en disco; el núcleo cuantizado a 4,455 BPW sobre 36,34B parámetros ronda los 20,2 GB, pero la memoria de n-gramas en BF16 (20,5B parámetros) reside en SSD y requiere espacio de almacenamiento rápido, no VRAM.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del núcleo, una GPU de 24 GB podría ser suficiente para el núcleo, pero la memoria de n-gramas en SSD y el motor propietario condicionan el despliegue.
- ¿Cabe en GPU de consumo? No confirmado. El núcleo cuantizado podría caber en GPUs de 24 GB, pero no hay datos oficiales del motor sobre requisitos mínimos.
- Opciones de despliegue: exclusivamente Kryonix Inference Engine. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que usa un formato de cuantización y runtime propietarios.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Kryonix Opal-35B-A3B | 56,8B totales, ~3B activos | 262.144 | Apache 2.0 | Propietario (Kryonix Engine) |
| Qwen4-35B-A3B (BF16) | 56,8B totales, ~3B activos | 262.144 | Apache 2.0 | Safetensors estándar |
| Alternativas cuantizadas GGUF del mismo modelo base | no disponible | 262.144 | Apache 2.0 | GGUF (llama.cpp, Ollama) |

La comparación directa con otras cuantizaciones del mismo modelo base no está disponible en la información proporcionada. La diferencia clave frente al BF16 original es el tamaño (62,7 GB frente a 113,6 GB) y la dependencia de un runtime propietario.

## Limitaciones y advertencias

- El modelo no es numéricamente sin pérdidas: error relativo de Frobenius de 0,1522 frente a un suelo de ruido de 0,054, concentrado en expertos enrutados y LM head.
- Los benchmarks son preliminares y el propio autor reconoce que no establecen superioridad consistente sobre el BF16 original; de hecho, AIME 2025 y MMLU-Pro empeoran ligeramente.
- Dependencia total del Kryonix Inference Engine: no se puede ejecutar con herramientas estándar del ecosistema (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad y la auditoría del runtime.
- La memoria condicional de n-gramas requiere almacenamiento SSD, lo que añade latencia y complejidad operativa en producción.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe más allá de lo que herede del modelo base.
- No hay información sobre sesgos, alucinación o comportamiento en dominios sensibles.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del motor propietario puede introducir restricciones adicionales no especificadas en la model card.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KryonixAI/Opal-35B-A3B
- Organización KryonixAI: https://huggingface.co/KryonixAI
- Kryonix Inference Engine (descarga): https://ai.kryonix.be/welcome
- Kryonix Inference Engine (información): https://ai.kryonix.be/engine
