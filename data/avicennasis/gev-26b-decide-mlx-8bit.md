# Avicennasis/GEV-26B-Decide-mlx-8bit

## Resumen

GEV-26B-Decide es un modelo de decisión tipada desarrollado por autotrust, distribuido originalmente en formato transformers y empaquetado en esta variante por Avicennasis para Apple Silicon mediante MLX. No es un modelo conversacional: responde preguntas cerradas (sí/no, elección entre 2 y 256 opciones, o puntuación de 0 a 5) devolviendo una probabilidad calibrada para cada opción en un único paso forward. El modelo base es un Gemma-4-26B-A4B con un adaptador LoRA de "System 1" fusionado y una cabeza de decisión de 24 slots.

La relevancia de esta ficha reside en su enfoque: en lugar de generar texto libre, el modelo produce decisiones estructuradas con probabilidades calibradas, lo que lo hace adecuado para sistemas de guardarraíles, triaje automático y enrutamiento con umbrales de confianza. Esta variante concreta cuantiza a 8 bits en formato MLX, eliminando la dependencia de PyTorch y permitiendo inferencia local en Macs con memoria unificada.

El modelo tiene 25.233.053.440 parámetros totales (aproximadamente 25,2 mil millones), un repositorio de 26,8 GB y licencia Apache 2.0. Solo soporta inglés y está pensado exclusivamente para texto. La variante 4-bit del mismo autor reduce el peso a 13 GB con un rendimiento prácticamente idéntico en velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma-4-26B-A4B (MoE) con LoRA System 1 fusionado y cabeza de decisión de 24 slots |
| Parametros totales | 25.233.053.440 |
| Parametros activos | no disponible (el backbone es A4B, pero no se detalla el número exacto de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, group size 64 (MLX); existe variante 4-bit del mismo autor |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más `head.safetensors`, `judge_config.json` y `calibration.json` |
| Libreria | mlx / mlx-lm 0.32.0, mlx 0.32.3 |
| Pipeline | text-classification |
| Tamano del repo | 26,8 GB |
| Memoria pico (M1 Max) | 26,9 GB |

## Arquitectura y entrenamiento

El modelo parte de un backbone Gemma-4-26B-A4B, una arquitectura transformer con mezcla de expertos (MoE) y atención global cuyos parámetros de configuración (`global_head_dim`, `num_global_key_value_heads`) fueron restaurados manualmente durante la conversión, ya que transformers 5.17 los reescribe en un bloque `per_layer_config` que mlx-lm 0.32 no lee. Sobre ese backbone se fusionó un adaptador LoRA de "System 1" mediante `merge_and_unload` de peft 0.21, con verificaciones de que el adaptador se cargó y de que los pesos objetivo se modificaron mientras los no objetivo permanecieron intactos. La torre de visión se descarta en esta variante, que es solo texto.

La decisión no proviene de la generación de texto del modelo, sino de una cabeza de decisión de 24 slots que se ejecuta con el script `gev_mlx.py` incluido. El proceso de conversión usó `mlx_lm.convert -q --q-bits 8 --q-group-size 64` en modo affine, manteniendo los routers del MoE en 8 bits. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La model card menciona que el modelo de referencia incluye un "System 2" (razonamiento Gemma 4 sin modificar) que esta variante no incorpora.

## Capacidades

- Decisión tipada sí/no (`noul`): devuelve probabilidades para `["false", "true"]`.
- Elección entre 2 y 256 opciones (`choice`): por encima de 16 opciones se ejecuta un torneo por grupos de hasta 16 y una final de 16.
- Puntuación de 0 a 5 (`score`): cuando la escala tiene exactamente seis niveles; otras escalas se tratan como elección.
- Probabilidades calibradas por opción en un único paso forward por pregunta.
- Acepta estado de entrada como cadena o cualquier valor JSON.
- Interfaz `systemone(request)` compatible con el cuerpo `POST /v1/systemone` de Jev/SystemOne.
- Servidor local con endpoints `POST /v1/decide`, `POST /v1/systemone`, `GET /health` y `GET /v1/models`.
- Calibración seleccionable: `calibration.json` por defecto o `calibration_gold.json` mediante `calibration="gold"`, recomendada cuando se condicionan acciones automáticas a la confianza.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en esta variante.

## Casos de uso

- Guardarraíles de comandos de shell: el modelo evalúa si un comando debe bloquearse o permitirse, devolviendo una probabilidad calibrada que permite fijar umbrales de actuación automática. La evaluación del autor incluye decisiones de este tipo.
- Triaje de bandeja de entrada: clasificación de correos o mensajes entrantes en categorías (por ejemplo, facturación, ingeniería, legal) mediante preguntas de elección con descripciones de opción.
- Enrutamiento a equipos: dado un incidente descrito en texto, decidir qué equipo debe atenderlo usando `kind="choice"` con las opciones de equipo como candidatas.
- Verificación de intención en atención al cliente: responder preguntas como "¿el cliente pide un reembolso?" con probabilidad calibrada para activar flujos automáticos solo cuando la confianza supera un umbral.
- Puntuación de riesgo o calidad: asignar una nota de 0 a 5 a un texto (por ejemplo, gravedad de una incidencia) cuando la escala tiene exactamente seis niveles.
- Filtrado previo en pipelines de datos: descartar o marcar registros con preguntas sí/no antes de pasarlos a modelos generativos más costosos, aprovechando la latencia de 0,18 s por decisión en M1 Max.
- Automatización local en Mac: despliegue del servidor `gev_mlx.py serve` en una estación de trabajo Apple Silicon para decisiones de baja latencia sin conexión a servicios externos.

## Benchmarks y rendimiento

La model card reporta resultados sobre 121 decisiones tipadas de un conjunto privado de evaluación (guardarraíles de shell y triaje de bandeja de entrada; decisiones sí/no, de 3 opciones y de 19 opciones).

| Metrica | Referencia (PyTorch bf16) | 8-bit MLX | 4-bit MLX |
|---|---|---|---|
| Misma respuesta top que la referencia | n/a | 118/121 | 118/121 |
| Delta máximo de probabilidad (mediana / máximo) | n/a | 0,006 / 0,113 | 0,012 / 0,386 |
| Exactitud en el conjunto | 109/121 | 110/121 | 112/121 |
| Latencia mediana por decisión (M1 Max) | 4,7 s por registro (2–4 decisiones) | 0,18 s sí/no, 0,24 s con 4 opciones | 0,19 s sí/no, 0,25 s con 4 opciones |
| Memoria pico | no disponible | 26,9 GB | 14,3 GB |

Las tres decisiones que cambiaron respecto a la referencia tenían confianza entre 0,41 y 0,59 en ambos lados, por lo que el autor las describe como lanzamientos de moneda. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 26,9 GB de pico para la variante 8-bit; 14,3 GB para la 4-bit.
- En macOS, la GPU solo puede fijar aproximadamente el 70–75 % de la RAM, por lo que se recomienda un Mac de 48 GB para la variante 8-bit y uno de 24 GB para la 4-bit.
- Hardware de referencia: Apple M1 Max con 64 GB; en ese chip ambas variantes corren a la misma velocidad.
- No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en esta variante MLX; el despliegue es específico de Apple Silicon.
- Opciones de despliegue: script `gev_mlx.py` (modo `predict` y `serve`), librería mlx-lm 0.32.0 con mlx 0.32.3; no requiere torch.
- Latencia: mediana de 0,18 s para sí/no y 0,24 s para 4 opciones en M1 Max con prompts cortos.
- El servidor integrado procesa las peticiones de una en una y no incluye autenticación; por defecto escucha solo en 127.0.0.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GEV-26B-Decide MLX 8-bit | 25,2 B | no disponible | Decisión tipada con probabilidades calibradas, solo texto | Apache 2.0 | Hugging Face, MLX |
| GEV-26B-Decide MLX 4-bit | 25,2 B | no disponible | Igual, cuantizado a 4 bits | Apache 2.0 | Hugging Face, MLX |
| autotrust/GEV-26B-Decide (referencia) | no disponible | no disponible | System 1 + System 2 (razonamiento Gemma 4) | Apache 2.0 | Hugging Face, transformers + peft |

No se dispone de información sobre otros modelos de decisión tipada comparables en la documentación proporcionada. Las diferencias entre las tres variantes se limitan a cuantización, memoria y latencia; la exactitud en el conjunto privado es prácticamente idéntica.

## Limitaciones y advertencias

- No es un modelo de chat: `mlx_lm.generate` lo carga, pero el texto que produce no es significativo. Las decisiones solo son válidas a través de la cabeza de decisión y del script `gev_mlx.py`.
- Solo inglés; no se documenta soporte multilingüe.
- Solo texto: la torre de visión se elimina en esta conversión.
- No incluye System 2 (razonamiento adaptativo de Gemma 4); las capacidades de razonamiento extendido del modelo de referencia no están disponibles aquí.
- Riesgo de alucinación no evaluado en la información disponible; el modelo devuelve probabilidades, no texto verificado, y las decisiones con confianza cercana a 0,5 deben tratarse como inciertas.
- Sesgos conocidos: no documentados en la información proporcionada.
- El servidor integrado no tiene autenticación y procesa peticiones secuencialmente; no está pensado para exposición directa a Internet.
- La calibración por defecto (`calibration.json`) corresponde a la ejecución del Decision Index de referencia; para acciones automáticas condicionadas a confianza se recomienda `calibration_gold.json`.
- Licencia Apache 2.0 permite uso comercial, pero se desconoce si el modelo base Gemma-4-26B-A4B impone restricciones adicionales no reflejadas en la model card.
- La longitud de contexto no está documentada, lo que limita la planificación de despliegues con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avicennasis/GEV-26B-Decide-mlx-8bit
- Modelo base: https://huggingface.co/autotrust/GEV-26B-Decide
- Variante 4-bit: https://huggingface.co/Avicennasis/GEV-26B-Decide-mlx-4bit
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de peft: https://github.com/huggingface/peft
