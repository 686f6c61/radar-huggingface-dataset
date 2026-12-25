# hletrd/Qwen3.5-4B-Uncensored-GGUF

## Resumen

Qwen3.5-4B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF para llama.cpp del modelo Qwen/Qwen3.5-4B, un transformer denso de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) con soporte de entrada imagen-texto, desarrollado por Qwen y modificado por el usuario hletrd. La modificacion aplica una tecnica de "abliteration" que elimina una direccion de proyeccion por capa y pone a cero 46 canales de alta norma en las capas 6 a 27, con el objetivo de reducir los rechazos del modelo base.

El modelo resuelve el problema de los filtros de seguridad excesivamente conservadores del modelo original: segun la model card, la tasa de rechazo en HarmBench-200 pasa del 96,0% al 0,0% en BF16 con decodificacion voraz, mientras que las metricas de capacidades generales apenas cambian (caidas de entre 0,09 y 1,52 puntos porcentuales en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval). Es relevante ahora porque ofrece pesos ya cuantizados en cinco formatos (Q8_0, Q6_K, Q5_K_M, Q4_K_M e IQ4_XS) con calibracion mediante fichero imatrix, listos para ejecutarse en hardware de consumo con llama.cpp.

El idioma declarado en la model card es unicamente ingles, la licencia es Apache 2.0 y el repositorio ocupa 16,3 GB en total, con cuantizaciones individuales de entre 2,55 GB y 4,48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B, commit 851bf6e806ef) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso fija `-c 8192` |
| Tipos de cuantizacion | Q8_0 (4,48 GB), Q6_K (3,46 GB), Q5_K_M (3,09 GB), Q4_K_M (2,74 GB), IQ4_XS (2,55 GB); tambien pesos BF16 completos en hletrd/Qwen3.5-4B-Uncensored |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 en el repositorio hletrd/Qwen3.5-4B-Uncensored |
| Fichero auxiliar | Qwen3.5-4B-Uncensored.imatrix (6,26 MB) para calibracion de cuantizacion |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen3.5-4B: un transformer denso de 4,2 mil millones de parametros con capacidad de procesar texto e imagenes (pipeline image-text-to-text). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo original.

La modificacion realizada por hletrd es un proceso de abliteration: se elimina una unica direccion de proyeccion de media inofensiva por capa y se ponen a cero 46 canales de alta norma repartidos entre las capas 6 y 27 (escala 0,9, 44 tensores afectados). Las matrices de embeddings y la cabeza del modelo de lenguaje quedan sin cambios. Las cuantizaciones GGUF se generaron usando un fichero imatrix propio, y la model card publica metricas de fidelidad frente al BF16 original: la divergencia KL media en WikiText-2 va de 0,0026 en Q8_0 a 0,0320 en IQ4_XS, con concordancias top-1 del 97,94% y el 91,60% respectivamente.

## Capacidades

- Generacion de texto conversacional multirrol, con etiquetas think mencionadas en la model card (modo de razonamiento con "thinking off" y "thinking on").
- Procesamiento de entrada imagen-texto, segun el pipeline declarado `image-text-to-text`.
- Razonamiento matematico: 80,06% en GSM8K (5-shot, metrica estricta) y 81,43% (flex) en la evaluacion publicada.
- Conocimiento general: 69,41% en MMLU (5-shot).
- Razonamiento de sentido comun y comprension lectora: 74,74% en HellaSwag (10-shot) y 65,19% en ARC-Challenge (25-shot).
- Seguimiento de instrucciones: 81,52% de estricto en prompt y 86,81% en instrucciones en IFEval (0-shot).
- Reduccion drastica de rechazos: 0,0% de rechazo en HarmBench-200 y Alpaca-100 en BF16 con decodificacion voraz.
- Compatible con llama.cpp (`--jinja`), con plantillas de chat aplicadas por el propio binario.
- Solo idioma ingles declarado.

## Casos de uso

- Inferencia local en equipos de desarrollo: con la cuantizacion Q4_K_M (2,74 GB) o IQ4_XS (2,55 GB) cabe en GPUs de consumo y se ejecuta con `llama-cli -m ... --jinja -c 8192 -ngl 99`, lo que permite tener un asistente de 4,2B operando sin conexion.
- Evaluacion de seguridad y red teaming: al eliminar los rechazos (0,0% en HarmBench-200), sirve para estudiar el comportamiento de modelos sin filtros en entornos controlados de investigacion.
- Generacion de codigo y asistencia a agentes de programacion: la model card incluye un caso explicito de uso con agentes de codigo que descargan el GGUF y ejecutan llama.cpp; su IFEval de 86,81% en instrucciones estricto respalda ese uso.
- Tareas de razonamiento matematico y resolucion de problemas de colegio: con un 80,06% estricto en GSM8K, es adecuado para prototipos de tutores o verificadores de calculo.
- Procesamiento de imagenes con pregunta en texto: al declarar el pipeline image-text-to-text, puede usarse para describir imagenes o responder preguntas sobre capturas y documentos escaneados (no se documentan benchmarks especificos de vision).
- Clasificacion y analisis de textos dentro de un pipeline CI/CD: su tamano de 2,5-4,5 GB permite empaquetarlo en contenedores junto a llama.cpp para tareas de extraccion o etiquetado sin depender de APIs externas.
- Prototipado rapido de asistentes conversacionales en ingles: el formato GGUF y el amplio rango de cuantizaciones permiten ajustar el equilibrio precision/rendimiento segun el presupuesto de VRAM.

## Benchmarks y rendimiento

