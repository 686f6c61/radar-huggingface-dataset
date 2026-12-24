# GhostA1/Elf-1-1.7B

## Resumen

Elf 1 (1.7B) es un modelo especializado en *tool calling* y *function calling* para carteras de criptomonedas en la red Solana, desarrollado por Ghost AI sobre el modelo base LiquidAI/LFM3-1.7B. Su función es recibir una petición breve del usuario junto con un catálogo de herramientas de cartera y devolver una llamada nativa con los argumentos completados, solicitar un dato faltante o rechazar la petición. En la aplicación de Ghost AI, cualquier acción que mueva fondos queda a la espera de confirmación explícita del usuario.

El modelo tiene 1.728.801.536 parámetros en BF16 y está pensado para ejecutarse en dispositivo (*on-device*), principalmente en móviles. El repositorio publica los pesos completos en Safetensors para ajuste fino, cuantización y uso en servidor, mientras que las builds GGUF (Q4_K_M, 1,02 GiB en disco) se distribuyen en un repositorio aparte para teléfonos y portátiles.

Su relevancia actual radica en que demuestra que un modelo de 1,7B puede alcanzar un 82,80% de precisión en 971 conversaciones de una suite de 30 categorías de tareas de cartera ejecutándose en un iPhone 16 Pro con Metal, con una latencia p50 de 1,88 s y p95 de 4,71 s, superando en 11,3 puntos a su modelo base y equiparando a Gemma 4 E2B con menos memoria (1,28 GB estimados frente a 3,62 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de tipo LFM3: 24 capas (13 de convolución corta, 5 de atención con ventana deslizante de 256 tokens y 6 de atención completa); tamaño oculto 2.048, 16 cabezas de atención con 4 cabezas key-value, vocabulario de 128.000 tokens |
| Parametros totales | 1.728.801.536 (BF16) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 4.096 tokens en las pruebas en teléfono del autor; la configuración admite hasta 262.144 tokens sin verificar |
| Tipos de cuantizacion | BF16 en el repositorio principal; builds GGUF (Q4_K_M en las pruebas publicadas, Q8_0 en servidor A100) en el repositorio GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (license: other, lfm1.0) |
| Formato de pesos | Safetensors (BF16); GGUF en el repositorio complementario |

## Arquitectura y entrenamiento

Elf 1 se construye mediante ajuste fino sobre LiquidAI/LFM3-1.7B, un modelo híbrido que combina capas de convolución corta con capas de atención (ventana deslizante de 256 tokens en 5 capas y atención completa en 6). El modelo cuenta con 24 capas y un tamaño oculto de 2.048, con 16 cabezas de atención y 4 cabezas key-value, además de un vocabulario de 128.000 tokens.

El posentrenamiento se realizó en dos fases: primero un ajuste supervisado (SFT) sobre todos los pesos y después GRPO con recompensas verificables (RLVR). El modelo está especializado en 189 herramientas de cartera de Solana que cubren órdenes, automatización, perpetuos, balances, investigación de tokens, privacidad, swaps, mercados de predicción, envíos, contactos, comprobaciones de seguridad e investigación web. En la aplicación, el recuperador muestra 7 de las 189 herramientas por petición. Según el autor, la cuantización Q4_K_M en iPhone 16 Pro y Q8_0 en un servidor A100 obtienen la misma precisión (82,8%), lo que indica robustez frente a la cuantización en este dominio; no se detalla la composición del dataset de entrenamiento ni el número de tokens utilizados.

## Capacidades

- Generación de llamadas a herramientas (*tool calling*) de forma nativa, con argumentos completados, o petición de datos faltantes, o rechazo de la solicitud.
- Soporte de *function calling* para un conjunto de 189 herramientas del dominio de carteras Solana (órdenes, automatización, perpetuos, balances, swaps, mercados de predicción, envíos, etc.).
- Gestión de conversaciones de varios turnos: la suite de evaluación incluye 874 conversaciones de un turno y 97 de varios turnos, con 1.068 turnos de usuario en total.
- Confirmación explícita antes de ejecutar llamadas que implican movimiento de fondos.
- Razonamiento en multi-paso y rutado entre categorías de tarea (30 clases de tarea evaluadas).
- Capacidades multilingües: únicamente inglés.
- Formato de salida validado: según el autor, no hubo llamadas a herramientas malformadas ni fallos de seguridad en 971 conversaciones.
- No se documentan capacidades de visión, audio ni modo de razonamiento (*thinking*) en el modelo base; en las pruebas con Qwen3.5-4B se desactivó su modo *thinking*.

## Casos de uso

- Carteras de criptomonedas en móvil: el modelo interpreta una petición en inglés (por ejemplo, enviar tokens o consultar un balance) y emite la llamada a la herramienta correspondiente con los argumentos rellenados. El tamaño de 1,7B con Q4_K_M (1,02 GiB) y 1,28 GB de RAM estimados permite ejecutarlo íntegramente en un iPhone 16 Pro dentro del límite de memoria de la aplicación.
- Confirmación de operaciones con dinero: para cualquier acción que mueva fondos, el modelo estructura la llamada y espera la confirmación del usuario antes de ejecutarla, lo que encaja en flujos de seguridad de billeteras no custodiales.
- Automatización de órdenes y perpetuos: con las categorías de órdenes y perpetuos del catálogo, un usuario puede definir instrucciones recurrentes y el modelo las traduce a llamadas de herramienta con parámetros verificables.
- Investigación de tokens integrada: las herramientas de investigación de tokens y de investigación web permiten construir un asistente que combine consultas on-chain con búsquedas y devuelva resultados estructurados, siempre mediante *tool calling*.
- Soporte y atención al usuario en la app: con 97 conversaciones multi-turno evaluadas, el modelo sirve para guiar al usuario en pasos encadenados (por ejemplo, configurar contactos o resolver un swap fallido) pidiendo los datos que falten en lugar de inventar valores.
- Agentes de mercados de predicción y privacidad: el catálogo de herramientas incluye mercados de predicción y privacidad; el modelo puede encadenar la consulta de datos con la emisión de la acción, con un contexto de 4.096 tokens suficiente para la interacción por turnos corta.
- Despliegue como servicio en servidor: los pesos BF16 en Safetensors permiten hospitalizar el modelo con vLLM o TGI y usarlo como backend de tool calling para una API de billetera, con la misma precisión reportada a Q8_0 (82,8%).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados externamente). Todos los resultados corresponden a builds Q4_K_M ejecutados en un iPhone 16 Pro (A18 Pro) con todas las capas en GPU mediante Metal, con contexto de 4.096 tokens y llamadas a herramientas nativas.

