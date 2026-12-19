# Jiunsong/SuperMuse-Glimmer-1.5

## Resumen

SuperMuse-Glimmer-1.5 es un checkpoint post-entrenado de tipo multimodal (image-text-to-text) desarrollado por Jiunsong a partir del modelo base Meta Muse Glimmer 1.5 30B. El modelo conserva la arquitectura del padre (torre de visión, proyector y decodificador de texto de 29.776.626.688 parámetros totales) y añade un proceso de ajuste supervisado (SFT) con LoRA de rango 16 y un ajuste posterior mediante aprendizaje por refuerzo con política de gradiente relativo a grupos (GRPO). El entrenamiento se realizó íntegramente en una única NVIDIA DGX Spark.

El objetivo declarado es mejorar la resolución de problemas generales en inglés, la generación de código Python, las transformaciones de datos y el uso de herramientas, sin necesidad de cargar adaptadores LoRA en tiempo de inferencia. El autor describe el checkpoint como experimental y no como una mejora general demostrada: en la comparativa de desarrollo el compuesto mejora, pero en pruebas de generación real el modelo padre obtuvo 145/159 aciertos frente a 143/159 del BF16 ajustado, ambos fallos por respuestas truncadas.

Es relevante ahora porque muestra un flujo completo de post-entrenamiento (SFT + RL) sobre un modelo multimodal de 30B ejecutado en hardware de escritorio de gama alta (DGX Spark), con artefactos verificables (manifiesto SHA-256, comparación tensor a tensor con el padre y builds GGUF cuantizados). La licencia Apache 2.0 y la disponibilidad de cuantizaciones GGUF facilitan su evaluación y despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión + proyector + decodificador de texto); arquitectura heredada de Meta Muse Glimmer 1.5 30B |
| Parametros totales | 29.776.626.688 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), GGUF (Q8_0, Q4_K_M y otras builds publicadas en el repo GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del padre: un decodificador de texto tipo transformer, una torre de visión y un proyector que alinea las representaciones visuales con el espacio del decodificador. El checkpoint BF16 incluye los 12 shards con lenguaje, torre de visión y proyector; el tokenizador, la configuración de generación y la plantilla de chat se conservan del modelo base. Es necesario un motor de inferencia que soporte la codificación de posición de visión de Glimmer 1.5.

El post-entrenamiento consta de dos fases. La fase SFT ejecutó 147 pasos de AdamW sobre 1.260 prompts distintos, con LoRA de rango 16 (alpha 32) aplicado a las proyecciones Q, V, O y MLP up/down de las capas de texto 44 a 51; embeddings, cabeza de salida, normas y pila de visión permanecieron congelados. La tasa de aprendizaje máxima fue 0,00006 con warmup de diez pasos y decaimiento coseno. Los datos incluyeron 256 soluciones de entrenamiento de GSM8K, 87 ejemplos de MBPP saneado con pruebas de referencia, 419 ejemplos de BIG-bench en diez tareas y 498 ejemplos procedimentales de instrucciones, salida de código, herramientas y datos. La fase RL partió del checkpoint SFT y usó gradiente de política relativo a grupos: seis continuaciones cortas por prompt a temperatura 1,22, con un límite de generación de ocho tokens, sobre 480 prompts de razonamiento numérico, trazado de código, lógica y operaciones de tabla. Se realizaron 40 actualizaciones; el checkpoint publicado corresponde a las primeras 20 actualizaciones (240 prompts, 1.440 respuestas muestreadas, 181 grupos informativos). El total de parámetros entrenables fue 10.452.992 y, tras el merge, cambiaron 40 de los 1.436 tensores del padre, todos en el decodificador de texto.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de razonamiento heredado del padre y ajustes por defecto sin cambios.
- Generación y ejecución de código Python, con ejemplos de MBPP y tareas de trazado de código en el conjunto de entrenamiento.
- Transformaciones de datos y operaciones sobre tablas.
- Razonamiento numérico y resolución de problemas cortos (GSM8K, problemas numéricos de BIG-bench).
- Salida estructurada en JSON y marcado de herramientas (tool markup), reforzado durante el SFT y el RL.
- Uso de herramientas y function calling básico, orientado a respuestas cortas y exactas.
- Capacidad multimodal image-text-to-text: entrada de imágenes mediante torre de visión y proyector.
- Soporte multilingüe limitado al inglés; no se declaran otros idiomas.
- No se declara soporte de audio ni de vídeo.

## Casos de uso

- Evaluación de post-entrenamiento sobre modelos multimodales: el checkpoint sirve como referencia reproducible de un pipeline SFT + RL con LoRA congelando la torre de visión, útil para investigar qué capas del decodificador conviene ajustar en modelos de 30B.
- Generación de código Python asistida: el modelo puede producir soluciones a problemas de programación y trazar la ejecución de fragmentos, aprovechando los 87 ejemplos de MBPP y los 498 ejemplos procedimentales de código.
- Respuestas estructuradas en JSON: el ajuste refuerza la coincidencia de secuencias de tokens de referencia en JSON (28/28 en desarrollo frente a 6/28 del padre), lo que lo hace adecuado para extracción de campos y salidas parseables en pipelines.
- Llamadas a herramientas con marcado: el modelo aprende el formato de marcado de herramientas (8/8 en desarrollo frente a 0/8 del padre), útil para prototipos de agentes que emiten cabeceras de destinatario y llamadas a funciones.
- Operaciones de tabla y transformación de datos: el RL incluyó 480 prompts de operaciones de tabla y lógica, por lo que el modelo puede abordar tareas de agregación, filtrado y cálculo sobre datos tabulares en inglés.
- Despliegue local en hardware de escritorio: al publicarse builds GGUF (Q8_0, Q4_K_M) y haberse entrenado en una DGX Spark, es adecuado para pruebas en estaciones de trabajo con GPU consumer de gama alta o con llama.cpp.
- Razonamiento numérico de respuesta corta: los problemas numéricos con respuesta de dos enteros fueron el foco del RL, por lo que encaja en tareas de cálculo exacto con salida breve.

## Benchmarks y rendimiento

La model card publica una comparativa de desarrollo (244 prompts) con el modelo base y los checkpoints intermedios:

| Candidato | MMLU /64 | ARC-C /48 | Problemas cortos /96 | JSON /28 | Tool markup /8 | Compuesto |
|---|---:|---:|---:|---:|---:|---:|
| base | 55 | 48 | 34 | 6 | 0 | 0,72416 |
| half | 54 | 48 | 32 | 28 | 6 | 0,74891 |
| sft | 54 | 48 | 37 | 28 | 8 | 0,76505 |
| rl1 | 54 | 48 | 38 | 28 | 8 | 0,76838 |
| rl2 | 54 | 48 | 37 | 28 | 8 | 0,76536 |
| route8 | 54 | 48 | 37 | 28 | 8 | 0,76527 |
| route17 | 54 | 48 | 36 | 28 | 8 | 0,76204 |

El compuesto de desarrollo pondera MMLU (32 %), ARC (23 %), problemas cortos (30 %) y la media de exp(-NLL medio de respuesta) para JSON y herramientas (15 %). Las columnas JSON y herramientas exigen coincidencia de secuencia de tokens con la referencia, no equivalencia semántica.

Además, el autor reporta: prueba de elección restringida con empate a 285/320 frente al padre; en generación real con los límites indicados, el padre pasó 145/159 y el BF16 ajustado 143/159, ambos fallos por respuestas truncadas; en el conjunto compartido más pequeño, las cuatro builds pasaron los mismos 33/35 ítems.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 60 GB en BF16 para los 29,78B parámetros (sin contar caché KV ni activaciones); aproximadamente 30 GB en Q8_0 y 18-20 GB en Q4_K_M.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16; para cuantizaciones Q8_0/Q4_K_M, RTX 4090 (24 GB) o RTX 5090 son suficientes, con posible offload parcial en Q8_0.
- Cabe en GPU consumer: sí en Q4_K_M (18-20 GB) en RTX 4090/5090; Q8_0 requiere 30 GB, por lo que en 24 GB habría que dividir capas o usar offload.
- Opciones de despliegue: llama.cpp (soportado explícitamente para el proyector GGUF y los tests de imagen), Ollama, vLLM y TGI siempre que el motor soporte la codificación de posición de visión de Glimmer 1.5; Transformers 5.27.1 con PyTorch 2.14.0+cu132 fue el entorno de verificación estructural.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SuperMuse-Glimmer-1.5 | 29,78B | no disponible | Apache 2.0 | Hugging Face (BF16 y GGUF) | Post-entrenamiento experimental sobre Muse Glimmer 1.5 30B |
| Meta Muse Glimmer 1.5 30B (padre) | ~30B | no disponible | no disponible en la información | Hugging Face | Modelo base; mejor en generación real (145/159 frente a 143/159) |
| Alternativas multimodales de ~30B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Checkpoint experimental: el propio autor indica que no es una mejora general demostrada; el compuesto de desarrollo mejora, pero la prueba de elección restringida empata con el padre y la generación real empeora ligeramente (143/159 frente a 145/159).
- Los fallos en generación real se debieron a respuestas truncadas, lo que sugiere sensibilidad al límite de tokens de salida.
- El RL se entrenó con un límite de generación de ocho tokens y no entrena trazas de razonamiento largas; el rendimiento en cadenas de razonamiento extensas no está validado.
- Solo inglés: no hay soporte declarado para otros idiomas.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- La evaluación JSON y de herramientas mide coincidencia exacta de tokens con la referencia, no equivalencia semántica; los números pueden sobreestimar la utilidad real.
- El conjunto de evaluación comparte plantillas y operaciones similares entre splits; solo se comprobaron duplicados exactos (2.476 cadenas únicas normalizadas).
- Requiere un motor de inferencia compatible con la codificación de posición de visión de Glimmer 1.5; motores sin ese soporte pueden fallar en entradas de imagen.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado.
- El primer candidato de RL generó cabeceras de destinatario inválidas en tres pruebas de imagen y no se publicó como build final; conviene validar el enrutamiento de respuestas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5
- Builds GGUF: https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Notas de compatibilidad del padre: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa/GETTING_STARTED.md
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset BIG-bench: https://huggingface.co/datasets/tasksource/bigbench
