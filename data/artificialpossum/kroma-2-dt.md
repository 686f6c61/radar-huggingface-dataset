# artificialpossum/Kroma-2-DT

## Resumen

Kroma-2-DT es un checkpoint de generación de imágenes derivado de los modelos Krea 2 Raw y Krea 2 Turbo, publicado por el usuario artificialpossum en Hugging Face. No se trata de un modelo de lenguaje, sino de un modelo de difusión para síntesis de imágenes que combina una mezcla de LoRAs (incluyendo varias versiones de Kroma 2) fusionadas sobre las bases de Krea 2, con el objetivo específico de funcionar bien dentro de la aplicación DrawThings. El foco declarado del autor es el fotorrealismo y la emulación de medios analógicos antiguos, como el grano de película química, aunque según la model card el modelo conserva y amplía las capacidades generales de Krea 2.

La versión documentada en la model card es la 6.2, que el autor señala como probablemente la última de la serie. Se distribuye en dos variantes principales: una mezcla Raw con aproximadamente un 75 % de Turbo "horneado", y una variante Turbo pura, además de LoRAs extraídas del proceso de fusión (la versión 5.3 es la última LoRA publicada, ya que no hay LoRA para la 6.2). El repositorio ocupa 237 GB, un tamaño coherente con múltiples checkpoints en precisión alta y LoRAs en fp32.

La relevancia de este modelo es acotada y muy específica: está pensado para usuarios de DrawThings que quieran un Krea 2 "descensurado" con un horizonte de conocimiento ampliado y estética fílmica, con ajustes de muestreo concretos (sampler TCD, CFG 1.0, shift 3.50) y resoluciones de 1,5 a 2,0 megapíxeles. La información pública disponible no incluye datos de arquitectura interna, parámetros, licencia ni idiomas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión derivado de Krea 2 Raw y Krea 2 Turbo; detalles internos no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; sin ventana de contexto de tokens) |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors; una LoRA indicada como fp32) |
| Idiomas soportados | no disponible (prompts en lenguaje natural; idiomas no declarados) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoints y LoRAs) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Krea 2 ni sobre el número de parámetros, la composición del dataset o el proceso de entrenamiento. Lo que sí documenta el autor es el método de construcción: Kroma-2-DT es una fusión (merge) de varias LoRAs de Krea 2, incluyendo distintas versiones de Kroma 2, aplicadas sobre los checkpoints Krea 2 Raw y Krea 2 Turbo. Posteriormente se extrajeron LoRAs del propio merge para redistribuirlas por separado, como la K2_KromaMix_v5.3_e95_fp32 y una Turbo LoRA extraída por el autor (K2_Turbo-v9a_r256).

La variante principal, Krea 2 Kroma Mix v6.2, incorpora aproximadamente un 75 % de Turbo "horneado" en la base Raw, lo que permite generar borradores aceptables en 10 pasos y resultados finales en 22-25 pasos con sampler TCD. No se mencionan técnicas como RLHF, DPO ni decodificación especulativa, ya que no aplican a este tipo de modelo. La innovación práctica es la optimización de los pesos y de los parámetros de muestreo para el motor de DrawThings, incluyendo la compatibilidad con TCD (Trajectory Consistency Distillation) y con samplers de tipo trailing.

## Capacidades

- Generación de imágenes texto-a-imagen con resolución preferente de 1,5 a 2,0 MP (por ejemplo, 1536x1024 o 1920x1280).
- Fotorrealismo orientado a retrato y escena, con especial énfasis en la estética de película analógica y medios antiguos.
- Generación rápida en modo borrador: la variante v6.2 produce resultados utilizables en 10 pasos.
- Variante Turbo para generación de baja latencia: 8 pasos con DDIM Trailing, 10 pasos con TCD o Euler A Trailing.
- Compatibilidad con LoRAs: la LoRA KromaMix 5.3 puede aplicarse al 100 % de fuerza sobre Krea 2 Turbo, o sobre Krea 2 Raw junto con la Turbo LoRA extraída.
- Amplitud temática heredada de Krea 2: el autor afirma que el modelo puede hacer todo lo que hace Krea 2 "y algo más", sin detallar categorías concretas.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking; no aplica a su naturaleza.

## Casos de uso

