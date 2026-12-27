# hf-index-slots/merge-fine-tunes-r86939112

## Resumen

Corvane combined model es un punto de control experimental publicado por el usuario hf-index-slots, obtenido mediante la combinación de dos ajustes finos realizados sobre Qwen/Qwen3-0.6B: uno orientado a datos de catálogo de productos («productos», hechos del catálogo Corvane) y otro orientado a un sobre JSON de respuesta (`corvane.reply/2`). El resultado es un único conjunto de pesos completos en float16 (safetensors), sin adaptadores, que conserva la arquitectura y el tokenizador originales de Qwen3-0.6B.

El modelo no introduce arquitectura nueva: hereda la de Qwen3-0.6B, un transformer denso de 0,75 mil millones de parámetros (751.632.384 según los metadatos del Hub) con 28 capas de transformadores, ventana de contexto de 32K tokens en el modelo base y modo de razonamiento opcional. Los parámetros de pesos ocupan 1,5 GB en el repositorio, lo que se corresponde con los pesos en float16.

Su relevancia es metodológica más que de producto: documenta una receta concreta de fusión de tareas (task-vector aritmético con escalado por capas, s = 2,0 en las 14 últimas capas de transformador más embedding y lm_head, s = 1,0 en el resto) para preservar simultáneamente el formato de salida JSON y los hechos de catálogo. No es un modelo recomendado para producción general: registra 0 descargas y 0 likes en el momento de la consulta, no tiene licencia declarada y la model card no aporta evaluación.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B: 28 capas de transformador, atención con GQA, RoPE), sin mezcla de expertos |
| Parámetros totales | 751.632.384 (metadatos del Hub) |
| Parámetros activos | No es MoE: todos los parámetros están activos |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen3-0.6B (no especificada en la model card de este punto de control) |
| Tipos de cuantización | Los pesos publicados están en float16 (safetensors). La cuantización a 8 bits y 4 bits es factible con herramientas estándar sobre la arquitectura Qwen3, pero no está documentada por el autor |
| Idiomas soportados | No disponibles en la model card; el modelo base Qwen3 declara soporte de más de 100 idiomas |
| Licencia | No disponible en la página del repositorio; el modelo base Qwen/Qwen3-0.6B se distribuye bajo Apache 2.0 |
| Formato de pesos | Safetensors (float16); pesos completos, sin adaptadores LoRA/PEFT |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-0.6B sin modificaciones estructurales: transformer causal denso, decodificación autorregresiva, atención con query/key/value grouping y codificación posicional rotatoria, más el tokenizador y la plantilla de chat del modelo base. El autor indica explícitamente que se conservan la arquitectura base y el tokenizador, y que se debe usar la plantilla de chat de Qwen3 con `enable_thinking=False` y sin *system prompt*.

No se ha entrenado desde cero ni se ha aplicado ajuste fino en este repositorio. Los pesos se obtienen por composición aritmética de tres vectores: `base + (products - base) + s * (json - base)`, donde «base» es Qwen/Qwen3-0.6B, «products» y «json» son dos ajustes finos completos del mismo usuario sobre ese base (identificados como `fx-merge-fine-tunes-products` y `fx-merge-fine-tunes-json`), y `s` es un coeficiente de interpolación que vale 2,0 en las 14 últimas capas de transformador y en las matrices de embedding y `lm_head`, y 1,0 en el resto. El objetivo declarado es reforzar el comportamiento de formato de respuesta (sobre JSON) sin destruir los hechos de catálogo aprendidos en el otro ajuste fino. No se documentan tokens de entrenamiento, composición de datos, métodos de alineación como RLHF o DPO, ni ninguna innovación técnica adicional.

## Capacidades

- Generación de texto autorregresiva dentro de la ventana de contexto de Qwen3-0.6B.
- Producción de respuestas con sobre JSON conforme a `corvane.reply/2`, objetivo del ajuste fino «json» reforzado con s = 2,0.
- Recuperación de hechos de catálogo de productos Corvane, objetivo del ajuste fino «products» retenido con s = 1,0.
- Hereda del modelo base la capacidad de obtener salidas en varios idiomas, aunque no se documenta el alcance real tras la fusión.
- Hereda del modelo base la capacidad de seguir la plantilla de chat de Qwen3 y el modo de razonamiento desactivable (`enable_thinking=False`), según la instrucción del autor.
- No hay documentación sobre *tool calling*, capacidades de agente, visión, audio ni razonamiento multi-paso verificadas en este punto de control.

## Casos de uso

