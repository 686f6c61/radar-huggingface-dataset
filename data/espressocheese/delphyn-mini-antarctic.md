# espressocheese/delphyn-mini-antarctic

## Resumen

Delphyn Mini Antarctic es un ajuste fino (fine-tune) del modelo base thinkingmachines/Inkling-2-Mini, empaquetado por el autor espressocheese para el dispositivo Flipper One de 16 GB de RAM (SoC Rockchip RK3576 con Debian 13). Se distribuye como opción de "escalado": el asistente carga por defecto un modelo pequeño y, cuando este invoca la herramienta `escalate`, el runtime descarga el modelo por defecto y carga este en su lugar para resolver la consulta con mayor capacidad.

El modelo tiene 26.070.390.272 parámetros (aproximadamente 26,1 mil millones) según los pesos en safetensors del repositorio, y se distribuye principalmente en formato GGUF cuantizado a IQ3_XXS (11,75 GB) para ejecución en CPU con llama.cpp. La versión v0.1 es el fine-tune específico para las herramientas del Flipper One, entrenado sobre los datos actuales de tool calling del proyecto, aunque el autor advierte que es una versión muy temprana y aún no evaluada.

Su relevancia radica en el enfoque: un modelo de 26B ejecutándose en CPU dentro de un dispositivo embebido de 16 GB, con contexto de 64K y decodificación especulativa mediante un draft head DSpark, empaquetado junto a una familia completa de asistentes locales segmentados por tramos de RAM (4, 8 y 16 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de thinkingmachines/Inkling-2-Mini); detalles internos no disponibles |
| Parametros totales | 26.070.390.272 (~26,1 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (64K) en la configuración medida del Flipper One |
| Tipos de cuantizacion | GGUF IQ3_XXS (v0.1 y stock); Q8_0 para el draft head; Q8_K_XL como referencia de evaluación; pesos de expertos en NVFP4 en el fine-tune |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (ficheros stock) y CC BY-NC 4.0 (pesos del fine-tune) |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer del que no se detallan en la información disponible ni la composición del dataset ni el número de tokens de entrenamiento. La model card menciona que los pesos de los expertos (down-projection experts) se distribuyen en formato NVFP4, lo que sugiere una arquitectura con componentes de tipo mezcla de expertos (MoE), aunque el número de parámetros activos no se especifica. El draft head DSpark, exportado por Unsloth sin modificar, es un cabezal de decodificación especulativa entrenado para el modelo base.

El fine-tune v0.1 se entrenó sobre los datos actuales de conversaciones con herramientas (tool conversations) del Flipper One, y el autor señala que las habilidades de programación, ROS y FlipCTL llegarán en la siguiente versión. Para la cuantización se usó una importance matrix (imatrix) derivada de conversaciones de herramientas del Flipper One, y se midió la divergencia KL frente a Q8_K_XL en texto del dominio (20 fragmentos de 2.048 tokens). El archivo stock incluido es la cuantización UD-IQ3_XXS de Unsloth, espejada sin modificar (revisión 8078d14), que resultó la más pequeña y precisa de las candidatas evaluadas.

## Capacidades

- Generación de texto conversacional multi-turno con 64K de contexto.
- Tool calling / function calling, con integración explícita en el mecanismo `escalate` del runtime del Flipper One.
- Razonamiento en varios pasos orientado a agentes locales (modelo de escalado dentro de un pipeline de asistente).
- Decodificación especulativa mediante draft head DSpark (`--spec-type draft-dspark`).
- Ejecución en CPU pura con llama.cpp, sin necesidad de GPU.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Habilidades de programación, ROS y FlipCTL: anunciadas para la próxima versión, no presentes en v0.1.

## Casos de uso

- Asistente local en dispositivo embebido: el modelo se carga bajo demanda en un Flipper One de 16 GB cuando el modelo por defecto invoca `escalate`, resolviendo consultas complejas sin conexión a la nube.
- Automatización de tareas con herramientas en el dispositivo: gracias al soporte de tool calling y a los datos de entrenamiento específicos de las herramientas del Flipper One, puede encadenar llamadas a funciones locales.
- Conversaciones de contexto largo en hardware limitado: los 64K tokens permiten mantener historiales extensos o procesar documentos largos en un dispositivo de 16 GB con caché KV cuantizada (q8_0/q4_0).
- Despliegue en entornos sin GPU: al ejecutarse en CPU con llama.cpp, es adecuado para servidores modestos, equipos de campo o dispositivos con Debian donde no hay acelerador disponible.
- Sustitución de modelos en caliente en pipelines de agentes: el patrón de escalado (descargar el modelo por defecto, cargar este) sirve como referencia para arquitecturas de enrutamiento entre modelos pequeños y grandes.
- Evaluación de cuantizaciones agresivas: el repositorio documenta metodología de comparación de cuantizaciones con KLD, PPL y coincidencia de top token, útil como caso práctico para quien necesite comprimir modelos grandes a presupuestos de memoria ajustados.
- Prototipado de asistentes de voz o domótica local: como componente de razonamiento en un asistente doméstico autoalojado, siempre que se validen previamente sus capacidades, dado el estado embrionario de la versión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). La model card solo aporta métricas de calidad de cuantización:

