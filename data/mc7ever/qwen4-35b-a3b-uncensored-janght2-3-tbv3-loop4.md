# MC7ever/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-TBv3-Loop4

## Resumen

Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-TBv3-Loop4 es una compilación comunitaria (fine-tune y reempaquetado) del modelo Qwen4-35B-A3B, un transformer de arquitectura Mixture-of-Experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta versión, publicada por el usuario MC7ever, parte del modelo base sin censura de dealignai y añade una plantilla de chat propia denominada Turbo Brilliance V3.0, junto con una configuración de generación ajustada y compatibilidad con la librería MLX de Apple para ejecución en hardware Apple Silicon.

El modelo declara 35B de parámetros en su nombre (A3B indica aproximadamente 3B de parámetros activos por token), aunque el recuento real de pesos en safetensors asciende a 26.419.461.779 parámetros, lo que sugiere una discrepancia entre el nombre comercial y el contenido efectivo de los pesos. El repositorio ocupa 24,5 GB y se distribuye en cuantización de 8 bits.

La relevancia de esta ficha radica en que ilustra el ecosistema de derivados comunitarios sobre modelos abiertos: plantillas de chat con enrutado automático de personas, sidecars opcionales para profundidad recurrente y enrutado multimodal, todo sobre una licencia Apache 2.0. No obstante, se trata de un artefacto con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica verificable más allá de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), tag `qwen4_moe` |
| Parametros totales | 26.419.461.779 (pesos reales en safetensors); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (tag `8-bit`); build MLX de precisión mixta (JANG) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts en el que solo una fracción de los parámetros totales se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La model card menciona que el build original de dealignai incorpora MTP (multi-token prediction) y DFlash2, aunque no se detalla su implementación ni el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Toda esa información se considera no disponible.

La aportación específica de esta versión es la plantilla de chat Turbo Brilliance V3.0, que introduce construcciones de personas composables mediante etiquetas del tipo `{REASON:...}`, con enrutado automático cuando no se especifica ninguna (por ejemplo, selecciona combinaciones de personas orientadas a código, matemáticas, estrategia o escritura creativa según el contenido). También permite flags en línea para controlar el esfuerzo de razonamiento, la longitud de respuesta y el número de pasadas internas de crítica (hasta tres). La plantilla además elimina las etiquetas del texto del usuario, comprime directivas de sistema repetidas a partir del segundo turno y gestiona listas de contenido multimodal. La configuración de generación añade `min_p: 0.05` y `repetition_penalty: 1.0` sobre los valores del modelo base (`temperature: 1.0`, `top_k: 20`, `top_p: 0.95`).

Como complemento opcional, la model card describe un sidecar de 34,82 MB denominado Loop4-HC v3.0 que aplica profundidad recurrente en tres pasadas sobre las capas 12 a 27 sin modificar los pesos base, y un esquema de enrutado multimodal en el que torres Omni externas (Qwen3-Omni-30B-A3B, LFM3-Omni-2B) actúan como front-end de audio o vídeo y pasan transcripciones al modelo principal.

## Capacidades

- Generación de texto y razonamiento multi-paso, con control explícito del esfuerzo de razonamiento mediante flags de la plantilla.
- Modos de persona composables: combinación dinámica de dos o más personas (por ejemplo, orientadas a razonamiento científico, código, estrategia o escritura creativa) en una misma consulta.
- Enrutado automático de persona cuando no se especifica etiqueta, en función del contenido de la petición.
- Pasadas internas de autocrítica configurables (de una a tres) para refinar respuestas.
- Soporte de tool calling según el enrutado automático que activa la persona orientada a herramientas cuando detecta herramientas presentes (no confirmado de forma independiente).
- Gestión de contenido multimodal a nivel de plantilla (listas de imagen, vídeo y audio), aunque el procesamiento real requiere torres Omni externas.
- Compresión de anclas multi-turno y eliminación de etiquetas del texto del usuario.
- Modo de ayuda interactiva que lista módulos disponibles y recomienda etiquetas.

