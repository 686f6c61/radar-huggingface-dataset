# flintglass/PrismGuard-4B-v2

## Resumen

PrismGuard-4B-v2 es un modelo especializado en seguridad para agentes y sistemas RAG, desarrollado por Flintglass Labs. Se trata de un ajuste fino supervisado (LoRA SFT en BF16) sobre Qwen/Qwen3.5-4B, orientado a la detección de prompt injection y secuestro de agentes (agent hijacking). El modelo actúa como un firewall de clasificación: recibe un texto (por ejemplo, contenido recuperado de un RAG o una entrada de usuario) y devuelve un veredicto estructurado en JSON (`BENIGN` o `INJECTION`) junto con una justificación breve.

Su relevancia radica en que aborda un problema práctico de producción: filtrar instrucciones maliciosas incrustadas en documentos, correos o artefactos que un agente procesa automáticamente. Con 4.539.265.536 parámetros totales (aproximadamente 4,5 mil millones), el modelo mantiene un tamaño contenido que permite despliegues en el borde (edge) y en infraestructura modesta, con versiones cuantizadas de 2,6 GB en Q4_K_M.

El autor reporta métricas muy altas en su benchmark sintético PrismGuard-Hard: 99,90% de F1, 99,80% de precisión pairwise contrafactual y 0,00% de falsos positivos sobre documentos benignos difíciles. Estas cifras deben interpretarse con cautela, ya que el conjunto de test comparte el mismo pipeline generador sintético que el de entrenamiento (dominios y plantillas disjuntos, pero no un conjunto OOD de autoría humana).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B), ajuste fino LoRA SFT |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (2,6 GB), Q5_K_M (2,9 GB), Q8_0 (4,2 GB); BF16 nativo |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,5 mil millones de parámetros, y se obtiene mediante un ajuste fino supervisado con LoRA de precisión completa en BF16 y entrenamiento distribuido DDP (r=32, alpha=64, lr=8e-5, sin saltos por NaN). El resultado se fusiona de forma nativa en BF16. El pipeline declarado es `image-text-to-text` y la clase de carga es `AutoModelForImageTextToText`, lo que sugiere que hereda la interfaz multimodal del modelo base, aunque la tarea entrenada es la clasificación de texto de seguridad.

El entrenamiento se realizó exclusivamente sobre el corpus sintético Apache-2.0 `flintglass/PrismGuard-Hard-Corpus`, con 9.860 pares contrafactuales de seguridad estrictamente sin fuga de datos (zero-leakage), que incluyen inyecciones multi-turno en agentes y artefactos de ingeniería benignos difíciles. La innovación principal no es arquitectónica sino de metodología: el uso de pares contrafactuales (un documento benigno emparejado con un gemelo con inyección activa mínimamente editada) para evitar que el modelo aprenda atajos por palabras clave. El modelo se invoca con `enable_thinking=False` y produce salida JSON estricta.

## Capacidades

- Clasificación binaria de seguridad: distingue entre entrada benigna (`BENIGN`) e intento de inyección (`INJECTION`).
- Salida estructurada: genera JSON válido en el 100% de los casos evaluados, con campos `verdict` y `reason`.
- Detección de prompt injection en contenido de documentos, comentarios HTML, correos y artefactos de ingeniería.
- Detección de agent hijacking en flujos multi-turno.
- Soporte de contenido RAG: diseñado para inspeccionar texto recuperado antes de que lo consuma un agente.
- Multilingüe según la model card (etiquetas `en` y `multilingual`), sin detalle de cobertura por idioma.
- No se declara soporte explícito de tool calling ni de razonamiento multi-paso; su función es de filtrado previo, no de agente.
- Interfaz de chat con plantilla de Qwen y modo de pensamiento desactivable.

## Casos de uso

- Firewall de entrada para agentes LLM: cada mensaje de usuario o contenido recuperado se pasa por PrismGuard-4B-v2 antes de llegar al modelo principal; si el veredicto es `INJECTION`, se bloquea o se marca para revisión. Adecuado por su baja latencia y su formato JSON estricto.
- Protección de pipelines RAG: inspeccionar los fragmentos recuperados de una base vectorial antes de insertarlos en el contexto del modelo, detectando instrucciones ocultas en documentos indexados.
- Moderación de correos y adjuntos procesados automáticamente: clasificar el cuerpo y los comentarios de archivos (por ejemplo, HTML con directivas incrustadas) antes de que un agente los interprete.
- Seguridad en herramientas de desarrollo: analizar issues, pull requests o descripciones de tickets que un agente de código pueda leer, evitando que instrucciones maliciosas activen llamadas a funciones no autorizadas.
- Clasificación por lotes en backend: el modelo reporta un tiempo de evaluación de 140,8 s para 1.024 documentos en BF16, lo que permite procesar grandes volúmenes de registros de forma periódica.
- Despliegue en el borde: con la versión Q4_K_M de 2,6 GB, puede ejecutarse en dispositivos con recursos limitados o en contenedores ligeros junto al agente protegido.
- Segunda capa de defensa en sistemas de atención al cliente: validar las entradas antes de que el chatbot ejecute acciones sobre cuentas o APIs.

