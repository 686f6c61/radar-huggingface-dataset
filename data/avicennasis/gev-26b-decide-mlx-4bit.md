# Avicennasis/GEV-26B-Decide-mlx-4bit

## Resumen

GEV-26B-Decide es un modelo de decisión tipada desarrollado por autotrust, distribuido originalmente como un fine-tuning LoRA sobre el backbone Gemma-4-26B-A4B. A diferencia de un modelo conversacional, su propósito es responder preguntas cerradas con una probabilidad calibrada por opción en un único forward pass: preguntas de sí/no, elecciones entre 2 y 256 opciones, o valoraciones de 0 a 5. Esta variante concreta, publicada por Avicennasis, es la conversión a MLX en cuantización de 4 bits para silicio de Apple, pensada para ejecución local en Macs.

El modelo conserva la cabeza de decisión original de 24 slots y descarta la torre de visión, por lo que esta build es exclusivamente texto. Tampoco incluye el modo de razonamiento adaptativo del modelo de referencia (System 2), limitándose al System 1. Con 25.233.053.440 parámetros totales y una arquitectura MoE derivada de Gemma 4, ofrece inferencia en torno a 0,19-0,25 segundos por decisión en un M1 Max.

Su relevancia práctica está en el uso como clasificador determinista y calibrado dentro de pipelines de guardrails, triaje o enrutamiento, donde se necesita una probabilidad fiable más que texto generado. La licencia Apache 2.0 facilita su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivado de Gemma 4 (Gemma-4-26B-A4B) con cabeza de decisión de 24 slots |
| Parametros totales | 25.233.053.440 |
| Parametros activos | no disponible (el nombre A4B sugiere ~4B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (grupo de 64, affine); routers MoE mantenidos en 8-bit |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), más `head.safetensors`, `judge_config.json` y ficheros de calibración |

## Arquitectura y entrenamiento

El modelo base es Gemma-4-26B-A4B, un transformer con mezcla de expertos (MoE). Sobre ese backbone se aplicó un LoRA (System 1) que se fusionó en los pesos mediante `merge_and_unload` de peft. La salida no es texto libre sino una distribución de probabilidad sobre slots de decisión: la cabeza original de 24 slots emite probabilidades calibradas para cada opción. Para preguntas de elección con más de 16 opciones, el sistema de referencia emplea un torneo por grupos de hasta 16 seguido de una final de 16.

La conversión a MLX aplicó `mlx_lm.convert -q --q-bits 4 --q-group-size 64` con cuantización affine, eliminó la torre de visión y restauró el `config.json` original para evitar incompatibilidades de `per_layer_config` con mlx-lm 0.32. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo de referencia.

## Capacidades

- Clasificación binaria (sí/no) con probabilidad calibrada para cada clase.
- Elección tipada entre 2 y 256 opciones, con probabilidades por opción.
- Valoración en escala de 0 a 5 (seis niveles); otras escalas se interpretan como elección.
- Procesamiento de estado de entrada como cadena o cualquier valor JSON.
- Una decisión por forward pass, sin generación de texto.
- Endpoint local compatible con `/v1/decide` y `/v1/systemone` mediante `gev_mlx.py serve`.
- Calibración seleccionable (`calibration.json` por defecto, `calibration_gold.json` para acciones automáticas condicionadas a confianza).
- Sin soporte de tool calling conversacional, agentes multi-paso ni visión en esta build.

## Casos de uso

- Guardrails de comandos de shell: el modelo evalúa si una orden debe bloquearse o permitirse, devolviendo una probabilidad que se compara con un umbral antes de ejecutar; la calibración `gold` es la recomendada cuando la acción automática depende de la confianza.
- Triaje de bandeja de entrada: clasificar correos o mensajes en categorías (facturación, ingeniería, legal) mediante `kind=choice` con las opciones pertinentes en una sola pasada.
- Enrutamiento de tickets de soporte: decidir a qué equipo asignar una incidencia a partir de la descripción del problema, usando elección entre un conjunto acotado de equipos.
- Detección de intención de reembolso: preguntas de sí/no sobre si el cliente solicita devolución, cancelación o escalado, con probabilidad asociada para priorizar la revisión humana.
- Moderación y filtrado de contenido: clasificación binaria de textos frente a políticas internas, aprovechando la salida probabilística para fijar umbrales ajustables.
- Evaluación automática de respuestas o candidatos: valoraciones de 0 a 5 sobre calidad de una respuesta o idoneidad de un perfil, integrables en pipelines de puntuación.
- Despliegue local en Mac: inferencia offline en portátiles con 24 GB o más de memoria unificada, útil para herramientas de escritorio que necesitan clasificación sin conexión.

