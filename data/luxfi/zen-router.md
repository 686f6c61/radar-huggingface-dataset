# luxfi/zen-router

## Resumen
Zen Router (edición Lux Network) es un modelo ligero de enrutamiento desarrollado por el equipo Zen AI (Hanzo AI) y adaptado por luxfi para su uso en nodos L0/L1 de la Lux Network. Su función consiste en clasificar cada petición entrante y predecir qué modelo del catálogo disponible es el más adecuado en términos de tarea, coste, latencia y calidad. Con ello se resuelve el problema de seleccionar dinámicamente entre decenas de modelos heterogéneos (locales, cloud y proveedores frontera) sin recurrir a heurísticas manuales.

Técnicamente es un encoder pooled sobre el backbone Zen 3 de 0,6B de parámetros, congelado durante el ajuste, al que se le añaden unas cabezas de enrutamiento de ~1,2 MB que producen tres salidas: clase de tarea, distribución sobre el catálogo de modelos y un embedding de características para adaptación online. La ventana de contexto alcanza 32K tokens y está pensado para ejecutarse delante de cada solicitud, incluso en dispositivos de borde.

La relevancia actual radica en su enfoque de router como componente de infraestructura: añadir un modelo enrutable se reduce a añadir una fila al catálogo, y el entrenamiento se hace con SFT más ajuste por recompensa (GRPO) sobre una función que penaliza coste y latencia. Es un modelo experimental, con pesos publicados para reproducibilidad, orientado a gateways de inferencia con SLO definidos por el llamante.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-pooled sobre backbone causal Zen 3 (`ZenForCausalLM`), 0.6B denso con backbone congelado y cabezas de routing entrenadas |
| Parámetros totales | 0,6 mil millones (backbone congelado, ~596M) + ~1,2 MB de cabezas de routing |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantización | GGUF Q4_K_M y MLX (según el flujo de cuantización del repositorio); fp32 para entrenamiento |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (biblioteca `transformers`); GGUF y MLX disponibles como artefactos derivados |

## Arquitectura y entrenamiento
El modelo sigue la Zen 3 Architecture con 596M parámetros, dimensión oculta de 1024 y 28 capas. La versión publicada mantiene congelado el backbone —derivado de `zenlm/zen-embedding-0.6B`— y entrena únicamente las cabezas de clasificación y enrutamiento. Una pasada forward sobre el prompt produce un pooled last hidden state que alimenta tres cabezas: una de tarea (taxonomía `hanzo-router` con categorías code, reasoning, math, creative, vision, long-context, cheap-chat y general), una de ruta con distribución sobre un catálogo de 28 modelos y una de features para bandits contextuales por usuario. También existe un modo generativo con decodificación restringida a una etiqueta de ruta (`<route model="..." level="fast|balanced|max"/>`) para gateways que solo aceptan texto.

El entrenamiento se realizó en dos fases. Primero, un SFT sobre pares `(prompt, task, mejor-modelo)` construidos a partir de perfiles de evaluación y telemetría del gateway, usando dos corpus documentados: sesiones locales extraídas de `~/.claude/projects` y `~/.codex/sessions` (5.993 prompts únicos) y un corpus privado agéntico de 9,9B de tokens y 2,3M muestras. Segundo, un ajuste con GRPO sobre la recompensa `quality − λ·cost − μ·latency`, alineado con el objetivo SLO del lado de servicio. El catálogo de modelos está definido en `training/catalog.yaml` y las cabezas se dimensionan automáticamente a partir de él (24-28 clases según el run). El procedimiento completo se ejecuta con los objetivos `make data`, `make train`, `make grpo`, `make eval` y `make quantize`. Los pesos publicados provienen del Run B (backbone congelado, corpus privado).