| Modelo | Precisión (n = 971) | Intervalo de Wilson 95% | RAM estimada de la app | Latencia p95 por turno |
|---|---:|---|---:|---:|
| Elf 1 (1.7B) | 82,80% | 80,3 a 85,0% | 1,28 GB | 4,71 s |
| Gemma 4 E2B | 80,84% | 78,2 a 83,2% | 3,62 GB | 18,79 s |
| Qwen3.5-4B | 74,46% | 71,6 a 77,1% | 3,19 GB | 32,9 s |
| LFM3-1.7B base | 71,47% | 68,6 a 74,2% | 1,28 GB | 10,0 s |

Metadatos adicionales del model-index del autor: precisión extremo a extremo del 82,8% en iPhone 16 Pro con Q4_K_M y del 82,8% en servidor A100 con Q8_0; cero bloqueadores de lanzamiento confirmados en iPhone 16 Pro.

Otras métricas declaradas en la model card:

| Métrica | Valor |
|---|---|
| Latencia p50 (iPhone 16 Pro) | 1,88 s por turno |
| Latencia p95 (iPhone 16 Pro) | 4,71 s por turno |
| Tamaño en disco (Q4_K_M) | 1,02 GiB |
| RAM de aplicación estimada | 1,28 GB (29% del límite de app iOS en ese teléfono) |
| Térmica | 971 conversaciones consecutivas en una ejecución de 37 minutos sin pausas |
| Fallos de seguridad / formato | 0 |

Metodología declarada: suite propia de 971 conversaciones y 1.068 turnos, 30 categorías de tarea, evaluador basado en reglas sin juez LLM, prueba MC Nemar exacta bilateral y funciones con respuestas fijas (no transacciones reales). El autor advierte de que Elf 1 está ajustado fino para esas 189 herramientas mientras que los modelos comparados se ejecutaron *zero-shot*, por lo que la comparación mide a un especialista en su propio dominio.

## Requisitos de hardware

