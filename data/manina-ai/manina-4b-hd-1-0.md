# manina-ai/Manina-4B-HD-1.0

## Resumen

Manina-4B-HD-1.0 es un modelo de grounding visual (localizacion de elementos de interfaz) de 4.000 millones de parametros desarrollado por manina-ai, construido como un fine-tuning de Qwen/Qwen3.5-4B. Su proposito es localizar elementos de interfaz de usuario (UI) a partir de capturas de pantalla en bruto en una unica pasada hacia delante (single forward pass), en lugar de generar coordenadas token a token como hacen los modelos vision-language convencionales.

La innovacion principal es una cabeza de lectura espacial ligera (`manina_locator`) que predice directamente la presencia del objetivo, la caja delimitadora normalizada `[x1, y1, x2, y2]`, el punto de clic `(x, y)` y una puntuacion de calidad de localizacion sobre un presupuesto visual maximo de 1.280 tokens visuales (32x32 px por token visual fusionado, sin recortes iterativos de zoom). El modelo esta orientado a agentes moviles, computer-use y automatizacion de escritorio y web.

Es relevante porque alcanza 96,81% (485/501) en ScreenSpot-v2 mobile, superando a modelos GUI de 8B como UI-Venus-1.5-8B (484/501, 96,6%), y mantiene mas del 93% de grounding en una sola pasada tanto en interfaces en ingles como en chino simplificado denso. El repositorio ocupa 9,4 GB y los pesos completos suman 4.659.865.088 parametros segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en transformer (Qwen3.5-4B) con cabeza de lectura espacial externa `manina_locator` |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Presupuesto visual | Maximo 1.280 tokens visuales (32x32 px por token visual fusionado) |
| Tipos de cuantizacion | No disponible para esta version (la version 1.1 dispone de GGUF oficial) |
| Idiomas soportados | No disponibles en metadatos; la model card reporta evaluacion en ingles y chino simplificado |
| Licencia | `manina-research-1.0` (etiqueta `other` en el Hub) |
| Formato de pesos | safetensors (incluye `locator.safetensors` como cabeza externa) |
| Modelo base | Qwen/Qwen3.5-4B |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 9,4 GB |

## Arquitectura y entrenamiento

Manina-4B-HD-1.0 parte del modelo Qwen/Qwen3.5-4B y le anade una cabeza de lectura espacial denominada `manina_locator`, que se mantiene congelada en esta version 1.0 para garantizar la reproducibilidad exacta del articulo arXiv:2612.00985. En lugar de decodificar digitos de coordenadas de forma autoregresiva, la cabeza predice de forma directa cuatro salidas sobre la representacion visual: presencia del objetivo, caja delimitadora normalizada, punto de clic y confianza de localizacion. El modelo procesa la captura de pantalla con un presupuesto visual acotado a 1.280 tokens visuales fusionados a 32x32 px, sin recortes iterativos de zoom-in ni ensamblados en tiempo de inferencia.

La evaluacion publicada se realizo en modo single-model, greedy y de una sola pasada, sin cropping iterativo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card indica que la version 1.0 no es directamente compatible con `convert_hf_to_gguf.py` porque decodifica coordenadas exclusivamente a traves de `locator.safetensors`; para generacion nativa con `{"bbox_2d": [x1, y1, x2, y2]}` y GGUF se recomienda la version 1.1.

## Capacidades