- Retrato fotorrealista con estética fílmica: usar la variante v6.2 con sampler TCD a 10 % SSS, CFG 1.0 y shift 3.50 para obtener imágenes de 1536x1024 con grano y respuesta tonal de película analógica, aprovechando el ajuste específico del modelo a ese look.
- Previsualización rápida en flujos de diseño: generar borradores en 10 pasos con la variante Turbo y, si el resultado convence, repetir la generación a 22-25 pasos para la versión final, reduciendo el coste de iteración.
- Producción de imágenes de fondo para webs y editorial: resoluciones de 1,5-2,0 MP suficientes para cabeceras y banners, con la ventaja de que el modelo está calibrado para DrawThings y no requiere ajuste manual de CFG.
- Exploración estilística mediante LoRAs: aplicar la LoRA KromaMix 5.3 al 100 % sobre Krea 2 Turbo para recuperar el estilo de versiones anteriores, o combinarla con la Turbo LoRA sobre Krea 2 Raw para controlar el equilibrio entre calidad y velocidad.
- Creación de material visual con referencias a medios antiguos: el foco declarado en emulación de película lo hace adecuado para proyectos de diseño que buscan texturas, halación y colorimetría de negativo químico.
- Uso en dispositivos de consumo a través de DrawThings: al estar empaquetado y ajustado para esa aplicación, permite inferencia local en Mac y equipos con GPU de consumo sin infraestructura de servidor, aunque el tamaño del repositorio (237 GB) obliga a descargar solo los archivos necesarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no publica cifras de memoria; el tamaño del repositorio (237 GB) incluye varios checkpoints y LoRAs, no el peso de un único modelo en memoria.
- GPU recomendadas: no disponible. El ecosistema objetivo es DrawThings, que ejecuta en Apple Silicon (Mac) y en GPUs de consumo compatibles con esa aplicación.
- Cabe en GPU de consumo: previsiblemente sí a través de DrawThings, ya que el modelo está diseñado para esa aplicación, pero no se especifican requisitos mínimos ni modelos de GPU concretos.
- Opciones de despliegue: DrawThings es el entorno documentado y soportado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión de este tipo.
- Latencia y throughput: no disponibles. Solo se indican recuentos de pasos (8-10 en Turbo, 22-25 en la mezcla v6.2) y que 10 pasos bastan para un borrador aceptable.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kroma-2-DT (Krea 2 Kroma Mix 6.2) | Checkpoint de difusión + LoRAs | Krea 2 Raw y Turbo | no aplica | no disponible | Hugging Face, optimizado para DrawThings |
| Krea 2 Raw | Checkpoint de difusión | — | no aplica | no disponible en esta ficha | Referenciado como base; distribución no detallada aquí |
| Krea 2 Turbo | Checkpoint de difusión (destilado) | — | no aplica | no disponible en esta ficha | Referenciado como base; distribución no detallada aquí |

No se dispone de datos de parámetros, rendimiento ni licencia de Krea 2 Raw, Krea 2 Turbo ni de otras alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del checkpoint ni de las LoRAs, lo que impide confirmar si el uso comercial está permitido. Es un riesgo directo para producción.
- Modelo de imágenes, no de lenguaje: no admite tool calling, agentes ni razonamiento textual; cualquier ficha que lo trate como LLM sería incorrecta.
- Dependencia de DrawThings: los parámetros recomendados (sampler TCD, CFG 1.0, shift 3.50) están calibrados para esa aplicación. En otros entornos el comportamiento puede diferir y no está documentado.
- Problemas conocidos de DrawThings: la aplicación fuerza el sampler a TCD Trailing al cambiar de modelo, lo que según el autor produce resultados menos atractivos que TCD, y activa Hi-Res Fix automáticamente por encima de 1536x1024, algo que no debería usarse con este modelo.
- Fecha de creación inusual (2026-08-09) y 0 descargas: los metadatos del repositorio no permiten validar su procedencia ni su adopción; conviene tratar la información con cautela.
- Riesgo de sesgos y alucinación visual: no hay documentación sobre sesgos demográficos ni sobre tendencia a generar anatomía incorrecta, texto ilegible o artefactos; son riesgos habituales en modelos de difusión sin evaluaciones publicadas.
- El autor describe el modelo como una versión "descensurada" de Krea 2: esto implica que puede generar contenido que los filtros del modelo base bloquearían, con las implicaciones legales y de moderación que ello conlleva en un despliegue público.
- La versión 6.2 se anuncia como probablemente la última, y no hay LoRA correspondiente a 6.2; las LoRAs anteriores a 5.3 se desaconsejan ("use at your own peril").

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artificialpossum/Kroma-2-DT
- Checkpoint Krea 2 Kroma Mix v6.2: https://huggingface.co/artificialpossum/Kroma-2-DT/blob/main/Krea%202%20Kroma%20Mix%20v6.2.safetensors
- Checkpoint Krea 2 Kroma Mix Turbo v6.2: https://huggingface.co/artificialpossum/Kroma-2-DT/blob/main/Krea%202%20Kroma%20Mix%20Turbo%20v6.2.safetensors
- LoRA K2_KromaMix_v5.3_e95_fp32: https://huggingface.co/artificialpossum/Kroma-2-DT/blob/main/K2_KromaMix_v5.3_e95_fp32.safetensors
- Turbo LoRA K2_Turbo-v9a_r256: https://huggingface.co/artificialpossum/Kroma-2-DT/blob/main/K2_Turbo-v9a_r256.safetensors
- Especificación de model cards de Hugging Face: https://github.com/huggingface/hub-docs/blob/main/modelcard.md?plain=1