- VRAM/RAM para inferencia: en el móvil de pruebas (iPhone 16 Pro), Q4_K_M ocupa 1,02 GiB en disco y unos 1,28 GB de RAM estimada de aplicación. Los pesos completos BF16 en el Hub suman 1,73B parámetros (repositorio de 3,5 GB), por lo que en servidor hacen falta al menos 4 GB de VRAM para BF16 y 2-3 GB para cuantizaciones de 4-8 bits.
- GPU recomendadas: el autor reporta resultados con Apple A18 Pro (Metal, Q4_K_M) y con A100 (Q8_0). Por tamaño, una RTX 4090 o una L4/A10G son suficientes para BF16 o Q8_0 en servidor.
- Cabe en GPUs de consumo: sí; con Q4_K_M ocupa aproximadamente 1 GiB, por lo que entra holgadamente en cualquier GPU consumer con más de 2 GB de VRAM y en muchos portátiles y teléfonos.
- Opciones de despliegue: llama.rn 0.13.0 en iOS (entorno de las pruebas), llama.cpp mediante GGUF del repositorio GhostA1/Elf-1-1.7B-GGUF, y cargadores de transformers/Safetensors para servidor. No se documentan despliegues con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: p50 de 1,88 s y p95 de 4,71 s por turno en iPhone 16 Pro con Q4_K_M; 971 conversaciones en 37 minutos de ejecución continua. No se publica throughput de tokens por segundo ni latencias en servidor diferentes de Q8_0.
- Aviso: el contexto de 262.144 tokens de la configuración no ha sido probado por el autor; las pruebas se hicieron a 4.096 tokens.

## Comparativa con modelos similares

Comparación en la suite propia del autor (971 conversaciones, iPhone 16 Pro, Q4_K_M):

| Modelo | Parametros | Contexto probado | Precisión | RAM estimada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Elf 1 (1.7B) | 1,73B | 4.096 | 82,80% | 1,28 GB | LFM Open License v1.0 | Hugging Face, BF16 y GGUF |
| Gemma 4 E2B | no disponible | no disponible | 80,84% | 3,62 GB | no disponible | GGUF en Unsloth |
| Qwen3.5-4B | no disponible | no disponible | 74,46% | 3,19 GB | no disponible | GGUF en Unsloth |
| LFM3-1.7B base | 1,73B | no disponible | 71,47% | 1,28 GB | LFM Open License v1.0 | Hugging Face, GGUF de Liquid AI |

Resumen: frente a Gemma 4 E2B, Elf 1 ofrece precisión comparable con 2,8 veces menos memoria y una latencia p95 4,0 veces menor; frente a Qwen3.5-4B supera su precisión y es notablemente más rápido; frente a su base, gana 11,3 puntos de precisión con el mismo tamaño. La caveat principal es que la comparación se hace sobre un dominio en el que Elf 1 fue ajustado a mano y los rivales no.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgos; el modelo solo ha sido entrenado y evaluado en inglés y en el dominio de carteras Solana, por lo que su comportamiento fuera de ese dominio no está caracterizado.
- Alucinación y seguridad: el autor declara 0 fallos de seguridad y 0 llamadas malformadas en 971 conversaciones, pero la evaluación usa funciones con respuestas fijas y un evaluador de reglas, sin transacciones reales ni juez LLM.
- Restricción de licencia: LFM Open License v1.0 (license: other). Es necesario revisar los términos de la licencia antes de un uso comercial; la información disponible no detalla las condiciones concretas.
- Contexto: la ventana probada es de 4.096 tokens; aunque la configuración permite hasta 262.144, no ha sido validada.
- Idioma: únicamente inglés; el rendimiento en castellano no está evaluado.
- Datos propios: la suite de 971 conversaciones pertenece al autor del modelo y la cartera de modelos comparados no está verificada. Las métricas están marcadas como no verificadas en el model-index.
- Producción: el modelo está ajustado a 189 herramientas concretas; si el catálogo de herramientas cambia, el rendimiento puede degradarse. El recuperador (7 herramientas de 189 por petición) forma parte del harness y no del modelo, por lo que debe reproducirse en producción.
- Adopción muy baja: 15 descargas y 1 like en el Hub; no hay comunidad ni verificaciones externas independientes.
- Requiere código personalizado (`custom_code`) para cargar el modelo con transformers, lo que puede complicar la integración con librerías estándar.

## Enlaces

- Hugging Face (pesos BF16): https://huggingface.co/GhostA1/Elf-1-1.7B
- Hugging Face (builds GGUF para móvil): https://huggingface.co/GhostA1/Elf-1-1.7B-GGUF
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio GGUF del base (Liquid AI): https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Sitio de Ghost AI: https://ghostai.fi
- Licencia (LFM Open License v1.0): https://huggingface.co/GhostA1/Elf-1-1.7B/blob/main/LICENSE
- Gemma 4 E2B (Unsloth, GGUF): https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Qwen3.5-4B (Unsloth, GGUF): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
