# Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber

## Resumen

K2-Horizon-4x0.9B-MoE-Cyber es un ajuste fino del modelo K2-Horizon-4x0.9B-MoE-heretic, desarrollado por Lucasgitguy-co, orientado a preguntas de ciberseguridad: defensa, deteccion, analisis de vulnerabilidades y tecnicas MITRE ATT&CK. El modelo parte de una arquitectura de mezcla de expertos (MoE) denominada `k2_horizon`, con 4 expertos por capa y enrutamiento top-1, que suma 3.060 millones de parametros totales y 1.080 millones de parametros activos por token.

El problema que aborda es la falta de asistentes especializados y ligeros para tareas de seguridad defensiva que puedan ejecutarse en hardware modesto. Con 6,1 GB en bf16 y variantes GGUF y MLX, el modelo esta pensado para despliegues locales, incluido un espacio de Hugging Face que lo ejecuta en el navegador mediante wllama. El ajuste se realizo con LoRA sobre 30.240 filas de instrucciones de ciberseguridad, fusionadas posteriormente en los pesos.

Es relevante ahora por su enfoque en eficiencia (1B de parametros activos con contexto declarado de 128K mediante YaRN) y por su publicacion bajo licencia Apache-2.0, lo que facilita su integracion en herramientas de analisis y formacion en seguridad. No obstante, el propio autor advierte que las mejoras en benchmarks de conocimiento general son pequenas y que la ganancia principal se observa en el estilo y contenido de las respuestas de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `k2_horizon` MoE, 4 expertos por capa, enrutamiento top-1 |
| Parametros totales | 3.060.266.496 (3,06B) |
| Parametros activos | 1,08B |
| Longitud de contexto | 128K (YaRN, heredado del modelo base); entrenado con secuencias de hasta 2.048 tokens |
| Tipos de cuantizacion | bf16, MLX 8-bit, MLX 4-bit, GGUF BF16 / Q8_0 / Q6_K / Q5_K_M / Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de mezcla de expertos con 4 expertos por capa y enrutamiento top-1, lo que activa aproximadamente 1,08B de los 3,06B parametros totales en cada token. El codigo de la arquitectura se distribuye con el repositorio y requiere `trust_remote_code=True` y transformers 5.x. El contexto declarado es de 128K tokens mediante YaRN, aunque el ajuste fino se realizo sobre secuencias de hasta 2.048 tokens.

El entrenamiento consistio en un ajuste LoRA sobre 30.240 filas de instrucciones de ciberseguridad (12,8 millones de tokens de respuesta) durante una epoca, con los adaptadores fusionados en los pesos finales. Los datos provienen de los datasets Voidreaper2026/cybersec-master-dataset y Vyber07/cyber-security, con una composicion orientada a defensa (36%), analisis causal de seguridad (16%), analisis de vulnerabilidades (14%), MITRE ATT&CK (12%), CISA KEV (8%), fichas de avisos CVE/OSV/GHSA (10%) y comandos de herramientas Kali (4%). Se excluyeron deliberadamente publicaciones de Security StackExchange (por su licencia share-alike), entradas de ExploitDB, la mayoria de fichas CVE templadas y los system prompts; cada fila se entreno como un turno simple usuario a asistente. El modelo base es un ajuste "heretic" (sin censura) del modelo K2-Horizon.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de plantilla de chat.
- Razonamiento y respuesta sobre ciberseguridad defensiva: deteccion, analisis causal de incidentes, cadenas de ataque y recomendaciones.
- Explicacion de tecnicas, subtecnicas y software de MITRE ATT&CK.
- Analisis de vulnerabilidades a partir de los detalles incluidos en la pregunta.
- Consulta y explicacion de vulnerabilidades explotadas conocidas (CISA KEV) y avisos CVE/OSV/GHSA.
- Generacion de comandos y flags de herramientas de Kali Linux.
- Modo sin razonamiento (no-think) por defecto, con un parametro `reasoning_effort` en la plantilla de chat.
- Capacidades multilingues limitadas al ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia a analistas de SOC: el modelo responde preguntas sobre tecnicas de ataque y deteccion (por ejemplo, Kerberoasting) con contexto de hasta 128K tokens, adecuado para resumir alertas y evidencias extensas.
- Analisis causal de incidentes: genera cadenas de ataque, evidencia, deteccion y recomendaciones a partir de una descripcion del incidente, gracias al 16% de datos de analisis causal en el entrenamiento.
- Formacion y concienciacion en seguridad: sirve como tutor local que explica tecnicas MITRE ATT&CK y vulnerabilidades conocidas sin depender de servicios en la nube.
- Analisis de vulnerabilidades: dado el detalle de un aviso, el modelo puede estructurar el impacto y las recomendaciones de mitigacion, aunque no debe usarse para recuperar detalles de CVE no incluidos en la pregunta.
- Referencia de comandos de Kali Linux: util como ayuda rapida para flags y ejemplos de comandos en entornos de laboratorio.
- Despliegue en el navegador o en portatiles: con variantes GGUF Q5_K_M o superiores y MLX 8-bit, puede ejecutarse localmente en equipos de sobremesa para consultas de seguridad sin conexion.
- Integracion en pipelines de documentacion de seguridad: puede redactar borradores de fichas de avisos o guias internas de deteccion, siempre con revision humana.

