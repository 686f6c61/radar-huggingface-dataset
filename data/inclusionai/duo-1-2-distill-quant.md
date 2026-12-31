# inclusionAI/Duo-1.2-distill-quant

## Resumen

Duo-1.2-distill-quant es el paquete de pesos cuantizados en FP8 de la variante "Realization" destilada a cuatro pasos de Duo 1.2, un modelo del mundo (world model) multimodal de tipo full-duplex desarrollado por inclusionAI (Ant Group) para generar y predecir interacciones audio-visuales en tiempo real. No es un modelo de lenguaje ni un generador de vídeo aislado: es un modelo recíproco que modela la dinámica conjunta de audio y vídeo bajo una causalidad bidireccional entre entradas y salidas.

El repositorio contiene únicamente el overlay destilado y cuantizado (47,0 GB), que debe combinarse con el bundle base `inclusionAI/Duo-1.2-causal-base`, encargado de aportar el backbone Realization, los códecs, los modelos de voz y el componente Intent v2.1.3. La cuantización en FP8 con escalado por canal (formato ModelOpt) y la destilación a cuatro pasos reducen de forma notable el coste de inferencia frente a los pesos en precisión completa, lo que lo hace relevante ahora para despliegues de interacción audio-visual de baja latencia.

La información pública disponible sobre arquitectura, número de parámetros y longitud de contexto es escasa; los campos no documentados se marcan como "no disponible". Los pesos se inicializaron a partir de MiniMax H3 y se entrenaron posteriormente por el equipo de Duo, bajo licencia MiniMax H3 Community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone "Realization" multimodal con componente Intent v2.1.3 (detalle arquitectónico completo no disponible); modelo de mundo causal para generación conjunta de audio y vídeo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 con escalado por canal (ModelOpt FP8, per-channel scaling) |
| Idiomas soportados | no disponible (los componentes de voz/speech provienen del bundle base) |
| Licencia | Otra: minimax-h3-community-license (vía LICENSE y NOTICE del repositorio) |
| Formato de pesos | safetensors (librería `duo-world-model`, integración con `diffusers`) |

Datos adicionales del repositorio: creado el 2026-12-27, actualizado el 2026-12-29, 16.266 descargas, 1 like, 47,0 GB de tamaño. Dependencia obligatoria: `inclusionAI/Duo-1.2-causal-base`. Sampler por defecto: Euler, 4 pasos, flow shift 5,0.

## Arquitectura y entrenamiento

Duo se presenta como un "modelo del mundo recíproco para interacción full-duplex": en lugar de generar vídeo o audio a partir de una condición fija, modela la interacción audio-visual en tiempo real con causalidad bidireccional, es decir, capaz de reaccionar a entradas del interlocutor mientras produce salida. El repositorio documenta que el sistema se compone de un backbone denominado "Realization" más un componente "Intent v2.1.3", junto con códecs y modelos de voz que se distribuyen en el bundle `Duo-1.2-causal-base`. Esta variante concreta es un overlay "Realization" destilado a cuatro pasos, por lo que el proceso de generación se ejecuta con un sampler Euler de 4 pasos y `flow shift` 5,0 en lugar de los pasos habituales de un modelo de difusión completo.

Respecto al entrenamiento, la ficha oficial indica que los pesos se inicializaron a partir de MiniMax H3 y fueron entrenados posteriormente por el equipo de Duo. No se documenta en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF o DPO. La innovación técnica destacable y verificable en la ficha es la combinación de destilación a cuatro pasos con cuantización FP8 por canal (ModelOpt), orientada a latencia baja en inferencia de audio-vídeo.

## Capacidades

- Generación de vídeo y audio de forma conjunta (audio-visual generation), con modelo causal para interacción en tiempo real.
- Modelado de mundo (world model): predicción de la evolución de un entorno audio-visual.
- Interacción full-duplex recíproca: procesa y produce audio y vídeo simultáneamente.
- Destilación a cuatro pasos con sampler Euler, flow shift 5,0, para reducir coste de inferencia.
- Cuantización FP8 por canal lista para runtime compatible con ModelOpt FP8.
- Componente Intent v2.1.3 (proveniente del bundle base) para interpretación de intenciones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo "thinking" u otras capacidades especiales: no disponible.

## Casos de uso

