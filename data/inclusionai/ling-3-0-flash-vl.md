# inclusionAI/Ling-3.0-flash-VL

## Resumen

Ling-3.0-flash-VL es un modelo multimodal nativo desarrollado por inclusionAI (equipo vinculado a Ant Group) que extiende el modelo de lenguaje Ling-3.0-flash con comprensión de imagen y vídeo integrada en todo el proceso de razonamiento. Con 124.848 millones de parámetros totales y solo 5.500 millones activados por token, emplea una arquitectura MoE dispersa sobre un backbone híbrido de 42 capas que alterna capas KDA y Gated MLA en proporción 5:1, lo que le permite procesar contexto largo de forma eficiente.

El modelo incorpora un codificador visual ViT con un proyector MLP de dos capas que alinea las características visuales con las representaciones textuales, además de VideoRoPE para codificar posiciones espaciales y orden temporal en vídeo. Soporta una ventana de contexto de hasta 256.000 tokens y está pensado para tareas de razonamiento multimodal, uso de herramientas y flujos agénticos que combinan percepción visual con acción.

Su relevancia actual radica en que integra visión, razonamiento y ejecución de acciones en un único modelo con coste de inferencia reducido (5,5B activos), lo que lo hace viable en despliegues con múltiples GPU de 80-141 GB. Se distribuye bajo licencia MIT, lo que facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con backbone de 42 capas que alterna KDA y Gated MLA (5:1); codificador visual ViT + proyector MLP de 2 capas; VideoRoPE |
| Parametros totales | 124.848.460.496 (124,8B) |
| Parametros activos | 5,5B por token |
| Longitud de contexto | 256K tokens (262.144; extensión YaRN factor 2.0 sobre 131.072 originales) |
| Tipos de cuantizacion | BF16 y FP8 (recetas SGLang); no se detallan otras en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, bailing_moe_v3_vl) |

## Arquitectura y entrenamiento

Ling-3.0-flash-VL se construye sobre Ling-3.0-flash y añade percepción visual nativa. El backbone de lenguaje consta de 42 capas híbridas que alternan capas KDA (atención lineal) y Gated MLA en proporción 5:1, diseño orientado a procesar contexto largo (texto, imágenes, vídeo e historiales de tareas agénticas) con coste computacional contenido. La capa MoE dispersa mantiene la capacidad total en 124,8B parámetros activando solo 5,5B por token. El módulo visual emplea un ViT que extrae características de imágenes y vídeo, y un proyector MLP de dos capas que las alinea con el espacio textual. VideoRoPE codifica posiciones espaciales y orden temporal, habilitando localización de eventos, preguntas sobre vídeos largos y edición de clips.

El modo de razonamiento (thinking) está activado por defecto mediante la plantilla de chat, con parámetros recomendados de temperature=0.6, top_p=0.95 y top_k=20 según la model card (temperature=1.0 en la configuración de generación indicada para SGLang). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Comprensión de imágenes: conteo de objetos, layouts complejos, gráficos y contenido de documentos.
- Comprensión de vídeo: localización de eventos, preguntas sobre vídeos largos y edición de clips gracias a VideoRoPE.
- Razonamiento multimodal: cálculo y razonamiento multi-paso apoyado en evidencia visual, verificación de información externa.
- Acción sobre interfaces: interpretación de interfaces web y de software, traducción de información visual en secuencias de acciones.
- Modo de razonamiento (thinking) activado por defecto, desactivable por petición con `enable_thinking: false`.
- Soporte de tool calling / function calling con parser `ling3` integrado en SGLang.
- Capacidades agénticas multi-paso con contexto de hasta 256K tokens.
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Automatización de atención al cliente con soporte visual: el modelo puede analizar capturas de pantalla o documentos enviados por el usuario y responder en conversaciones multi-turno gracias a su ventana de 256K tokens.
- Agentes de navegación web: interpreta la interfaz renderizada y genera secuencias de acciones (clics, entradas de texto) para completar tareas, con soporte de tool calling en SGLang.
- Análisis de documentos y gráficos: extrae y razona sobre tablas, gráficos y layouts complejos en informes financieros o técnicos, combinando percepción visual y razonamiento multi-paso.
- Preguntas sobre vídeos largos: localiza eventos y responde consultas temporales en grabaciones extensas gracias a VideoRoPE y al contexto de 256K tokens.
- Verificación de información con evidencia visual: contrasta datos externos con lo mostrado en imágenes o vídeos, útil en auditoría y control de calidad.
- Asistencia en entornos de desarrollo: con Terminal-Bench 2.1 evaluado bajo protocolo AA, el modelo puede operar en tareas de terminal y pipelines agénticos de CI/CD con tool calling.
- Moderación y análisis de contenido multimedia: clasificación y descripción de imágenes y vídeos a escala con coste de inferencia reducido (5,5B activos).

