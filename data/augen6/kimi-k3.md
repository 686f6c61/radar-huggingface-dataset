# augen6/Kimi-K3

## Resumen

Kimi K3 es un modelo multimodal nativo de tipo agéntico, publicado con pesos abiertos por Moonshot AI. Se trata de un Mixture-of-Experts (MoE) de 2,8 billones de parámetros totales que activa 104 mil millones por token, lo que lo sitúa como el primer modelo abierto de la clase de 3 billones de parámetros. Está disenado para inteligencia de frontera en programación de largo horizonte, trabajo de conocimiento y razonamiento, con una ventana de contexto de un millón de tokens y capacidades nativas de visión (texto, imagen y vídeo en el mismo modelo).

La arquitectura introduce dos innovaciones propias: Kimi Delta Attention (KDA) y Attention Residuals (AttnRes), combinadas con un marco Stable LatentMoE que aumenta la dispersión del MoE activando 16 de 896 expertos. Según la model card, esto supone una mejora de aproximadamente 2,5 veces en eficiencia de escalado respecto a Kimi K2. El modelo consta de 93 capas (1 densa) y combina 69 capas de atención KDA con 24 de Gated MLA.

El repositorio corresponde a la cuenta `augen6`, que redistribuye los pesos bajo la licencia Kimi K3. La model card apunta a una versión posterior, `moonshotai/Kimi-K3.1-Pro`. Es relevante ahora porque pone a disposición de la comunidad un modelo de escala frontier con contexto de 1M tokens y multimodalidad nativa para investigación y despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con Kimi Delta Attention (KDA) y Attention Residuals (AttnRes) |
| Parámetros totales | 2,8 T (2.779.931.837.184 según safetensors) |
| Parámetros activos | 104 B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | 8-bit (tag compressed-tensors); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Kimi K3 License (license: other) |
| Formato de pesos | safetensors |
| Capas | 93 (1 densa) |
| Composición de atención | 69 KDA + 24 Gated MLA |
| Dimensión oculta de atención | 7168 |
| Cabezas de atención | 96 |
| Dimensión latente MoE | 3584 |
| Dimensión oculta MoE por experto | 3072 |
| Número de expertos | 896 (16 activos) |
| Tamaño del repo | 1561,0 GB |

## Arquitectura y entrenamiento

Kimi K3 es un transformer MoE con dos mecanismos de atención propios. Kimi Delta Attention (KDA) sustituye a la atención estándar en 69 de las 93 capas, mientras que las 24 restantes usan Gated MLA (Multi-head Latent Attention con compuerta). La combinación de Attention Residuals (AttnRes) y el marco Stable LatentMoE permite escalar la dispersión del MoE hasta 896 expertos con solo 16 activos por token, manteniendo una dimensión latente de 3584 y 3072 por experto. La model card reporta una mejora de aproximadamente 2,5 veces en eficiencia de escalado frente a Kimi K2.

El modelo es multimodal nativo: procesa texto, imágenes y vídeo dentro de la misma arquitectura. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifican innovaciones de decodificación (como decodificación especulativa) más allá de los mecanismos de atención y el esquema de expertos descritos. El pipeline declarado es `image-text-to-text` y la librería es transformers con código personalizado (`custom_code`).

## Capacidades

