# eigensmith/Qwen3-8B-Base-AWQ-3bit-wikitext-calib

## Resumen

Qwen3-8B-Base-AWQ-3bit-wikitext-calib es una cuantizacion AWQ de 3 bits del modelo base Qwen/Qwen3-8B-Base, publicada por el usuario eigensmith en Hugging Face. La cuantizacion se realizo con GPTQModel 7.15.0, con group size 128, cuantizacion asimetrica y cabeza de salida tambien cuantizada. El texto de calibracion empleado fue WikiText (128 muestras de 2048 tokens) con semilla 0.

El resultado es un checkpoint de 4,22 GB (calculado a partir de los recuentos de bits) que reduce de forma notable la huella de memoria del modelo original de 8 mil millones de parametros, pensado para facilitar su despliegue en GPUs con VRAM limitada. La licencia es Apache 2.0, heredada del modelo base, y el unico idioma declarado es el ingles.

Se trata de una publicacion reciente (30 de diciembre de 2026), sin descargas ni likes, acompanada de una evaluacion con lm_eval 0.4.13 sobre GSM8K, ARC y PIQA, y de una medicion de perplejidad en WikiText-2. El autor documenta explicitamente la variabilidad de las metricas entre semillas, un dato relevante para interpretar los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B-Base); cuantizacion AWQ |
| Parametros totales | No disponible (el alcance del recuento no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | AWQ de 3 bits, asimetrica, group size 128, cabeza de salida cuantizada; calibracion WikiText (128 muestras de 2048 tokens, semilla 0) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,22 GB) |

## Arquitectura y entrenamiento

El modelo es una version cuantizada del checkpoint Qwen/Qwen3-8B-Base, un transformer decoder-only de 8 mil millones de parametros. Los pesos fueron comprimidos mediante AWQ (Activation-aware Weight Quantization) con GPTQModel 7.15.0, a 3 bits por peso, con group size de 128, cuantizacion asimetrica y cabeza de salida tambien cuantizada. El proceso de calibracion se realizo sobre WikiText con 128 muestras de 2048 tokens y semilla 0.

Las evaluaciones publicadas se midieron expandiendo los pesos de vuelta a 16 bits antes de la inferencia, usando lm_eval 0.4.13: GSM8K con 5 ejemplos (few-shot), y ARC y PIQA sin ejemplos, normalizando la precision sobre las opciones. La perplejidad se calculo sobre el split de test de WikiText-2 en ventanas de 2048 tokens.

Cabe senalar un caveat del propio autor: la calibracion de GSM8K (y el entrenamiento de NanoQuant sobre dicha tarea) utiliza el split de entrenamiento de GSM8K en el formato de las preguntas de test, lo que debe tenerse en cuenta al interpretar los resultados de GSM8K.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Qwen3-8B-Base.
- Razonamiento y resolucion de problemas matematicos elementales (evaluado con GSM8K).
- Conocimiento general y comprension lectora (evaluado con ARC-easy, ARC-challenge y PIQA).
- Capacidades heredadas del modelo base Qwen3 (tool calling, agentes, razonamiento multi-step): no disponibles en la documentacion especifica de esta cuantizacion, aunque vienen heredadas del checkpoint base.
- Idiomas: solo se declara ingles; el Qwen3 base es multilingue, pero esta publicacion no documenta el rendimiento multilingue.
- La cuantizacion a 3 bits puede degradar capacidades finas; no hay evaluacion especifica del efecto de la cuantizacion frente al modelo original en la informacion disponible.

## Casos de uso

- Prototipado de aplicaciones de generacion de texto en GPUs consumer: el checkpoint ocupa 4,22 GB, lo que permite cargarlo en GPUs de 8-12 GB de VRAM para pruebas de pipeline sin depender de hardware de datacenter.
- Evaluacion comparativa de cuantizacion: util para investigadores que quieran medir el impacto de AWQ a 3 bits frente a otras configuraciones (4 bits, 8 bits) sobre el mismo modelo base, usando el script de lm_eval documentado.
- Generacion de texto offline o en entornos con VRAM limitada: al reducir el tamano de pesos a ~4,2 GB, facilita despliegues en estaciones de trabajo o servidores con una sola GPU de gama media.
- Investigacion academica sobre "bits vs brains": el autor publica el codigo experimental (repositorio bits-vs-brains), por lo que este checkpoint sirve como punto de referencia reproducible para estudiar trade-offs entre bits y calidad.
- Tareas basicas de razonamiento y comprension en ingles (GSM8K, ARC) como linea base para comparar cuantizaciones en un pipeline de evaluacion estandarizado.
- Despliegue experimental con vLLM o similar: al estar en formato safetensors y AWQ, es potencialmente compatible con motores que soportan AWQ, aunque el autor solo documenta la carga via GPTQModel.

