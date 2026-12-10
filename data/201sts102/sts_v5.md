# 201STS102/STS_V5

## Resumen

STS_V5 es un ajuste fino (fine-tune) del modelo Qwen3-0.6B publicado por el usuario 201STS102. Se trata de un modelo de generación de texto de pequeno tamano, con 596.049.920 parámetros y una ventana de contexto heredada de su modelo base, orientado a tareas verificables como aritmética, conversión de unidades, formato e instrucciones concretas. El autor lo describe como una versión de la familia STS entrenada en local y publicada automáticamente tras superar un examen fijo de 120 preguntas.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con la librería transformers y text-generation-inference. Su relevancia es limitada: no es un asistente general, sino un experimento de ajuste sobre una base pequena, con cero descargas y cero likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

La ficha se apoya exclusivamente en los datos disponibles en la model card y en los metadatos de Hugging Face. No hay información pública sobre el dataset de entrenamiento, el proceso de alineación ni benchmarks estándar, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros. No se especifica en la model card si se modificó la arquitectura base, si se amplió el vocabulario o si se aplicaron técnicas como decodificación especulativa o atención lineal. Tampoco se detalla la composición del dataset de ajuste, el número de tokens utilizados ni si hubo fases de RLHF o DPO.

El único dato de entrenamiento disponible es la evaluación sobre un examen fijo de 120 preguntas, con una puntuación global del 74,17% y un desglose por categorías: aritmética 75,0%, conocimiento 100,0%, formato 100,0%, instrucciones 55,0%, lógica 0,0%, símbolos 90,0% y unidades 100,0%. El autor indica que el modelo se publica automáticamente cuando mejora respecto a la versión anterior (STS_V4) en dicho examen. No se aporta información sobre hiperparámetros, duración del entrenamiento ni hardware utilizado.

## Capacidades

- Generación de texto conversacional en espanol e inglés, según los idiomas declarados.
- Aritmética básica: el examen interno reporta un 75,0% de acierto en la categoría de aritmética.
- Conversión de unidades: 100,0% en la categoría de unidades del examen interno.
- Conocimiento básico: 100,0% en la categoría de conocimiento del examen interno.
- Cumplimiento de formato: 100,0% en la categoría de formato del examen interno.
- Manejo de símbolos: 90,0% en la categoría de símbolos del examen interno.
- Seguimiento de instrucciones: 55,0% en la categoría de instrucciones, lo que indica un rendimiento parcial.
- Razonamiento lógico: 0,0% en la categoría de lógica del examen interno, lo que supone una limitación severa.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Verificación de operaciones aritméticas simples: el modelo puede emplearse como comprobador de sumas, restas y cálculos básicos en pipelines de validación, dado su 75,0% en la categoría de aritmética del examen interno.
- Conversión de unidades en formularios o asistentes de domótica: su 100,0% en la categoría de unidades lo hace adecuado para tareas acotadas de transformación de magnitudes (longitud, masa, temperatura) dentro de un flujo con validación posterior.
- Normalización de formato de salida: con un 100,0% en la categoría de formato, puede usarse para reescribir respuestas en un esquema fijo (JSON, listas, plantillas) en entornos controlados.
- Respuestas de conocimiento acotado: su 100,0% en la categoría de conocimiento del examen interno sugiere utilidad en preguntas de un dominio restringido y verificado, siempre con revisión humana.
- Generación de texto bilingüe es/en en prototipos: al declarar ambos idiomas, puede emplearse en demos de generación de texto breve y conversación simple, con expectativas moderadas.
- Filtrado y clasificación de símbolos: su 90,0% en la categoría de símbolos permite usarlo en tareas de detección o transformación de cadenas con caracteres especiales en preprocesamiento de datos.
- Base para experimentación académica: al ser un fine-tune pequeno y con licencia Apache 2.0, sirve como punto de partida reproducible para estudiar el efecto del ajuste fino sobre Qwen3-0.6B en tareas verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de evaluación es el examen interno del proyecto, con 120 preguntas:

| Categoria | Puntuacion |
|---|---|
| Global | 74,17% |
| Aritmetica | 75,0% |
| Conocimiento | 100,0% |
| Formato | 100,0% |
| Instrucciones | 55,0% |
| Logica | 0,0% |
| Simbolos | 90,0% |
| Unidades | 100,0% |

No se dispone de comparación con otros modelos en este examen ni de la metodología de evaluación, por lo que estos números no son directamente comparables con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 596 millones de parámetros, en fp16 requiere aproximadamente 1,2 GB de pesos; en cuantización de 8 bits, alrededor de 0,6 GB; en 4 bits, en torno a 0,3 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM libre debería poder alojarlo en fp16; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. Para despliegue en servidor, A100 o H100 no son necesarias por tamano, pero son compatibles.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPU consumer modernas, incluso en cuantizaciones de 4 u 8 bits.
- Opciones de despliegue: transformers (soporte declarado), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque el autor no los proporciona.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| STS_V5 | 596.049.920 | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible en la informacion proporcionada | apache-2.0 | Hugging Face (modelo base) |
| Alternativas de ~0,5B | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada. El único punto de referencia claro es su modelo base, Qwen3-0.6B, del que hereda arquitectura y licencia, pero no se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El propio autor indica que no es un asistente general: está entrenado para tareas verificables (aritmética, unidades, instrucciones, formato, conocimiento básico).
- Rendimiento nulo en la categoría de lógica (0,0%) en el examen interno, lo que desaconseja su uso en tareas de razonamiento deductivo.
- Rendimiento parcial en instrucciones (55,0%), lo que implica riesgo de incumplimiento en peticiones complejas o multi-paso.
- Riesgo de alucinación: al ser un modelo pequeno sin información pública sobre alineación, puede generar contenido plausible pero incorrecto, especialmente fuera de las tareas para las que fue ajustado.
- Sesgos conocidos: no disponibles; no se documenta ninguna evaluación de sesgos.
- Limitaciones de contexto e idioma: solo se declaran es y en; la longitud de contexto no se especifica en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B también es Apache 2.0, por lo que no se identifican restricciones adicionales.
- Caveat para producción: con cero descargas y cero likes, no hay evidencia de validación externa; el examen interno es propiedad del autor y su metodología no es pública, por lo que los resultados deben tomarse con cautela.
- No se proporcionan pesos en GGUF ni cuantizaciones listas, lo que limita el despliegue en entornos ligeros sin conversión previa.

## Enlaces

- Hugging Face: https://huggingface.co/201STS102/STS_V5
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
