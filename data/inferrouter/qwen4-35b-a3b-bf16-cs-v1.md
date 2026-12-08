# inferRouter/Qwen4-35B-A3B-BF16-CS-v1

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba, distribuido en este repositorio por el usuario inferRouter bajo el identificador `inferRouter/Qwen4-35B-A3B-BF16-CS-v1`. Se trata de la variante abierta de 35 000 millones de parametros totales con 3000 millones activos por token, construida sobre la arquitectura Qwen4, que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) y un diseno Mixture of Experts de 256 expertos.

El modelo resuelve el problema del coste de inferencia en tareas de agente de largo horizonte: gracias a su ventana de contexto nativa de 1 048 576 tokens, su cache reducida y sus embeddings de n-gramas, puede mantener sesiones prolongadas de trabajo con una huella de memoria notablemente inferior a la de un transformer denso equivalente. La presencia de un modulo de prediccion multi-token (MTP) acelera la decodificacion.

Es relevante ahora porque representa la primera hornada abierta de la arquitectura Qwen4, pensada para despliegue autoalojado y para flujos de trabajo profesionales (desarrollo frontend, modelado 3D, automatizacion de oficina) con un equilibrio entre calidad y coste por tarea. El repositorio pesa 113,7 GB y los pesos en safetensors suman 56 823 261 843 parametros reales, incluyendo los 20 000 millones de embeddings de n-gramas y los 2000 millones del modulo MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con encoder de vision; hibrido de Gated DeltaNet (atencion lineal) y Qwen Sparse Attention, con MoE y embeddings de n-gramas |
| Parametros totales | 56 823 261 843 (35B LM + 20B n-gram embedding + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1 048 576 tokens nativo |
| Tipos de cuantizacion | no disponible (el repositorio se distribuye en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado como 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128; la Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de 64 dimensiones y un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida con presupuesto de 512 bloques (2048 tokens). La dimension oculta es 2048, el vocabulario esta acolchado a 248 320 tokens y los embeddings de n-gramas (bigramas y trigramas en la capa 2) alcanzan los 10 000 000 de entradas.

El bloque MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. El residual con compuerta tiene 4 ramas y rango de cuello de botella 256. El modulo MTP consta de una capa entrenada con multiples pasos y se actualizo el 7 de diciembre de 2026 para mejorar la velocidad de generacion sin alterar los pesos principales. La model card no detalla el volumen de tokens de preentrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con modos de esfuerzo configurables (thinking mas conciso y niveles mejor separados).
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante encoder de vision.
- Codigo y desarrollo de software, incluido frontend, con soporte para herramientas profesionales.
- Modelado 3D y desarrollo de videojuegos con software especializado.
- Capacidades de agente de largo horizonte: ejecucion sostenida de tareas con multiples rondas de interaccion.
- Tool calling y function calling, con herramientas integradas en la API oficial de Qwen Cloud.
- Contexto ultralargo de hasta 1 048 576 tokens para documentos y sesiones extensas.
- Decodificacion acelerada mediante MTP y embeddings de n-gramas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de oficina de largo horizonte: el modelo puede encadenar cientos de pasos sobre un mismo contexto de hasta 1M tokens, lo que permite mantener el estado de una tarea administrativa compleja sin truncar el historial.
- Desarrollo frontend asistido: genera y revisa componentes de interfaz, integrable en pipelines de CI/CD mediante tool calling para ejecutar linters y tests.
- Automatizacion de flujos con herramientas externas: su soporte de function calling permite conectar el modelo a APIs de CRM, calendarios o sistemas de ticketing y orquestar acciones multi-paso.
- Analisis de documentos extensos con imagenes: al aceptar entrada image-text-to-text y contexto de 1M tokens, puede procesar informes escaneados, graficos y tablas en una sola pasada.
- Asistencia en modelado 3D y game development: la model card destaca mejoras especificas en el uso de software profesional, adecuado para generar scripts de modelado o prototipos de juego.
- Servicio de atencion al cliente multi-turno: la ventana de contexto nativa y el cache reducido permiten mantener conversaciones largas con historial completo a un coste de memoria contenido.
- Despliegue autoalojado en produccion: compatible con vLLM, SGLang y TokenSpeed, lo que facilita servir el modelo en infraestructura propia con throughput ajustado.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en formato textual en la informacion proporcionada. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; en BF16 los 56 823 261 843 parametros requieren aproximadamente 113,7 GB de pesos, por lo que se necesita un nodo multi-GPU o GPU con memoria unificada de gran capacidad.
- GPU recomendadas: no disponibles en la informacion; por volumen de pesos, se orienta a H100/H200, A100 80 GB en configuracion multi-GPU o aceleradores con memoria agregada equivalente.
- Cabe en GPU de consumo: no disponible; el tamano en BF16 excede la VRAM de cualquier GPU consumer actual, aunque una cuantizacion agresiva podria reducirlo (no se documentan cuantizaciones oficiales).
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed; la model card recomienda motores dedicados como SGLang, vLLM y TokenSpeed para produccion y alto throughput.
- Latencia y throughput: no disponibles; la model card indica que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM (3B activos) + 20B n-gram + 2B MTP | 1 048 576 | Apache 2.0 | Pesos abiertos en HF, API en Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Flagship de la serie Qwen4, mencionado en el blog |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Referencia previa de la arquitectura Qwen4 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones especificas publicadas en la model card.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue sin verificacion.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del servicio Qwen Cloud si se usa la API oficial en produccion.
- El repositorio lo publica el usuario `inferRouter`, no el equipo oficial de Qwen; verificar la integridad de los pesos antes de usarlos en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria de esta copia concreta.
- La model card no detalla el dataset de entrenamiento ni si hubo RLHF/DPO, lo que limita la evaluacion de riesgos.
- El elevado tamano en BF16 (113,7 GB) exige infraestructura significativa; no se documentan cuantizaciones oficiales para reducir requisitos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/inferRouter/Qwen4-35B-A3B-BF16-CS-v1
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