## Benchmarks y rendimiento

| Medida | Valor |
|---|---|
| GSM8K, strict | 48,8 % |
| GSM8K, flexible | 53,9 % |
| ARC-easy | 67,4 % |
| ARC-challenge | 44,7 % |
| PIQA | 75,0 % |
| Perplejidad en WikiText-2 (menor es mejor) | 14,60 |
| Tamano en GB (calculado por bits) | 4,22 |

Evaluado con lm_eval 0.4.13: GSM8K con 5 ejemplos; ARC y PIQA sin ejemplos; precision normalizada sobre opciones. Perplejidad sobre el split de test de WikiText-2 en ventanas de 2048 tokens. No hay comparacion con el Qwen3-8B-Base sin cuantizar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,2 GB para los pesos (calculado por bits), mas memoria para el contexto (KV cache) y overhead del runtime; el total dependera de la longitud de secuencia y del motor.
- Compatibilidad con GPUs consumer: con ~4,2 GB de pesos, el modelo deberia caber en GPUs de 8 GB o superiores, si bien el autor no documenta pruebas especificas de VRAM.
- GPUs recomendadas: no disponible en la informacion proporcionada (no se documentan pruebas en A100, H100, RTX 4090 u otras).
- Opciones de despliegue: el README solo documenta la carga mediante GPTQModel 7.15.0 con `GPTQModel.load(...)`. No se documentan otros motores (vLLM, llama.cpp, Ollama, TGI) para este checkpoint; la compatibilidad con otros motores no esta verificada.
- Latencia y throughput: no disponibles.
- Nota: el autor indica que las puntuaciones se midieron expandiendo los pesos a 16 bits, por lo que el rendimiento en 3 bits reales puede diferir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-8B-Base-AWQ-3bit-wikitext-calib | 8B (base, no verificado el recuento) | No disponible | Apache 2.0 | Cuantizacion AWQ 3 bits, calibracion WikiText |
| Qwen/Qwen3-8B-Base (modelo base) | 8B | No disponible en esta info | Apache 2.0 | Pesos sin cuantizar; referencia para medir la perdida por cuantizacion |
| Otras cuantizaciones de Qwen3-8B (4 bits, 8 bits) | 8B | No disponible | Apache 2.0 | No disponibles en la informacion proporcionada para comparar metricas |

Comparativa: no se dispone de evaluaciones de alternativas en la informacion proporcionada; la comparacion se limita a identificar el modelo base y la ausencia de datos de otros checkpoints cuantizados.

## Limitaciones y advertencias

- Variabilidad de metricas: el autor avisa de que la mayoria de configuraciones se ejecutaron con una sola semilla; repetir una configuracion con otra semilla movio GSM8K hasta 4,8 puntos y el promedio zero-shot hasta 5,7. Los resultados deben interpretarse con esta incertidumbre.
- Evaluacion no reproducible en detalle: no se guardaron las respuestas por pregunta, por lo que verificar una puntuacion obliga a repetir la evaluacion.
- Contaminacion potencial: la calibracion de GSM8K (y el entrenamiento de NanoQuant sobre dicha tarea) usa el split de entrenamiento de GSM8K con el formato de las preguntas de test; esto debe considerarse al interpretar los scores de GSM8K.
- Idiomas: solo se declara ingles; no hay evaluacion multilingue.
- Degradacion por cuantizacion: no hay comparacion directa con el modelo base sin cuantizar en la informacion disponible; la perdida de calidad a 3 bits no esta cuantificada en el README.
- Recuento de parametros no verificado: el aviso oficial indica que el alcance del recuento no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- Herramienta de carga restringida: el unico camino documentado es GPTQModel 7.15.0; la compatibilidad con otros motores no esta garantizada.
- Repositorio experimental: la publicacion tiene 0 descargas y 0 likes, y el codigo experimental (bits-vs-brains) puede no estar disponible aun ("being published; the link may not work yet").
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen/Qwen3-8B-Base por si existe alguna condicion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/eigensmith/Qwen3-8B-Base-AWQ-3bit-wikitext-calib
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio experimental (bits-vs-brains): https://github.com/eigensmith/bits-vs-brains (puede no estar disponible todavia)
- Logs de la ejecucion: carpeta `logs/` del repositorio experimental