## Benchmarks y rendimiento

| Benchmark | Ling-3.0-flash-VL | Ling-3.0-flash |
|---|---|---|
| Artificial Analysis Intelligence Index v4.1.1 | 42 | 38 |

La model card menciona evaluaciones en benchmarks multimodales organizadas en tres dimensiones (comprender, razonar, actuar) y una evaluación en Terminal-Bench 2.1 bajo protocolo AA (harness Terminus 2, timeout de 2 horas, 3 ejecuciones por tarea, temperature=1.0, max_new_tokens=32K, contexto de 256K), pero no se proporcionan los valores numéricos de esas tablas en la información disponible.

## Requisitos de hardware

- Inferencia en BF16/FP8: receta recomendada con 4 GPU de clase 141 GB (H20-3e, H200) o nodos Blackwell de 4 GPU (B300, GB300) con tensor parallelism 4 y contexto de 256K.
- En tarjetas de 80 GB (H100/H800): escalar a `--tp 8`.
- No cabe en GPU de consumo (RTX 4090, 24 GB) con los pesos completos; requeriría cuantizaciones agresivas no documentadas en la información disponible.
- Despliegue principal mediante SGLang (imagen `lmsysorg/sglang:dev-Ling-3.0-flash-VL`), con parsers de razonamiento y tool calling `ling3`.
- Se mencionan recetas BF16/FP8 con perfiles de baja latencia y alto throughput en el cookbook de SGLang; no se publican cifras concretas de latencia o throughput en la información disponible.
- Tamaño del repositorio: 249,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Ling-3.0-flash-VL | 124,8B | 5,5B | 256K | MIT | Multimodal nativo, AA Index 42 |
| Ling-3.0-flash | no disponible | no disponible | no disponible | no disponible | Modelo base solo texto, AA Index 38 |

No se dispone en la información proporcionada de datos suficientes para comparar con otros modelos multimodales de la misma categoría (parámetros, contexto, rendimiento y licencia de alternativas): no disponible.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos generativos, especialmente en razonamiento sobre evidencia visual ambigua.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados no especificados; el rendimiento fuera de los idiomas principales de entrenamiento es desconocido.
- El modo thinking activado por defecto incrementa el consumo de tokens y la latencia; debe desactivarse explícitamente cuando no se requiera.
- Requiere hardware de gama alta (mínimo 4 GPU de 141 GB o 8 de 80 GB en BF16/FP8); no apto para despliegue en GPU de consumo sin cuantización adicional no documentada.
- Licencia MIT: permite uso comercial, pero conviene revisar las dependencias de código personalizado (`custom_code`, `bailing_moe_v3_vl`) y los términos de los datasets de entrenamiento no detallados.
- Los resultados de benchmarks multimodales no se publican con valores numéricos en la información disponible; no deben extrapolarse rendimientos sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Organización en Hugging Face: https://huggingface.co/inclusionAI
- Organización en ModelScope: https://modelscope.cn/organization/inclusionAI
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.0-flash-VL
