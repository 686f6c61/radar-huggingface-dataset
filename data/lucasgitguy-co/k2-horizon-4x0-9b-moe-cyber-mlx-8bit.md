# Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-MLX-8bit

## Resumen

K2-Horizon-4x0.9B-MoE-Cyber-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo K2-Horizon-4x0.9B-MoE-Cyber, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con cuatro expertos especializado en ciberseguridad. Lo desarrolla el usuario Lucasgitguy-co y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-lm. El modelo base parte de K2-Horizon-4x0.9B-MoE-heretic, al que se le aplico un ajuste fino con LoRA sobre datasets de seguridad informatica.

El modelo resuelve la necesidad de disponer de un asistente local de ciberseguridad que quepa en hardware de consumo y funcione sin conexion. Con aproximadamente 3.060 millones de parametros totales y en torno a 1B de parametros activos por token (dado que activa top-1 de cuatro expertos), ofrece un equilibrio entre capacidad y coste computacional. Esta cuantizado con mlx-lm en modo affine de 8 bits con group size 64, manteniendo el router de 4 vias en bf16.

Es relevante ahora porque permite desplegar conocimiento especializado en seguridad (analisis de vectores CVSS, tecnicas de ataque y defensa, deteccion) en portatiles Apple sin GPU dedicada, con una perdida de rendimiento medida muy pequena respecto al modelo en bf16 (0.732 frente a 0.732 en CyberMetric-500 y una perdida held-out de 1.021 frente a 1.020). Su licencia Apache-2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, 4 expertos, top-1 routing, puerto `k2_horizon` para MLX |
| Parametros totales | 3.060.266.496 |
| Parametros activos | Aproximadamente 1B por token (top-1 de 4 expertos, ~0,9B por experto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit (affine, group size 64; router en bf16). Existen versiones MLX 4-bit y GGUF BF16/Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con `k2_horizon_mlx.py` referenciado en `config.json` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con cuatro expertos y enrutamiento top-1, sobre una base transformer. La particularidad tecnica es que mlx-lm no incluye de forma nativa el MoE `k2_horizon`, por lo que la implementacion viaja dentro del propio repositorio como `k2_horizon_mlx.py`, referenciada desde el campo `model_file` de `config.json`. Esto obliga a cargar el modelo con `trust_remote_code`. El puerto MLX fue validado contra el codigo transformers original del modelo, obteniendo una concordancia top-1 de 1.000 en fp32.

El ajuste fino se realizo con LoRA sobre los datasets Voidreaper2026/cybersec-master-dataset y Vyber07/cyber-security. El modelo base habia sido sometido previamente a un proceso de eliminacion de rechazos (abliteration) mediante la herramienta Heretic. Los cuatro expertos comenzaron como copias casi identicas y el LoRA por experto permite que diverjan, aunque el enrutamiento no se reentreno. Los datos de entrenamiento se filtraron eliminando preguntas que coincidian con preguntas de CyberMetric o ARC. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dominios de ciberseguridad.
- Conocimiento de conceptos de seguridad: tecnicas de ataque (pass-the-hash, Kerberoasting), vectores CVSS, deteccion y defensa.
- Respuesta a preguntas de opcion multiple evaluada mediante log-probabilidad de la letra de opcion.
- Modo de razonamiento configurable mediante `reasoning_effort` con valores `none`, `low`, `medium` y `high` (heredados del modelo base; el ajuste fino no los entreno y el valor por defecto es `none`, respuesta directa).
- Modelo sin censura (uncensored): el base tuvo los rechazos eliminados con Heretic y el ajuste fino no los reintrodujo.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente local de estudio de ciberseguridad: el modelo permite consultar conceptos de ataque y defensa en un portatil Apple sin conexion, gracias a su cuantizacion de 8 bits y su ejecucion sobre mlx-lm.
- Analisis de vectores CVSS: puede interpretar cadenas como `AV:N/AC:L` en un flujo de triaje de vulnerabilidades, aunque el autor advierte de errores en la lectura de vectores, por lo que debe usarse como primera pasada con verificacion humana.
- Formacion y laboratorios autorizados: util para generar explicaciones de tecnicas como pass-the-hash o Kerberoasting en entornos de aprendizaje controlados, dado su caracter uncensored.
- Redaccion de documentacion de seguridad: puede ayudar a describir mecanismos de ataque y contramedidas en informes internos, con revision posterior por el caracter propenso a errores del modelo.
- Chat interactivo de escritorio: mediante `mlx_lm.chat` o la demo K2-Horizon Cyber Chat en el navegador, para consultas rapidas sobre conceptos de seguridad en local.
- Base para ajuste fino adicional: al estar disponible el codigo de entrenamiento y las herramientas de calibracion, sirve como punto de partida para especializar aun mas el modelo en un subdominio concreto de seguridad.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de 8 bits frente a 4 bits en tareas de seguridad, ya que el autor publica resultados de perdida held-out para ambas.

## Benchmarks y rendimiento

| Modelo | CyberMetric-500 | ARC-Easy (500) | Perdida held-out |
|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-heretic (base) | 0.714 | 0.782 | 1.686 |
| K2-Horizon-4x0.9B-MoE-Cyber (bf16) | 0.732 | 0.770 | 1.020 |
| MLX 8-bit (este modelo) | 0.732 | no disponible | 1.021 |
| MLX 4-bit | 0.684 | no disponible | 1.162 |

La evaluacion de opcion multiple se puntua por la log-probabilidad de la letra de cada opcion tras `Answer:` en el turno del asistente, en modo sin razonamiento. CyberMetric-500 corresponde a tihanyin/CyberMetric (Apache-2.0) y ARC-Easy a las primeras 500 preguntas del split de test de allenai/ai2_arc. La perdida held-out es la media de perdida sobre tokens de respuesta en 200 filas de validacion nunca entrenadas. Con 500 preguntas el margen de error es de aproximadamente ±0,02 (un error estandar), por lo que las diferencias en opcion multiple son pequenas y no demuestran una mejora clara de conocimiento. La cuantizacion de 8 bits apenas degrada el rendimiento respecto a bf16.

## Requisitos de hardware

- VRAM/unificada estimada: el repositorio ocupa 3,3 GB, por lo que la inferencia en 8 bits requiere en torno a 3-4 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y posteriores) mediante mlx-lm 0.32.2 o superior.
- Cabe en GPU de consumo Apple con al menos 8 GB de memoria unificada; no esta pensado para GPU NVIDIA directamente en este formato.
- Opciones de despliegue: mlx-lm con `--trust-remote-code` (obligatorio); para LM Studio, Ollama o llama.cpp debe usarse la version GGUF del mismo modelo, ya que el motor MLX de LM Studio no carga este repositorio.
- Existe una demo en navegador (K2-Horizon Cyber Chat) que se ejecuta localmente en navegadores de escritorio recientes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CyberMetric-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-Cyber-MLX-8bit | 3,06B totales (~1B activos) | no disponible | 0.732 | Apache-2.0 | MLX (Apple Silicon) |
| K2-Horizon-4x0.9B-MoE-Cyber (bf16) | 3,06B totales (~1B activos) | no disponible | 0.732 | Apache-2.0 | transformers |
| K2-Horizon-4x0.9B-MoE-Cyber-MLX-4bit | 3,06B totales (~1B activos) | no disponible | 0.684 | Apache-2.0 | MLX (Apple Silicon) |
| K2-Horizon-4x0.9B-MoE-heretic (base) | 3,06B totales (~1B activos) | no disponible | 0.714 | Apache-2.0 | transformers |

