# dioalma/velveteen-network

## Resumen

Velveteen Network es un proyecto experimental de entrenamiento e inferencia distribuidos desarrollado por dioalma (Diogo Rafael Amado Almeida). No es un modelo de lenguaje convencional, sino una plataforma descentralizada construida sobre Holochain que permite a varios equipos combinar CPU, memoria y almacenamiento para entrenar, ejecutar y expandir de forma progresiva un modelo compartido mediante sharding de capas (model parallelism).

El repositorio de Hugging Face empaqueta el código fuente de la release v0.1.5-alpha junto con un checkpoint semilla de 20 pasos de entrenamiento. Ese checkpoint corresponde a la arquitectura `velveteen-decoder-v1`: un transformer decoder-only de 1.288.640 parámetros en FP32, con 4 capas, 4 cabezas de atención, anchura oculta de 160, feed-forward de 640, embeddings rotatorios, normalización pre-capa, GELU y embeddings de entrada y salida compartidos.

El contexto es de solo 64 tokens y el tokenizador es un BPE a nivel de byte con vocabulario de 320. El modelo se entrenó con inicialización aleatoria y 20 pasos de AdamW sobre CPU, con pérdida de validación de 5,015 y perplejidad de 150,65. Es, por tanto, una prueba de software y no un modelo utilizable en producción: el propio autor advierte de salidas incoherentes o repetitivas y de la ausencia total de instruction tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`velveteen-decoder-v1`), 4 capas, 4 cabezas de atencion, anchura oculta 160, feed-forward 640, RoPE, pre-LayerNorm, GELU, embeddings de entrada y salida compartidos |
| Parametros totales | 1.288.640 en FP32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP32) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | MIT (el texto de entrenamiento original se publica bajo CC0-1.0) |
| Formato de pesos | safetensors y ficheros de runtime propios dentro de `seed-run/` (8 ficheros); no compatible con `AutoModel` de Transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only pequeño de 4 capas con 4 cabezas de atención por capa, dimensión oculta de 160 y red feed-forward de 640. Incorpora embeddings posicionales rotatorios (RoPE), normalización previa a cada capa (pre-LayerNorm), activación GELU y pesos de embedding de entrada y salida compartidos (tied embeddings). El tokenizador es un BPE a nivel de byte con vocabulario de 320 y ventana de contexto de 64 tokens.

El entrenamiento del checkpoint semilla parte de inicialización aleatoria y ejecuta 20 pasos de AdamW sobre CPU con objetivo de predicción del siguiente token. Los datos provienen de seis documentos cortos en inglés, dos de ellos reservados para validación; el texto original se publica bajo CC0-1.0. En el paso 20, cuatro lotes de validación muestreados dieron una pérdida de 5,015 y una perplejidad de 150,65. La innovación del proyecto no está en el modelo en sí, sino en el sistema: sharding de capas distribuidas mediante Holochain, con entrenamiento colaborativo e inferencia distribuida entre pares. El checkpoint semilla es fijo; el aprendizaje posterior permanece en los espacios de trabajo de los participantes.

## Capacidades

- Generacion de texto autoregresiva basica (prediccion del siguiente token) con contexto maximo de 64 tokens.
- Entrenamiento distribuido colaborativo mediante sharding de capas y model parallelism sobre Holochain.
- Inferencia distribuida entre pares, siempre que exista una copia alcanzable de cada capa.
- Carga y verificacion nativa del checkpoint, optimizador y ficheros de runtime mediante el CLI `velveteen`.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking) ni de vision ni audio.
- Capacidad multilingue no disponible: solo se declara ingles y el vocabulario es de 320 tokens a nivel de byte.
- No tiene instruction tuning ni alineacion; no es apto para respuestas factuales.

## Casos de uso

- Prueba de concepto de entrenamiento distribuido: equipos de investigacion pueden desplegar el CLI `velveteen`, inspeccionar el checkpoint semilla con `velveteen inspect --run seed-run` y verificar que el pipeline de sharding y sincronizacion funciona antes de escalar a modelos mayores.
- Evaluacion de infraestructura Holochain: el proyecto sirve para validar comunicacion entre pares, descubrimiento de nodos y tolerancia a desconexiones en una red sin coordinador central.
- Investigacion sobre model parallelism en entornos heterogeneos: permite estudiar latencia, throughput y comportamiento de la inferencia cuando cada capa reside en una maquina distinta y las conexiones son lentas.
- Docencia y formacion en sistemas distribuidos de IA: el modelo es lo bastante pequeno (1,29 M de parametros) para que estudiantes tracen el flujo completo de pesos, gradientes y actualizaciones entre nodos.
- Banco de pruebas de seguridad y privacidad: permite reproducir el escenario que advierte el autor, en el que valores intermedios y gradientes pueden filtrar prompts o texto de entrenamiento, y disenar mitigaciones.
- Generacion de texto local sin conexion: las ordenes `velveteen generate` funcionan en local sin unirse a Holochain, utiles para comprobar el pipeline de tokenizacion y decodificacion en Linux x86_64 o macOS Apple Silicon.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, resumen de documentos ni ninguna tarea que requiera coherencia factual o contextos superiores a 64 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento publicado es la metrica de validacion del checkpoint semilla:

