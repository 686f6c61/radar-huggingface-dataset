# edihasaj/surebranch-4b

## Resumen

Surebranch 4B es un modelo experimental de decisión desarrollado por el usuario edihasaj (edihasaj/surebranch-4b) a partir de Mapika/decider-4b, que a su vez se basa en Qwen3.5 4B. En lugar de generar texto libre, el modelo puntúa opciones tipadas a partir de un contexto y devuelve probabilidades en un único forward pass. Está pensado para tareas de clasificación estructurada y enrutamiento de decisiones, no para generación abierta.

El modelo se entrenó con preguntas de código etiquetadas ejecutando realmente los programas, mezcladas con decisiones generales para intentar preservar las capacidades del modelo base. El autor cerró el experimento el 2 de octubre de 2026 y publica los pesos como material de investigación, sin código de entrenamiento ni datasets.

Con 4.205.751.296 parámetros (4,2 mil millones), licencia CC BY-SA 4.0 para el fine-tune y contexto de entrada confirmado de hasta 8.192 tokens, Surebranch 4B es relevante como referencia para quienes investigan modelos que eligen entre opciones en lugar de escribir respuestas, y como ejemplo de adaptación de un transformer Qwen a una interfaz de decisión tipada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag qwen3_5_text); no es un modelo solo encoder |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens de entrada confirmados en evaluación; contextos mayores no cualificados |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY-SA 4.0 para el fine-tune; los pesos base conservan Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 8,4 GB) |

## Arquitectura y entrenamiento

Surebranch 4B es un fine-tune de Mapika/decider-4b, un modelo basado en Qwen3.5 4B con arquitectura transformer decoder-only. La interfaz de inferencia no es generativa: recibe un contexto y una lista de preguntas con opciones, y produce puntuaciones tipadas sobre las opciones en un solo forward pass, sin decodificación de texto. El paquete `decider-ai` (versión >= 1.4.0) proporciona la interfaz de petición y de slots de respuesta.

El entrenamiento se realizó con preguntas de código etiquetadas mediante ejecución real de los programas, mezcladas con decisiones generales de siete familias para intentar retener las capacidades del modelo base. No se detalla el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. El autor indica que el modelo no usa datos destilados de Jev y que es independiente de TypeSafe AI. No se incluyen código de entrenamiento ni datasets en el repositorio. La configuración incluye una temperatura por tipo de respuesta, sin calibración adicional de probabilidades.

## Capacidades

- Puntuación de opciones tipadas: dado un contexto y un conjunto fijo de opciones, devuelve probabilidades por opción en un único forward pass.
- Decisiones múltiples empaquetadas: permite formular varias preguntas con sus opciones en una sola llamada (modo packed).
- Clasificación y enrutamiento: asignación a categorías como equipos, acciones o respuestas sí/no.
- Evaluación de código en formato Python: responde preguntas sobre conteo de tests que pasan, suites completas y aserciones individuales.
- Decisiones generales: cubre siete familias de decisiones generales en las pruebas del autor.
- Interfaz estructurada: integración mediante el paquete `decider-ai` con slots de respuesta tipados.
- Sin tool calling, sin agentes multi-paso, sin visión ni audio: la model card no declara estas capacidades.
- Multilingüe: solo inglés declarado; no hay soporte documentado de otros idiomas.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar una incidencia (por ejemplo, "el cliente fue cobrado dos veces") entre opciones como billing, support o sales, y decidir si requiere revisión de reembolso, usando la interfaz de decisión tipada en una sola pasada.
- Triaje de incidencias en pipelines: puntuar opciones fijas de severidad o categoría para cada evento, con la ventaja de obtener probabilidades comparables sin generación de texto.
- Evaluación automática de código en CI: formular preguntas sobre si un conjunto de tests pasa o cuántas aserciones fallan, aprovechando el entrenamiento con programas etiquetados por ejecución (con las limitaciones de precisión medidas).
- Clasificación de contenido con etiquetas cerradas: asignar textos a un conjunto predefinido de categorías cuando el esquema es fijo y se necesita una salida estructurada.
- Investigación sobre modelos de decisión: servir como checkpoint de referencia para estudiar la sustitución de generación por selección de opciones en un transformer Qwen.
- Enrutamiento de consultas en asistentes: decidir entre un conjunto pequeño de intenciones antes de invocar un componente generativo separado, reduciendo coste frente a una generación completa.
- Anotación asistida con probabilidades: priorizar revisiones humanas según la confianza del modelo en cada opción, sin tratar las probabilidades como prueba de corrección.