## Benchmarks y rendimiento

| Metrica | Referencia (PyTorch bf16) | MLX 8-bit | MLX 4-bit |
|---|---|---|---|
| Misma respuesta top que la referencia | n/a | 118/121 | 118/121 |
| Delta de probabilidad mediana / máxima por decisión | n/a | 0,006 / 0,113 | 0,012 / 0,386 |
| Precisión en el conjunto de 121 decisiones | 109/121 | 110/121 | 112/121 |
| Mediana por decisión (M1 Max) | 4,7 s por registro (2-4 decisiones) | 0,18 s sí/no, 0,24 s 4 opciones | 0,19 s sí/no, 0,25 s 4 opciones |
| Memoria pico | no disponible | 26,9 GB | 14,3 GB |

El conjunto de evaluación es privado y consta de 121 decisiones tipadas (sí/no, elección de 3 y de 19 opciones) procedentes de guardrails de comandos y triaje de bandeja. Las tres decisiones que difieren entre cuantizaciones se situaban en 0,41-0,59 de confianza, por lo que el autor las atribuye a empates estadísticos y no a pérdida de calidad. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 14,3 GB pico para la build 4-bit; 26,9 GB para la 8-bit.
- En macOS el GPU solo puede cablear aproximadamente el 70-75 % de la RAM, por lo que se recomienda un Mac de 24 GB para 4-bit y de 48 GB para 8-bit.
- GPU recomendadas: Apple Silicon (M1 Max validado). No hay datos de ejecución en A100, H100 ni RTX 4090, dado que el formato es MLX.
- Cabe en GPU de consumo Apple con memoria unificada suficiente; no aplica a GPU NVIDIA por el formato MLX.
- Despliegue: `mlx-lm` 0.32.0 y `mlx` 0.32.3 con el script `gev_mlx.py` incluido; servidor local en `127.0.0.1:8000` con endpoints `/v1/decide`, `/v1/systemone`, `/health` y `/v1/models`, procesando una petición a la vez.
- Latencia: 0,19 s por decisión sí/no y 0,25 s para 4 opciones en M1 Max; el 4-bit y el 8-bit rinden igual en ese chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| GEV-26B-Decide-mlx-4bit | 25,2B (MoE) | no disponible | MLX safetensors | apache-2.0 | Decisión tipada calibrada, texto, System 1 |
| GEV-26B-Decide-mlx-8bit | 25,2B (MoE) | no disponible | MLX safetensors | apache-2.0 | Igual, mayor precisión de pesos, 25 GB |
| autotrust/GEV-26B-Decide | 25,2B (MoE) | no disponible | transformers + peft | apache-2.0 | Referencia bf16 con System 2 y visión |

No se dispone de información sobre otros modelos de decisión tipada comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: `mlx_lm.generate` lo carga pero el texto producido carece de sentido; debe usarse mediante `gev_mlx.py`.
- Esta build es solo texto y solo System 1; no incluye el razonamiento adaptativo (System 2) ni la torre de visión del modelo de referencia.
- Solo soporta inglés según la model card.
- El servidor local no tiene autenticación; debe mantenerse el binding a `127.0.0.1` o colocarse detrás de un proxy propio.
- Procesa una petición a la vez, lo que limita el throughput en cargas concurrentes.
- El conjunto de evaluación es privado y pequeño (121 decisiones), por lo que la precisión reportada no garantiza generalización a otros dominios.
- Riesgo de calibración deficiente fuera de la distribución de entrenamiento; se recomienda usar `calibration_gold.json` cuando las acciones automáticas dependan de umbrales de confianza.
- No se han publicado datos sobre sesgos, alucinación (limitada por no generar texto) ni comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avicennasis/GEV-26B-Decide-mlx-4bit
- Variante 8-bit: https://huggingface.co/Avicennasis/GEV-26B-Decide-mlx-8bit
- Modelo base: https://huggingface.co/autotrust/GEV-26B-Decide
