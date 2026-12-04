# emee-ai/d1-2B-MLX-8bit

## Resumen

d1-2B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo LiquidAI/d1-2B, desarrollado por Liquid AI y empaquetado por el usuario emee-ai para su ejecucion en Apple Silicon. A diferencia de los modelos generativos convencionales, d1-2B es un modelo de decision: recibe un estado (texto, imagenes o video) y responde a preguntas nombradas y tipadas con probabilidades calibradas en un unico pase forward, sin generar tokens. Esta orientado a tareas de clasificacion, calibracion y enrutamiento en el borde (edge), no a la conversacion abierta.

El modelo base emplea la arquitectura LFM3 (Liquid Foundation Model 3) de Liquid AI, con aproximadamente 1.918 millones de parametros y una torre de vision multimodal. Esta version cuantizada mantiene el modelo de lenguaje en 8 bits con cuantizacion afin por grupos de 64, mientras que la torre de vision, el proyector y las normas permanecen en FP16. Segun la model card, frente al checkpoint original en float32 conserva las 52 respuestas de prueba y desplaza las probabilidades como maximo 0,008.

La relevancia de esta ficha radica en que documenta una variante de despliegue local para macOS: permite ejecutar un modelo de decision multimodal de ~2B parametros en hardware Apple con un consumo de pesos de 2,22 GB, integrado mediante MLX-VLM 0.7.11 o superior. No es un modelo para chat generativo; su API expone `model.system_one` y un comando `decide` para obtener respuestas estructuradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (Liquid Foundation Model 3) multimodal, con torre de vision y proyector |
| Parametros totales | 1.918.181.888 (~1,92B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afin por grupos de 64 (MLX); torre de vision, proyector y normas en FP16 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (licencia "other" con nombre lfm1.0) |
| Formato de pesos | safetensors (MLX), 8-bit |

## Arquitectura y entrenamiento

El modelo base d1-2B pertenece a la familia LFM3 de Liquid AI y combina un modelo de lenguaje con una torre de vision para procesar entradas de texto, imagen y video. Su rasgo distintivo es el paradigma "system-one": en lugar de generar tokens autoregresivamente, realiza una unica pasada forward sobre un estado y devuelve respuestas a preguntas nombradas y tipadas (por ejemplo, `noul`, `choice`, `score`) con probabilidades calibradas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles en la informacion proporcionada.

La version MLX-8bit aplica cuantizacion afin de 8 bits con grupos de 64 exclusivamente al modelo de lenguaje, manteniendo la torre de vision, el proyector y las capas de normalizacion en FP16 para preservar la calidad de las representaciones visuales. La validacion reportada por el autor indica que, frente al checkpoint original en float32, se conservan las 52 respuestas de prueba y la desviacion maxima de probabilidad es de 0,008, lo que sugiere una degradacion practicamente despreciable para tareas de clasificacion calibrada.

## Capacidades

- Decision multimodal sobre texto, imagenes y video en un unico pase forward, sin generacion de tokens.
- Respuestas a preguntas nombradas y tipadas: tipos `noul` (si/no con probabilidad), `choice` (seleccion unica o multiple con criterios) y `score` (puntuacion ordinal con leyenda).
- Probabilidades calibradas, aptas para umbrales y enrutamiento automatizado.
- Clasificacion y enrutamiento de tickets, moderacion de contenido y etiquetado de datos.
- Procesamiento de imagenes y video mediante la torre de vision integrada.
- Soporte multilingue en 16 idiomas, incluido el espanol.
- No soporta chat generativo ni tool calling: la model card indica explicitamente que las aplicaciones de chat y `mlx_vlm.generate` no pueden ejecutarlo.
- No se documentan capacidades de agente multi-paso ni modo thinking.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y responde en un solo pase a preguntas como "es una solicitud de reembolso" (`noul`), "que equipo debe gestionarlo" (`choice` con criterios billing/shipping/technical) y "que urgencia tiene" (`score`). Es adecuado porque devuelve probabilidades calibradas que permiten fijar umbrales de derivacion automatica.
- Moderacion de contenido: clasificar mensajes o imagenes en categorias de riesgo con probabilidades, integrando el resultado en un pipeline de revision. La calibracion permite ajustar el punto de corte segun la politica de la plataforma.
- Etiquetado y triaje de datos para anotacion: aplicar preguntas tipadas sobre lotes de imagenes o textos para preclasificar antes de la revision humana, reduciendo coste de anotacion.
- Analisis de imagenes en el borde: ejecutar el modelo en un Mac con Apple Silicon para clasificar capturas, fotografias o fotogramas de video sin enviar datos a la nube, con 2,22 GB de pesos.
- Extraccion de senales en formularios o documentos escaneados: plantear preguntas de tipo `choice` o `noul` sobre la imagen para decidir si un documento contiene ciertos campos o cumple criterios.
- Filtrado previo en pipelines de video: muestrear fotogramas y consultar al modelo sobre presencia de objetos o condiciones, usando las probabilidades como senal para descartar segmentos antes de un analisis mas costoso.
- Verificacion de calidad en produccion: comparar las probabilidades del modelo cuantizado con las del original para detectar derivas, dado que la desviacion reportada es de solo 0,008.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la de fidelidad de la cuantizacion: conserva las 52 respuestas de prueba y desplaza las probabilidades como maximo 0,008 respecto al checkpoint original en float32.

## Requisitos de hardware

- VRAM/peso en disco: 2,22 GB de pesos en 8 bits MLX; el repositorio ocupa 2,2 GB.
- Hardware objetivo: Apple Silicon (MLX). No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en cualquier Mac con Apple Silicon con memoria unificada suficiente; con 8 GB de RAM unificada deberia ser viable, aunque no se especifica el minimo oficial.
- Despliegue: MLX-VLM 0.7.11 o superior, mediante `model.system_one` o el comando `decide`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en esta variante MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-2B-MLX-8bit (esta ficha) | ~1,92B | no disponible | Decision multimodal calibrada, MLX 8-bit | lfm1.0 | Hugging Face (MLX) |
| LiquidAI/d1-2B | ~1,92B | no disponible | Decision multimodal calibrada, pesos originales | lfm1.0 | Hugging Face |
| LFM3-1.7B (Liquid AI) | ~1,7B | no disponible | Generacion de texto LFM3 | lfm1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; las aplicaciones de chat y `mlx_vlm.generate` no pueden ejecutarlo.
- La licencia lfm1.0 es de tipo "other"; es necesario revisar el archivo LICENSE para conocer las restricciones de uso comercial antes de desplegarlo en produccion.
- Solo funciona en el ecosistema MLX (Apple Silicon); no hay soporte para CUDA, vLLM ni llama.cpp en esta variante.
- Requiere MLX-VLM 0.7.11 o superior; versiones anteriores no son compatibles.
- La longitud de contexto no esta documentada, lo que limita la planificacion de entradas largas.
- Al ser una cuantizacion, existe una desviacion residual de probabilidad (hasta 0,008) frente al modelo original; para aplicaciones con umbrales muy ajustados conviene validar con el checkpoint completo.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al tratarse de un modelo de decision calibrada, el riesgo se traslada a probabilidades mal calibradas en dominios fuera de distribucion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/emee-ai/d1-2B-MLX-8bit
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- Blog de Liquid AI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Documentacion de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Consola/API de Liquid AI: https://console.liquid.ai/dashboard
- Playground: https://playground.liquid.ai/
- Banner de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B/resolve/main/assets/liquid-ai-banner.webp