## Capacidades
- Clasificación de tarea en ocho categorías (code, reasoning, math, creative, vision, long-context, cheap-chat, general).
- Enrutamiento multi-modelo: distribuye probabilidad sobre un catálogo de hasta 28 modelos, decodificando bajo el SLO del llamante (techo de coste, presupuesto de latencia, suelo de calidad).
- Emisión de embeddings de características para personalización online mediante bandit contextual sin reentrenar.
- Modo generativo con salida estructurada de una etiqueta de ruta, útil cuando el gateway solo admite texto de entrada y salida.
- Soporte multilingüe limitado a inglés y chino.
- Ejecución en borde con latencia objetivo <50 ms en CPU y <10 ms en Metal a Q4.
- No es un modelo de generación general: no produce respuestas al usuario, solo decisiones de enrutamiento.
- No se documenta soporte nativo de tool calling ni de agentes en sentido clásico; su papel es el del componente que decide qué modelo invocar.

## Casos de uso
- Gateway de inferencia multi-proveedor: situar el router como primera capa antes de despachar a Anthropic, OpenAI, Gemini, Grok, Kimi, MiniMax o instancias locales. La cabeza de ruta distribuye sobre el catálogo respetando el SLO del cliente, reduciendo el coste medio por petición frente a heurísticas estáticas de tier.
- Control de costes en asistentes de código: para cada prompt clasificado como `code`, decidir entre un modelo grande de frontera y uno local barato en función del presupuesto configurado, manteniendo un suelo de calidad declarado.
- Atención al cliente con enrutamiento por tarea y latencia: las peticiones `cheap_chat` se dirigen a modelos pequeños con latencia baja; las peticiones `long-context` se envían a modelos con ventanas amplias, evitando los costes de un modelo único para todo el tráfico.
- Personalización por usuario sin reentrenar: consumir la salida `features` como contexto para un bandit que ajusta el enrutamiento según preferencias observadas por cliente.
- Nodos de borde y dispositivos con recursos limitados: con <50 ms en CPU y <10 ms en Metal a Q4, el router cabe en despliegues de L0/L1 con verificación post-cuántica y atestación on-chain para comprobar la decisión de enrutamiento.
- Orquestación de pipelines de evaluación: utilizar la predicción de tarea para repartir prompts de benchmarks sintéticos hacia el modelo adecuado antes de medir calidad, acelerando las suites de evaluación comparativa.
- Gateways con interfaces restringidas: emplear el modo generativo con la etiqueta `<route .../>` cuando el sistema intermedio solo soporta texto plano y no puede consumir tensores o distribuciones.

## Benchmarks y rendimiento
Los únicos datos publicados corresponden a los dos runs SFT realizados sobre hardware Apple M4 Max (128 GB de memoria unificada, macOS 26.5, PyTorch 2.12.1, Transformers 5.13.0, backend MPS, fp32). Los pesos publicados se corresponden con el Run B.

| Run | Métrica | Valor | Comentario |
|---|---|---|---|
| A (full fine-tune, datos locales) | task_acc (holdout 1.091) | 0,824 | Task accuracy medida en 5.455 prompts únicos (80/20) |
| A | route_acc | 0,961 | Baseline mayoritario 94,2%; la cabeza emite solo 2 de 24 modelos |
| A | top3 | 0,999 | El alto valor refleja memorización de etiquetas, no habilidad de routing |
| B (backbone congelado, publicado) | no disponible | — | Incluye corpus privado agéntico de 9,9B tokens; no hay cifras desglosadas en la información proporcionada |

Advertencia: en el Run A la distribución de etiquetas está fuertemente sesgada (`claude-opus-4-8` concentra el 94,6% de las filas y 19 modelos del catálogo tienen cero muestras), por lo que las métricas de ruta del holdout deben interpretarse con cautela.

