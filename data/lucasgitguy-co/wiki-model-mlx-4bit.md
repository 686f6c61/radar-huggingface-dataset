# Lucasgitguy-co/wiki-model-MLX-4bit

## Resumen

wiki-model-MLX-4bit es una cuantizacion en 4 bits del modelo base wiki-model (Lucasgitguy-co/wiki-model), empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. El modelo lo publica el usuario Lucasgitguy-co y se ha generado con la herramienta `mlx_lm.convert` integrada en el flujo de trabajo lvw-calibrate. Se trata de un modelo de lenguajes de tipo transformer con 134.515.008 parametros totales (aproximadamente 135M), lo que lo situa en la categoria de modelos pequenos orientados a tareas acotadas y a entornos con recursos limitados.

La relevancia de esta publicacion es doble. Por un lado, ofrece una variante lista para ejecutar en macOS con el framework MLX, con un consumo de memoria medido de 0,085 GB en el smoke test, lo que permite desplegarlo en portatiles y equipos de sobremesa con Apple Silicon sin GPU dedicada. Por otro lado, la model card documenta de forma inusualmente detallada el impacto de la cuantizacion: incluye divergencia KL frente al modelo BF16, porcentaje de coincidencia del token mas probable y velocidad en un Apple M4 con 16 GB, lo que facilita una evaluacion realista de la perdida de calidad.

El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors cuantizado a 4 bits. No se especifican los idiomas soportados ni la longitud de contexto en la informacion disponible, aunque el uso de `rope_theta` con valor 100.000 en la configuracion (corregido en el repositorio el 8 de diciembre de 2026) sugiere una ventana de contexto relativamente amplia para su tamano. La ficha se limita a los datos publicados por el autor y no extrapola capacidades no documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama, segun los tags del repositorio) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base dispone de variantes MLX 8 bits, GGUF Q4_K_M y OpenVINO int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion MLX 4 bits) |

## Arquitectura y entrenamiento

La model card identifica el modelo como perteneciente a la familia llama segun los tags de Hugging Face, con un total de 134.515.008 parametros. No se detalla en la informacion disponible el numero de capas, dimensiones ocultas, cabezas de atencion ni el esquema exacto de atencion. La configuracion incluye un parametro `rope_theta` de 100.000, que la version MLX original omitia a nivel superior y que provocaba que mlx-lm aplicase 10.000 por defecto; esta discrepancia se corrigio en ambos repositorios MLX el 8 de diciembre de 2026 y los numeros publicados corresponden a los ficheros corregidos.

El proceso de cuantizacion se realizo con `mlx_lm.convert` dentro del flujo de trabajo lvw-calibrate. La model card menciona que el repositorio contiene directorios `calibration/` (conjunto de calibracion, conjunto de validacion, resultados y comandos para los cuantos GGUF dinamicos) y `training/` (explicacion del entrenamiento del modelo base y de como ajustarlo finamente). No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectonicas mas alla del uso estandar de RoPE.

## Capacidades

- Generacion de texto autoregresiva: el smoke test incluido en la model card demuestra la generacion de continuaciones coherentes a partir de un prompt corto ("The capital of France is").
- Razonamiento basico y respuesta a preguntas simples, condicionado por el reducido tamano del modelo (135M parametros).
- Ejecucion local en Apple Silicon mediante MLX, con aceleracion por GPU.
- Compatibilidad con el ecosistema mlx-lm para generacion, evaluacion y conversion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se enumeran idiomas soportados.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado rapido en macOS: un desarrollador puede descargar el modelo y ejecutar `mlx_lm.generate` en un Mac con Apple Silicon para validar prompts y flujos de generacion antes de invertir en modelos mayores. El consumo medido de 0,085 GB de memoria pico lo hace adecuado para este fin.
- Pruebas de cuantizacion y evaluacion de degradacion: el repositorio incluye metricas de divergencia KL y coincidencia de token superior frente al modelo BF16, lo que permite usar esta variante como referencia para estudiar el impacto del 4-bit en modelos pequenos.
- Educacion e investigacion sobre formatos MLX: sirve como ejemplo practico de conversion con `mlx_lm.convert` y de correccion de configuraciones (el caso de `rope_theta`), util para quien aprenda a publicar cuantizaciones.
- Generacion de texto de baja latencia en entornos con recursos limitados: con 329,8 tokens por segundo en un M4 de 16 GB, puede alimentar tareas de autocompletado o generacion de borradores donde la calidad no sea critica.
- Integracion en pipelines de CI/CD para pruebas de humo: el bajo consumo de memoria permite ejecutar verificaciones de inferencia en runners macOS sin GPU dedicada.
- Evaluacion comparativa de backends: junto con las variantes OpenVINO int8 y GGUF del mismo modelo base, permite comparar rendimiento y fidelidad entre MLX, OpenVINO y llama.cpp en el mismo texto de validacion.
- Filtrado o clasificacion de texto simple en local: para tareas de etiquetado o generacion de respuestas cortas en dispositivos Apple, siempre que se acepte la perdida de fidelidad documentada.