## Benchmarks y rendimiento

Resultados de desarrollo publicados por el autor (conjunto de 250 programas Python ejecutados dos veces, separados de los programas de entrenamiento del adaptador). Son resultados de desarrollo usados para selección de modelo, no una evaluación final independiente.

| Tarea | Casos | Precisión |
|---|---:|---:|
| Conteo exacto de tests que pasan (modo ordinary) | 250 | 46,8% |
| Suite completa pasa (modo ordinary) | 250 | 76,8% |
| Aserción individual pasa (modo ordinary) | 250 | 84,4% |
| Conteo exacto de tests que pasan (modo packed) | 250 | 46,8% |
| Suite completa pasa (modo packed) | 250 | 74,4% |
| Aserción individual pasa (modo packed) | 2.500 | 82,00% |

En modo packed detectó 203 de 555 aserciones fallidas. En 250 decisiones generales de siete familias, la precisión macro con familias equiponderadas fue del 88,9%. No se ha superado una prueba de paridad fresca frente a Jev ni se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; con 4,2 mil millones de parámetros, la inferencia en fp16 requiere aproximadamente 8,4 GB solo para pesos, más memoria para activaciones y contexto.
- GPU recomendadas: no disponibles en la información proporcionada.
- GPU de consumo: no confirmado; por tamaño, los pesos en fp16 caben en GPUs con 12-16 GB o más, pero el autor no cualifica hardware ni cuantizaciones.
- Despliegue: el uso documentado es mediante `transformers>=5`, `huggingface_hub` y el paquete `decider-ai>=1.4.0`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor señala que no se ha cualificado un precio de producción en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---:|---|---|---|
| Surebranch 4B | 4,2 mil millones | 8.192 tokens confirmados | Decisión sobre opciones tipadas, un forward pass | CC BY-SA 4.0 (fine-tune); base Apache-2.0 |
| Mapika/decider-4b | no disponible | no disponible | Modelo base de decisión sobre Qwen3.5 4B | no disponible |
| Jev (referencia citada por el autor) | no disponible | no disponible | Modelo que elige respuesta en lugar de escribirla | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada, ni de una comparación con modelos generativos de tamaño similar.

## Limitaciones y advertencias

- Pesos experimentales: el autor cerró el experimento el 2 de octubre de 2026 y los publica solo para que otros los prueben.
- Resultados de desarrollo abiertos: se usaron para selección de modelo y no constituyen una evaluación final independiente.
- Sin prueba de paridad fresca frente a Jev.
- El conteo exacto de tests que pasan es difícil (46,8%) y la detección de aserciones fallidas es limitada (203 de 555 en modo packed).
- Las probabilidades no deben tratarse como prueba de corrección; no hay calibración adicional más allá de la temperatura por tipo de respuesta.
- El orden de las preguntas puede cambiar las respuestas en modo packed.
- El modelo no ejecuta código: solo puntúa opciones sobre el contexto dado.
- Contexto máximo confirmado de 8.192 tokens de entrada; contextos mayores no están cualificados.
- Solo inglés declarado; no hay soporte documentado de otros idiomas.
- Licencia CC BY-SA 4.0 para el fine-tune, con obligaciones de compartir igual; los pesos base conservan Apache-2.0 y deben respetarse sus términos.
- No se distribuyen ejemplos de entrenamiento ni recibos de evaluación, lo que limita la reproducibilidad.
- No se han documentado sesgos específicos ni tasas de alucinación; al no generar texto, el riesgo principal es una asignación de probabilidad errónea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edihasaj/surebranch-4b
- Modelo base: https://huggingface.co/Mapika/decider-4b
- NOTICE.md del repositorio (procedencia y licencias de datos): https://huggingface.co/edihasaj/surebranch-4b/blob/main/NOTICE.md