| Metrica | Valor |
|---|---|
| Paso de entrenamiento | 20 |
| Perdida de validacion (4 lotes muestreados) | 5,015 |
| Perplejidad de validacion | 150,65 |
| Inicializacion | Aleatoria |
| Optimizador | AdamW |
| Hardware de entrenamiento | CPU |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32 para los 1.288.640 parametros; el cuello de botella no es la GPU sino la memoria del sistema y el almacenamiento de los ficheros de runtime.
- GPU recomendadas: no se requiere GPU; el entrenamiento semilla se ejecuto en CPU. Cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer, incluso en equipos sin GPU dedicada.
- Opciones de despliegue: CLI nativo `velveteen` (Python 3.12, Linux x86_64 o macOS Apple Silicon) y la aplicacion de escritorio v0.1.5-alpha. No es compatible con vLLM, llama.cpp, Ollama ni TGI, y `AutoModel` de Transformers no puede cargar el checkpoint directamente.
- Latencia y throughput: no disponibles. El autor advierte de que la inferencia distribuida depende de copias alcanzables de cada capa y de que las conexiones lentas pueden retrasar cada token.

## Comparativa con modelos similares

No disponible. El proyecto no es comparable con modelos de lenguaje de proposito general por su escala (1,29 M de parametros, contexto de 64 tokens, vocabulario de 320) y por su naturaleza de sistema distribuido. Como referencia de escala, los modelos decoder-only mas pequenos de uso comun en docencia (por ejemplo, variantes de GPT-2 small con 124 M de parametros y contexto de 1024 tokens) son dos ordenes de magnitud mayores en parametros y dieciseis veces mayores en contexto, pero no comparten el enfoque de sharding sobre Holochain.

## Limitaciones y advertencias

- Calidad de salida muy baja: el autor indica explicitamente que se esperen salidas incoherentes o repetitivas, incluido texto incompleto.
- Sin instruction tuning: no responde a instrucciones ni es apto para respuestas factuales.
- Contexto de 64 tokens: insuficiente para practicamente cualquier tarea real de generacion de texto.
- Vocabulario de 320 tokens a nivel de byte: la tokenizacion es muy ineficiente y limita la expresividad.
- Solo ingles declarado; no hay soporte multilingue.
- Riesgo de fuga de privacidad en modo online: los valores intermedios y los gradientes pueden revelar prompts o texto de entrenamiento, y los pares pueden conservar copias de las actualizaciones del modelo. El autor recomienda usar solo texto publico y el modo de chat local privado para contenido sensible.
- Dependencia de la red: la inferencia distribuida requiere copias alcanzables de todas las capas; si el primer equipo se desconecta, el aprendizaje solo continua con un lector activo, memoria suficiente y cobertura completa de capas.
- Compatibilidad limitada: el checkpoint no se carga con `AutoModel` de Transformers; requiere el loader nativo y mantener juntos los ocho ficheros de `seed-run/`.
- Licencia MIT para el codigo y el checkpoint, con el texto de entrenamiento original bajo CC0-1.0; no se identifican restricciones adicionales para uso comercial, pero el modelo no tiene utilidad comercial por su calidad.
- Version alpha (v0.1.5-alpha): la API, el formato de checkpoint y el protocolo de red pueden cambiar sin aviso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dioalma/velveteen-network
- Documentacion del proyecto (Linux): https://diogorafaelamadoalmeida.github.io/velveteen-network/
- Documentacion para Apple Silicon: https://diogorafaelamadoalmeida.github.io/velveteen-network/macos.html
- Release v0.1.5-alpha: https://github.com/DiogoRafaelAmadoAlmeida/velveteen-network/releases/tag/v0.1.5-alpha
- Codigo fuente en el commit 194df7c: https://github.com/DiogoRafaelAmadoAlmeida/velveteen-network/tree/194df7c90a82a61d34735ca9f5fc4dd7e33e15c7
- Texto de entrenamiento original (CC0-1.0): https://github.com/DiogoRafaelAmadoAlmeida/velveteen-network/blob/194df7c90a82a61d34735ca9f5fc4dd7e33e15c7/data/examples/seed.txt
- Archivo fuente empaquetado: https://huggingface.co/dioalma/velveteen-network/resolve/main/Velveteen-Network-v0.1.5-alpha-source.zip
- Carpeta del checkpoint semilla: https://huggingface.co/dioalma/velveteen-network/tree/main/seed-run
- Licencia: https://huggingface.co/dioalma/velveteen-network/blob/main/LICENSE
- Sumas de verificacion: https://huggingface.co/dioalma/velveteen-network/blob/main/SHA256SUMS
