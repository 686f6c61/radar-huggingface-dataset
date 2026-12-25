# ambitionmagician/drbrentallenjensen-interiors

## Resumen
drbrentallenjensen-interiors es un ajuste fino (fine-tune) especializado del modelo Qwen/Qwen3-1.7B, publicado por ambitionmagician bajo la línea de investigación Radical Blueprinting Research de Dr. Brent Allen Jensen. El modelo responde preguntas sobre decoración de interiores histórica y artes domésticas de finales del siglo XIX y principios del XX, entrenado exclusivamente sobre cuatro libros de dominio público con un total de 176.029 palabras (Wharton y Codman 1897, de Wolfe 1913, Wheeler 1903 y Vollmer 1912).

Con una arquitectura transformer de 1.720.574.976 parámetros, 1,7B de contexto procedente de Qwen3 y licencia Apache-2.0, el modelo se distribuye en formato GGUF (tamaño de repositorio 1,1 GB), pensado para inferencia local vía Ollama. Es el sexto modelo de la colección "Forgotten Crafts" del autor, orientado a recuperar conocimiento artesanal histórico y ponerlo a disposición de desarrolladores e investigadores mediante un formato reproducible.

Su relevancia reside en la evaluación: el autor reporta mejoras consistentes frente al modelo base en un conjunto de 50 preguntas reservadas (F1 de 0,247 a 0,359), con respuestas más concisas (longitud media de ~920 a ~190 caracteres), lo que facilita la integración en pipelines de consulta especializada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (varias cuantizaciones; especificaciones exactas no disponibles) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only denso de aproximadamente 1,7 mil millones de parámetros. Sobre esta base se aplicó un LoRA fine-tune con adaptadores en las proyecciones q/v, rango 8, alpha 16 y dropout 0,05. El entrenamiento consistió en 265 actualizaciones sobre un paquete de 1.564 filas (955 pares pregunta/respuesta fundamentados más texto de época en bruto), con un total de 227.574 tokens, tasa de aprendizaje 1.5e-4 con decaimiento coseno, realizado en diciembre de 2026.

El corpus de entrenamiento combina cuatro libros de dominio público: 65.189 palabras de *The Decoration of Houses* (1897), 58.717 de *The House in Good Taste* (1913), 35.264 de *Principles of Home Decoration* (1903) y 16.859 de *A Book of Distinctive Interiors* (1912). El 15% final de cada libro se reservó antes del entrenamiento como conjunto de evaluación sellado, sin fuga de datos verificada. No se reporta uso de RLHF ni DPO. El ajuste busca un estilo de respuesta directo y conciso frente al modelo base, y prescribe un formato pregunta/respuesta (prompt tipo "question / Solution:") en lugar de una plantilla conversacional.

## Capacidades
- Generación de texto especializada en decoración de interiores histórica: disposición y amueblamiento de habitaciones, tratamiento de paredes, color, cortinajes y mobiliario.
- Respuesta a preguntas sobre principios estéticos de época (adecuación, simplicidad, proporción) formulados por los decoradores originales.
- Recuperación de terminología histórica y referencias a estilos, autores y fechas del período 1897-1913.
- Formato de respuesta pregunta/respuesta: no está entrenado como chat conversacional multi-turno.
- Capacidad multilingüe limitada al inglés (en); no soporta castellano según la información disponible.
- No se documenta soporte de tool calling/function calling, agentes, razonamiento multi-paso extenso ni modalidades de visión o audio.

