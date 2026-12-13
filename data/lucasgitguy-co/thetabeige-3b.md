# Lucasgitguy-co/ThetaBeige-3B

## Resumen

ThetaBeige-3B es un experimento independiente de ajuste fino sobre el modelo Nanbeige4.3-3B, orientado a generar respuestas estructuradas (JSON, CSV) en Apple Silicon. Lo desarrolla Lucasgitguy-co y combina dos piezas: el modelo de lenguaje Nanbeige4.3-3B como base y Theta-3B, un autoencoder de pesos que reconstruye los vectores de normalización (RMSNorm) del modelo y proporciona una dirección adicional para ajustar cada capa. La inferencia se realiza con un único modelo MLX, sin red auxiliar en tiempo de ejecución.

El modelo tiene 4.169.800.704 parámetros totales (unos 3.150 millones no correspondientes a embeddings) y utiliza la receta de cuantización mixta 4/6 bits de MLX con tamaño de grupo 64, ocupando 2,56 GB en disco. Está pensado para ejecutarse localmente en hardware Apple Silicon, con un enfoque explícito en tareas de formato estructurado y seguimiento de instrucciones acotadas, no en razonamiento general.

Su relevancia es doble: por un lado, demuestra un flujo de entrenamiento reproducible en un Apple M4 con 16 GB de memoria unificada; por otro, publica una comparación honesta frente a un control sin Theta que no muestra una ventaja clara del enfoque de autoencoder de pesos. Es, por tanto, más una pieza de investigación reproducible que un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Nanbeige4.3-3B, 22 bloques aplicados dos veces con pesos compartidos) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX mixta 4/6 bits, tamano de grupo 64 |
| Idiomas soportados | en, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4 shards |
| Tamano en disco | 2,56 GB (2,6 GB de repo) |
| Modelo base | Nanbeige/Nanbeige4.3-3B |
| Libreria | mlx-lm 0.32.2, transformers 5.27.1 |

## Arquitectura y entrenamiento

La base es Nanbeige4.3-3B, un transformer con 22 bloques aplicados dos veces mediante pesos compartidos, lo que da unos 3.150 millones de parametros no de embeddings y 4.169.800.704 en total. Sobre esa base, ThetaBeige incorpora Theta-3B, un autoencoder de pesos que procesa los 45 vectores RMSNorm originales en una ventana con padding usando los embeddings de capa correspondientes de su propio checkpoint. Para cada vector se calcula la diferencia entre la reconstruccion de Theta y el original, se divide por la RMS de esa diferencia y se recorta a ±4. Durante el entrenamiento, un escalar aprendido por vector pondera esa direccion junto con un offset por canal tambien aprendido; la suma se escala por la RMS del vector original y se anade a este. Las actualizaciones se pliegan en las escalas BF16 guardadas, de modo que en inferencia no hay una segunda red que cargar.

El entrenamiento se ejecuto localmente en un Apple M4 con 16 GB de memoria unificada. Solo se optimizaron 138.240 offsets y 45 coeficientes escalares. La comparacion de control uso unicamente offsets, con el mismo orden determinista de ejemplos, Adam con decaimiento coseno de 0,0007 a 0,0001, lotes de tres y una pasada de 78 pasos. La perdida cubre solo la respuesta y el token de fin, y los checkpoints se compararon cada 26 pasos mediante perdida de validacion. No se aplico RLHF ni DPO; el ajuste es supervisado sobre un generador sintetico de prompts.

## Capacidades

- Generacion de texto conversacional en ingles, neerlandes y chino.
- Generacion de salida estructurada: extraccion de JSON, formateo CSV, decisiones de inventario y deteccion de precios ausentes.
- Aritmetica basica y ordenacion dentro de tareas de formato acotadas.
- Seguimiento de instrucciones de formato estricto (por ejemplo, "devuelve solo JSON con las claves city y count").
- Plantilla de chat con soporte de modo thinking desactivable mediante `enable_thinking=False`.
- Inferencia en Apple Silicon mediante MLX con un unico modelo cargado.
- No se han evaluado razonamiento general, contexto largo ni uso de herramientas (tool calling); no hay evidencia publicada de soporte de agentes o function calling.

## Casos de uso

