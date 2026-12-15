# asher577/nla-qwen3-8b

## Resumen

NLA (Qwen3-8B, layer 24) es un autoencoder en lenguaje natural (natural language autoencoder) entrenado sobre la corriente residual de la capa 24 del modelo Qwen/Qwen3-8B. Lo publica el usuario asher577 en Hugging Face y su propósito es de interpretabilidad: dado un vector de activación interno de 4096 dimensiones, un verbalizador lo traduce a una explicación en texto libre y un reconstructor hace el camino inverso, devolviendo un vector que se compara con el original mediante la fracción de varianza explicada (FVE).

El sistema consta de dos modelos: un verbalizador (`av/`) que es un Qwen3-8B afinado y un reconstructor (`ar/`) que es un Qwen3-8B truncado a sus primeras 25 capas más una cabeza lineal 4096→4096. La activación se inyecta en el verbalizador reemplazando el residual en un token marcador (`㈎`, token 149705) por `h + |h| * x / |x|`. El repo ocupa 27,4 GB y se distribuye bajo licencia Apache 2.0.

Es relevante porque sirve como línea base no composicional para técnicas más avanzadas de interpretabilidad (Focus y Subspace NLAs) y demuestra que es posible reconstruir activaciones internas de un LLM de 8B con un FVE en torno al 69 % en datos retenidos. No obstante, el propio autor advierte de que las lecturas suelen acertar el tipo de petición pero fallar en el contenido concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) en dos piezas: verbalizador completo y reconstructor truncado a 25 capas + cabeza lineal 4096→4096 |
| Parametros totales | Verbalizador: Qwen3-8B (≈8,2 mil millones). Reconstructor: Qwen3-8B truncado a 25 capas (parámetros exactos no disponibles) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-8B; el verbalizador genera con tope de 310 tokens durante el RL) |
| Tipos de cuantizacion | No disponible en la model card; pesos en bf16 |
| Idiomas soportados | No disponibles de forma explícita; los datos de entrenamiento mezclan chat (WildChat) y texto web (FineFineWeb) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Hugging Face); verbalizador bf16 con LoRA RL fusionada; reconstructor con `value_head.safetensors` separado |

## Arquitectura y entrenamiento

El verbalizador es un Qwen3-8B afinado que recibe una activación vectorial `x` de dimensión 4096 correspondiente a la salida de la capa 24 del decodificador (`hidden_states[25]` en numeración de Hugging Face). La inyección se realiza en la salida de la capa 1 del decodificador: el residual `h` en la posición del token marcador `㈎` (token 149705) se sustituye por `h + |h| * x / |x|`. El prompt emplea la plantilla `actor` de `nla_meta.yaml` como un único turno de usuario con el chat template aplicado, y la respuesta se encierra en etiquetas `<explanation>`. El reconstructor envuelve la explicación completa en la plantilla `critic` (`Summary of the following text: <text>...</text> <summary>`) y proyecta el último estado oculto del último token, reescalado a norma √d, mediante una cabeza lineal para obtener `x_hat`.

El entrenamiento parte de activaciones extraídas de una mezcla paritaria de chat (WildChat) y texto web (FineFineWeb), con 10 posiciones de token por documento, todas en la posición 50 o posterior. El arranque en caliente consiste en un ajuste supervisado del verbalizador sobre explicaciones escritas por Claude del texto hasta cada posición (ocho párrafos cortos en formato libre) y del reconstructor en la dirección inversa. Después se aplica RL con GRPO durante 1.000 pasos (256 activaciones × 8 muestras por paso, generación limitada a 310 tokens), con una recompensa basada en la calidad de reconstrucción de la explicación completa. El verbalizador se entrena como LoRA de rango 128 (fusionada en los pesos publicados) con penalización KL de 0,02 respecto al arranque en caliente; el reconstructor se afina por completo de forma simultánea. El FVE en retenido del paso publicado es de aproximadamente 68,8 % (media entre los pasos 900 y 990, con 500 activaciones retenidas por evaluación).

## Capacidades

- Interpretabilidad de activaciones internas: traduce un vector de la corriente residual de la capa 24 de Qwen3-8B a una explicación textual de unos ocho párrafos cortos.
- Reconstrucción inversa: convierte una explicación en texto de vuelta a un vector de 4096 dimensiones y permite medir la fidelidad mediante FVE.
- Identificación genérica del tipo de petición y de la estructura esperada de la respuesta.
- Evaluación cuantitativa de la calidad de la lectura mediante la fracción de varianza explicada.
- No es un modelo de propósito general: no está pensado para generación de texto, código, matemáticas, visión ni tool calling.
- No dispone de modo de razonamiento (thinking) ni de capacidades multimodales.

