# ExclusiveMoviesOfficial/Kimi-K3

## Resumen

Kimi K3 es un modelo de lenguaje multimodal nativo y de tipo agéntico, publicado con pesos abiertos por Moonshot AI. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 2,8 billones de parámetros totales y 104 mil millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos de escala 3T. Incorpora una ventana de contexto de un millón de tokens y capacidades nativas de visión, además de texto y vídeo, todo dentro del mismo modelo.

La arquitectura se apoya en dos innovaciones principales: Kimi Delta Attention (KDA) y Attention Residuals (AttnRes), junto con un marco de enrutamiento denominado Stable LatentMoE que activa 16 de 896 expertos por token. Según la model card, este diseño ofrece una mejora aproximada de 2,5 veces en eficiencia de escalado respecto a Kimi K2. El modelo está orientado a tareas de codificación de largo horizonte, trabajo de conocimiento agéntico y razonamiento complejo.

El modelo se distribuye bajo la licencia Kimi K3 (etiquetada como "other" en Hugging Face) y está diseñado para investigación, despliegue y desarrollo posterior. Su relevancia actual radica en ser, según el autor, el primer modelo abierto de clase 3T, lo que lo convierte en una referencia para evaluar el estado del arte en modelos abiertos de gran escala con capacidades multimodales y de agente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con Kimi Delta Attention (KDA) y Attention Residuals (AttnRes) |
| Parámetros totales | 2,8 billones (2.8T) |
| Parámetros activos | 104 mil millones (104B) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | compressed-tensors (según tags); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Kimi K3 License (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (repo de 74,3 GB); también compressed-tensors |

## Arquitectura y entrenamiento

Kimi K3 es un transformer de tipo MoE con 93 capas, de las cuales una es densa. La composición de capas de atención es de 69 capas KDA (Kimi Delta Attention) y 24 capas Gated MLA (Multi-head Latent Attention). La dimensión oculta de atención es de 7168, con 96 cabezas de atención. El bloque MoE utiliza una dimensión latente de 3584 y una dimensión oculta por experto de 3072, con 896 expertos en total y 16 expertos seleccionados por token. El marco Stable LatentMoE se presenta como la innovación que permite escalar la dispersión del MoE manteniendo estabilidad en el enrutamiento.

La model card menciona que el modelo es multimodal nativo (texto, imágenes y vídeo) y que está diseñado para razonamiento de largo horizonte y trabajo agéntico. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal más allá de las ya citadas (KDA y AttnRes).

## Capacidades

- Generación de texto y razonamiento complejo, orientado a tareas de largo horizonte.
- Codificación de largo horizonte: sesiones de ingeniería prolongadas, navegación de repositorios masivos y orquestación de herramientas de terminal.
- Capacidades multimodales nativas: comprensión de texto, imágenes y vídeo en el mismo modelo.
- Soporte de contexto largo: ventana de 1.000.000 de tokens.
- Trabajo de conocimiento agéntico: investigación profunda con visualizaciones interactivas, widgets, dashboards y edición de vídeo.
- Orquestación de herramientas y flujos multi-paso (según la descripción de "agentic model" y "terminal tools").
- Aplicaciones especializadas mencionadas: optimización de kernels de GPU, desarrollo de compiladores, desarrollo de videojuegos con visión en el bucle, CAD y diseño de chips.
- Capacidades multilingües: no disponible.

## Casos de uso

- Codificación de largo horizonte en producción: el modelo puede mantener sesiones de ingeniería prolongadas y navegar repositorios masivos gracias a su contexto de 1M de tokens, lo que lo hace adecuado para refactorizaciones amplias y migraciones de código.
- Orquestación de agentes con herramientas de terminal: su diseño agéntico permite integrarlo en pipelines que ejecutan comandos, interpretan salidas y corrigen errores de forma autónoma en entornos de CI/CD.
- Investigación profunda automatizada: puede generar informes con visualizaciones interactivas, widgets y dashboards a partir de grandes volúmenes de documentación, aprovechando su capacidad multimodal.
- Análisis de vídeo e imagen en el mismo flujo: al ser multimodal nativo, puede procesar capturas de pantalla, diagramas o vídeos junto con texto para tareas de documentación técnica o soporte.
- Optimización de kernels de GPU y desarrollo de compiladores: la model card cita explícitamente estos escenarios como objetivos de diseño, lo que lo hace adecuado para asistentes de bajo nivel.
- Diseño asistido por ordenador (CAD) y diseño de chips: el modelo puede integrarse en flujos de trabajo que combinan visión y razonamiento técnico para tareas de diseño.
- Edición de vídeo y diseño de movimiento: sus capacidades multimodales permiten asistir en la generación y revisión de contenido audiovisual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 74,3 GB, lo que sugiere que los pesos distribuidos están en formato comprimido o cuantizado, pero no se detalla la configuración exacta.
- GPU recomendadas: no disponible. Por el tamaño del modelo (2,8T de parámetros totales, 104B activos), se requiere infraestructura de múltiples GPU de clase数据中心; no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No disponible; por la escala del modelo, es altamente improbable que quepa en una GPU de consumo convencional.
- Opciones de despliegue: la librería indicada es transformers; no se detallan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3 | 2,8T | 104B | 1M | Kimi K3 License | Pesos abiertos en Hugging Face |
| Kimi K2 | no disponible en la información | no disponible | no disponible | no disponible | no disponible |
| Otros modelos de clase 3T | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; como modelo generativo de gran escala, es esperable, pero no se aportan datos concretos.
- Limitaciones de contexto o idioma: se desconoce la cobertura idiomática; el contexto es de 1M de tokens, pero no se detallan limitaciones prácticas.
- Restricciones de licencia: la licencia Kimi K3 (etiquetada como "other") puede imponer condiciones para uso comercial; es necesario revisar el texto completo de la licencia antes de desplegar en producción.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor del repositorio (ExclusiveMoviesOfficial) no coincide con el organización oficial de Moonshot AI, lo que puede indicar una réplica no oficial; se recomienda verificar la procedencia de los pesos.
- No se dispone de información sobre latencia, throughput ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Kimi-K3
- Organización oficial en Hugging Face: https://huggingface.co/moonshotai
- Blog técnico: https://www.kimi.com/blog/kimi-k3
- Informe técnico completo: https://github.com/MoonshotAI/Kimi-K3/blob/main/k3_tech_report.pdf
- Página principal: https://www.moonshot.ai
- Chat: https://www.kimi.com
- Twitter: https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