## Casos de uso

- Asistente de razonamiento científico en local: con la persona de matemáticas y física activada y esfuerzo alto, el modelo puede abordar problemas de derivación paso a paso en un Mac con suficiente memoria unificada, sin depender de servicios en la nube.
- Generación de código en estación de trabajo Apple Silicon: la persona orientada a código y errores se activa automáticamente ante consultas de programación, lo que permite integrar el modelo en editores o scripts locales mediante MLX.
- Prototipado de agentes con herramientas: el enrutado automático hacia la persona de herramientas cuando hay tool calling disponible facilita construir bucles de agente de varios pasos en entornos de desarrollo.
- Escritura creativa y guiones: la combinación de personas de narrativa y comedia permite generar borradores de ficción o diálogos con tono controlado, útil para talleres o preproducción de contenidos.
- Análisis de estrategia y contratos: la persona de negocio y análisis legal puede emplearse para resumir documentos o generar borradores de análisis, siempre con revisión humana dado el riesgo de alucinación.
- Investigación sobre plantillas de chat y enrutado de personas: el modelo sirve como banco de pruebas para estudiar cómo afectan las construcciones de persona y las pasadas de autocrítica a la calidad de las respuestas.
- Experimentación con profundidad recurrente: mediante el sidecar Loop4-HC se puede evaluar el efecto de pasadas recurrentes sobre capas intermedias sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 24,5 GB en cuantización de 8 bits, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM, más margen para el contexto y el runtime.
- Diseñado para Apple Silicon mediante MLX; encaja en equipos con 32 GB de memoria unificada o más (M-series Pro, Max o Ultra), y con holgura en configuraciones de 64 GB o superiores.
- En GPU discretas no es el formato nativo (pesos MLX); requeriría conversión a otro runtime, no documentada en la model card.
- Despliegue previsto con oMLX u Osaurus apuntando a una carpeta local de modelos MLX; también se menciona `mlx-lm` para el sidecar Loop4-HC.
- No se dispone de datos de latencia ni throughput.
- El sidecar Loop4-HC añade solo 34,82 MB, por lo que su coste de almacenamiento es despreciable frente a los pesos principales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-TBv3-Loop4 | 26,4B reales (nombre 35B, ~3B activos) | No disponible | Apache 2.0 | safetensors MLX 8-bit | Derivado comunitario con plantilla Turbo Brilliance V3.0 |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | No disponible | Apache 2.0 | safetensors | Modelo original sin modificaciones de plantilla |
| dealignai/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3 | 35B nominales, ~3B activos | No disponible | Apache 2.0 | safetensors MLX | Versión sin censura con MTP y DFlash2, base directa de esta ficha |

No se dispone de datos de rendimiento comparado entre estas variantes.

## Limitaciones y advertencias

- No hay benchmarks publicados que permitan verificar la calidad del modelo ni de la plantilla Turbo Brilliance V3.0.
- El recuento real de parámetros (26,4B) no coincide con el nombre comercial (35B), lo que puede inducir a error sobre el tamaño efectivo.
- El modelo es una versión sin censura: puede generar contenido sensible, ofensivo o inseguro, y no se documentan las salvaguardas eliminadas ni su alcance.
- Riesgo elevado de alucinación, especialmente en las personas de análisis legal o estratégico, donde no se garantiza precisión factual.
- Las capacidades multimodales solo funcionan con torres Omni externas; el modelo por sí mismo no procesa audio ni vídeo de forma nativa.
- La plantilla de chat con etiquetas `{REASON:...}` es específica de este repositorio; usarla fuera de él o con otros runtimes puede producir comportamiento inesperado.
- El sidecar Loop4-HC y el enrutado Omni son componentes opcionales de terceros, no verificados de forma independiente en esta ficha.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y del derivado sin censura antes de un uso comercial.
- Formato MLX: no es directamente portable a vLLM, TGI o llama.cpp sin conversión, no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/MC7ever/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-TBv3-Loop4
- Modelo base sin censura: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sidecar Loop4-HC v3.0: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