## Benchmarks y rendimiento

| Modelo | CyberMetric-500 | ARC-Easy (500) | Perdida en respuestas retenidas |
|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-heretic (base) | 0,714 | 0,782 | 1,686 |
| K2-Horizon-4x0.9B-MoE-Cyber (bf16) | 0,732 | 0,770 | 1,020 |
| MLX 8-bit | 0,732 | no disponible | 1,021 |
| MLX 4-bit | 0,684 | no disponible | 1,162 |

La evaluacion de opcion multiple se puntua por la log-probabilidad de cada letra de opcion tras `Answer:` en el turno del asistente, en modo sin razonamiento. CyberMetric-500 corresponde a tihanyin/CyberMetric y ARC-Easy a las primeras 500 preguntas del split de test de allenai/ai2_arc. La perdida retenida es la media de perdida en tokens de respuesta sobre 200 filas de validacion nunca entrenadas. El autor indica que 500 preguntas implican aproximadamente ±0,02 (un error estandar), por lo que las diferencias en opcion multiple son pequenas y la mejora clara se observa en la perdida retenida.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,1 GB para bf16; alrededor de 3,5 GB para Q5_K_M; cerca de 2,5 GB para Q4_K_M (estimaciones a partir del tamano del repositorio y de las cuantizaciones habituales, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para bf16; RTX 3060/4060 y superiores para cuantizaciones GGUF; A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para bf16 y en tarjetas con 4-6 GB para cuantizaciones Q4/Q5.
- Opciones de despliegue: transformers con `trust_remote_code=True`, llama.cpp (build 12110 o superior), LM Studio, Ollama, mlx-lm para variantes MLX y wllama en el navegador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-Cyber | 3,06B totales / 1,08B activos | 128K (YaRN) | Apache-2.0 | Ciberseguridad defensiva en ingles |
| K2-Horizon-4x0.9B-MoE-heretic | 3,06B totales / 1,08B activos | 128K (YaRN) | Apache-2.0 | Modelo base sin censura, uso general |
| Alternativas especializadas en ciberseguridad de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos especializados en ciberseguridad en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion en detalles de CVE: el autor advierte que el modelo base no puede memorizar 1,6 millones de registros CVE y que entrenar con muchas fichas templadas le ensena a inventar detalles. No debe usarse como fuente de identificadores o datos de vulnerabilidades no incluidos en la pregunta.
- Las mejoras en benchmarks de conocimiento general (ARC-Easy) son pequenas y dentro del error estadistico; la ganancia principal esta en el estilo y contenido de las respuestas de dominio.
- La cuantizacion MLX 4-bit degrada notablemente el rendimiento (0,684 en CyberMetric-500 frente a 0,732 en 8-bit); se recomienda MLX 8-bit o GGUF Q5_K_M y superiores.
- El ajuste se entreno con secuencias de hasta 2.048 tokens, aunque el contexto declarado sea de 128K; el comportamiento mas alla de esa longitud no esta validado.
- Es un modelo "uncensored" (heretic) en su base, lo que puede producir respuestas sin filtros de seguridad; requiere supervision en produccion.
- El modelo se entreno sin system prompts, por lo que el uso de plantillas con system prompt puede alterar el comportamiento esperado.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre la exactitud del contenido de seguridad.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo incluido en el repositorio; conviene revisarlo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic
- Variante MLX 8-bit: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-MLX-4bit
- Variantes GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-GGUF
- Demo en navegador: https://huggingface.co/spaces/Lucasgitguy-co/K2-Horizon-Cyber-Chat
- Dataset CyberMetric: https://huggingface.co/datasets/tihanyin/CyberMetric
- Dataset de entrenamiento: https://huggingface.co/datasets/Voidreaper2026/cybersec-master-dataset
- Dataset de entrenamiento: https://huggingface.co/datasets/Vyber07/cyber-security