- **Avatares conversacionales en tiempo real**: el modelo genera audio y vídeo de forma sincronizada y full-duplex, por lo que puede alimentar un avatar que responde al usuario mientras escucha, sin el corte secuencial típico de pipelines TTS + talking-head.
- **Telepresencia y agentes audiovisuales interactivos**: al ser un modelo del mundo causal, puede utilizarse para simular respuestas coherentes de un entorno ante las acciones del interlocutor en aplicaciones de presencia remota.
- **Generación de vídeo con audio integrado para prototipado creativo**: el paquete destilado a cuatro pasos permite producir clips audio-visuales en pocos pasos de muestreo, adecuado para iteración rápida en preproducción.
- **Simulación de entornos para entrenamiento de agentes**: el componente "world model" permite rodar escenarios audio-visuales controlados en los que un agente percibe y actúa, útil para evaluar políticas antes de pasar a entornos reales.
- **Investigación en modelos full-duplex**: sirve como referencia reproducible con pesos FP8 públicos para estudiar búsqueda, latencia y estabilidad del modo recíproco (convocatoria a la colección Duo v1 y al repositorio de código).
- **Despliegue en producción con vLLM-Omni**: el repositorio documenta explícitamente el uso con vLLM-Omni mediante `--model-root` (bundle base) y `--fp8-transformer` (este overlay), lo que lo hace apto para servir endpoints de interacción audio-visual.
- **Integración en pipelines `diffusers` / librería `duo-world-model`**: al estar etiquetado como `diffusers`, encaja en flujos de generación condicionada que ya usan esa librería, reduciendo el coste de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 47,0 GB en safetensors, en formato FP8. La VRAM necesaria para cargar los pesos es, como mínimo, del orden del tamaño del repo, más el overhead del backbone Realization completo y los códecs/speech models del bundle base (no cuantificados en esta ficha).
- Al depender de un bundle base adicional (`inclusionAI/Duo-1.2-causal-base`), el requisito real es la suma de ambos paquetes.
- GPU recomendadas: no disponibles; por el formato FP8 y la carga de trabajo audio-vídeo se espera hardware con soporte FP8 (gama数据中心 de NVIDIA), pero no se documenta en la información proporcionada.
- ¿Cabe en GPU de consumo? No hay datos que lo confirmen ni lo descarten; el tamaño de 47 GB solo del overlay lo hace improbable en tarjetas de consumo sin offload.
- Opciones de despliegue: vLLM-Omni es el runtime documentado (script de preparación de Duo con `--model-root` y `--fp8-transformer`), junto con la librería `duo-world-model` y soporte de `diffusers`. No se documenta llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras. Como referencia cualitativa, el diseño está destilado a 4 pasos (sampler Euler, flow shift 5,0) para minimizar pasos de muestreo.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para construir una comparativa numérica fiable con otros modelos de la misma categoría (world models full-duplex audio-visuales). Se indica a continuación únicamente lo que la ficha sí permite afirmar sobre su propia familia:

| Modelo | Rol | Cuantizacion | Pasos de muestreo | Licencia |
|---|---|---|---|---|
| Duo-1.2-distill-quant (este) | Overlay Realization destilado | FP8 ModelOpt por canal | 4 (Euler, flow shift 5,0) | minimax-h3-community-license |
| Duo-1.2-causal-base | Bundle base obligatorio | No documentada | N/A | No disponible |
| Otros world models audio-visuales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Requiere el bundle base**: este repositorio no es autocontenido; hay que descargar `inclusionAI/Duo-1.2-causal-base` en un directorio separado y sincronizar ambos pesos. Sin él los pesos no son utilizables.
- **Formato FP8 obligatorio**: el runtime debe soportar ModelOpt FP8 o ofrecer una ruta de conversión equivalente; no todas las integraciones de `diffusers` / vLLM-Omni lo aceptan de forma nativa.
- **Licencia restrictiva**: la licencia `minimax-h3-community-license` no es Apache/MIT; hay que revisar LICENSE y NOTICE antes de uso comercial o de redistribución.
- **Linaje de los pesos**: los pesos se inicializaron a partir de MiniMax H3; las obligaciones de atribución o de tipo similar que imponga la licencia deben cumplirse.
- **Sesgos conocidos**: no se documentan en la información disponible.
- **Riesgo de alucinación**: no se cuantifica; en modelos generativos audio-visuales, la coherencia temporal y la sincronía labial pueden degradarse fuera de las condiciones de entrenamiento, pero no hay datos oficiales.
- **Idioma y contexto**: no existe información sobre idiomas soportados ni longitud de contexto; no asumir cobertura multilingüe.
- **Métricas de calidad**: sin benchmarks publicados, no es posible validar el rendimiento frente a alternativas.
- **Requisitos de memoria**: 47 GB solo del overlay FP8; con el bundle base la huella es mayor, lo que descarta despliegues sencillos en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Duo-1.2-distill-quant
- Bundle base obligatorio: https://huggingface.co/inclusionAI/Duo-1.2-causal-base
- Colección de modelos Duo v1: https://huggingface.co/collections/inclusionAI/duo-v1
- Paper (arXiv 2611.15131): https://arxiv.org/abs/2611.15131
- Página del proyecto (homepage): https://duo-v1.github.io/
- Repositorio de código: https://github.com/inclusionAI/Duo
- ModelScope (colección Duo v1): https://www.modelscope.cn/collections/inclusionAI/Duo-v1
