# CSI-Dex/pi05-dexjoco-x-xlvla-single-mt-noemb

## Resumen

pi05-dexjoco-x-xlvla-single-mt-noemb es un modelo de política robótica (vision-language-action, VLA) obtenido por ajuste fino completo de lerobot/pi05_base sobre el conjunto de datos DexJoCo-X. Lo desarrolla CSI-Dex y está orientado a manipulación diestra con múltiples manos robóticas: el modelo recibe observaciones visuales y una instrucción en lenguaje natural y emite acciones de 38 dimensiones en el espacio XL-VLA (6 de brazo más 32 latentes). Su relevancia radica en que un único checkpoint resuelve 21 celdas de tarea (3 tareas por 7 manos distintas) sin que el nombre de la mano aparezca en el prompt, lo que lo convierte en un caso de estudio de generalización cross-embodiment.

El modelo tiene 3.616.769.814 parámetros (unos 3,6 mil millones) y se distribuye en formato safetensors, con un repositorio de 14,5 GB. Es un ajuste fino de tipo full fine-tune, incluido el modelo de lenguaje, durante 30.000 pasos con batch global de 128 sobre 4 GPU B200. No es un modelo de propósito general: es un componente de control para robots, pensado para integrarse en pilas de evaluación con LeRobot.

La información pública disponible es escasa: la model card se limita a describir datos, espacio de acciones y receta de entrenamiento, y no incluye licencia, idiomas, benchmarks ni pipeline declarados. Cualquier evaluación de rendimiento debe hacerse por cuenta propia con el protocolo DexJoCo-X.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de pi05 (lerobot/pi05_base); no se detalla la topología interna |
| Parámetros totales | 3.616.769.814 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (las instrucciones de entrenamiento son en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de acciones | XL-VLA, 38-D (brazo 6 + latente 32), variante single_right38 |
| Modelo base | lerobot/pi05_base |
| Pasos de entrenamiento | 30.000, semilla 42, batch global 128 (32 x 4 B200) |

## Arquitectura y entrenamiento

El modelo parte de lerobot/pi05_base, un VLA que combina un codificador visual, un modelo de lenguaje y una cabeza de acciones. El ajuste fino es completo, incluido el modelo de lenguaje (variable DXJX_FREEZE_LANGUAGE=0), lo que implica que se actualizan todos los pesos y no solo el adaptador de acciones. La salida se proyecta a un espacio de acciones XL-VLA de 38 dimensiones: 6 componentes de brazo más 32 dimensiones latentes, bajo la variante single_right38.

Los datos de entrenamiento provienen de DexJoCo-X training_v1, con 50 demostraciones por celda. Se cubren tres tareas (hammer_nail, pick_bucket y single_hand_hanoi) sobre siete manos (allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji y xhand), lo que da 21 celdas multitarea. Una decisión técnica destacable es la eliminación del prefijo "Embodiment: <hand>. " de las instrucciones públicas de DexJoCo-X mediante la función clean() de training/dexjoco_prompt.py, tanto en entrenamiento como en evaluación; el prompt no contiene el nombre de la mano. El checkpoint incluye latent_stats.json y prompt.json con la marca strip_embodiment, necesarios para reproducir la normalización. El código de entrenamiento está en el repositorio HyeonseokE/cross_dex, con scripts copiados en training/.

## Capacidades

- Manipulación robótica diestra multitarea: ejecuta hammer_nail, pick_bucket y single_hand_hanoi con siete manos distintas a partir de un único conjunto de pesos.
- Control visomotor: genera acciones de 38 dimensiones (6 de brazo más 32 latentes) condicionadas por observaciones visuales.
- Seguimiento de instrucciones en lenguaje natural en inglés, sin identificación explícita de la mano en el prompt.
- Generalización cross-embodiment: el mismo modelo se evalúa en allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji y xhand.
- No se documentan capacidades de tool calling, razonamiento multi-paso, diálogo multilingüe, visión general, audio ni modo de pensamiento; es un modelo de política, no un asistente conversacional.

## Casos de uso

- Evaluación comparativa de manos robóticas: usar el mismo checkpoint para medir el rendimiento de cada una de las siete manos en las tres tareas, controlando la variable del modelo y aislando el efecto del hardware.
- Manipulación multitarea en un solo despliegue: un único servidor de inferencia atiende las 21 celdas, lo que simplifica la orquestación frente a mantener 21 políticas independientes.
- Investigación en generalización cross-embodiment: entrenar y evaluar variantes con y sin nombre de mano en el prompt para cuantificar cuánto depende la política de la identidad del efector.
- Automatización de tareas de ensamblaje y recogida: hammer_nail y pick_bucket sirven como bancos de prueba para pipelines de pick-and-place y clavado en entornos controlados.
- Benchmark de destreza con objetos: single_hand_hanoi permite medir precisión y planificación motora fina en siete morfologías de mano.
- Base para ajuste fino posterior: al ser un full fine-tune de pi05_base, puede reutilizarse como inicialización para nuevos conjuntos de demostraciones con el código de cross_dex.
- Reproducción de experimentos: el checkpoint incluye latent_stats.json y prompt.json, lo que facilita replicar la normalización y el preprocesado de prompts en evaluaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito por tarea ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,6 mil millones de parámetros, en fp16/bf16 se requieren aproximadamente 7,2 GB solo para pesos, más el codificador visual y los estados de activación; en la práctica, entre 12 y 16 GB para un despliegue cómodo. En fp32, unos 14,5 GB solo de pesos.
- GPU recomendadas: el entrenamiento se realizó con 4 B200 (batch 32 por GPU); para inferencia basta una GPU de datacenter (A100, H100, L40S) o una consumer de gama alta.
- Cabe en GPU consumer: sí, previsiblemente en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16; en tarjetas de 16 GB puede requerir cuantización o descarga parcial de capas, no documentada por el autor.
- Opciones de despliegue: el ecosistema natural es LeRobot (carga de políticas pi05); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son adecuados para un VLA con cabeza de acciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-dexjoco-x-xlvla-single-mt-noemb | 3,62 B | no disponible | Manipulación diestra multitarea (21 celdas) | no disponible | Hugging Face (CSI-Dex) |
| lerobot/pi05_base | no disponible | no disponible | VLA base de propósito general | no disponible | Hugging Face (LeRobot) |
| Políticas single-task de DexJoCo-X | no disponible | no disponible | Una tarea por política | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible: no hay benchmarks publicados ni datos de parámetros de las políticas single-task del mismo conjunto de datos.

## Limitaciones y advertencias

- Ámbito muy restringido: solo tres tareas y siete manos del conjunto DexJoCo-X; no se garantiza transferencia a otros robots, objetos o entornos.
- Dependencia del preprocesado del prompt: si no se aplica clean() para eliminar el prefijo "Embodiment: <hand>. " en evaluación, la distribución de entrada difiere de la de entrenamiento y el rendimiento puede degradarse.
- Requiere latent_stats.json y prompt.json del checkpoint para normalizar acciones y prompts correctamente.
- Licencia no declarada: no puede asumirse uso comercial; debe consultarse al autor antes de cualquier despliegue en producción.
- Idiomas no declarados: las instrucciones parecen estar en inglés; no hay evidencia de soporte en castellano.
- Riesgo de alucinación y fallos de política: como todo VLA, puede generar trayectorias inválidas ante observaciones fuera de distribución; se recomienda supervisión y paradas de seguridad en hardware real.
- Sesgos: no documentados; el conjunto de datos es limitado (50 demos por celda), lo que puede infrarepresentar variaciones de iluminación, posiciones y objetos.
- Sin métricas publicadas: la ausencia de tasas de éxito impide validar afirmaciones de rendimiento sin evaluación propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CSI-Dex/pi05-dexjoco-x-xlvla-single-mt-noemb
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Código de entrenamiento: https://github.com/HyeonseokE/cross_dex