- Extracción estructurada para catálogos de productos: el modelo está fusionado precisamente para emitir respuestas dentro del sobre `corvane.reply/2`, de modo que puede encajar como último paso de una canalización que genera fichas de producto en JSON a partir de una consulta de usuario.
- Asistente interno de consulta de catálogo: al combinar el conocimiento de hechos de catálogo con el formato de respuesta, sirve para prototipar un bot de consulta de productos con salida JSON validada por un esquema.
- Generación de respuestas sintéticas de entrenamiento: puede usarse para producir pares entrada-salida JSON a partir de datos de catálogo, que luego se filtran y se emplean como corpus para otros modelos mayores.
- Validación de una receta de fusión por capas: es un caso de uso de investigación; el cociente de escalado s = 2,0 restringido a las 14 últimas capas es reproducible y sirve para estudiar cómo se degradan hechos frente a formato al ajustar el coeficiente.
- Prototipado en local y pruebas de humo: con 0,75 mil millones de parámetros en float16 y 1,5 GB de pesos, cabe en una GPU de consumo o incluso en CPU cuantizado, lo que permite iterar sobre la plantilla de chat y el esquema JSON sin coste de infraestructura.
- Base para un segundo ajuste fino: al ser pesos completos safetensors sin adaptadores, se pueden cargar con transformers y aplicar un ajuste adicional sobre un subconjunto de datos propio antes de pasar a un modelo mayor.
- Clasificación rápida con salida estructurada: el formato de respuesta forzado a JSON permite usarlo como clasificador o etiquetador en tareas donde la salida deba consumirse por programa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Ni el repositorio de Hugging Face ni la model card aportan métricas de MMLU, HumanEval, GSM8K, evaluación de la adherencia al esquema JSON ni comparativas con el modelo base.

## Requisitos de hardware

- Inferencia en float16: aproximadamente 1,5 GB solo de pesos, más caché KV y activaciones; se calcula un total en torno a 2 GB de VRAM para contextos moderados.
- Inferencia cuantizada a 8 bits: aproximadamente 0,8 GB de pesos; a 4 bits, en torno a 0,5 GB (cálculo estimado según el tamaño de 751 millones de parámetros).
- Cabe en cualquier GPU de consumo con 4 GB o más de VRAM; también en CPU con llama.cpp, aunque con latencia mayor.
- GPU recomendadas: no se requieren aceleradores de centro de datos; sirven una RTX 3060/4060 o superiores, o incluso una iGPU para pruebas.
- Opciones de despliegue: transformers con los pesos safetensors, llama.cpp o Ollama tras conversión a GGUF, y vLLM o TGI para servicio HTTP si se requiere concurrencia.
- Latencia y rendimiento: no disponibles; no se han publicado medidas de tokens por segundo ni de latencia de primera ficha.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Corvane combined model (hf-index-slots/merge-fine-tunes-r86939112) | 751.632.384 | 32.768 tokens heredados de Qwen3-0.6B | No disponible | No disponible | 0 descargas, 0 likes |
| Qwen/Qwen3-0.6B | 751.632.384 | 32.768 tokens | Sí, publicado por Alibaba en la model card | Apache 2.0 | Modelo oficial con uso amplio |
| Qwen/Qwen2.5-0.5B-Instruct | ~494 millones | 32.768 tokens | Sí, publicado por Alibaba | Apache 2.0 | Modelo oficial con uso amplio |
| Llama-3.2-1B-Instruct | ~1.240 millones | 128.000 tokens | Sí, publicado por Meta | Llama 3.2 Community License | Amplia disponibilidad |

Frente al Qwen3-0.6B original, este punto de control añade el comportamiento de formato JSON y los hechos de catálogo Cabrante/Corvane, pero no aporta licencia declarada ni evaluación, por lo que para uso general conviene partir del modelo base oficial. Frente a Qwen2.5-0.5B-Instruct y Llama-3.2-1B-Instruct, la diferencia de tamaño (0,75 frente a 0,49 y 1,24 mil millones de parámetros) sitúa al modelo en el mismo escalón de modelos pequeños desplegables en GPU de consumo, sin ventaja de contexto frente a Llama 3.2.

## Limitaciones y advertencias

- Licencia no disponible: el repositorio no declara licencia, lo que impide asumir términos de uso comercial aunque el modelo base sea Apache 2.0. Conviene verificarlo antes de cualquier uso en producción.
- Modelo experimental sin descargas ni likes: no hay evidencia de uso real, validación comunitaria ni mantenimiento posterior; la fecha de actualización es el mismo día de creación (27 de diciembre de 2026).
- La combinación aritmética de dos ajustes finos puede degradar capacidades generales del modelo base (razonamiento, matemáticas, código) por interferencia de tareas; no hay evaluación que cuantifique esa degradación.
- Riesgo de alucinación: al reforzarse los hechos de catálogo con s = 1,0 y el formato con s = 2,0, el modelo puede emitir con alta confianza campos JSON o datos de producto que no sean correctos; la salida debe validarse contra un esquema y contra la fuente de verdad.
- El autor exige `enable_thinking=False` y ausencia de *system prompt*; usarlo con otras configuraciones puede producir salidas fuera del sobre `corvane.reply/2`.
- Idiomas soportados no documentados: no se garantiza el multilingüismo tras la fusión aunque el modelo base lo ofrezca.
- Contexto de 32K tokens en un modelo de 0,75 mil millones de parámetros: la calidad en ventanas largas puede degradarse y no hay datos de evaluación que lo respalden.
- Sin adaptadores ni configuración adicional: el modelo solo publica los pesos completos; si se necesita un comportamiento distinto al de la model card, hay que reajustar sobre estos pesos.

## Enlaces

- Página de Hugging Face: https://huggingface.co/hf-index-slots/merge-fine-tunes-r86939112
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Referencias citadas en la model card, sin enlace verificado: repositorios `fx-merge-fine-tunes-products` y `fx-merge-fine-tunes-json` del mismo autor; no se han encontrado URL en la información disponible.
- Paper, blog, repositorio de código y demo: no disponibles.
