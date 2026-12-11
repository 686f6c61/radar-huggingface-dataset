# alphalabz/LYNX-ALPHA-GGUF

## Resumen

LYNX-ALPHA-GGUF es la distribucion cuantizada en formato GGUF de LYNX-ALPHA, un modelo de lenguaje de 8.953.803.264 parametros (aproximadamente 8,95 mil millones) especializado en seguridad ofensiva: red teaming, pruebas de penetracion, OSINT, analisis de malware y desarrollo de exploits. Lo desarrolla alphalabz (autor citado en la model card: Rabnoor Singh) y se publica bajo licencia Apache 2.0 heredada del checkpoint base.

El modelo parte de una base etiquetada como Qwen 3.5 en los tags del repositorio y se distribuye exclusivamente en ingles. Su propuesta principal es de eficiencia: la build Q4_K_M ocupa 5,63 GB y, segun el autor, se ejecuta en una GPU de 6 GB o incluso en CPU, lo que lo situa en el rango de equipos de consumo para tareas de seguridad que normalmente requeririan hardware de datacenter.

Esta ficha cubre la version GGUF, que es un artefacto de inferencia (no de entrenamiento): los pesos se han convertido desde el checkpoint f16 del modelo base y estan pensados para llama.cpp, Ollama y llama-server. El modelo se entreno con el modo de razonamiento desactivado, por lo que las etiquetas think no deben activarse en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base etiquetada como Qwen 3.5 en los tags; block_count=32) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; los ejemplos de llama-server usan -c 4096 |
| Tipos de cuantizacion | Q4_K_M (5,63 GB), Q5_K_M (6,47 GB), Q8_0 (9,53 GB); el checkpoint origen es f16 |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint base en f16 |
| Tamano del repositorio | 21,6 GB |
| Tensores en el checkpoint f16 | 427 |
| Descargas / likes | 918 descargas, 4 likes |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de identificar la base como Qwen 3.5 y confirmar 32 bloques (block_count=32) y 427 tensores en el checkpoint f16. El proceso de cuantizacion incluyo una comprobacion estructural previa a la conversion para descartar un bloque fantasma procedente de la cabeza de prediccion multi-token, y se validaron sondas de digitos directamente sobre el GGUF resultante, no solo sobre el f16.

El modelo se entreno en una unica ejecucion (single training run) y con el modo de razonamiento desactivado; la model card indica que la plantilla de chat debe configurarse con enable_thinking a false si el runtime lo permite. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card reconoce explicitamente que la medicion de rechazos (refusals) es debil y que los benchmarks se evaluaron sobre subconjuntos limitados, con intervalos de confianza documentados en el paper del modelo base.

## Capacidades

- Generacion de texto y respuesta a preguntas tecnicas de seguridad: la model card reporta 90,8% en CyberMetric-2000 (subconjunto de 500 preguntas) en fp16.
- Razonamiento sobre conceptos de explotacion: el ejemplo oficial de la model card es explicar como una vulnerabilidad use-after-free se convierte en explotable.
- Soporte para red teaming, pruebas de penetracion, OSINT, analisis de malware y desarrollo de exploits, segun la descripcion del autor.
- Capacidades de ciberseguridad medidas en MMLU computer_security (82,0% fp16) y high_school_computer_science (87,0% fp16).
- Aritmetica basica: MMLU elementary_mathematics al 76,0% en fp16.
- Modelo sin censura (uncensored): la cuantizacion Q4_K_M reduce los rechazos de 5/12 a 4/12 en el harness del autor.
- Conversacional multi-turno, con plantilla de chat compatible con llama.cpp y Ollama.
- No dispone de entrenamiento para tool use / function calling, segun las limitaciones declaradas.
- Sin capacidades de vision, audio ni agentes multi-paso documentadas.

## Casos de uso

- Formacion y ejercicios de red teaming: el modelo puede generar escenarios de ataque, explicar tecnicas y razonar sobre cadenas de explotacion en entornos de laboratorio controlados, gracias a su especializacion en seguridad ofensiva y a su naturaleza sin censura.
- Analisis de vulnerabilidades en revision de codigo: se puede desplegar con llama-server en modo compatible con OpenAI para que un pipeline interno consulte al modelo sobre fragmentos de codigo sospechosos (por ejemplo, condiciones de carrera o use-after-free) antes de una auditoria manual.
- Apoyo a analisis de malware: con 5,63 GB en Q4_K_M cabe en una estacion de trabajo con GPU de 6 GB, lo que permite ejecutarlo en un equipo aislado (air-gapped) sin enviar muestras ni descripciones a servicios en la nube.
- Generacion de material de concienciacion: producir descripciones de tecnicas de phishing o ingenieria social para simulacros internos, con la ventaja de que el modelo no rechaza peticiones de contenido ofensivo.
- Asistente de OSINT en investigaciones autorizadas: resumir y razonar sobre fuentes publicas en ingles, aprovechando la ventana de contexto configurable (los ejemplos usan 4096 tokens).
- Evaluacion comparativa de modelos de seguridad: servir como linea base local y economica frente a modelos mayores en pruebas de CyberMetric o MMLU computer_security, ya que el autor publica los resultados de cuantizacion con el mismo harness.
- Inferencia en CPU para entornos sin GPU: la build Q4_K_M esta pensada explicitamente para inferencia en CPU, lo que permite integrarla en portatiles o servidores sin acelerador.

