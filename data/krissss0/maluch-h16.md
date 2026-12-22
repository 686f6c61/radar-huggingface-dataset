# krissss0/Maluch-H16

## Resumen

Maluch H16 es un checkpoint experimental de generacion de texto de 75,35 MiB desarrollado por Krzysztof Gwóźdź (usuario krissss0), derivado del modelo Qwen3-0.6B-Base mediante destilacion y entrenamiento continuado con pesos ternarios. El proyecto investiga si un modelo de lenguaje puede seguir aprendiendo en una placa NVIDIA Jetson Orin Nano de 8 GB de memoria compartida y si es posible ampliar selectivamente solo las partes que necesitan mas capacidad. La arquitectura sustituye las proyecciones estandar por una factorizacion estructurada 16 x 16 con coeficientes ternarios (-1, 0, +1) y escalas aprendidas en punto flotante, lo que reduce el peso del fichero a 79.014.248 bytes para 277.125.120 parametros almacenados.

El modelo esta orientado a polaco (principalmente) e ingles, cuenta con un vocabulario compartido de 65.536 tokens y 28 bloques transformer de anchura oculta 1.024. La relevancia actual reside en su enfoque de compresion extrema para edge AI: pesos ternarios empaquetados en un formato propietario H16N, motores de inferencia nativos en C para CPU (ARM NEON) y CUDA, y un mecanismo de crecimiento selectivo de caminos por proyeccion. Se distribuye bajo licencia MITNC-1.0 y esta explicitamente marcado como checkpoint de investigacion inacabado, no apto para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con proyecciones factorizadas 16 x 16 y pesos ternarios |
| Parametros totales | 277.125.120 almacenados (274.530.304 coeficientes ternarios + 2.594.816 escalas y normalizacion en punto flotante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (presupuesto total por defecto en el wrapper C) |
| Tipos de cuantizacion | Ternaria nativa (-1, 0, +1) con escalas aprendidas en punto flotante; no soporta GGUF ni cuantizaciones estandar |
| Idiomas soportados | Polaco (principal) e ingles |
| Licencia | MITNC-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | H16N propietario empaquetado (model/maluch.h16n); tokenizer nativo H16T (model/tokenizer.h16t) |

Datos adicionales de arquitectura: 28 bloques transformer, anchura oculta 1.024, 16 cabezas de query, 8 cabezas KV, tamano de cabeza 128, vocabulario compartido de 65.536 tokens. De las 196 proyecciones, 138 tienen 16 caminos, 30 tienen 24 y 28 tienen 32.

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3-0.6B-Base y reemplaza las siete proyecciones de atencion y feed-forward de cada bloque por una factorizacion estructurada 16 x 16. Cada proyeccion se representa como un indice de caracteristicas dentro de un tile escrito con dos digitos hexadecimales; un camino puede desplazarse por la fila, bajar por la columna y saltar entre tiles, procesandose todas las posiciones simultaneamente. Cada proyeccion suma caminos con escalas aprendidas, usando factores en {-1, 0, +1}. El entrenador puede anadir caminos con un factor final cero, de modo que su contribucion inicial es nula, lo que habilita el crecimiento selectivo de capacidad por proyeccion. El beneficio de este crecimiento selectivo aun requiere una comparacion controlada segun el autor.

El proceso de conversion desde el profesor Qwen3, la reconstruccion por bloques y la destilacion se realizaron en computo A100 alquilado. El vocabulario se redujo y se entreno con coeficientes ternarios. El entrenamiento continuado se ejecuto en una Jetson Orin Nano de 8 GB de memoria compartida, acumulando 100.999.168 tokens en esa ultima fase (el contador solo cubre esta etapa). La mezcla local incluye texto en polaco e ingles, dialogo, aritmetica generada, ejercicios de palabras e historias, logica y material Lean. El repositorio publica el codigo de entrenamiento y bancos de pruebas fijos, pero omite los corpus completos, los estados intermedios del profesor y el estado del optimizador; los pesos empaquetados no permiten reanudar la trayectoria original del optimizador.

## Capacidades

- Generacion de texto autoregresiva en polaco e ingles con decodificacion greedy por defecto.
- Aritmetica basica entrenada por plantillas: sumas y multiplicaciones con resultados correctos en la mayoria de los casos del banco de desarrollo (49/50 en suma, 49/50 en multiplicacion).
- Resolucion de puzzles emparejados y tareas de palabras dentro de los bancos de prueba del proyecto.
- Razonamiento de un solo turno: cada pregunta abre un contexto nuevo en el wrapper incluido.
- Inferencia nativa en CPU (Linux little-endian de 64 bits con ARM NEON) y en NVIDIA CUDA (objetivo por defecto sm_87, Jetson Orin Nano).
- No dispone de tool calling, function calling, soporte de agentes, vision, audio ni modo de razonamiento extendido.
- No es compatible con AutoModelForCausalLM.from_pretrained ni con runtimes GGUF estandar; requiere el driver C incluido.

## Casos de uso

- Investigacion sobre compresion ternaria: el checkpoint permite estudiar el impacto de pesos en {-1, 0, +1} con escalas en punto flotante sobre un modelo de 0,6B, comparando la calidad frente al profesor Qwen3-0.6B-Base en tareas controladas.
- Estudio de factorizacion estructurada 16 x 16: los 196 manifiestos de proyeccion con 16, 24 o 32 caminos permiten analizar como la asignacion de caminos afecta a la capacidad efectiva de cada capa.
- Experimentos de crecimiento selectivo: el entrenador puede anadir caminos con factor final cero, lo que sirve para investigar tecnicas de expansion de capacidad sin reinicializar el modelo.
- Edge AI en Jetson Orin Nano: el modelo cabe holgadamente en 8 GB de memoria compartida y se ejecuta con los motores nativos C y CUDA incluidos, util para validar pipelines de inferencia en dispositivos embebidos.
- Banco de pruebas de aritmetica elemental en polaco: con 49/50 en suma y multiplicacion, es util como referencia de evaluacion de modelos pequenos en tareas aritmeticas con plantillas.
- Analisis de tokenizer reducido: el tokenizer H16T de 1.321.050 bytes y el JSON incluido para analisis permiten estudiar el efecto de reducir el vocabulario a 65.536 tokens en modelos multilingues pequenos.
- Docencia y prototipado de formatos empaquetados: el formato H16N y el codigo de verificacion en Python 3.10+ sirven como ejemplo practico de diseno de formatos de pesos personalizados.

## Benchmarks y rendimiento

Resultados publicados en la suite de desarrollo del proyecto (pruebas pequenas y especificas del proyecto, no comparables con benchmarks estandar):

| Suite de desarrollo | Puntuacion | Interpretacion |
|---|---:|---|
| Suma | 49/50 | Aritmetica valida y respuesta final correcta |
| Multiplicacion | 49/50 | 20/21 en el subconjunto sin coincidencia en el escaneo de solapamiento |
| Puzzles emparejados | 38/60 | Ambas respuestas finales correctas; 95/120 individualmente |
| Tareas de palabras | 103/150 | 100/150 con la regla estricta de palabra unica |
| Examen general | 26/100 | Controles de aceptacion estrictos v3.2; 0/10 en conocimiento |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que el escaneo de solapamiento no puede descartar memorizacion. Como dato de rendimiento, existe un resultado historico de 151 tok/s procedente de una conversion H16 anterior de Qwen3-0.6B; el throughput CUDA de este checkpoint exacto aun no se ha medido. Los motores CPU y CUDA compilaron en la Jetson y las pruebas de humo en CPU pasaron.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 75,35 MiB para los pesos en formato H16N, mas el overhead del tokenizer y del contexto (presupuesto por defecto de 1.024 tokens); el consumo total es muy bajo y cabe en cualquier GPU consumer.
- GPU recomendadas: NVIDIA Jetson Orin Nano (objetivo por defecto, sm_87) para el motor CUDA; cualquier GPU NVIDIA con soporte CUDA puede compilarse cambiando el target. En CPU funciona en Linux little-endian de 64 bits con ARM NEON.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer NVIDIA; tambien en CPU sin GPU.
- Opciones de despliegue: exclusivamente el driver C incluido (bash maluch, bash maluch --cuda) con los ficheros model/maluch.h16n y model/tokenizer.h16t. No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput estimados: 151 tok/s historico en una conversion H16 anterior de Qwen3-0.6B; no medido para este checkpoint exacto. El wrapper usa por defecto decodificacion greedy, dos hilos de CPU y 96 tokens generados con presupuesto total de contexto de 1.024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maluch H16 | 277M almacenados (ternarios) | 1.024 tokens | H16N propietario | MITNC-1.0 | Hugging Face (repo de 0,1 GB) |
| Qwen3-0.6B-Base | 0,6B | 32.768 tokens (segun Qwen3) | safetensors | Apache 2.0 | Hugging Face |
| BitNet b1.58 (referencia) | Variable | No disponible | No disponible | No disponible | No disponible |

Frente a Qwen3-0.6B-Base, su modelo profesor, Maluch H16 reduce el peso a 75,35 MiB mediante pesos ternarios y factorizacion estructurada, a costa de un contexto mucho menor (1.024 tokens), perdida de capacidades de conocimiento (0/10 en el examen general) y un formato propietario no integrable en ecosistemas estandar. La comparacion con BitNet b1.58 no puede detallarse porque no se dispone de datos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion inacabado: el autor lo declara explicitamente inadecuado para consejos fiables, decisiones de alto riesgo o despliegue sin supervision.
- Alucinacion frecuente: el modelo a menudo inventa hechos, repite texto o da respuestas inconsistentes; en el examen general obtiene 0/10 en conocimiento.
- Errores aritmeticos y de razonamiento: preguntado en polaco por el numero de patas de un perro, respondio 10; los pasos intermedios escritos pueden ser incorrectos aunque la respuesta final sea correcta.
- Sesgos de los datos: la mezcla local incluye plantillas recurrentes y datos de terceros que pueden portar sesgos.
- Limitacion de contexto: 1.024 tokens en el wrapper por defecto, muy inferior al contexto de Qwen3-0.6B-Base; cada pregunta abre un contexto nuevo.
- Restricciones de licencia: MITNC-1.0, etiquetada como "other" en Hugging Face; el texto completo esta en el fichero LICENSE del repositorio y debe revisarse antes de cualquier uso comercial.
- Reproducibilidad limitada: los corpus completos, los estados intermedios del profesor y el estado del optimizador no se publican; los pesos empaquetados no permiten reanudar la trayectoria original del optimizador.
- Incompatibilidad de formato: H16N no se carga con AutoModelForCausalLM.from_pretrained ni con runtimes GGUF; requiere el driver C incluido y Linux little-endian de 64 bits con Bash, Make y GCC.
- Evaluacion limitada: los bancos de prueba son pequenos y especificos del proyecto, y el escaneo de solapamiento no puede descartar memorizacion.
- Throughput CUDA de este checkpoint sin medir; solo existe el dato historico de 151 tok/s de una conversion anterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krissss0/Maluch-H16
- Repositorio GitHub: https://github.com/krisss0mecom/Maluch-H16
- Binarios para Jetson (v0.1.0): https://github.com/krisss0mecom/Maluch-H16/releases/tag/v0.1.0
- Documentacion de arquitectura: https://huggingface.co/krissss0/Maluch-H16/blob/main/docs/architecture.md
- Documentacion de evaluacion: https://huggingface.co/krissss0/Maluch-H16/blob/main/docs/evaluation.md
- Documentacion de entrenamiento: https://huggingface.co/krissss0/Maluch-H16/blob/main/docs/training.md
- Guia de inferencia: https://huggingface.co/krissss0/Maluch-H16/blob/main/docs/inference.md
- Manifiesto de arquitectura: https://huggingface.co/krissss0/Maluch-H16/blob/main/model/architecture.json
- Licencia: https://huggingface.co/krissss0/Maluch-H16/blob/main/LICENSE
- Modelo base Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