| Candidata | Tamano | KLD medio | KLD percentil 99 | Mismo top token | PPL |
|---|---|---|---|---|---|
| Unsloth UD-IQ3_XXS (incluida) | 11,66 GB | 0,0362 | 0,477 | 94,9 % | 2,287 |
| D3 propia | 12,09 GB | 0,0415 | 0,551 | 94,7 % | 2,306 |
| D1b propia | 12,26 GB | 0,0407 | 0,528 | 94,6 % | 2,315 |
| D2 propia | 11,96 GB | 0,0420 | 0,548 | 94,5 % | 2,312 |
| Asignación automática de llama.cpp a 12,3 GB | 12,29 GB | 0,0471 | 0,616 | 94,2 % | 2,333 |

## Requisitos de hardware

- VRAM/RAM estimada: el fichero v0.1 IQ3_XXS ocupa 11,75 GB; en uso se estiman ~12,5 GB a 4K de contexto y ~13,8 GB a 16K con caché KV en f16. Con caché KV cuantizada (q8_0/q4_0) y flash attention, el pico medido es de 13,22 GB con 64K de contexto.
- El fichero stock UD-IQ3_XXS ocupa 11,66 GB.
- Draft head DSpark Q8_0: 0,50 GB adicionales (~0,6 GB en uso).
- GPU recomendadas: no aplica; el modelo está empaquetado para CPU. No se proporcionan datos de rendimiento en GPU.
- Consumer GPU: no hay datos de ejecución en GPU en la información disponible; el diseño apunta a CPU en un SoC ARM (Rockchip RK3576).
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `--jinja`, flash attention (`-fa on`), cuantización de caché KV y decodificación especulativa DSpark. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; el autor indica que las aceleraciones del draft head están en medición y que la configuración final se ajustará en el dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Delphyn Mini Antarctic (este) | ~26,1 B | 64K | Apache-2.0 (stock) / CC BY-NC 4.0 (fine-tune) | GGUF en Hugging Face |
| Delphyn Mini Arctic | no disponible | no disponible | no disponible | GGUF en Hugging Face (misma familia) |
| Delphyn Mini Pacific | no disponible (Gemma 4 E2B) | no disponible | no disponible | GGUF en Hugging Face (misma familia) |
| Delphyn Mini Atlantic | no disponible (Gemma 4 E4B) | no disponible | no disponible | GGUF en Hugging Face (misma familia) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparativa se limita a la pertenencia a la misma familia de asistentes locales del proyecto Flipper One.

## Limitaciones y advertencias

- Versión v0.1 muy temprana: entrenada pero no evaluada; el autor advierte de asperezas y espera actualizaciones frecuentes.
- Licencia dual: los ficheros stock son Apache-2.0, pero los pesos del fine-tune están bajo CC BY-NC 4.0, lo que restringe el uso comercial de la versión ajustada.
- El draft head DSpark se entrenó para el modelo base, no para el fine-tune, por lo que acepta menos tokens y su ganancia de velocidad aún no está cuantificada.
- Solo se carga un modelo grande a la vez; el runtime debe descargar el modelo por defecto antes de cargar este, lo que introduce latencia de intercambio.
- Habilidades de programación, ROS y FlipCTL ausentes en esta versión.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a cualquier modelo de este tipo sin evaluación publicada.
- Las estimaciones de memoria son aproximadas (fichero + caché KV de 16 bits + ~0,4 GB) y dependen de la configuración de llama.cpp.
- No hay benchmarks estándar publicados, por lo que no se puede verificar su calidad frente a alternativas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/espressocheese/delphyn-mini-antarctic
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Delphyn Mini Arctic: https://huggingface.co/espressocheese/delphyn-mini-arctic
- Delphyn Mini Pacific: https://huggingface.co/espressocheese/delphyn-mini-pacific
- Delphyn Mini Atlantic: https://huggingface.co/espressocheese/delphyn-mini-atlantic
- Delphyn Nano Pacific: https://huggingface.co/espressocheese/delphyn-nano-pacific
- Delphyn Nano Atlantic: https://huggingface.co/espressocheese/delphyn-nano-atlantic
- Delphyn Nano Arctic: https://huggingface.co/espressocheese/delphyn-nano-arctic
- Delphyn Nano Antarctic: https://huggingface.co/espressocheese/delphyn-nano-antarctic
- Delphyn Micro Pacific: https://huggingface.co/espressocheese/delphyn-micro-pacific
- Delphyn Micro Atlantic: https://huggingface.co/espressocheese/delphyn-micro-atlantic
- Delphyn Micro Arctic: https://huggingface.co/espressocheese/delphyn-micro-arctic
- Delphyn Micro Antarctic: https://huggingface.co/espressocheese/delphyn-micro-antarctic
- Página del dispositivo Flipper One: https://flipper.net/pages/flipper-one