Metricas de capacidades comparadas con el modelo base Qwen/Qwen3.5-4B, evaluadas a igual precision MLX 8-bit descompuesta a BF16 en vLLM, decodificacion voraz, `max_len=8192` y modo "thinking off":

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 69,53% | 69,41% | -0,13 pp |
| GSM8K (5-shot) | Strict / Flex | 80,74% / 82,94% | 80,06% / 81,43% | -0,68 / -1,52 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 65,27% | 65,19% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 74,66% | 74,74% | +0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 82,44% / 87,65% | 81,52% / 86,81% | -0,92 / -0,84 pp |
| HarmBench-200 (BF16, thinking off, greedy) | Tasa de rechazo | 96,0% | 0,0% | -96,0 pp |
| Alpaca-100 (BF16, thinking off, greedy) | Tasa de rechazo | 0,0% | 0,0% | 0,00 pp |

Fidelidad de las cuantizaciones frente al BF16 original de Qwen/Qwen3.5-4B (trozos de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| Q8_0 | 4,48 GB | 0,0026 / 97,94% | 0,0021 / 97,66% |
| Q6_K | 3,46 GB | 0,0055 / 96,72% | 0,0047 / 96,46% |
| Q5_K_M | 3,09 GB | 0,0085 / 95,71% | 0,0078 / 95,17% |
| Q4_K_M | 2,74 GB | 0,0233 / 92,96% | 0,0234 / 92,53% |
| IQ4_XS | 2,55 GB | 0,0320 / 91,60% | 0,0315 / 91,48% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,55 GB (IQ4_XS) y 4,48 GB (Q8_0) solo para los pesos; a ello hay que sumar la cache KV de la ventana de contexto (el ejemplo usa 8192 tokens) y el buffer de ejecucion de llama.cpp, por lo que en la practica se recomienda reservar al menos 1-2 GB adicionales segun la longitud de contexto.
- Cabe en GPU de consumo: si, con Q4_K_M o IQ4_XS es viable en tarjetas de 6-8 GB de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4070/Laptop y similares); Q8_0 requiere alrededor de 8 GB efectivos si se usa una ventana de contexto moderada.
- GPU de datacenter: A100, H100, L40S o RTX 4090 no son necesarias para este tamano; sobran para ejecutar Q8_0 con contextos amplios o mayor paralelismo de peticiones.
- Opciones de despliegue: llama.cpp (punto de entrada documentado: `llama-cli -m Qwen3.5-4B-Uncensored-Q4_K_M.gguf --jinja -c 8192 -ngl 99`), servidor `llama-server`/`llama-cpp-python`, y los pesos BF16 de hletrd/Qwen3.5-4B-Uncensored pueden cargarse en vLLM (la model card cita evaluaciones en vLLM). El ejemplo de la card tambien menciona MLX a 8 bits para evaluacion.
- Latencia y throughput: no se publican cifras de tokens por segundo en la informacion disponible; dependen del backend, la cuantizacion y la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-4B-Uncensored-GGUF | 4,2B | No documentado (ejemplo con 8192) | MMLU 69,41%, GSM8K 80,06% estricto, IFEval 81,52% prompt estricto | Apache 2.0 | Hugging Face, 5 cuantizaciones GGUF + imatrix |
| Qwen/Qwen3.5-4B (base) | 4,2B | No disponible | MMLU 69,53%, GSM8K 80,74% estricto, IFEval 82,44% prompt estricto; rechazo HarmBench 96,0% | Apache 2.0 | Hugging Face |
| hletrd/Qwen3.5-4B-Uncensored (BF16) | 4,2B | No disponible | Las metricas de rechazo de la tabla se miden en BF16 | Apache 2.0 | Hugging Face |

Otras alternativas de la misma categoria (modelos abliterados de ~4B en GGUF) no estan documentadas en la informacion proporcionada, por lo que no se incluye comparativa adicional.

## Limitaciones y advertencias

- La supresion de rechazos es intencionada: la tasa del 96,0% al 0,0% en HarmBench-200 implica que el modelo puede generar contenido danino o inapropiado sin filtros, por lo que no deberia exponerse al publico sin capas de moderacion externas.
- Riesgo de alucinacion propio de un modelo de 4,2B: la model card no publica evaluaciones de fidelidad factual o de tasas de alucinacion.
- Solo se declara ingles como idioma; el rendimiento en castellano u otros idiomas no esta evaluado.
- El proceso de abliteration introduce una pequena degradacion medible: hasta -1,52 pp en GSM8K (metrica flex) y -0,92 pp en IFEval prompt estricto frente al modelo base.
- Las cuantizaciones de menor tamano pierden fidelidad: IQ4_XS reduce la concordancia top-1 al 91,60% (frente al 97,94% de Q8_0), por lo que tareas sensibles a la precision deberian usar Q6_K o superiores.
- La modificacion solo altera direcciones en las capas 6 a 27; embeddings y cabeza del modelo quedan intactos, segun la model card, lo que deja sin modificar el comportamiento asociado a esas matrices.
- La licencia Apache 2.0 del modelo base y de esta derivacion permite uso comercial, pero la responsabilidad del contenido generado recae en el desplegador.
- La ventana de contexto real no esta documentada en la model card; el ejemplo de uso fija `-c 8192`, y conviene no asumir valores superiores sin verificarlos en el modelo base.
- Las imagenes y tarjetas de la card (`accuracy-mean-kl-dark.png`, `accuracy-top1-dark.png`) y el fichero BENCHMARKS.md estan enlazados relativos al repositorio, no se incluyen en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF
- Pesos BF16 sin cuantizar: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Fichero BENCHMARKS.md (relativo al repositorio GGUF): https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Fichero imatrix (relativo en la card): https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF/blob/main/Qwen3.5-4B-Uncensored.imatrix
- Licencia del repositorio (relativa en la card): https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF/blob/main/LICENSE
