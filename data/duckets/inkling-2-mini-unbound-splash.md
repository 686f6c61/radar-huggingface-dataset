# Duckets/Inkling-2-Mini-Unbound-Splash

## Resumen

Inkling-2-Mini-Unbound-Splash es una conversión al formato MLX del modelo nokeepai/Inkling-2-Mini-Unbound v3, un fine-tune "abliterated" (sin censura) del Inkling-2-Mini de Thinking Machines. La arquitectura es `inkling2_loop`, con 26.388.641.280 parámetros totales, aproximadamente 5.400 millones activos (configuración tipo MoE), ventana de contexto de 1 millón de tokens y capacidad de visión. Lo publica el usuario Duckets en Hugging Face bajo licencia Apache-2.0.

El valor de esta ficha concreta no está en el modelo base, sino en el empaquetado: es un checkpoint MLX cuantizado a 4 bits (NVFP4, tamaño de grupo 16, unas 5,236 bits por peso) con el layout de claves que aceptan el runtime Splash (versión 1.3.1 o superior) y el motor MLX de LM Studio. Además, se ha eliminado el módulo MTP (`mtp.safetensors` y `mtp_config`) para que Splash empareje automáticamente su propio drafter especulativo DFlash2 (`incoai/Inkling-2-Mini-DFlash2`), declarado en `splash-prep.json`.

Es relevante ahora porque permite ejecutar un modelo multimodal de 26B con contexto de 1M en hardware Apple Silicon (el autor lo verificó en un M5 Max con 128 GB) sin necesidad de GPU NVIDIA ni de infraestructura en la nube. El modelo es explícitamente "uncensored": no tiene entrenamiento de seguridad superpuesto, lo que lo orienta a uso local y privado bajo responsabilidad del operador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (transformer con visión, configuración MoE) |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | ~5.400 millones (según model card) |
| Longitud de contexto | 1.000.000 tokens (1M, según model card) |
| Tipos de cuantizacion | 4 bits NVFP4, grupo 16 (5,236 bits/peso); capas 20–23 con expertos en MXFP8 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); 1.449 claves de pesos, incluidas 422 de visión y 0 de MTP |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini, de Thinking Machines, usa la arquitectura `inkling2_loop`, una variante de transformer con mezcla de expertos (MoE) que activa aproximadamente 5,4B de los 26,4B parámetros totales por token, e incluye torre de visión para entrada image-text-to-text. La model card no detalla la composición del dataset de preentrenamiento ni el número de tokens utilizados.

Sobre esa base, nokeep aplicó un proceso de "abliteration" (eliminación de las capas de rechazo) y un fine-tune que da lugar a Inkling-2-Mini-Unbound v3. Este incluye además el add-on "Prime", un LoRA entrenado específicamente para mitigar el comportamiento de sobre-razonamiento y los bucles de degeneración ("doom-loop") del modelo base. Esta conversión concreta se generó con `mlx_vlm 0.8.1 convert -q --q-mode nvfp4 --q-group-size 16`, partiendo de la revisión `14d5c3e1ced6140d2f150feb74e4c60f65be7bf5` del repositorio fuente, con verificación byte a byte del safetensors original (sha256 `88e78b0126722a99dcecf26dd7b6cf242860d415f4f74b651e57b18d6abf3b88`). Se eliminó el módulo MTP para delegar la decodificación especulativa al drafter DFlash2 de Inco AI.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento con traza de pensamiento ("thinking"), acotable mediante un límite de tokens (el autor recomienda 4.096).
- Razonamiento aritmético y matemático básico: verificado en la model card con 17 × 23 = 391 y √169 = 13.
- Comprensión de imágenes (pipeline image-text-to-text, 422 claves de pesos de visión).
- Contexto largo de hasta 1M tokens.
- Decodificación especulativa mediante emparejamiento automático con el drafter DFlash2 en Splash.
- Sin censura ni capas de seguridad: sigue instrucciones dañinas según advierte el propio autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no documentadas explícitamente en la información disponible.
- Multilingüismo: limitado a inglés según el campo `language`.

## Casos de uso