## Benchmarks y rendimiento

Los datos publicados en la model card miden la divergencia KL frente al modelo BF16 (commit `e3419ae`, ejecutado en PyTorch) sobre el texto de validacion de `calibration/heldout.txt`, con 32 fragmentos de 512 tokens y puntuando la segunda mitad de cada uno (8.160 tokens). La velocidad se mide con 128 tokens nuevos, decodificacion greedy, en un Apple M4 con 16 GB (MLX en GPU, OpenVINO en CPU).

| Variante | KLD media | Percentil 99 | Mismo token superior | tok/s |
|---|---:|---:|---:|---:|
| MLX 8 bits | 0,0041 | 0,021 | 96,6% | 302,6 |
| MLX 4 bits (este repositorio) | 0,4040 | 1,754 | 67,7% | 329,8 |
| OpenVINO int8 (CPU) | 0,0060 | 0,033 | 95,3% | 118,1 |

Para contexto, la model card cita la tabla GGUF medida sobre el mismo texto con llama.cpp: Q4_K_M 0,0509 en modo plano y 0,0154 en modo dinamico. El autor senala explicitamente que el fichero de 4 bits pierde mucha fidelidad en un modelo de este tamano (135M parametros). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,085 GB de memoria pico en el smoke test con MLX en Apple Silicon; el repositorio ocupa 0,1 GB, por lo que la huella completa es inferior a 1 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No se documenta soporte para GPU NVIDIA o AMD en esta variante.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; el benchmark se ejecuto en un M4 con 16 GB de memoria unificada.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), y el ecosistema MLX en general. Para otras plataformas existen variantes del mismo modelo base en GGUF (llama.cpp) y OpenVINO int8.
- Latencia y throughput: 329,8 tokens por segundo en generacion con 128 tokens nuevos y decodificacion greedy en un Apple M4 de 16 GB; 510,490 tokens por segundo en el smoke test de 8 tokens. El prompt se proceso a 8,385 tokens por segundo en ese mismo smoke test.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wiki-model-MLX-4bit (este) | 134.515.008 | no disponible | 0,4040 | Apache 2.0 | Hugging Face, formato MLX |
| wiki-model MLX 8 bits | 134.515.008 | no disponible | 0,0041 | Apache 2.0 | Hugging Face, formato MLX |
| wiki-model OpenVINO int8 | 134.515.008 | no disponible | 0,0060 | Apache 2.0 | Hugging Face, formato OpenVINO |
| wiki-model GGUF Q4_K_M | 134.515.008 | no disponible | 0,0509 (plano) / 0,0154 (dinamico) | Apache 2.0 | Hugging Face, formato GGUF |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card, ya que no se proporcionan datos de modelos alternativos de otros autores. No disponible la comparacion con modelos de la misma categoria de otros desarrolladores.

## Limitaciones y advertencias

- Perdida de fidelidad significativa por la cuantizacion: la KLD media de 0,4040 y el 67,7% de coincidencia del token superior frente al BF16 indican una degradacion considerable, reconocida por el propio autor para un modelo de 135M parametros.
- Riesgo elevado de alucinacion: el tamano reducido del modelo y la cuantizacion agresiva incrementan la probabilidad de respuestas incorrectas o incoherentes, especialmente en tareas de razonamiento o conocimiento factual.
- Sesgos conocidos: no disponible; la model card no documenta evaluaciones de sesgo.
- Limitaciones de contexto e idioma: no se especifican la ventana de contexto ni los idiomas soportados, por lo que no se puede garantizar un comportamiento adecuado fuera del ingles observado en el smoke test.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de las herramientas de conversion (lvw-calibrate) antes de un despliegue en produccion.
- Caveat de configuracion: la version original tenia un `rope_theta` incorrecto que provocaba deriva en las respuestas (KLD 0,109 incluso en 8 bits); los ficheros corregidos son los del 8 de diciembre de 2026, por lo que conviene usar esa revision o posterior.
- Idoneidad para produccion: limitada a tareas de baja exigencia; para casos con requisitos de calidad, se recomienda la variante MLX 8 bits o el modelo BF16 original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/wiki-model-MLX-4bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/wiki-model
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/wiki-model-GGUF
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de evaluacion lm_kld.py: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