- Grounding visual de UI en una sola pasada: localizacion de elementos a partir de capturas de pantalla en bruto.
- Prediccion de caja delimitadora normalizada `[x1, y1, x2, y2]`, punto de clic `(x, y)` y puntuacion de confianza.
- Prediccion de presencia del objetivo (deteccion de si el elemento solicitado existe en pantalla).
- Grounding en interfaces moviles, de escritorio y web (ScreenSpot-v2 Desktop, Web y Mobile).
- Soporte de interfaces bilingues: evaluacion reportada en ingles y chino simplificado denso.
- Orientado a agentes moviles y computer-use (tags `mobile-agent`, `computer-use`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan en la informacion disponible capacidades de generacion de texto libre, tool calling generico, razonamiento multi-paso ni vision general fuera del grounding de UI.

## Casos de uso

- Automatizacion de agentes moviles: el modelo recibe una captura de pantalla de un telefono y una instruccion en lenguaje natural y devuelve el punto de clic y la caja del elemento objetivo en una sola pasada, lo que permite construir bucles de control de bajo coste computacional para tareas como activar Wi-Fi o abrir ajustes.
- RPA de escritorio: localizacion de botones, menus y campos en aplicaciones de escritorio (evaluado en ScreenSpot-v2 Desktop con 317/334) para automatizar flujos repetitivos sin depender de selectores DOM o de accesibilidad.
- Automatizacion web: grounding de elementos en paginas web (396/437 en ScreenSpot-v2 Web) para agentes de navegador que deben hacer clic en enlaces o formularios a partir de una instruccion textual.
- Control de interfaces en chino simplificado: la model card reporta mas del 93,9% de grounding en interfaces reales de telefonia en chino simplificado, lo que lo hace adecuado para mercados donde las aplicaciones super-app densas son predominantes.
- Integracion en pipelines de agentes computer-use: al devolver directamente coordenadas y confianza, el modelo se puede encadenar con un ejecutor de acciones (tap, click) sin post-procesado de texto generado, reduciendo la latencia del bucle percepcion-accion.
- Verificacion de presencia de elementos: la salida de presencia del objetivo permite distinguir entre "elemento no encontrado" y "elemento localizado con baja confianza", util para sistemas que deben decidir si reintentar o abortar una tarea.
- Servicio de grounding como API: la model card menciona un API alojado (Manina-4B-Lite) con latencias declaradas de 100 a 300 ms por llamada, lo que permite usar el modelo como componente de localizacion en arquitecturas donde el agente principal es otro LLM.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ScreenSpot-v2 Mobile (501) | Precision total | 96,81% (485/501) | Single-pass, greedy |
| ScreenSpot-v2 Mobile Text (290) | Precision | 99,31% (288/290) | Single-pass, greedy |
| ScreenSpot-v2 Mobile Icon (211) | Precision | 93,36% (197/211) | Single-pass, greedy |
| ScreenSpot-v2 Overall (1.272) | `support_kl` | 94,18% (1.198/1.272) | Desktop 317/334, Web 396/437, Mobile 485/501 |
| ScreenSpot-v2 Overall (1.272) | `support_kl_iou` | 94,34% (1.200/1.272) | Single-pass, greedy |
| Interfaz real en ingles | Grounding single-pass | 92,6%+ | Datos de la model card |
| Interfaz real en chino simplificado | Grounding single-pass | 93,9%+ | Datos de la model card |
| iOSWorld (Vision-only) | Posicion en leaderboard | #3 | Segun badge de Papers with Code |
| Latencia en navegador (ZeroGPU Space) | Tiempo de verificacion | ~300 ms | Demo interactiva |

Comparativa de referencia reportada en la model card: UI-Venus-1.5-8B obtiene 484/501 (96,6%) en ScreenSpot-v2 mobile, por debajo de Manina-4B-HD-1.0. La model card tambien afirma que en ScreenSpot-v2 mobile solo dos modelos de 72B en el leaderboard publico puntuan por encima, y que el modelo reduce en un 36,4% la tasa de error en iconos moviles frente a Qwen/Qwen3.5-4B con el mismo presupuesto visual. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia de orden de magnitud, un modelo de 4.659.865.088 parametros en precision completa (fp16/bf16) requiere del orden de 9,3 GB solo para los pesos, a lo que hay que sumar el estado del modelo visual y el presupuesto de 1.280 tokens visuales.
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en GPU de gama alta de consumo (RTX 4090 con 24 GB) y en GPU de datacenter (A100, H100) para despliegues concurrentes.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 16 GB o mas en fp16/bf16; no se confirma en la informacion disponible.
- Opciones de despliegue: la model card indica que la version 1.0 no es directamente compatible con `convert_hf_to_gguf.py` por depender de `locator.safetensors`, por lo que llama.cpp, Ollama y LM Studio no son opciones directas para esta version. Se recomienda la version 1.1 y su GGUF oficial para esos entornos. El despliegue de la 1.0 se realiza via transformers con el script `manina_hd.py` (~139 lineas, dependencias: torch, transformers, safetensors, Pillow). Compatible con endpoints de Hugging Face.
- Latencia y throughput: la model card reporta ~300 ms de verificacion en la demo ZeroGPU y 100-300 ms por llamada para el API alojado Manina-4B-Lite. No se publican cifras de throughput en GPU local.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | ScreenSpot-v2 Mobile (501) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Manina-4B-HD-1.0 | 4,66B | Grounding single-pass con cabeza espacial | 96,81% (485/501) | `manina-research-1.0` | Hugging Face, API alojado |
| UI-Venus-1.5-8B | 8B | Modelo GUI | 96,6% (484/501) | No disponible | No disponible en la informacion |
| Qwen/Qwen3.5-4B | 4B | Modelo base vision-language | No disponible (la model card indica que Manina reduce su error en iconos moviles un 36,4%) | No disponible | Hugging Face |
| Manina-4B-HD-1.1 | No disponible | Version con salida `bbox_2d` nativa y GGUF | No disponible | `manina-research-1.0` | Hugging Face (con GGUF oficial) |

## Limitaciones y advertencias

- Licencia `manina-research-1.0`: es una licencia de investigacion, no una licencia permisiva estandar; el uso comercial requiere revisar el archivo LICENSE del repositorio. No se detallan en la informacion disponible las condiciones exactas.
- La version 1.0 no es compatible con `convert_hf_to_gguf.py` y, por tanto, con llama.cpp, Ollama o LM Studio, por su dependencia de `locator.safetensors`. Para esos entornos hay que usar la version 1.1.
- El modelo esta especializado en grounding de UI; no se documentan capacidades generales de generacion de texto, razonamiento o tool calling, por lo que no debe usarse como LLM generalista.
- Riesgo de alucinacion de objetivos: la cabeza predice presencia del objetivo y confianza, pero no se detallan en la informacion disponible tasas de falsos positivos sobre elementos inexistentes.
- Cobertura idiomatica: los metadatos del Hub no listan idiomas soportados; la evaluacion publicada se limita a ingles y chino simplificado.
- Presupuesto visual acotado a 1.280 tokens visuales (32x32 px por token): pantallas muy densas o con elementos de muy pequeno tamano pueden quedar por debajo de la resolucion efectiva del grounding.
- No se dispone de datos de sesgos, robustez frente a capturas degradadas ni comportamiento en dominios distintos de UI (por ejemplo, imagenes naturales).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manina-ai/Manina-4B-HD-1.0
- Version 1.1: https://huggingface.co/manina-ai/Manina-4B-HD-1.1
- Version 1.1 GGUF: https://huggingface.co/manina-ai/Manina-4B-HD-1.1-GGUF
- Articulo arXiv: https://arxiv.org/abs/2612.00985
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/henryht11111/Manina-4B-HD-1.0-Demo
- Repositorio GitHub del agente movil: https://github.com/onehumanbeing/esp32-iphone-agent
- API alojado y precios: https://manina.ai/llm
- CLI: https://manina.ai/cli
- Documentacion del API: https://manina.ai/llm/docs
- Pagina de precios: https://manina.ai/pricing
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