No se dispone de datos de benchmarks de modelos de otros autores en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Modelo pequeno: alrededor de 1B de parametros activos por token; se esperan errores, especialmente en numeros exactos de CVE, fechas, versiones y flags de herramientas. Verificar antes de actuar sobre una respuesta.
- Errores confiados observados: en una prueba de 10 respuestas, el modelo describio mal el mecanismo de Kerberoasting y leyo incorrectamente un vector CVSS; las respuestas suenan fluidas aunque sean erroneas.
- Sin razonamiento por defecto: `reasoning_effort` vale `none` por defecto; los modos `low`, `medium` y `high` existen en el base pero no fueron entrenados en el ajuste fino.
- Expertos casi identicos: los cuatro expertos comenzaron como copias y el enrutamiento no se reentreno, lo que limita la especializacion real por experto.
- Base sin censura: los rechazos se eliminaron con Heretic y no se reintrodujeron; usar solo para aprendizaje, defensa y pruebas autorizadas. La responsabilidad de uso recae en el usuario.
- Solo ingles: los datos de entrenamiento estan en ingles.
- Requiere `trust_remote_code`: aplicaciones que no pasen esa opcion (como el motor MLX de LM Studio) no cargaran el repositorio.
- La cuantizacion de 8 bits altera ligeramente el modelo; la version de 4 bits pierde rendimiento de forma notable, por lo que se recomienda 8 bits en MLX o Q5_K_M y superiores en GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-MLX-8bit
- Modelo base bf16: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber
- Version MLX 4-bit: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-MLX-4bit
- Version GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-GGUF
- Modelo base heretic: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic
- Demo en navegador: https://huggingface.co/spaces/Lucasgitguy-co/K2-Horizon-Cyber-Chat
- Dataset CyberMetric: https://huggingface.co/datasets/tihanyin/CyberMetric
- Dataset de entrenamiento: https://huggingface.co/datasets/Voidreaper2026/cybersec-master-dataset
- Dataset de entrenamiento: https://huggingface.co/datasets/Vyber07/cyber-security
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