- Asistente local privado en Apple Silicon: desplegado con Splash CLI (`splash serve --model Duckets/Inkling-2-Mini-Unbound-Splash`) o LM Studio sobre un Mac con suficiente memoria unificada, sin enviar datos a servicios externos.
- Análisis de documentos extensos: la ventana de 1M tokens permite procesar libros completos, expedientes o bases de código en una sola pasada sin técnicas de chunking ni recuperación.
- Procesamiento de imágenes con descripción textual: gracias a la torre de visión, puede extraer información de capturas, diagramas o documentos escaneados y convertirla en texto estructurado.
- Investigación sobre alineación y seguridad: al carecer de entrenamiento de rechazo, sirve como contrapunto experimental para estudiar el comportamiento de modelos abliterated frente a sus versiones alineadas.
- Prototipado de pipelines multimodales en MLX: el formato de pesos y el layout de claves son directamente compatibles con `mlx_vlm`, lo que facilita integrarlo en scripts de investigación en Python sobre macOS.
- Generación de código y razonamiento técnico en local: con temperatura 0,6 y tope de pensamiento de 4.096 tokens, adecuado para tareas de análisis y escritura de código sin dependencia de API externa.
- Evaluación de decodificación especulativa: el emparejamiento con DFlash2 permite medir el impacto del drafter en latencia dentro de Splash, útil para comparar configuraciones de serving.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las métricas del autor de Unbound corresponden a los pesos completos o GGUF, y que esta build MLX no se ha vuelto a evaluar contra ellas. La única verificación documentada es cualitativa: en un M5 Max con 128 GB, la batería de razonamiento pasa (17 × 23 = 391, √169 = 13) con traza de pensamiento corta a temperatura 0,6.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 17,3 GB en cuantización 4 bits; se recomienda al menos 24–32 GB de memoria disponible para inferencia con margen para el contexto y el drafter.
- Verificado por el autor en un Apple M5 Max con 128 GB de memoria unificada.
- No cabe en GPUs consumer de 8–16 GB; en Apple Silicon requiere configuraciones de gama alta (M-series Pro/Max/Ultra con 32 GB o más).
- En GPUs NVIDIA no es el formato nativo: al ser un checkpoint MLX, el despliegue está orientado a Apple Silicon; para CUDA habría que recurrir a los pesos originales del modelo base.
- Opciones de despliegue: Splash (versión 1.3.1 o superior) mediante `splash serve`, o el motor MLX de LM Studio cargando la carpeta en el directorio de modelos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-Splash (este) | 26,4B totales / ~5,4B activos | 1M | Sí | Apache-2.0 | MLX safetensors 4-bit |
| nokeepai/Inkling-2-Mini-Unbound (base) | 26,4B totales / ~5,4B activos | 1M | Sí | Apache-2.0 | safetensors / GGUF |
| Thinking Machines Inkling-2-Mini (original) | 26,4B totales / ~5,4B activos | 1M | Sí | no disponible en la información | no disponible |

La diferencia principal frente a los dos anteriores es el empaquetado: esta build está optimizada para MLX y Splash, con MTP eliminado y emparejamiento automático con DFlash2, mientras que el modelo de nokeep mantiene los pesos completos y el original conserva sus capas de seguridad. No se dispone de datos de rendimiento comparativo entre las tres variantes.

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones dañinas y no tiene entrenamiento de seguridad superpuesto, según advierte el propio autor. Uso exclusivamente local y bajo responsabilidad del operador.
- Riesgo de bucles de razonamiento: versiones anteriores entraban en bucle a temperatura 0; se recomienda no usar decodificación greedy y fijar temperatura 0,6 con tope de pensamiento de 4.096 tokens.
- Solo inglés: el campo `language` declara únicamente `en`; el rendimiento en castellano no está garantizado ni evaluado.
- Sin benchmarks propios: no se ha re-evaluado esta build MLX contra las métricas del autor del fine-tune, por lo que el rendimiento real en tareas estandarizadas es desconocido.
- Contexto de 1M declarado pero no verificado en esta build: no hay evidencia en la model card de pruebas de recuperación a longitudes extremas.
- Dependencia de ecosistema Apple: el formato MLX limita el despliegue a Apple Silicon y a runtimes compatibles (Splash, LM Studio con motor MLX).
- Ausencia de sidecars de calibración `.biases`: el repositorio fuente no los incluye, por lo que esta build tampoco los lleva.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de alineación de seguridad puede incumplir políticas de plataformas o legislación aplicable en determinados contextos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Duckets/Inkling-2-Mini-Unbound-Splash
- Modelo base (fine-tune de nokeep): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Drafter especulativo DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
