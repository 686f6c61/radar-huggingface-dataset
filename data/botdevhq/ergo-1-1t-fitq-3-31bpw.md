# botdevhq/Ergo-1.1T-FITQ-3.31bpw

## Resumen

Ergo-1.1T-FITQ-3.31bpw es una cuantizacion en formato FITQ 1.0 a 3,31 bits por peso del modelo Amazon Ergo 1.1T, un Mixture-of-Experts de 1,1 billones de parametros totales y 55 mil millones de parametros activos desarrollado por Amazon. La cuantizacion la firma bot.dev Labs (botdevhq) y esta disenada especificamente para ejecutar el modelo en un unico Apple M5 Ultra con 512 GB de memoria unificada, mediante el motor de inferencia Metal 4 INT8 NAX de codigo abierto tensorfold-fitq-m5.

El modelo base emplea una arquitectura transformer hibrida con atencion local/global en proporcion 3:1, 64 capas y 256 expertos enrutados mas un experto compartido. Esta version cuantizada comprime los pesos originales en mxfp8 a un unico fichero `model.fitq` de 426 GiB, con activaciones INT8, manteniendo una divergencia KL media de 0,01369 frente al modelo oficial y un 96,50% de coincidencia Top-1.

Su relevancia es doble: por un lado demuestra que es viable servir un modelo de escala billonaria en hardware de consumo profesional (Apple Silicon de gama alta) sin GPU de centro de datos; por otro, introduce el formato abierto FITQ 1.0 con decodificacion especulativa y cuantizacion trellis selectiva por sensibilidad, publicado con metricas de evaluacion completas y verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con atencion hibrida local/global 3:1, 64 capas, 256 expertos enrutados + 1 compartido |
| Parametros totales | 1.105.619.123.968 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | no disponible (la model card menciona caches KV Q8 de 128K-256K) |
| Tipos de cuantizacion | FITQ 1.0 trellis (t3, t3p5, t4, t5, t6), plain8, int8row, exact BF16/F32; media 3,310 bpw; activaciones INT8 (a8) |
| Idiomas soportados | en (ingles) |
| Licencia | amazon-ergo-open-weights (other) |
| Formato de pesos | model.fitq (FITQ 1.0), fichero unico de 457.453.959.744 bytes (426,04 GiB) |

## Arquitectura y entrenamiento

El modelo base Amazon Ergo 1.1T es un transformer Mixture-of-Experts con 64 capas que combina atencion local y global en una proporcion 3:1, 256 expertos enrutados y un experto compartido. La variante cuantizada conserva esa topologia y redistribuye la precision por sensibilidad de tensor: los expertos enrutados de mayor volumen usan trellis de 3,0 bpw (22.788 tensores), mientras que las proyecciones criticas del tronco y la atencion reciben 5,0-6,0 bpw (203 tensores) y el `lm_head` junto con proyecciones criticas se mantienen en 8,0 bpw (91 tensores). Las normas, routers y escalas residuales quedan en BF16/F32 exacto (765 tensores), y se incluyen 16.385 vectores de signo de Transformada de Hadamard aleatorizada de 1024 puntos.

El proceso de cuantizacion usa el formato abierto FITQ 1.0 con `activation_route: a8` (activaciones INT8) y una asignacion de bits guiada por sensibilidad. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card de Amazon-FMR/Ergo-mxfp8 y no se incluyen en la informacion proporcionada. La innovacion destacable de esta version es la integracion con el motor tensorfold-fitq-m5, que implementa decodificacion especulativa mediante el drafter Amazon-FMR/Ergo-dspark y alcanza el techo de ancho de banda de memoria por capa del M5 Ultra (918 GB/s, con un 93-98% de utilizacion).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento complejo, incluyendo modo thinking (la model card reporta 8/8 en pruebas de matematicas con razonamiento duro).
- Generacion de codigo (8/8 en pruebas internas de coding).
- Razonamiento matematico.
- Tool calling y function calling (dominio "Tools" evaluado con 99,04% de Top-1 y 100% de Top-5 frente al original).
- Salidas estructuradas (JSON y similares), aunque con mayor degradacion relativa que otros dominios (+2,70% de delta de perplejidad).
- Capacidades multilingues limitadas (el modelo declara solo ingles, aunque la evaluacion incluye un dominio multilingue con 93,89% de Top-1).
- Decodificacion especulativa compatible con el drafter Ergo-dspark para acelerar la generacion en coding.

## Casos de uso

- Asistencia de codigo en local: el modelo puede generar y completar codigo en un unico Mac Studio con M5 Ultra, alcanzando hasta 70,6 tok/s con decodificacion especulativa, lo que lo hace viable como copiloto de desarrollo sin conexion a la nube.
- Razonamiento matematico y analisis tecnico: el modo thinking y el 97,31% de coincidencia Top-1 en el dominio de matematicas permiten usarlo para resolver problemas paso a paso en entornos de investigacion con requisitos de privacidad.
- Automatizacion de agentes con tool calling: el 99,04% de Top-1 en el dominio Tools y el soporte de function calling lo hacen adecuado para pipelines de agentes que invocan APIs y ejecutan acciones multi-paso.
- Generacion de JSON y salidas estructuradas: util para extraccion de datos y rellenado de formularios, aunque conviene validar la salida por el mayor delta de perplejidad en ese dominio (+2,70%).
- Atencion al cliente automatizada en ingles: la ventana de contexto permite caches KV de 128K-256K, suficiente para conversaciones largas con historial extenso.
- Servicio multi-usuario en hardware unico: con 16 streams simultaneos a 96,2 tok/s agregados, puede atender a varios usuarios concurrentes desde una sola maquina, util para equipos pequenos o demos internas.
- Prefill de documentos largos: 1.156 tok/s en prefill en frio de 16K y 1.138 tok/s sostenidos a 64K, adecuado para procesar documentos extensos antes de responder.

