# abayb/inkling2-looped-lens

## Resumen

Inkling2-looped-lens es un conjunto de pesos de tipo "lens" (lente logit) de precisión lineal, publicados por el usuario abayb, diseñados para su uso con el modelo base `thinkingmachines/Inkling-2-Mini`. No es un modelo de lenguaje generativo, sino un artefacto de interpretabilidad: proyecta estados ocultos intermedios del modelo base al espacio de vocabulario para inspeccionar qué tokens se predicen en cada capa y cada visita del bucle.

El artefacto se enmarca en la Fase 2 de "The Looped Lens Challenge", una competición de NDIF centrada en modelos transformer con bucle (looped transformer). La técnica combina un backbone Coda de dos capas (L18 y L19 del modelo base) con un ensemble lineal de cuatro componentes calibrados, y aplica higiene estática de vocabulario para filtrar tokens de control y puntuación.

Su relevancia es acotada pero específica: sirve a investigadores que necesitan una lente calibrada y reproducible para analizar el comportamiento interno de Inkling-2-Mini sin entrenar su propia sonda. El repositorio ocupa 0,3 GB y contiene un único fichero `coda_bar_v1.safetensors` bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente logit de precision lineal sobre backbone Coda de 2 capas (L18-L19 de Inkling-2-Mini); no es un modelo generativo |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Inkling-2-Mini) |
| Tipos de cuantizacion | No disponible; pesos publicados en safetensors (presumiblemente fp32/fp16, no especificado) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`coda_bar_v1.safetensors`) |

## Arquitectura y entrenamiento

El método descrito en la model card parte de un backbone Coda exacto de dos capas (`c20`): enruta cada visita del núcleo con bucle, representada por `(h, block_states)`, a través de las capas Coda deslizantes L18 y L19 del propio Inkling-2-Mini, deteniéndose antes del pico de normalización y plantilla de chat de L22. Sobre esa representación se construye un ensemble geométrico puramente lineal de misma visita, calibrado como distribución de Boltzmann truncada top-64, con cuatro componentes ponderados: `c20` zero-shot (peso 0,15), BlockAttnRes Affine Coda-Linear con compuerta por norma (0,25), regresión ridge de segundo orden sobre `[h, c20]` con KL de negativos duros (0,25) y Coda-BAR Linear estandarizado por z-score por coordenada (0,35).

Además, se aplica higiene estática de vocabulario independiente del prompt: filtrado de tokens de control y puntuación, y deduplicación canónica por mayúsculas y espacios en blanco. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; el entrenamiento es de una sonda supervisada, no de un modelo de lenguaje.

## Capacidades

- Proyección de estados ocultos intermedios al espacio de vocabulario (logit lens) en cada visita del bucle de Inkling-2-Mini.
- Ensemble calibrado de cuatro lentes lineales con pesos explícitos y reproducibles.
- Backbone Coda restringido a L18-L19, evitando la distorsión de la plantilla de chat y la normalización de L22.
- Filtrado estático de tokens de control, puntucción y duplicados por mayúsculas/espacios.
- Integración prevista con el ecosistema NDIF para el desafío Looped Lens.
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües: es un artefacto de análisis, no un modelo de inferencia.

## Casos de uso

- Análisis de interpretabilidad en modelos con bucle: inspeccionar qué token predice Inkling-2-Mini en cada visita del núcleo usando la lente calibrada, sin entrenar una sonda propia.
- Reproducción de resultados del Looped Lens Challenge: comparar la lente `coda_bar_v1` con otras lentes enviadas a la Fase 2 bajo las mismas condiciones de evaluación.
- Diagnóstico de capas intermedias: localizar en qué visita del bucle emerge una predicción concreta y cómo evoluciona hasta la capa final.
- Investigación de mecanismos de copia y recuperación: usar la higiene de vocabulario para separar tokens de contenido de tokens de control y puntucción al estudiar patrones de copia.
- Auditoría de sesgos léxicos: examinar la distribución top-64 de Boltzmann en prompts controlados para detectar sesgos en las preferencias tempranas del modelo base.
- Desarrollo de herramientas NDIF: integrar la lente como componente de pipelines de análisis remoto de activaciones de Inkling-2-Mini.
- Docencia y formación: ilustrar cómo funciona una logit lens y cómo se calibra un ensemble lineal sobre un transformer con bucle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada; el repositorio ocupa 0,3 GB en disco, pero la lente requiere cargar Inkling-2-Mini para operar, por lo que la VRAM vendrá determinada por el modelo base.
- GPU recomendadas: no disponible; depende del modelo base y del entorno NDIF utilizado.
- Cabe en GPU consumer: no disponible; el artefacto de lente en sí es ligero, pero el modelo base condiciona el requisito.
- Opciones de despliegue: no se especifican; el formato safetensors es compatible con PyTorch y con el ecosistema NDIF. No hay indicios de soporte en vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abayb/inkling2-looped-lens | Lente logit lineal (Coda-BAR) | No disponible | No disponible | MIT | Hugging Face |
| Lentes logit estándar (p. ej. tuned lens) | Sonda lineal por capa | Depende del vocabulario y la capa | No aplica | Variable | Repositorios de investigación |
| Otras lentes del Looped Lens Challenge | Sondas calibradas para modelos con bucle | No disponible | No disponible | Variable | NDIF / Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde prompts; su uso requiere cargar Inkling-2-Mini y extraer activaciones.
- La lente está calibrada específicamente para Inkling-2-Mini y para las capas L18-L19; no es transferible a otros modelos sin recalibración.
- El backbone se detiene antes de L22 por el pico de normalización y plantilla de chat; las predicciones en capas posteriores no están cubiertas.
- La distribución top-64 de Boltzmann trunca el vocabulario, por lo que pueden perderse tokens de baja probabilidad relevantes en análisis finos.
- La higiene de vocabulario es estática e independiente del prompt; puede eliminar tokens legítimos en contextos donde la puntucción sea informativa.
- No se especifican idiomas soportados ni datos de entrenamiento, lo que limita la reproducibilidad completa del calibrado.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantías de idoneidad para producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/abayb/inkling2-looped-lens
- Looped Lens Challenge (NDIF): https://ndif.us/looped-lens-challenge/
- Modelo base referenciado: `thinkingmachines/Inkling-2-Mini` (no se proporciona URL directa en la información disponible)
