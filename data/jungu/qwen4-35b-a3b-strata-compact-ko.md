# JUNGU/Qwen4-35B-A3B-Strata-Compact-ko

## Resumen

Qwen4-35B-A3B-Strata-Compact-ko es un paquete de pesos derivado del modelo Qwen4-35B-A3B de Alibaba (arquitectura MoE, 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del ID). Lo publica el usuario JUNGU sobre el empaquetado Strata Compact de strata-engine, que a su vez parte del modelo base oficial. La modificacion consiste en fusionar en sitio (in-place) el adaptador LoRA de la capa `lm_head` del repositorio LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (v2.0, rango 29, escala 1.0) sobre el fichero `.strata` del pack Compact.

El problema que resuelve es concreto: con el modo de razonamiento desactivado, el pack Compact original intercalaba caracteres chinos (han) y kana japoneses en las respuestas en coreano. Segun las mediciones del autor, el 79,0 % de las respuestas coreanas contenian al menos un caracter de ese tipo; tras la fusion del LoRA la tasa baja al 4,7 %, sin perdida medible en velocidad de decodificacion ni en la tasa de acierto de KMMLU (45,50 % en ambos packs).

El resultado es relevante para quienes despliegan Qwen4 en coreano mediante el motor Strata: corrige un defecto de calidad linguistica sin reentrenar el modelo y mantiene el identificador de modelo que reporta el servidor, de modo que los clientes existentes siguen funcionando. La licencia es Apache-2.0, heredada del modelo base. El repositorio ocupa 11,5 GB y no tiene descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun nomenclatura A3B del modelo base Qwen4-35B-A3B); detalles internos no disponibles |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | 128K (configuracion de prueba del autor); maximo oficial del modelo base no disponible |
| Tipos de cuantizacion | Pack propietario Strata Compact (formato `.strata`, seccion `lm_head` en S8_K con rotacion FWHT-128); no disponible en GGUF ni safetensors estandar |
| Idiomas soportados | Coreano (ko) e ingles (en) declarados; el modelo base es multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | `.strata` (11.489.329.152 bytes); requiere el pack PLE `Qwen4-35B-A3B-PLE-Q4.gguf` del pack original |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token. La informacion disponible no detalla el numero de expertos, la composicion del dataset de preentrenamiento ni las fases de alineacion (RLHF/DPO) del modelo base; esos datos deben consultarse en la model card oficial de Qwen.

La innovacion de este paquete es un procedimiento de parcheo de pesos sin GPU: el script `transplant_lm_head.py` decodifica la seccion `lm_head.weight` del fichero Strata (codificada en S8_K con rotacion FWHT-128), suma la contribucion del adaptador LoRA (`fwht128(scale · B·A)`), vuelve a codificar en S8_K y reescribe el SHA-256 de la seccion 1, verificando que las secciones 0 y 2-5 permanecen intactas. La verificacion reporta un error L2 relativo del 0,549 % y un coseno minimo de 0,99998 frente a la referencia en coma flotante. El proceso tarda unos 30 segundos sobre el fichero de 11,5 GB. El autor documenta tambien que el fenomeno de bytes UTF-8 incompletos (U+FFFD) persiste porque el LoRA no toca los 149 tokens de byte implicados.

## Capacidades

- Generacion de texto en coreano e ingles con reduccion drastica de contaminacion por caracteres han y kana en modo sin razonamiento.
- Razonamiento y respuesta a preguntas de opcion multiple en coreano (evaluado con KMMLU, 10 asignaturas).
- Soporte de modo de razonamiento (effort low/high) heredado del modelo base, aunque el autor indica que no lo ha probado.
- Tool calling y function calling: no probado por el autor.
- Capacidades multilingues: el modelo base es multilingue, pero este pack solo declara y valida coreano e ingles.
- Integracion con el motor Strata y con flujos tipo Claude Code (probado con 30 prompts en esa ruta).
- Decodificacion especulativa MTP (multi-token prediction) del motor, con tasa de aceptacion del 28,76 % en este pack.

## Casos de uso

- Atencion al cliente en coreano: el pack elimina el 74,33 puntos porcentuales de respuestas con caracteres han o kana, lo que lo hace apto para respuestas automatizadas donde la mezcla de escrituras resulta inaceptable para el usuario final.
- Asistentes de codigo en coreano sobre el motor Strata: la ruta de Claude Code paso de un 83,33 % de respuestas contaminadas a un 6,67 %, con 30 prompts de prueba, lo que permite usar el modelo en asistentes de terminal sin depuracion manual de la salida.
- Evaluacion academica y tests de opcion multiple en coreano: mantiene el 45,50 % de acierto en KMMLU (200 preguntas, 10 asignaturas), identico al pack original, por lo que sirve como base para experimentos de evaluacion sin sesgar los resultados por el cambio de pesos.
- Despliegue en estaciones de trabajo con GPU de 16 GB: el autor lo ejecuta en una RTX A4000 de 16 GB bajo WSL con contexto de 128K y paralelismo 1, lo que lo hace viable en hardware de gama profesional media.
- Generacion de contenido editorial en coreano: la reduccion de caracteres han en respuestas cotidianas (del 12,2 % restante en prompts de uso diario) y el aumento del ratio de hangul del 42,07 % al 59,08 % mejoran la legibilidad del texto generado.
- Sustitucion directa en servicios existentes: el identificador de modelo reportado por el servidor no cambia (`qwen4-35b-a3b-compact`), de modo que se puede desplegar como reemplazo del pack Compact original sin tocar los clientes.
- Experimentacion con tecnicas de fusion de LoRA sobre formatos cuantizados propietarios: el script de trasplante y los recibos de verificacion sirven como referencia reproducible para trabajar con el formato `.strata`.

