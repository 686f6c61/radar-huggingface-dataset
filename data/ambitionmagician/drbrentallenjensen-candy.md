# ambitionmagician/drbrentallenjensen-candy

## Resumen

`drbrentallenjensen-candy` es un modelo de lenguaje especializado en elaboración histórica de dulces, publicado por Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research dentro de su línea Deep Archives. Se trata de un fine-tune LoRA de Qwen2.5-1.5B-Instruct entrenado exclusivamente con textos de confitería de dominio público (recetarios históricos, tratados sobre cocción del azúcar, técnicas de tirado y moldeado).

El modelo está pensado para responder preguntas sobre técnicas tradicionales de confitería usando el vocabulario y los estadios de azúcar propios de la época, en lugar de paráfrasis modernas. Su distribución principal es un único archivo GGUF en cuantización Q4_K_M, listo para ejecutarse con Ollama o llama.cpp, lo que lo convierte en un especialista ligero (1.543.714.304 parámetros) y fácil de desplegar en hardware de consumo.

Su relevancia actual es acotada pero clara: demuestra un patrón de publicación de modelos de nicho entrenados sobre corpus de dominio público con evaluación contra el modelo base en un conjunto de examen sellado, y con licencia Apache-2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct, fine-tune LoRA) |
| Parametros totales | 1.543.714.304 (según metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros aproximadamente. Sobre esa base se aplicó un fine-tune LoRA con rangos y dimensiones declaradas: matrices q/v, r=8, alpha=16. Posteriormente los adaptadores se fusionaron con los pesos base y el resultado se cuantizó a GGUF Q4_K_M.

El corpus de entrenamiento son únicamente textos de confitería de dominio público, con vocabulario histórico sobre estadios de almíbar, temperaturas de trabajo, cristalización, tirado y moldeado. El autor indica que el 15% final de cada libro fuente se reservó antes del entrenamiento para construir un examen sellado de 50 preguntas retenidas. No se menciona en la información disponible el número de tokens de entrenamiento ni el uso de RLHF, DPO u otras técnicas de alineación adicionales.

## Capacidades

- Generación de texto en inglés orientada a preguntas y respuestas sobre confitería histórica.
- Conocimiento de terminología de época: estadios del azúcar, temperaturas de cocción, técnicas de tirado, cristalización, cremas y caramelos.
- Conversación multi-turno básica (el modelo base es instruct, aunque la información no detalla ajustes conversacionales adicionales del especialista).
- Capacidad de seguir instrucciones heredada del modelo base Qwen2.5-1.5B-Instruct.
- No se documentan capacidades de tool calling, visión, audio ni modo de razonamiento extendido específico en la información disponible.
- Soporte multilingüe limitado declarado en inglés únicamente.

## Casos de uso

- Consulta de técnicas históricas de confitería: el modelo responde con el vocabulario de época a preguntas sobre estadios del almíbar o procedimientos de tirado, útil para historiadores de la alimentación y recreacionistas.
- Digitalización y enriquecimiento de recetarios antiguos: permite resolver preguntas sobre referencias terminológicas en manuscritos o tratados digitalizados de dominio público sin aplicar paráfrasis modernizantes.
- Museos y exposiciones temáticas: asistente de consulta para piezas y demostraciones de oficios históricos donde se necesita contextualizar técnicas pasadas.
- Educación en historia culinaria: apoyo como fuente interactiva para cursos que estudien la evolución de la repostería y sus vocabularios técnicos.
- Recreacionismo y cocina histórica: asesoría sobre interpretaciones de recetas antiguas a nivel de terminología y procesos (no de seguridad alimentaria).
- Prototipado ligero en local: ejecución en Ollama o llama.cpp para pruebas de concepto en entornos con GPU de consumo, gracias al tamaño de 1,5B parámetros en Q4_K_M.
- Base para un asistente temático sobre el corpus Deep Archives: como punto de partida para construir herramientas de recuperación y explicación de textos públicos sobre oficios históricos.

## Benchmarks y rendimiento

El autor publica resultados de un examen sellado de 50 preguntas retenidas:

| Metrica | Modelo base (Qwen2.5-1.5B-Instruct) | Fine-tune |
|---|---|---|
| F1 en examen sellado | 0,126 | 0,243 |
| Comparación cara a cara | 37 victorias, 9 derrotas, 4 empates para el fine-tune | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: en torno a 1 GB de pesos, más overhead de contexto y KV cache (dependiente de la longitud de contexto efectiva).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM puede ejecutarlo cómodamente; tarjetas de gama media y alta (RTX 3060, RTX 4090, A100, H100) lo ejecutan sin problemas, sobrando capacidad.
- Cabe en GPU de consumo: sí, incluso en tarjetas integradas o CPU con cuantización Q4_K_M.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-candy`), llama.cpp y servidores compatibles con GGUF; etiquetado como `endpoints_compatible` en el Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de una comparativa frente a modelos especializados comparables en la información proporcionada. Como referencia de base arquitectónica:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| drbrentallenjensen-candy | 1.543.714.304 | No disponible | Apache-2.0 | GGUF, Hub, Ollama |
| Qwen2.5-1.5B-Instruct (base) | ~1.500 millones | No detallado en la ficha | Apache-2.0 | Hub, GGUF, frameworks de inferencia |
| drbrentallenjensen-chocolate | No disponible | No disponible | Apache-2.0 | Hub (línea Deep Archives) |
| drbrentallenjensen-old-recipes | No disponible | No disponible | Apache-2.0 | Hub (línea Deep Archives) |

## Limitaciones y advertencias

- Especialización muy estrecha: fuera del dominio de confitería histórica, el modelo se degrada hacia el comportamiento del base de 1,5B parámetros, que es modesto.
- Riesgo de alucinación: procedimientos, temperaturas y proporciones citadas pueden no corresponder a lo que dice realmente cada recetario; conviene verificar contra la fuente original.
- Los métodos, ingredientes y supuestos periodistas pueden no cumplir las normas actuales de seguridad alimentaria. No es asesoramiento profesional actual.
- Idioma: solo inglés.
- Licencia Apache-2.0: uso comercial permitido, con obligaciones de atribución y aviso de licencia.
- El examen sellado de 50 preguntas y el margen de mejora (0,126 a 0,243 en F1) son modestos, lo que sugiere una ganancia real pero moderada sobre el modelo base.
- La única cuantización publicada es Q4_K_M, así que no hay opción de precisión superior en el repositorio.
- Dependencia de jets de texto públicos de Project Gutenberg y corpus similares: puede heredar errores de OCR y sesgos de las fuentes históricas.
- No se detalla longitud de contexto en la ficha; en la práctica estará limitada por la del base y por el despliegue elegido.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-candy
- Repositorio de tienda del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: Qwen/Qwen2.5-1.5B-Instruct (Hugging Face)
- Modelos hermanos mencionados: `drbrentallenjensen-chocolate`, `drbrentallenjensen-old-recipes`, `drbrentallenjensen-woodwork` (en el mismo perfil del Hub)
- Ejecución: `ollama run ambitionmagician/drbrentallenjensen-candy`