- Extraccion de campos estructurados en local: el modelo convierte frases en JSON con claves fijas, adecuado para prototipos en un Mac con Apple Silicon donde no se quiere enviar datos a la nube.
- Formateo de datos tabulares: genera CSV a partir de descripciones textuales, util para pipelines ligeros de conversion de inventarios o listados.
- Clasificacion y decision de inventario: responde a preguntas del tipo "cuantos articulos faltan" con salida parseable, integrable en scripts de validacion.
- Preprocesado en neerlandes: al cubrir nl junto con en y zh, sirve para normalizar entradas multilingues en herramientas internas de paises bajos.
- Prototipado de asistentes con salida estricta: la plantilla de chat y el modo sin thinking permiten respuestas cortas y deterministas para demos de UI.
- Reproduccion de investigacion en weights-space learning: el repositorio de GitHub incluye las escalas de control para comparar en memoria el efecto de Theta frente a un ajuste de normalizacion convencional.
- Evaluacion de tecnicas de cuantizacion mixta 4/6 bits en MLX: sirve como banco de pruebas de recetas de cuantizacion en hardware de consumo.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a un generador sintetico con 234 prompts de entrenamiento, 36 de validacion y 54 de test en ingles, neerlandes y chino. La coincidencia exacta exige que el token superior en cada posicion de la respuesta de referencia coincida bajo teacher forcing, incluyendo espacios y token de fin; la perdida es la log-verosimilitud negativa media por token en nats.

| Modelo | Validacion exacta | Test exacto | Perdida test | Comprobaciones de generacion separadas |
|---|---:|---:|---:|---:|
| Nanbeige cuantizado | 4/36 | 5/54 | 2,0364 | 5/9 |
| Mismo entrenamiento sin Theta | 32/36 | 51/54 | 0,0148 | 8/9 |
| **ThetaBeige-3B** | **33/36** | **47/54** | **0,0280** | **8/9** |

Las comprobaciones separadas usan generacion greedy real con thinking desactivado y un limite de 48 tokens sobre nueve prompts escritos a mano. Ambos modelos entrenados devolvieron `{"Noor":8}` donde una peticion en neerlandes requeria `{"naam":"Noor","aantal":8}`. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en Apple Silicon con MLX; el propio autor entrenó en un Apple M4 con 16 GB de memoria unificada.
- Pesos en disco: 2,56 GB en cuantizacion mixta 4/6 bits; se debe reservar memoria adicional para la inferencia.
- No hay soporte documentado para CUDA, vLLM, llama.cpp, Ollama ni TGI; la libreria declarada es mlx-lm 0.32.2.
- Entorno recomendado: Python 3.12 con `mlx-lm==0.32.2`, `transformers==5.27.1`, `sentencepiece` y `protobuf`.
- Descarga offline mediante el release v1.0 de GitHub, con verificacion `shasum -a 256 -c SHA256SUMS`; los cuatro shards son obligatorios y el ultimo contiene las escalas de normalizacion entrenadas.
- Latencia y throughput estimados: no disponibles.
- Para reproducir el entrenamiento se necesitan unos 30 GB de espacio de trabajo entre checkpoints intermedios y finales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThetaBeige-3B | 4.169.800.704 | no disponible | Ajuste de RMSNorm guiado por autoencoder de pesos (MLX) | apache-2.0 | Hugging Face y GitHub |
| Nanbeige4.3-3B (base) | 4.169.800.704 | no disponible | Transformer con pesos compartidos | no disponible en la informacion | Hugging Face |
| Mismo entrenamiento sin Theta (control) | 4.169.800.704 | no disponible | Ajuste de offsets de normalizacion sin Theta | no disponible | GitHub del proyecto |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor concluye que el experimento no aporta evidencia clara de una ventaja de Theta sobre el ajuste convencional de normalizacion; el control obtuvo cuatro coincidencias exactas mas en test.
- Los benchmarks son sinteticos y acotados: miden formato e instrucciones, no razonamiento general, contexto largo ni uso de herramientas.
- Riesgo de formato incorrecto: ambos modelos entrenados fallaron en un esquema JSON en neerlandes, devolviendo claves en otro idioma.
- La base anadia a menudo vallas Markdown a las respuestas JSON, lo que penaliza la puntuacion exacta.
- No hay datos publicados sobre sesgos; el entrenamiento es supervisado sobre datos sinteticos, con el riesgo de sobreajuste a plantillas.
- Cobertura linguistica limitada a ingles, neerlandes y chino; no se declara castellano.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Nanbeige4.3-3B antes de desplegar.
- Dependencia estricta de MLX y Apple Silicon; no hay ruta documentada para GPU NVIDIA u otros aceleradores.
- Validar siempre el esquema y los valores de las respuestas antes de usarlas en automatizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/ThetaBeige-3B
- Modelo base Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Theta-3B (autoencoder de pesos): https://huggingface.co/weightspacelabs/theta-3B
- Codigo en GitHub: https://github.com/Gitguy268/ThetaBeige-3B
- Releases y descarga offline: https://github.com/Gitguy268/ThetaBeige-3B/releases/tag/v1.0