## Requisitos de hardware
- VRAM estimada para inferencia: ~1,2 GB en fp16 para el backbone de 0,6B; ~0,6 GB en Q4 (Q4_K_M); MLX proporciona artefactos equivalentes en Apple Silicon.
- GPU recomendadas: cualquier GPU consumer con ≥2 GB de VRAM es suficiente. En producción no requiere A100 ni H100; su propósito es ejecutarse delante de esos modelos.
- Compatibilidad con GPU consumer: sí, cabe en RTX 3050/4060 en adelante, y también en iGPU/NPU de portátiles y dispositivos Apple M-series (perfil recomendado Metal).
- Opciones de despliegue: `transformers` (biblioteca declarada), GGUF Q4_K_M para `llama.cpp` y derivados, MLX para Apple Silicon, y servicio como microservicio HTTP en un gateway propio. No se documenta despliegue con TGI ni vLLM.
- Latencia objetivo: <50 ms en CPU y <10 ms en Metal a Q4; el Run A completo (full fine-tune, 1 epoch, batch 16, secuencia 512) se ejecutó en ~17 minutos sobre M4 Max.
- Throughput: no disponible en la información proporcionada; dado el tamaño del modelo, se espera capacidad para decenas o cientos de peticiones por segundo por instancia en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Enrutamiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Zen Router 0.6B (luxfi) | Encoder pooled + cabezas de routing | 0,6B congelados + ~1,2 MB | 32K | Apache 2.0 | Sí: tarea + ruta + features | Hugging Face `luxfi/zen-router` |
| zenlm/zen-router | Modelo base del que deriva el anterior | 0,6B | 32K | Apache 2.0 | Sí (origen de las cabezas) | Hugging Face `zenlm/zen-router` |
| hanzo-router (citado en la model card) | Referencia de taxonomía de tareas en gateway | No disponible | No disponible | No disponible | Clasificación heurística de tareas | Referencia interna del ecosistema Hanzo |
| Enrutadores comerciales de gateway (estilo routeLLM) | Clasificadores binarios o por tier | No disponibles en la información | No disponible | No disponible | Enrutamiento simple de dos o pocas clases | No disponible |

Los datos de benchmark de los comparadores no están publicados en la información proporcionada, por lo que la comparativa se limita a características estructurales y de disponibilidad.

## Limitaciones y advertencias
- Sesgo de etiquetas: en el Run A, el 94,6% de las muestras corresponden a un solo modelo (`claude-opus-4-8`) y 19 de los 28 modelos del catálogo tienen cero filas; la accuracy de ruta en el holdout refleja memorización, no capacidad real de routing.
- Proxy de calidad fijo: durante el entrenamiento la calidad se fijó en 1,0 porque la calidad contrafactual de modelos no ejecutados no es observable; la latencia real de los logs se registró como 0. Esto limita la fidelidad de la recompensa GRPO.
- Cobertura de tareas muy desequilibrada: long_context 0,07%, vision y creative 0% en los datos del Run A; el router puede degradar en esas categorías en producción.
- Multilingüismo restringido a inglés y chino; el español no está soportado oficialmente en la model card.
- El Run B, del que proceden los pesos publicados, incorpora un corpus privado no redistribuible, por lo que la reproducibilidad completa de los pesos no es posible.
- El estado del modelo es experimental; los pesos permanecen disponibles solo para reproducibilidad.
- El aviso de la fuente original menciona verificación de precios marcados en el catálogo (`# verify` para modelos como `claude-fable-5`, `gpt-5.5`, `gemini-3-*`, `grok-4`); si se usa la salida de enrutamiento para decisiones de coste, conviene validar el catálogo con `training/catalog.yaml` en uso activo.
- Aunque la licencia es Apache 2.0, el uso comercial del modelo debe respetar las condiciones del catálogo de modelos sobre los que enruta, que son de origen distinto.
- No es un modelo generativo: no debe usarse para responder al usuario, solo para emitir decisiones de ruta o etiquetas estructuradas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/luxfi/zen-router
- Modelo base: https://huggingface.co/zenlm/zen-router
- Backbone congelado: https://huggingface.co/zenlm/zen-embedding-0.6B
- Colección Zen Router: https://huggingface.co/collections/zenlm/zen-router-model-selection
- Zen LM: https://zenlm.io
- Lux Network: https://lux.network
- Precios del catálogo del gateway: https://pricing.hanzo.ai
- Preprint citado en la tarjeta: arXiv:2403.12031