## Casos de uso

- Investigación en interpretabilidad mecanicista: extraer activaciones de la capa 24 de Qwen3-8B en un corpus controlado y verbalizarlas para estudiar qué representaciones se forman en esa capa. El FVE de ~69 % permite cuantificar cuánta información se captura.
- Línea base para comparar técnicas de NLA: el autor lo presenta explícitamente como línea base no composicional frente a Focus y Subspace NLAs, de modo que sirve para medir la mejora de métodos más sofisticados sobre el mismo conjunto de activaciones.
- Detección de sesgos y temas latentes en corpus de chat: aplicar el verbalizador a activaciones de WildChat y agrupar las explicaciones para identificar patrones temáticos o estilos de petición recurrentes.
- Auditoría de comportamiento de un LLM desplegado: leer las activaciones de Qwen3-8B ante entradas sospechosas (por ejemplo, intentos de jailbreak) para comprobar si el modelo representa la intención real de la petición.
- Validación de pipelines de extracción de características: usar el reconstructor para verificar que las activaciones extraídas por un script propio coinciden con las esperadas, comparando el FVE obtenido con el ~69 % de referencia.
- Educación y divulgación técnica: mostrar de forma tangible cómo un LLM codifica información en su corriente residual, con un ejemplo reproducible mediante `scripts/hf_quickstart.py` que requiere una GPU de ~20 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato cuantitativo de rendimiento es el FVE en datos retenidos:

| Metrica | Valor |
|---|---|
| FVE en retenido (paso publicado) | ≈68,8 % (media de evaluaciones entre pasos 900 y 990, 500 activaciones retenidas por evaluación) |

## Requisitos de hardware

- VRAM estimada para inferencia: el quickstart oficial indica que se necesita una GPU con aproximadamente 20 GB de memoria. El repo pesa 27 GB y Qwen/Qwen3-8B otros 16 GB en descarga.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para ejecutar el quickstart completo; en GPUs de 16 GB habría que cuantizar o cargar las piezas por separado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y previsiblemente en RTX 3090 (24 GB); en GPUs de 16 GB no está garantizado con los pesos en bf16.
- Opciones de despliegue: el autor proporciona el repositorio `nla` con helpers de inferencia en `nla/` y el ejemplo `scripts/hf_quickstart.py`; la instalación se hace con `pip install -e . einops` desde la raíz del repo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El verbalizador genera hasta 310 tokens por activación en la configuración de RL.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El propio autor menciona Focus NLA y Subspace NLA como alternativas más avanzadas, pero no se incluyen sus especificaciones ni resultados en la model card.

| Modelo | Parametros | Contexto | Rendimiento (FVE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NLA (Qwen3-8B, layer 24) | Verbalizador Qwen3-8B + reconstructor 25 capas | No disponible | ≈68,8 % en retenido | Apache 2.0 | Hugging Face (`asher577/nla-qwen3-8b`) |
| Focus NLA | No disponible | No disponible | No disponible | No disponible | No disponible |
| Subspace NLA | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las lecturas del verbalizador no son una transcripción fiable del texto: en comprobaciones puntuales leyó una carta de presentación de enfermería como si fuera de marketing y una pregunta sobre pagar un lavavajillas roto como si tratara de un contrato de alquiler.
- Los tokens con activaciones de norma superior a 10 veces la mediana ("sink tokens", como los que el chat template añade tras el mensaje) producen lecturas poco fiables; el FVE no detecta este problema porque esas activaciones apuntan en direcciones casi idénticas y se reconstruyen bien.
- Las posiciones de token anteriores a la posición 50 quedan fuera de la distribución de entrenamiento, por lo que las lecturas ahí son menos fiables.
- Las frases entrecomilladas y los detalles concretos de una explicación pueden ser erróneos; deben contrastarse con la entrada.
- El reconstructor emite una advertencia al cargarse porque `lm_head.weight` y `model.norm.weight` se inicializan de nuevo; es esperado, ya que lee directamente la última capa del decodificador y sustituye ambas por identidades.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo está diseñado para investigación en interpretabilidad, no para producción como generador de texto.
- No se han publicado datos sobre sesgos, idiomas soportados ni comportamiento fuera de Qwen3-8B.

## Enlaces

- Hugging Face: https://huggingface.co/asher577/nla-qwen3-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio `nla` (mencionado en la model card, sin URL explícita): no disponible
- Paper, blog o demo: no disponibles en la información proporcionada