- Generación de texto y razonamiento de largo horizonte, orientado a tareas de conocimiento complejas.
- Programación de largo horizonte: sesiones de ingeniería sostenidas, navegación de repositorios grandes y orquestación de herramientas de terminal.
- Capacidades multimodales nativas: comprensión de texto, imagen y vídeo en el mismo modelo.
- Visión en el bucle para desarrollo de videojuegos, CAD y diseno de chips (según la model card).
- Trabajo de conocimiento agéntico: investigación profunda con visualizaciones interactivas, widgets, paneles y diseno de movimiento.
- Ventana de contexto de 1 millón de tokens para documentos y repositorios extensos.
- Soporte de tool calling y flujos multi-paso: la model card describe orquestación de herramientas de terminal, aunque no se detalla el formato exacto de function calling.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Programación de largo horizonte en repositorios grandes: el modelo puede mantener sesiones de ingeniería prolongadas y navegar repositorios masivos gracias a su contexto de 1M tokens, lo que resulta adecuado para refactorizaciones extensas y migraciones de código.
- Orquestación de terminal y agentes de CI/CD: con soporte de tool calling y orquestación de herramientas de terminal, puede integrarse en pipelines para ejecutar comandos, interpretar salidas y corregir errores de forma autónoma.
- Optimización de kernels de GPU y desarrollo de compiladores: la model card cita explícitamente estos escenarios como objetivos de diseno, aprovechando el razonamiento técnico y la capacidad de iterar sobre código de bajo nivel.
- Investigación profunda con visualizaciones: puede generar informes con paneles, widgets y visualizaciones interactivas, útil para herramientas de análisis y business intelligence.
- Diseno asistido por visión en el bucle: para CAD, diseno de chips y desarrollo de videojuegos, donde el modelo interpreta imágenes o vídeo junto con texto para guiar el diseno.
- Edición de vídeo y diseno de movimiento: su multimodalidad nativa permite describir, analizar y asistir en flujos de postproducción y animación.
- Análisis de documentos extensos: con 1M de tokens de contexto puede procesar contratos, expedientes o bases de conocimiento completas en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,8 T de parámetros totales, incluso en 8 bits los pesos ocupan del orden de 2,8 TB; en precisión completa superan los 5,5 TB. No cabe en ninguna GPU de consumo.
- GPU recomendadas: despliegue multi-nodo con aceleradores de datacenter (H100, H200, B200 o equivalentes). El número exacto de GPUs no está disponible en la información proporcionada.
- GPU de consumo: no es viable en RTX 4090 ni en ninguna GPU consumer.
- Opciones de despliegue: transformers con `custom_code`; compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información disponible.
- Latencia y throughput: no disponibles. Con 104 B de parámetros activos por token, el coste por token es elevado y requiere infraestructura distribuida.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3 | 2,8 T | 104 B | 1M | Kimi K3 License | Pesos abiertos (repo augen6) |
| Kimi K2 | no disponible | no disponible | no disponible | no disponible | Referencia citada en la model card |
| Kimi K3.1-Pro | no disponible | no disponible | no disponible | no disponible | Versión posterior citada (`moonshotai/Kimi-K3.1-Pro`) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; cabe esperar los sesgos habituales de los datos de entrenamiento a gran escala.
- Riesgo de alucinación: no cuantificado; en tareas agénticas de largo horizonte conviene validar las acciones del modelo, especialmente las que ejecutan comandos o modifican código.
- Limitaciones de idioma: los idiomas soportados no están declarados, por lo que el rendimiento en castellano no está garantizado.
- Licencia: la Kimi K3 License es una licencia `other`; es imprescindible revisar sus términos antes de cualquier uso comercial, ya que puede imponer restricciones.
- Repositorio redistribuido: el repositorio pertenece a la cuenta `augen6`, no a `moonshotai`; conviene verificar la integridad de los pesos y contrastar con la fuente oficial.
- Versión superada: la model card apunta a `moonshotai/Kimi-K3.1-Pro` como nueva versión, por lo que este checkpoint puede quedar obsoleto.
- Requisitos de infraestructura: el tamaño de 1561 GB del repo y los 2,8 T de parámetros hacen inviable el despliegue fuera de clústeres de datacenter.
- Formato: el uso requiere `custom_code` y la librería transformers; la compatibilidad con otros motores de inferencia no está confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/augen6/Kimi-K3
- Repositorio oficial citado: https://huggingface.co/moonshotai
- Nueva versión: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Blog técnico: https://www.kimi.com/blog/kimi-k3
- Informe técnico: https://github.com/MoonshotAI/Kimi-K3/blob/main/k3_tech_report.pdf
- Licencia: https://huggingface.co/moonshotai/Kimi-K3/blob/main/LICENSE
- Chat: https://www.kimi.com
- Web de Moonshot AI: https://www.moonshot.ai
- Twitter: https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
