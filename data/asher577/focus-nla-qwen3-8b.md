# asher577/focus-nla-qwen3-8b

## Resumen

Focus NLA (Qwen3-8B, layer 24) es un autoencoder en lenguaje natural (natural-language autoencoder, NLA) entrenado sobre el flujo residual de la capa 24 de Qwen/Qwen3-8B. Lo desarrolla el usuario asher577 y se publica bajo licencia Apache 2.0. No es un modelo de chat ni de generación general: es una herramienta de interpretabilidad mecanicista que traduce activaciones internas de un transformer a descripciones en texto y viceversa.

El sistema consta de dos modelos de 8.000 millones de parámetros derivados de Qwen3-8B. El verbalizador recibe un vector de activación inyectado en su flujo residual y escribe cuatro párrafos cortos que lo describen; el reconstructor, truncado a 25 capas con una cabeza lineal, mapea cada párrafo de vuelta a un vector, y la suma de los cuatro vectores más una media fija `mu` aproxima la activación original. La calidad se mide con la fracción de varianza explicada (FVE), que ronda el 73,9 % en datos retenidos.

Su relevancia es metodológica: permite inspeccionar el estado interno del modelo en lenguaje legible para humanos, con párrafos de roles fijos (procedencia del texto, persona activa, creencias sobre el autor y objetivos inmediatos). Requiere unos 20 GB de VRAM para el quickstart y está pensado para investigación, no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (Qwen3-8B); verbalizador completo y reconstructor truncado a 25 capas con cabeza lineal 4096 a 4096 |
| Parametros totales | 8.000 millones por modelo (verbalizador y reconstructor); tamano del repo 27,4 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face); incluye `comp_mean_bias.npy`, `nla_meta.yaml` y `nla_config.json` |

## Arquitectura y entrenamiento

El verbalizador es un Qwen3-8B afinado con LoRA (rango 128, fusionado en los pesos publicados) que recibe la activación `x` del flujo residual a la salida de la capa 24 (dimension 4096). La inyección se realiza en el token marcador `㈎` (token 149705): a la salida de la capa 1, el residual `h` en esa posición se sustituye por `h + |h| * x / |x|`. El modelo genera cuatro párrafos dentro de etiquetas de explicación, separados por líneas en blanco. El reconstructor es un Qwen3-8B truncado a sus primeras 25 capas, con la normalización final y la cabeza LM sustituidas por identidades; el último estado oculto del último token de cada párrafo, reescalado a norma raíz de 4096, pasa por una cabeza lineal y produce el vector del párrafo. La reconstrucción es `x_hat = mu + suma de los cuatro vectores`.

El entrenamiento usa activaciones de conversaciones de WildChat (10 posiciones por conversación, todas en la posición 50 o posterior). Hay un arranque supervisado: el verbalizador se ajusta sobre descripciones de cuatro párrafos escritas por Claude y el reconstructor sobre la dirección inversa. Después se aplica RL con GRPO (256 activaciones por 8 muestras por paso), con recompensa basada en la calidad de reconstrucción de los párrafos sumados, penalización KL de 0,01 respecto al arranque y ajuste completo del reconstructor. El verbalizador publicado proviene del paso 1.000 de una ejecución de 2.000 pasos (los pasos anteriores generan párrafos más coherentes); el reconstructor es del paso 2.000. La FVE retenida en torno al paso 1.000 fue del 73,9 % (media de evaluaciones entre los pasos 950 y 1.050, con 128 activaciones retenidas cada una).

## Capacidades

- Descripción en lenguaje natural de activaciones internas del flujo residual de la capa 24 de Qwen3-8B.
- Generación de cuatro párrafos con roles fijos: procedencia y contexto del texto, persona activa del modelo (empieza por `Persona:`), creencias sobre el autor del texto y objetivos inmediatos.
- Reconstrucción inversa: conversión de párrafos descriptivos a vectores de activación mediante el reconstructor y la cabeza lineal.
- Medición cuantitativa de fidelidad mediante FVE (fracción de varianza explicada).
- Funcionamiento en modo chat con `--chat`, leyendo el último token del mensaje en lugar de los tokens que añade la plantilla.
- Detección de tokens sumidero (activaciones con norma más de 10 veces la mediana) con aviso en el quickstart.
- No soporta tool calling, function calling, agentes, visión ni audio: es una herramienta de interpretabilidad, no un asistente general.

## Casos de uso