## Benchmarks y rendimiento

Calidad frente al modelo oficial Amazon-FMR/Ergo-mxfp8 (evaluacion fitq-eval/1, 22.131 tokens retenidos en 6 dominios):

| Checkpoint | Tamano | KL media | Top-1 | Top-5 | Delta PPL rel. |
|---|---:|---:|---:|---:|---:|
| Ergo-1.1T-FITQ-3.31bpw | 426,0 GiB | 0,01369 | 96,50% | 99,95% | +0,71% |
| Ciru CVQ-v2.3 (referencia publicada) | 417,8 GiB | 0,01743 | no disponible | no disponible | no disponible |
| Ergo-TFQ-Balanced (referencia previa) | 426 GiB | 0,0304 | no disponible | no disponible | no disponible |

Desglose por dominio:

| Dominio | Tokens | KL media | Top-1 | Top-5 | Delta PPL rel. |
|---|---:|---:|---:|---:|---:|
| Chat | 6.880 | 0,00992 | 95,97% | 99,97% | +0,85% |
| Code | 4.566 | 0,00804 | 98,34% | 100,00% | +0,43% |
| Math | 3.829 | 0,01159 | 97,31% | 99,97% | +0,45% |
| Multilingual | 3.467 | 0,02100 | 93,89% | 99,83% | +0,19% |
| Structured | 2.243 | 0,03447 | 95,76% | 99,91% | +2,70% |
| Tools | 1.146 | 0,00313 | 99,04% | 100,00% | -0,33% |

Rendimiento en Apple M5 Ultra (512 GB), medido con tensorfold-fitq-m5:

| Metrica | Valor |
|---|---|
| Decodificacion plana | 25,1 tok/s |
| Decodificacion con Ergo-dspark (coding) | hasta 70,6 tok/s (media 60,5) |
| Prefill 16K en frio | 1.156 tok/s |
| Prefill 4K en caliente (chunk) | 1.422 tok/s |
| Prefill sostenido a 64K | 1.138 tok/s |
| 8 streams | 58,6-64,2 tok/s |
| 16 streams | 96,2 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 426,04 GiB para los pesos; se necesita un equipo con al menos 512 GB de memoria unificada para dejar margen a caches KV Q8 de 128K-256K y al drafter.
- GPU recomendada: Apple M5 Ultra con 512 GB de memoria unificada (unico hardware validado en la model card).
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) ni en configuraciones multi-GPU estandar sin adaptar el formato.
- Opciones de despliegue: exclusivamente el motor tensorfold-fitq-m5 (Metal 4 INT8 NAX) de bot.dev Labs; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 25,1 tok/s en decodificacion plana, hasta 70,6 tok/s con decodificacion especulativa en coding, 1.138-1.422 tok/s en prefill y 96,2 tok/s agregados con 16 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-1.1T-FITQ-3.31bpw | 1,1 B totales / 55 mM activos | no disponible | FITQ 1.0, 426 GiB | amazon-ergo-open-weights | Hugging Face (botdevhq) |
| Amazon-FMR/Ergo-mxfp8 | 1,1 B totales / 55 mM activos | no disponible | mxfp8 | amazon-ergo-open-weights | Hugging Face (Amazon-FMR) |
| Ciru CVQ-v2.3 | no disponible | no disponible | 417,8 GiB | no disponible | referencia publicada |
| Ergo-TFQ-Balanced | 1,1 B totales / 55 mM activos | no disponible | 426 GiB | no disponible | referencia previa |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de modelos alternativos de escala comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada, aunque la evaluacion incluye un dominio multilingue con degradacion algo mayor (KL 0,02100).
- El dominio Structured es el mas afectado por la cuantizacion (+2,70% de delta de perplejidad y 0,87% de flips de alta confianza), por lo que las salidas JSON deben validarse en produccion.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion introduce un 0,125% de flips de alta confianza (16 de 12.765 tokens), concentrados en Structured.
- Licencia amazon-ergo-open-weights: es necesario revisar el fichero LICENSE.md y la politica de uso aceptable (Exhibit A) antes de cualquier uso comercial.
- El despliegue esta atado al motor tensorfold-fitq-m5 y al hardware Apple M5 Ultra; no hay soporte documentado para otras plataformas.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el fichero de pesos no esta incluido en el repo (tamano de repo 0,0 GB), por lo que la distribucion efectiva de los pesos no esta confirmada.
- No se dispone de informacion sobre sesgos del modelo base ni sobre su composicion de datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/botdevhq/Ergo-1.1T-FITQ-3.31bpw
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Modelo base original BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Drafter especulativo: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Motor de inferencia: https://github.com/botdevhq/tensorfold-fitq-m5
- bot.dev Labs: https://bot.dev
