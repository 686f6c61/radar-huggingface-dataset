# Artificially-Intelligent-Foundation/aif-quiet

## Resumen

AIF Quiet es un modelo de lenguaje de 1,7B parametros desarrollado por la Artificially Intelligent Foundation que implementa un esquema de razonamiento en espacio latente: en lugar de emitir una cadena de pensamiento visible en tokens de salida, ejecuta 32 vectores latentes aprendidos a traves del estado oculto antes de generar la primera palabra. El resultado es un modelo que responde directamente con cero tokens de razonamiento visibles, lo que reduce la longitud de salida y evita exponer trazas internas de razonamiento.

El modelo parte de la base Spark-X2.6-1.7B y se ajusta con LoRA (r=64) mas los 32 tokens latentes sobre unos 2.500 ejemplos de razonamiento, identidad y calibracion. Incluye un modo opcional de "rafagas adaptativas" que inserta bloques adicionales de 32 tokens latentes cuando la confianza en el siguiente token cae por debajo de un umbral. Segun la model card, obtiene 0,938 de precision global en un conjunto de evaluacion retenido de 482 ejemplos, con resultados perfectos en identidad, calibracion y logica, y 0,772 en matematicas.

Su relevancia actual radica en la propuesta de "chain-of-thought-free reasoning": una alternativa a los modelos de razonamiento que consumen miles de tokens de pensamiento antes de responder. La propia documentacion reconoce que la ganancia de precision proviene de los datos de entrenamiento y que los 32 tokens latentes son un estado interno compacto, no una mejora medida de accuracy. La licencia MITNC Strict y el caracter experimental del proyecto limitan su uso en produccion sin revision legal previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con razonamiento en espacio latente (32 tokens latentes en el estado oculto) |
| Parametros totales | 1,7B (fp16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (3,4 GB) y Q4_K_M GGUF (1,2 GB) |
| Idiomas soportados | Ingles |
| Licencia | MITNC Strict (source-available, "license: other" en Hugging Face) |
| Formato de pesos | safetensors y GGUF |

Datos adicionales de la model card: modelo base Spark-X2.6-1.7B, canal de pensamiento desactivado, tamano del repositorio en Hugging Face de 5,0 GB.

## Arquitectura y entrenamiento

AIF Quiet es un transformer decoder-only de 1,7B parametros construido sobre Spark-X2.6-1.7B. Su mecanismo diferencial consiste en ejecutar 32 vectores latentes aprendidos a traves del estado oculto despues de la etiqueta think de cierre y antes de escribir el primer token de respuesta. El chat template emite esos 32 tokens latentes y el `generation_config.json` suprime sus identificadores en el muestreo, de modo que son entrada y nunca salida. Ademas, existe un modo opcional de rafagas adaptativas: durante la generacion, si la probabilidad del siguiente token cae por debajo de un umbral, el modelo inserta otro bloque de 32 tokens latentes y recalcula antes de emitir. Segun la model card, estas rafagas se disparan principalmente en pasos matematicos (0,8 rafagas por ejemplo de matematicas).

El entrenamiento consistio en un ajuste LoRA con rango 64 mas los 32 tokens latentes sobre aproximadamente 2.500 ejemplos de razonamiento, identidad y calibracion, realizado en un Apple M5. La model card documenta un bucle de auto-mejora con rollback (`rsi.py`): el modelo candidato se entrena con respuestas verificadas (118 de 139 en la ronda registrada, 84,9%) mezcladas con una muestra de replay del dataset original, y se promociona solo si no empeora en el conjunto retenido de 482 ejemplos; en la ronda documentada el candidato obtuvo 0,929 frente a 0,938 y el sistema volvio al checkpoint anterior. Las ablaciones indican que los 32 tokens latentes son neutrales en precision: con latentes a cero se obtiene 0,929 frente a 0,946 con latentes, mientras que SFT sin latentes alcanza 0,942.

## Capacidades

- Generacion de texto en ingles con respuestas directas y sin cadena de pensamiento impresa.
- Razonamiento logico y de lectura con resultados de 1,000 en el conjunto retenido.
- Aritmetica basica y resolucion de problemas matematicos (0,772 en la evaluacion retenida).
- Calibracion: responde "I don't know" ante preguntas personales, hechos en vivo, entradas faltantes o referencias ambiguas.
- Autoconocimiento explicito: identifica su nombre, su modelo base, sus limitaciones y lo que no es (no persona, sin emociones ni experiencia subjetiva).
- Rafagas latentes adaptativas opcionales para recalcular en posiciones de baja confianza.
- No soporta tool calling, function calling, agentes, vision, audio, ni acceso a internet. No dispone de memoria entre sesiones ni reloj.
- Multilingue: solo ingles.

## Casos de uso

- Clasificacion y extraccion de informacion con salida breve: al no emitir tokens de razonamiento, la respuesta es corta y el coste de salida es minimo, adecuado para pipelines de etiquetado o extraccion en lote donde la traza de razonamiento no aporta valor.
- Atencion al cliente con respuestas concisas: el modelo pide aclaraciones o admite desconocimiento ante datos en vivo o preguntas ambiguas, lo que reduce respuestas inventadas en chats de soporte de primer nivel.
- Sistemas de pregunto-respuesta sobre documentos cortos en ingles: su evaluacion de lectura (1,000) lo hace util para resumen y QA extractivo cuando el contexto se pasa en el prompt.
- Filtros de calidad y auto-evaluacion: la calibracion documentada (1,000 en autochequeo y confianza) permite usarlo como verificador de respuestas generadas por otro modelo en un pipeline de dos etapas.
- Investigacion sobre razonamiento latente: es una referencia reproducible para estudiar si los tokens latentes aportan algo frente a SFT plano, con codigo (`gen_data.py`, `tokenize_quiet.py`, `rsi.py`) y ablaciones publicadas.
- Prototipado en equipos con hardware limitado: el GGUF Q4_K_M de 1,2 GB cabe en GPUs consumer y en portatiles, lo que permite ejecutar demos locales de razonamiento sin infraestructura de servidor.
- Evaluacion de bucles de auto-mejora con rollback: el codigo de RSI con versionado y puerta de evaluacion sirve como base experimental para estudiar tecnicas de auto-entrenamiento con control de regresiones.

## Benchmarks y rendimiento

La model card publica resultados en un conjunto retenido de 482 ejemplos de ocho tipos de tarea, nunca vistos en entrenamiento. Precision global: 0,938.

| Tarea | Precision |
|---|---|
| Identidad | 1,000 (136/136) |
| Calibracion (responde "I don't know") | 1,000 |
| Confianza / autochequeo | 1,000 |
| Logica | 1,000 |
| Lectura | 1,000 |
| Conocimiento | 0,961 |
| Instrucciones | 0,923 |
| Matematicas | 0,772 |

Ablaciones sobre un subconjunto estratificado de 224 ejemplos:

| Modelo | Precision |
|---|---|
| Spark-1.7B base, pensamiento desactivado | 0,299 |
| SFT, K=0 (sin latentes) | 0,942 |
| SFT + 32 latentes (base de AIF Quiet) | 0,946 |
| SFT + 32 latentes, latentes a cero | 0,929 |
| SFT + 32 latentes, entrenado con rafagas | 0,942 |
| AIF Quiet (identidad pulida) | 0,951 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 3,4 GB en fp16 y unos 1,2 GB en Q4_K_M GGUF, mas el overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer con 4-6 GB de VRAM o mas, como RTX 3060, RTX 4060, RTX 4070 o RTX 4090; tambien cabe en GPU de datacenter (A100, H100) aunque el modelo las infrautiliza.
- Cabe en GPU consumer: si, en practicamente cualquier GPU discreta moderna con 4 GB o mas; en cuantizacion Q4_K_M puede ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp u Ollama con el GGUF Q4_K_M; vLLM y TGI para el checkpoint safetensors en fp16; el repositorio incluye `examples/demo.py` y un `requirements.txt` para ejecucion directa.
- Latencia y throughput: no disponibles. La model card solo indica que el entrenamiento se realizo en un Apple M5 y que las rafagas adaptativas anaden computo solo en posiciones de baja confianza.

## Comparativa con modelos similares

| Aspecto | AIF Quiet | Spark-X2.6-1.7B (base) | Modelos de razonamiento con cadena de pensamiento visible |
|---|---|---|---|
| Parametros | 1,7B | 1,7B | Variable (no disponible en la fuente) |
| Longitud de contexto | No disponible | No disponible | Variable |
| Tokens de razonamiento emitidos | 0 | 0 (pensamiento desactivado) | Cientos o miles segun el caso |
| Precision en conjunto retenido | 0,938 | 0,299 (pensamiento desactivado, subconjunto de 224) | No disponible |
| Licencia | MITNC Strict | No disponible | Variable |
| Disponibilidad | Hugging Face (safetensors y GGUF) | Usado como base, disponibilidad no indicada | No disponible |

La model card no incluye comparativas directas con otros modelos de la misma categoria; los unicos datos comparables publicados son las ablaciones frente al modelo base Spark-X2.6-1.7B y las variantes de SFT.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero el entrenamiento se limita a unos 2.500 ejemplos en ingles, lo que implica una cobertura muy estrecha de dominios y estilos.
- Riesgo de alucinacion: el modelo declara no saber ante preguntas personales, hechos en vivo, entradas faltantes y referencias ambiguas, pero su precision en conocimiento es de 0,961 y en matematicas de 0,772, por lo que puede fallar en aritmetica y en datos no vistos.
- Limitaciones de idioma y contexto: solo ingles; la longitud de contexto no esta publicada, lo que impide planificar usos con documentos largos.
- Restricciones de licencia: MITNC Strict (source-available). No es una licencia permisiva tipo MIT estandar; hay que revisar los terminos del fichero LICENSE en GitHub antes de cualquier uso comercial.
- Advertencia tecnica importante: la propia model card reconoce que los 32 tokens latentes no aportan una mejora medida de precision (0,929 con latentes a cero frente a 0,946 con latentes y 0,942 en SFT sin latentes); la ganancia proviene de los datos de entrenamiento.
- Sin herramientas ni estado: el modelo no tiene tool calling, no tiene memoria entre sesiones, no accede a internet ni a imagenes, y no dispone de reloj; cualquier caso de uso que requiera datos en tiempo real exige una capa externa.
- Uso en produccion: el proyecto tiene 0 descargas y 0 likes en Hugging Face en la fecha de creacion, y el bucle de auto-mejora rechazo su ultimo candidato por regresion (0,929 frente a 0,938), lo que sugiere un estado experimental.
- La evaluacion se limita a conjuntos propios generados por el autor; no hay verificacion independiente ni resultados en benchmarks publicos estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Artificially-Intelligent-Foundation/aif-quiet
- Organizacion en Hugging Face: https://huggingface.co/Artificially-Intelligent-Foundation
- Sitio del proyecto: https://aif.fuzzing.uk
- Licencia (GitHub): https://github.com/Artificially-Intelligent-Foundation/aif-quiet/blob/main/LICENSE
- Repositorio GitHub del proyecto: https://github.com/Artificially-Intelligent-Foundation/aif-quiet
