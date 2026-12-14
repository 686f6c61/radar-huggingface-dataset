# gravion-ux/gravion-support

## Resumen

Gravion Support es un módulo de clasificación y respuesta orientado a tareas de soporte, desarrollado por Priyanshu Kumar Thakur dentro de la plataforma modular Gravion AI, que agrupa 19 modelos propios. A diferencia de los LLM generativos convencionales, este modelo es un clasificador disperso de n-gramas con 859.969 parámetros, entrenado exclusivamente sobre un corpus semilla propiedad del autor (2.691 ejemplos y 182 clases de respuesta) y con un mecanismo de fallback determinista cuando no encuentra una coincidencia fiable.

Su relevancia práctica está en el despliegue: funciona en CPU, de forma totalmente offline, sin clave de API y con pesos cuantizados incluidos en el repositorio. No es un modelo de propósito general ni compite en benchmarks de razonamiento; es una pieza de infraestructura para enrutar consultas de soporte hacia respuestas predefinidas. La ventana de contexto declarada es de 131.072 tokens, aunque el mecanismo real de funcionamiento es de coincidencia sobre n-gramas, no de atención sobre secuencias largas.

El modelo se publica bajo licencia MIT y se acompaña de otros hermanos de pesos abiertos de la misma familia (Gravion Canvas para imagen y Gravion Melody para música). El acceso completo a la plataforma se ofrece a través de la API de Gravion AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador disperso de n-gramas (sparse n-gram classifier), no transformer |
| Parametros totales | 859.969 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (declarada) |
| Tipos de cuantizacion | Pesos almacenados en formato cuantizado (esquema concreto no disponible) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Pesos cuantizados incluidos en el repositorio (formato exacto no disponible) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo de lenguaje generativo: se trata de un clasificador disperso de n-gramas con 859.969 parámetros contados a partir de los pesos cuantizados almacenados. El modelo mapea secuencias de entrada hacia una de 182 clases de respuesta predefinidas. Cuando la confianza de la coincidencia entrenada no es suficiente, activa un fallback determinista, lo que evita respuestas inventadas pero limita la cobertura a lo aprendido en el corpus.

El entrenamiento se realizó únicamente con el corpus semilla propietario de Gravion Support, compuesto por 2.691 ejemplos. No hay información disponible sobre número de tokens de entrenamiento, composición detallada del dataset, uso de RLHF/DPO ni técnicas de alineación. El modelo está diseñado para ejecutarse en CPU, offline y sin clave de API en su módulo local.

## Capacidades

- Clasificación de consultas de soporte en 182 clases de respuesta predefinidas.
- Generación de respuestas de soporte a partir de coincidencias entrenadas (no generación libre de texto).
- Fallback determinista ante entradas sin coincidencia fiable.
- Ejecución local en CPU, sin red y sin clave de API.
- Ventana de contexto declarada de 131.072 tokens.
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni razonamiento multi-paso documentadas.
- Capacidades multilingües: no disponibles.
- No se documentan modos thinking, visión ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: el clasificador asigna cada consulta entrante a una de las 182 clases de respuesta, lo que permite derivar automáticamente a la cola o al artículo correcto sin coste de inferencia en GPU.
- Respuestas FAQ offline en entornos air-gapped: al ejecutarse en CPU y sin red, puede desplegarse en instalaciones sin conectividad para resolver preguntas frecuentes con respuestas predefinidas.
- Primer nivel de atención al cliente en aplicaciones de escritorio: integrado como módulo local, responde consultas frecuentes sin depender de una API externa ni de una clave.
- Prefiltrado antes de un LLM mayor: actúa como capa barata que resuelve las consultas cubiertas por el corpus y solo escala al modelo generativo las que caen en el fallback.
- Clasificación de intenciones en asistentes integrados: las 182 clases pueden reutilizarse como etiquetas de intención para enrutar flujos conversacionales.
- Despliegue en dispositivos con recursos limitados: con menos de un millón de parámetros, cabe en entornos de CPU modestos donde un transformer no sería viable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier CPU consumer; el tamaño de pesos es inferior a un millón de parámetros.
- Opciones de despliegue: ejecución local en CPU según el módulo de Gravion AI; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gravion Support | 859.969 | 131.072 | Clasificador de n-gramas | MIT | Hugging Face |
| Modelos de clasificación de intenciones tipo TF-IDF/linear | Variable (típicamente < 1M) | no aplica | Clasificador clásico | Variable | Frameworks como scikit-learn |
| LLM pequeños de soporte (p. ej. variantes de < 1B) | 100M–1B | 4K–32K | Transformer generativo | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo publicados para Gravion Support, por lo que la comparación se limita a parámetros, contexto declarado y licencia.

## Limitaciones y advertencias

- No es un modelo generativo: solo puede devolver respuestas pertenecientes a las 182 clases entrenadas o el fallback determinista.
- Corpus de entrenamiento muy reducido (2.691 ejemplos), lo que limita la cobertura y la generalización a consultas fuera de distribución.
- Sesgos conocidos: no documentados, pero al derivarse de un corpus propietario pequeño puede reflejar los sesgos de su composición.
- Riesgo de alucinación bajo por diseño (fallback determinista), pero riesgo de respuestas incorrectas cuando la coincidencia de n-gramas es espuria.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- La ventana de contexto de 131.072 tokens es una declaración del autor y no está respaldada por un mecanismo de atención verificable.
- Licencia MIT permite uso comercial, pero el corpus semilla es propiedad de Gravion y no se distribuye como dato abierto.
- Sin descargas ni likes en el momento de la consulta; madurez y mantenimiento no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gravion-ux/gravion-support
- Listado principal de Gravion AI: https://huggingface.co/gravion-ux/gravion-ai
- Hermano de pesos abiertos (imagen): Gravion Canvas
- Hermano de pesos abiertos (música): Gravion Melody