- Investigación en interpretabilidad mecanicista: leer el estado interno de Qwen3-8B en una posición concreta y obtener una descripción legible para analizar qué información codifica el modelo en la capa 24.
- Auditoría de persona y sesgos: el segundo párrafo describe la persona que el modelo cree estar adoptando, útil para estudiar cómo cambia el comportamiento según el contexto conversacional.
- Análisis de creencias sobre el interlocutor: el tercer párrafo recoge lo que el modelo infiere sobre quien escribe, aplicable a estudios de atribución de características del usuario.
- Seguimiento de objetivos internos: el cuarto párrafo expone los objetivos inmediatos del modelo, útil para depurar comportamientos inesperados en tareas de generación.
- Validación de técnicas de interpretabilidad: la FVE permite comparar métodos de extracción de características o de entrenamiento de autoencoders sobre el mismo modelo base.
- Docencia y divulgación: el quickstart con un solo comando y unos 20 GB de VRAM permite demostrar en un taller cómo se traduce una activación interna a texto y se reconstruye.
- Estudio de robustez de la reconstrucción: analizar qué posiciones (por ejemplo, tokens tempranos o tokens sumidero) quedan fuera de la distribución de entrenamiento y degradan la lectura.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| FVE en datos retenidos | 73,9 % | Media de evaluaciones entre los pasos 950 y 1.050, con 128 activaciones retenidas cada una, medida con el reconstructor de ese mismo paso |
| FVE en datos de entrenamiento | no disponible | No se publica |
| MMLU, HumanEval, GSM8K | no disponible | No aplica: el modelo no es un LLM de propósito general |

No se han publicado resultados de benchmarks convencionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 20 GB para el quickstart completo (verbalizador y reconstructor en bf16).
- Descarga necesaria: 27 GB del repositorio más 16 GB de Qwen/Qwen3-8B.
- GPU recomendadas: A100 de 40 GB o superior, H100, L40S; una RTX 4090 de 24 GB puede quedarse justa al cargar ambos modelos y el modelo base simultáneamente.
- Cabe en GPU de consumo con 24 GB solo con cuantización adicional o carga secuencial de componentes, no documentada en la model card.
- Opciones de despliegue: el repositorio `nla` compartido con los pesos, con helpers de inferencia en `nla/` y el ejemplo `scripts/hf_quickstart.py`; instalación con `pip install -e . einops`.
- Latencia y throughput: no disponibles.
- Aviso técnico: al cargar el reconstructor aparece un warning de que `lm_head.weight` y `model.norm.weight` se inicializan de nuevo; es esperado, porque el reconstructor lee la última capa decoder directamente y sustituye ambos por identidades.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Focus NLA (Qwen3-8B, layer 24) | Autoencoder en lenguaje natural sobre Qwen3-8B | 8.000 millones por componente | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-8B | LLM base denso | 8.000 millones | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Sparse autoencoders (SAE) sobre LLM | Extracción de características dispersas | Variable, típicamente mucho menor | no aplica | Variable | Repositorios de investigación |

La comparación directa con SAE no está cuantificada en la información disponible: no se ofrecen métricas cruzadas de fidelidad ni de interpretabilidad frente a alternativas.

## Limitaciones y advertencias

- Las lecturas en tokens anteriores a la posición 50 quedan fuera de la distribución de entrenamiento y son menos fiables.
- Los tokens sumidero, con activaciones de más de 10 veces la norma mediana (por ejemplo, tokens que la plantilla de chat añade tras el mensaje), producen lecturas poco fiables; la FVE no lo detecta porque esas activaciones apuntan en direcciones casi idénticas y se reconstruyen bien.
- Una lectura es la descripción del verbalizador, no una transcripción del texto: las frases citadas y los detalles concretos pueden ser erróneos y deben contrastarse con la entrada.
- El verbalizador publicado es del paso 1.000 de 2.000; el reconstructor es del paso 2.000, por lo que la pareja no es exactamente la evaluada con FVE del 73,9 %.
- El sistema está acoplado a la capa 24 y a la dimensión 4096 de Qwen3-8B; no es transferible a otros modelos o capas sin reentrenamiento.
- No es un modelo de propósito general: no genera respuestas útiles, no soporta tool calling ni agentes y no debe usarse como asistente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene sus propios términos que deben respetarse.
- No se documentan sesgos específicos ni evaluación multilingüe; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinación inherente a la generación de texto: los párrafos descriptivos pueden contener afirmaciones no sustentadas por la activación real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asher577/focus-nla-qwen3-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio `nla` con helpers de inferencia y quickstart: referenciado en la model card como repositorio compartido con los pesos; no se proporciona URL en la información disponible.