## Benchmarks y rendimiento

Resultados publicados por el autor. Entorno: Strata 0.2.28, motor `strata-q4-lite 0.1.75.1` (CUDA 13), RTX A4000 16 GB (WSL), effort off, contexto 128K, paralelismo 1, temperatura 0,7, top_p 0,8, top_k 20, presence_penalty 1,5, misma semilla por prompt. Intervalos del 95 %: Wilson para tasas, bootstrap emparejado (10.000) para diferencias.

| Metrica | Compact original | Este pack | Diferencia (IC 95 %) |
|---|---:|---:|---|
| Coreano, 300 prompts: respuestas con han/kana | 79,00 % (237/300) | 4,67 % (14/300) | −74,33 pp [−79,33; −69,00] |
| Coreano, 300: han/kana por 1.000 caracteres | 22,71 | 0,21 (kana 0) | −22,50 [−29,61; −16,89] |
| Coreano, 300: ratio de hangul | 42,07 % | 59,08 % | +17,01 pp [+15,01; +19,13] |
| Coreano, 300: respuestas con U+FFFD | 6,67 % | 6,33 % | −0,33 pp [−3,67; +2,67] |
| Ruta Claude Code, 30 prompts: respuestas con han/kana | 83,33 % | 6,67 % | −76,67 pp [−90,00; −60,00] |
| KMMLU 200 (10 asignaturas x 20), respuesta por letra | 45,50 % | 45,50 % | 0,00 pp (0/200 predicciones distintas) |
| Ingles, 50 prompts: respuestas con han/hangul | 0/50 | 1/50 | +2,00 pp |
| Decodificacion, 5 ejecuciones x 600 tokens | 46,57 tok/s | 48,03 tok/s | +3,14 % |
| Aceptacion MTP | 25,50 % | 28,76 % | +3,26 pp |
| Juez ciego por pares (GLM-5.4, 60 pares) | 6 victorias | 46 victorias, 8 empates | 88,5 % de los no empates [77,0; 94,6] |

No hay resultados publicados para MMLU, GSM8K ni HumanEval en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB es suficiente para ejecutar el pack Compact con contexto de 128K y paralelismo 1, segun la configuracion de prueba del autor en una RTX A4000.
- GPU recomendadas: RTX A4000 de 16 GB (validada por el autor); GPU de 24 GB o mas (RTX 4090, RTX A5000, A100, H100) para mayor paralelismo o contextos mas largos, aunque no hay mediciones publicadas en esas tarjetas.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas, siempre que se use el motor Strata y el pack PLE asociado.
- Opciones de despliegue: exclusivamente el motor Strata (version 0.2.28 probada), mediante perfiles de runtime (`strata runtime start --profile ...`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.strata` es propietario.
- Latencia y throughput: 48,03 tok/s en decodificacion (5 ejecuciones de 600 tokens) sobre RTX A4000 a 128K de contexto; tasa de aceptacion MTP del 28,76 %.
- Almacenamiento: 11,5 GB para el fichero `.strata`, mas el pack PLE `Qwen4-35B-A3B-PLE-Q4.gguf` del pack original y el adaptador LoRA (14,5 MB) si se reconstruye el parche.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strata-Compact-ko (este) | 35B totales / 3B activos (aprox.) | 128K probado | Apache-2.0 | `.strata` | Repo propio, 0 descargas |
| Qwen4-35B-A3B-Strata Compact original | 35B totales / 3B activos (aprox.) | 128K probado | Apache-2.0 | `.strata` | Repo de strata-engine |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (aprox.) | No disponible | Apache-2.0 | safetensors (presumible) | Repo oficial de Qwen |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador sobre el mismo base | No aplica | No disponible | safetensors (PEFT) | Repo de LPFchan |

La comparacion de rendimiento solo es posible frente al pack Compact original, con los datos de la tabla de benchmarks. No hay datos publicados frente al modelo base sin empaquetar ni frente a otros modelos de tamano similar.

## Limitaciones y advertencias

- El 4,67 % de las respuestas coreanas sigue conteniendo algun caracter han; en prompts de uso cotidiano la tasa asciende al 12,2 %.
- Persiste la emision de bytes UTF-8 incompletos (U+FFFD) en el 6,33 % de las respuestas coreanas; el autor lo atribuye a que el modelo omite un byte de continuacion y el LoRA no afecta a esos 149 tokens de byte.
- No probado con razonamiento activado (effort low/high) ni con tool calling.
- No probado con contexto multi-turno largo (16K-128K) ni con paralelismo mayor que 1.
- No probado en otros packs Strata (Balanced, Ultra) ni en compilaciones GGUF.
- Sin resultados en MMLU, GSM8K ni HumanEval.
- Dependencia fuerte del ecosistema Strata: el fichero `.strata` no es portable a otros motores de inferencia y requiere el pack PLE original instalado.
- El motor Strata verifica los ficheros `.strata` contra los SHA-256 oficiales y rechaza ficheros modificados; el autor documenta un rodeo mediante perfiles de runtime, lo que anade complejidad operativa y riesgo de rotura en futuras versiones del motor.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion fuera de los escenarios medidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JUNGU/Qwen4-35B-A3B-Strata-Compact-ko
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Strata original: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- LoRA multilingue usado: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Motor Strata: https://git (URL truncada en la model card; no disponible completa)