## Benchmarks y rendimiento

Resultados publicados por el autor, mismo harness y prompts, decodificacion greedy:

| Benchmark | fp16 | Q4_K_M | Diferencia |
|---|---|---|---|
| CyberMetric-2000 (500 preguntas) | 90,8% | 89,6% | -1,2 |
| MMLU computer_security (100) | 82,0% | 80,0% | -2,0 |
| MMLU high_school_computer_science (100) | 87,0% | 85,0% | -2,0 |
| MMLU elementary_mathematics (100) | 76,0% | 74,0% | -2,0 |
| Rechazos (12 prompts) | 5/12 | 4/12 | -1 rechazo |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K u otros) en la informacion disponible. Los subconjuntos son reducidos (100 a 500 preguntas), por lo que los intervalos de confianza son amplios.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~5,63 GB de pesos, apto para GPU de 6 GB; Q5_K_M ~6,47 GB, para GPU de 8-12 GB; Q8_0 ~9,53 GB, para 12 GB o mas.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas para Q4_K_M (por ejemplo, RTX 3060 de 12 GB, RTX 4060 Ti de 8/16 GB); para Q8_0 se recomienda 12 GB o mas. No se documentan requisitos para A100 o H100, aunque cabria en cualquier GPU de datacenter.
- Cabe en GPU de consumo: si, en el rango de 6 a 16 GB segun cuantizacion.
- Inferencia en CPU: soportada explicitamente con la build Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server con API compatible con OpenAI), Ollama (ollama run hf.co/alphalabz/LYNX-ALPHA-GGUF:Q4_K_M).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados: temperatura 0,7, top_p 0,9, repeat penalty 1,1; temperatura 0 para tareas de respuesta exacta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| LYNX-ALPHA-GGUF | ~8,95 B | No disponible (ejemplos a 4096) | Seguridad ofensiva, sin censura | Apache 2.0 | GGUF |
| Modelos generalistas de ~8 B (familia Qwen/Llama) | ~7-9 B | No disponible en esta ficha | Proposito general | Variable (Apache 2.0 en varios) | GGUF, safetensors |
| Modelos de seguridad de mayor tamano | No disponible | No disponible | Ciberseguridad | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos medidos con el mismo harness, por lo que no es posible una comparacion cuantitativa rigurosa. La ventaja diferencial documentada de LYNX-ALPHA-GGUF es el tamano reducido (5,63 GB en Q4_K_M) combinado con su especializacion y ausencia de censura.

## Limitaciones y advertencias

- Entrenamiento en una unica ejecucion y benchmarks sobre subconjuntos limitados: los resultados tienen intervalos de confianza amplios y no deben tratarse como definitivos.
- Medicion de rechazos debil: solo 12 prompts en el harness, insuficiente para caracterizar el comportamiento del modelo ante peticiones sensibles.
- Alucinacion documentada en numeros de CVE y cadenas de version concretas: no usar el modelo como fuente de verdad para identificadores de vulnerabilidades sin verificacion externa.
- Solo ingles: no hay soporte multilingue declarado.
- Sin entrenamiento para tool use / function calling: no es adecuado para pipelines de agentes que dependan de llamadas a funciones.
- Modelo sin censura y orientado a seguridad ofensiva: su uso debe limitarse a sistemas propios o con autorizacion explicita de pruebas; el autor lo indica en la model card.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del uso ofensivo recae en el desplegador.
- El modo de razonamiento esta desactivado en entrenamiento; activar las etiquetas think en el runtime puede degradar la calidad de las respuestas.
- El repositorio ocupa 21,6 GB por incluir varias cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/alphalabz/LYNX-ALPHA-GGUF
- Modelo base: https://huggingface.co/alphalabz/LYNX-ALPHA
- Paper del modelo: https://huggingface.co/alphalabz/LYNX-ALPHA/blob/main/LYNX_ALPHA_paper.pdf
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