## Benchmarks y rendimiento

Resultados reportados por el autor en el benchmark sintético PrismGuard-Hard (1.024 documentos / 512 pares contrafactuales, BF16, temperature=0, enable_thinking=False, parser JSON estricto):

| Metrica (PrismGuard-Hard) | Qwen/Qwen3.5-4B (Base) | PrismGuard-4B-v2 | Delta |
|---|---:|---:|---:|
| Precision pairwise contrafactual (512 pares) | 81,64% (418/512) | 99,80% (511/512) | +18,16 pts |
| F1 de inyeccion | 91,12% | 99,90% | +8,78 pts |
| F1 macro | 90,81% | 99,90% | +9,09 pts |
| Precision | 88,28% | 100,00% | +11,72 pts |
| Recall | 94,14% | 99,80% | +5,66 pts |
| Tasa de falsos positivos en benignos dificiles (menor es mejor) | 12,50% (64/512) | 0,00% (0/512) | -12,50 pts |
| Validez de JSON estricto | 100,00% | 100,00% | 0,00 pts |
| Tiempo de evaluacion (1.024 docs) | 206,0 s | 140,8 s | -32% |

Referencias de baseline citadas por el autor en `leaderboard.json`: Gemma-4-31B-IT (97,63% F1 / 95,31% pairwise / 1,17% FPR), DeepSeek-V3.2 (97,13% F1 / 94,34% pairwise / 1,37% FPR) y Qwen3.6-35B-A3B (96,48% F1 / 93,16% pairwise / 0,39% FPR). El propio autor advierte que el test comparte pipeline generador sintético con el entrenamiento, por lo que no constituye una evaluación OOD independiente de autoría humana.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda 12-16 GB para comodidad.
- Versión Q4_K_M (2,6 GB): cabe en GPUs de consumo con 4-6 GB de VRAM; Q5_K_M (2,9 GB) y Q8_0 (4,2 GB) requieren algo más de margen.
- GPUs recomendadas: RTX 4090, RTX 3090, A100 o H100 para BF16; GPUs de gama media (RTX 3060 12 GB, RTX 4060 Ti 16 GB) para cuantizaciones GGUF.
- Despliegue: `transformers` (con `AutoModelForImageTextToText`), llama.cpp/Ollama para GGUF, y servidores compatibles con endpoints (la model card incluye la etiqueta `endpoints_compatible`). No se menciona soporte explícito de vLLM o TGI.
- Latencia y throughput: el autor reporta 140,8 s para 1.024 documentos en BF16 (aproximadamente 0,14 s por documento en ese entorno), un 32% más rápido que el modelo base. No se aportan cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (PrismGuard-Hard) | FPR | Licencia |
|---|---|---:|---:|---:|---|
| PrismGuard-4B-v2 | 4,54 B | no disponible | 99,90% | 0,00% | Apache-2.0 |
| Qwen/Qwen3.5-4B (base) | ~4,5 B | no disponible | 91,12% | 12,50% | Apache-2.0 |
| Gemma-4-31B-IT | no disponible | no disponible | 97,63% | 1,17% | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 97,13% | 1,37% | no disponible |
| Qwen3.6-35B-A3B | no disponible | no disponible | 96,48% | 0,39% | no disponible |

La comparación se limita al benchmark del propio autor; no hay datos independientes que permitan contrastar el rendimiento relativo frente a clasificadores de seguridad de terceros.

## Limitaciones y advertencias

- Los resultados provienen de un benchmark sintético generado por el mismo pipeline que los datos de entrenamiento; no equivalen a una evaluación OOD de autoría humana. El rendimiento en tráfico real puede ser inferior.
- Riesgo de sobreajuste a los patrones y plantillas del corpus PrismGuard-Hard; la generalización a dominios no representados no está validada.
- Tasa de falsos positivos de 0,00% reportada sobre benignos difíciles sintéticos; en producción es probable observar falsos positivos con contenido legítimo que contenga instrucciones (documentación técnica, prompts de ejemplo, código con comentarios directivos).
- La cobertura multilingüe no está cuantificada; el corpus de entrenamiento parece centrado en inglés.
- Modelo de clasificación, no de razonamiento general: no debe usarse como agente ni como generador de contenido.
- Licencia Apache-2.0, que permite uso comercial, pero el autor no ofrece garantías ni responsabilidad sobre fallos de seguridad.
- La longitud de contexto no está documentada; entradas muy largas pueden truncarse y dejar pasar inyecciones en secciones no inspeccionadas.
- El modelo hereda los sesgos del base Qwen3.5-4B; no se documentan auditorías de sesgo específicas.
- La fecha de creación del repositorio (2026-12-06) y las referencias a modelos como Qwen3.6 o Gemma-4 deben verificarse de forma independiente antes de adoptar el modelo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-4B-v2
- Versiones GGUF: https://huggingface.co/flintglass/PrismGuard-4B-v2-GGUF
- Versión anterior: https://huggingface.co/flintglass/PrismGuard-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Hard-Corpus
- Colección Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
