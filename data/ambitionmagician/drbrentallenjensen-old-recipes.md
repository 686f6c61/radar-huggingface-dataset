# ambitionmagician/drbrentallenjensen-old-recipes

## Resumen

drbrentallenjensen-old-recipes es un ajuste fino (fine-tune) del modelo Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el investigador independiente Dr. Brent Allen Jensen dentro de la línea "Deep Archives" de Radical Blueprinting Research. El modelo está especializado en la lectura, interpretación y explicación de recetas históricas de dominio público, escritas antes de la normalización de medidas, ingredientes y métodos de cocción modernos.

El objetivo es resolver un problema concreto: los modelos de propósito general alucinan cuando se enfrentan a terminología arcaica culinaria (términos como "moderate oven", medidas de época o nombres antiguos de ingredientes). Según la model card, el ajuste consigue una mejora medible sobre su modelo base en un examen sellado de 50 preguntas (precisión 0,121 → 0,229), ganando 39 de 50 comparativas directas.

Se distribuye exclusivamente en formato GGUF Q4_K_M, con 1.543.714.304 parámetros y licencia Apache-2.0, lo que facilita su despliegue local en hardware consumer mediante Ollama. Es relevante ahora como ejemplo de especialización vertical de un modelo pequeño (1,5B) sobre un dominio muy acotado, con metodología de evaluación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Metodo de ajuste | LoRA (q/v, r=8, alpha=16), fusionado y cuantizado |
| Tamano del repositorio | 1.0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso de 1,5 mil millones de parámetros, y se ajusta mediante LoRA con rango 8 y alpha 16 aplicado a las proyecciones de query y value (q/v). Posteriormente, el adaptador se fusiona con los pesos base y el resultado se cuantiza a GGUF en formato Q4_K_M.

Los datos de entrenamiento provienen exclusivamente de libros de cocina históricos de dominio público, con referencias explícitas en los tags a Project Gutenberg, Fannie Farmer y Eliza Leslie. La metodología de evaluación es destacable: el examen se selló por construcción, reservando el último 15% de cada libro fuente antes de iniciar el entrenamiento, de modo que ninguna respuesta del examen estuvo presente en los datos de entrenamiento. El autor indica que el ajuste se realizó y examinó en diciembre de 2026. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto en inglés orientada a la interpretación de recetas históricas y terminología culinaria de época.
- Explicación de términos arcaicos, medidas antiguas ("moderate oven", unidades de época) y nombres históricos de ingredientes.
- Conversación multi-turno (tag `conversational`, pipeline `text-generation`).
- Razonamiento sobre métodos de cocción de fogón y cocinas primitivas.
- Capacidad de responder preguntas sobre fuentes históricas de dominio público incluidas en el entrenamiento.
- Despliegue directo mediante Ollama (`ollama run ambitionmagician/drbrentallenjensen-old-recipes`).
- No se documenta soporte de tool calling, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Interpretación de recetas históricas para libros y documentales: el modelo traduce terminología culinaria arcaica ("a moderate oven", "butter the size of a walnut") a instrucciones modernas comprensibles, aprovechando su especialización en texto de época.
- Digitalización y anotación de fondos bibliográficos de cocina: puede procesar recetas de Project Gutenberg y explicar sus instrucciones, útil para proyectos de humanidades digitales.
- Reconstrucción culinaria histórica: chefs e historiadores pueden consultar cómo se interpretaban medidas y métodos en fuentes como Fannie Farmer o Eliza Leslie.
- Asistente educativo de gastronomía histórica: responde preguntas sobre prácticas de cocina de épocas pasadas con menor tasa de alucinación que su modelo base (39/50 victorias comparativas).
- Chat local en hardware modesto: al ser un GGUF de 1 GB en Q4_K_M, puede ejecutarse en portátiles sin GPU dedicada para consultas puntuales sobre recetas antiguas.
- Prototipado de especialización vertical: sirve como referencia metodológica para desarrolladores que quieran hacer fine-tunes LoRA de modelos pequeños con evaluación sellada.

## Benchmarks y rendimiento

La model card reporta los resultados de un examen sellado propio de 50 preguntas, no de benchmarks estándar (no hay MMLU, HumanEval ni GSM8K publicados).

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| Precisión global (examen sellado, 50 preguntas) | 0,121 | 0,229 |
| Comparativa cara a cara (victorias sobre 50) | — | 39 de 50 |
| Categoria "archaic terms" | 0,154 | 0,318 |
| Categorias ganadas | — | 4 de 4 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en Q4_K_M (el repositorio completo ocupa 1,0 GB), más la sobrecarga del contexto y el runtime.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente; también funciona en CPU.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, GTX 1660, integradas con 4 GB o más).
- Opciones de despliegue: Ollama (metodo documentado por el autor), llama.cpp y cualquier runtime compatible con GGUF. No se documenta vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-old-recipes | 1,54B | No disponible | Recetas historicas en ingles | Apache-2.0 | Hugging Face, Ollama |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54B | No disponible en esta ficha | Proposito general | Apache-2.0 | Hugging Face |
| drbrentallenjensen-chocolate | No disponible | No disponible | Chocolate historico | No disponible en esta ficha | Hugging Face (misma linea Deep Archives) |
| drbrentallenjensen-candy | No disponible | No disponible | Reposteria historica | No disponible en esta ficha | Hugging Face (misma linea Deep Archives) |

La comparativa relevante es frente a su propio modelo base: el ajuste duplica la precisión en el examen propio (0,229 frente a 0,121) y gana 39 de 50 comparativas directas, con el coste de perder generalidad fuera del dominio culinario histórico. Los modelos hermanos de la colección Deep Archives comparten metodología pero no se detallan sus especificaciones.

## Limitaciones y advertencias

- Especialista de dominio muy estrecho: fuera de recetas históricas en inglés el rendimiento probablemente cae por debajo del modelo base.
- Tamaño pequeño (1,5B): capacidad de razonamiento y generación de código limitadas en comparación con modelos de 7B o superiores.
- Riesgo de alucinación relevante: la propia model card reconoce que el modelo base alucinaba en el dominio y que el ajuste solo mejora la precisión a 0,229, es decir, la mayoría de respuestas del examen siguen siendo incorrectas.
- Contenido histórico no verificado: métodos, ingredientes y suposiciones de época pueden no cumplir estándares de seguridad alimentaria modernos; no es asesoramiento profesional actual.
- Solo inglés; no se garantiza capacidad multilingüe.
- Contexto: el dato de longitud de contexto no está disponible en la información proporcionada.
- Uso comercial permitido por Apache-2.0, pero el autor advierte que verifica cualquier dato crítico contra fuentes primarias modernas.
- Examen de evaluación propio y pequeño (50 preguntas): no sustituye a benchmarks independientes ni a evaluaciones en producción.
- Cuantización única Q4_K_M: puede degradar ligeramente la calidad respecto a pesos sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-old-recipes
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Tienda del autor: https://drbrentallenjensen.gumroad.com
- Ejecución con Ollama: `ollama run ambitionmagician/drbrentallenjensen-old-recipes`