## Casos de uso
- Consulta de referencia histórica para investigadores y restauradores: el modelo devuelve descripciones directamente extraídas de los libros de época sobre técnicas y convenciones decorativas, útil como atajo de búsqueda sobre el corpus.
- Asistente de documentación para museos o casas históricas: permite redactar fichas de mobiliario, colores o estilos periodificados a partir de las fuentes entrenadas.
- Generación de contenido editorial de nicho: guiones o textos divulgativos sobre historia de la decoración con terminología y estilo de época consistentes.
- Educación en diseño de interiores: complemento para explicar conceptos clásicos formulados por Wharton, de Wolfe, Wheeler y Vollmer con la terminología original.
- Base para sistemas de recuperación aumentada (RAG) sobre archivos históricos: su concisión (~190 caracteres de media) reduce coste de tokens en consultas rápidas.
- Prototipado de asistentes temáticos locales: el formato GGUF permite ejecutarlo completamente en máquina del usuario con Ollama para entornos sin conectividad.

## Benchmarks y rendimiento
Evaluación sobre un examen sellado de 50 preguntas reservadas (15% final de cada libro):

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| F1 global | 0.247 | 0.359 |
| Cantidades | 0.311 | 0.478 |
| Procesos | 0.275 | 0.397 |
| Personas y fechas | 0.159 | 0.235 |
| Términos arcaicos | 0.236 | 0.263 |

En comparación cara a cara sobre las 50 preguntas, el modelo ajustado ganó 39, perdió 9 y empató 2. La longitud media de respuesta descendió de ~920 a ~190 caracteres. Los agregados fueron recalculados de forma independiente por el autor y coincidieron. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (1,7B parámetros en GGUF): aproximadamente 1,1-1,5 GB con cuantización de 4 bits; ~3,5 GB en FP16.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4060, RTX 4090 e incluso iGPU modernas), así como en CPU.
- GPU recomendadas para producción: cualquier GPU con ≥4 GB de VRAM; A100/H100 son sobredimensionadas para este tamaño.
- Opciones de despliegue documentadas: Ollama (comando `ollama run ambitionmagician/drbrentallenjensen-interiors`); al ser GGUF, también es compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Tamaño de repositorio 1,1 GB.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-interiors | 1,72B | no disponible | F1 0.359 (examen propio) | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-1.7B (base) | 1,72B | no disponible | F1 0.247 (mismo examen) | Apache-2.0 | Hugging Face |
| drbrentallenjensen-woodwork (Forgotten Crafts #1) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (línea del mismo autor) |
| drbrentallenjensen-sewing (Forgotten Crafts #3) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (línea del mismo autor) |

Los modelos de la misma colección (woodwork, metalwork, sewing, leather, machineshop, chocolate, candy, old-recipes, chocolate-granite) pertenecen al mismo dominio de especialización histórica y no son competidores directos, sino pares temáticos. No se dispone de comparativas frente a modelos generalistas de tamaño similar en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinación sobre detalles históricos no presentes en el corpus: al ser un fine-tune sobre solo 176.029 palabras, su cobertura factual es acotada y puede confabular fechas, nombres o técnicas.
- Sesgos y contenido de época: los libros describen prácticas de 1897-1913, incluyendo materiales peligrosos (pinturas con plomo, productos químicos de época); el autor advierte explícitamente que esto es registro histórico, nunca consejo actual.
- Limitación de idioma: solo inglés; puede degradar gravemente en castellano u otros idiomas.
- Limitación de formato: entrenado para pregunta/respuesta, no para conversación multi-turno; los prompts conversacionales pueden producir respuestas inconsistentes.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conlleva los avisos de atribución; aun así, no debe considerarse asesoría profesional actual.
- Caveats en producción: no es adecuado para tareas generalistas ni de razonamiento o codificación; debe verificarse contra fuentes modernas cualquier información que suponga carga material.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-interiors
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Línea Deep Archives (referenciada en la model card): modelos drbrentallenjensen-woodwork, drbrentallenjensen-metalwork, drbrentallenjensen-sewing, drbrentallenjensen-leather, drbrentallenjensen-machineshop, drbrentallenjensen-chocolate, drbrentallenjensen-candy, drbrentallenjensen-old-recipes, drbrentallenjensen-chocolate-granite.
- No se proporcionan papers, blogs, repositorios ni demos adicionales en la información disponible.
