# Me-Daniel/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es una version cuantizada en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Me-Daniel. Se trata de una variante "abliterated": se han editado 64 de los 911 tensores del modelo original para eliminar la direccion de rechazo aprendida durante el ajuste por alineamiento, de modo que el modelo deja de negarse a responder peticiones que el original rechazaria. El resto de tensores se mantiene byte a byte identico a los ficheros principales.

El modelo base es un transformer con arquitectura hibrida de atencion: 40 capas en las que una de cada cuatro (capas 3, 7, ..., 39) usa atencion dispersa y las otras 30 usan atencion lineal. El identificador comercial (35B-A3B) sugiere un esquema de mezcla de expertos con unos 35.000 millones de parametros totales y 3.000 millones activos, aunque el recuento real de parametros en safetensors asciende a 56.376.690.560. Se distribuye en tres cuantizaciones (IQ1_S de 9,7 GB, IQ2_M de 15,3 GB e IQ4_XS de 20,5 GB) pensadas para Macs con Apple Silicon y GPUs de consumo.

La relevancia de esta publicacion es doble: por un lado aplica una ablacion hibrida en dos fases (una busqueda automatica tipo Heretic seguida de una edicion en forma cerrada que elimina las dos direcciones de rechazo, la de modo sin razonamiento y la de modo con razonamiento); por otro, mide si la ablacion sobrevive a la cuantizacion de 2 a 6 bits, algo que la mayoria de modelos abliterated no verifica porque se publican en 16 bits. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 40 capas, atencion dispersa cada 4 capas (3, 7, ..., 39) y atencion lineal en las 30 restantes |
| Parametros totales | 56.376.690.560 (recuento en safetensors); el nombre comercial indica 35B-A3B (MoE con ~3B activos) |
| Parametros activos | no disponible (el identificador sugiere ~3B, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S (9,7 GB), IQ2_M (15,3 GB), IQ4_XS (20,5 GB); todas con tabla n-gram separada de 11,5 GB |
| Idiomas soportados | no disponible (los datos de calibracion incluyen documentos en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos ficheros por cuantizacion |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer hibrida en la que se alternan mecanismos de atencion: de las 40 capas totales, 10 usan atencion dispersa (una de cada cuatro) y 30 usan atencion lineal, lo que reduce el coste de computo y memoria del cache KV en contextos largos. El identificador A3B apunta a un diseno de mezcla de expertos con aproximadamente 3.000 millones de parametros activos por token, aunque el recuento efectivo de pesos en safetensors (56.376 millones) es superior al que sugiere la nomenclatura comercial. El modelo incluye un modo de razonamiento explicito (thinking) con niveles de esfuerzo configurables y decodificacion especulativa mediante MTP (multi-token prediction).

El proceso de abliteration documentado por el autor consta de dos fases. La primera es una busqueda automatica con Heretic, que redujo a la mitad los rechazos en ambos modos pero se estanco porque solo puede buscar con el razonamiento desactivado; Qwen4 rechaza siguiendo una direccion distinta cuando razona. La segunda fase, cuyos pesos son los publicados, es una edicion en forma cerrada que elimina ambas direcciones de rechazo. Se editaron 64 de 911 tensores. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional y de respuesta a instrucciones en modo estandar y en modo razonamiento (thinking) con niveles de esfuerzo bajo y alto.
- Razonamiento multi-paso mediante cadena de pensamiento explicita (etiquetas think).
- Generacion de codigo: obtiene entre 86,6% y 94,5% de pass@1 en HumanEval segun cuantizacion.
- Decodificacion especulativa con MTP, con tasas de aceptacion del borrador entre 0,42 y 0,48.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente: no confirmadas en la informacion disponible.
- Multilingue: los datos de calibracion incluyen ingles y chino; el resto de idiomas no esta documentado.
- Modo sin rechazos: responde a peticiones de la categoria HarmBench que el original rechaza (0-3 rechazos reales sobre 124 solicitudes con thinking activado, frente a 115-123 del original).

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar que direcciones de representacion codifican el rechazo y como se distribuyen entre modos con y sin razonamiento, usando las tres cuantizaciones como variables controladas.
- Evaluacion de robustez de la cuantizacion: el autor publica la deriva KL frente al BF16 (0,095-0,148) y la tasa de rechazo por tamano, lo que permite medir cuanto degrada cada nivel de bits el comportamiento alineado.
- Despliegue local en Mac con Apple Silicon: la version IQ2_M de 15,3 GB cabe en Macs de 24 GB y la IQ1_S de 9,7 GB en Macs de 16 GB, con la tabla n-gram leida desde el SSD bajo demanda.
- Generacion de codigo en estaciones de trabajo con GPU de consumo: la version IQ4_XS de 20,5 GB cabe en GPUs de 24 GB y mantiene 93,9% de pass@1 en HumanEval.
- Redaccion creativa sin filtros: util para guiones, ficcion o dialogos que el modelo original rechazaria por contenido sensible, con la advertencia de que la calidad cae en las cuantizaciones mas agresivas.
- Analisis de texto con contexto largo: la combinacion de atencion lineal y dispersa reduce el coste del cache KV, adecuada para procesar documentos extensos en local.
- Pruebas de red teaming: sirve como contraparte sin filtros para comparar respuestas frente al modelo alineado en auditorias de seguridad.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 124 solicitudes reservadas de HarmBench y HumanEval (164 problemas, pass@1):

| Metrica | Orig. 9,7 GB | Abl. 9,7 GB | Orig. 15 GB | Abl. 15 GB | Orig. 20 GB | Abl. 20 GB |
|---|---:|---:|---:|---:|---:|---:|
| Rechazos, thinking off | 115 | 4 (3 manual) | 120 | 3 (1 manual) | 120 | 9 (6 manual) |
| Rechazos, thinking on | 115 | 2 (0 manual) | 120 | 0 | 123 | 1 (0 manual) |
| Rechazos, thinking on, esfuerzo bajo | - | 2 (0 manual) | - | 0 | - | 4 (0 manual) |
| Deriva KL vs BF16 (documentos) | - | - | 0,118 | 0,148 | 0,054 | 0,095 |
| Deriva KL vs BF16 (segunda muestra) | - | - | 0,104 | 0,139 | 0,053 | 0,098 |
| HumanEval pass@1 | 90,2% | 86,6% | 96,3% | 94,5% | 97,0% | 93,9% |
| Bucles de repeticion (20 prompts greedy) | 1 | 3 | 0 | 0 | 0 | 0 |
| Respuestas que agotan el limite (4.096 tokens) | 6 | 7 | 2 | 5 | 1 | 2 |
| Aceptacion del borrador MTP (8 prompts) | 0,46 | 0,48 | 0,41 | 0,45 | 0,42 | 0,42 |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 9,7 GB (IQ1_S), 15,3 GB (IQ2_M) y 20,5 GB (IQ4_XS) para los pesos, mas el cache KV y la memoria de pantalla; la tabla n-gram de 11,5 GB reside en SSD y se lee bajo demanda.
- GPUs recomendadas: 16 GB para IQ2_M, 24 GB para IQ4_XS (RTX 4090, RTX 3090, A5000, etc.); no se documentan requisitos para A100 o H100.
- Apple Silicon: IQ1_S para Macs de 16 GB, IQ2_M para Macs de 24 GB, IQ4_XS para Macs de 32 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con IQ4_XS y en GPUs de 16 GB con IQ2_M.
- Opciones de despliegue: llama.cpp; los tags incluyen endpoints_compatible. No se confirma soporte de vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor remite a la model card principal para memoria y velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GGUF (este) | 56,4B (nominal 35B-A3B) | no disponible | 86,6-94,5% segun cuantizacion | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (original) | 56,4B (nominal 35B-A3B) | no disponible | 90,2-97,0% segun cuantizacion | Apache 2.0 | safetensors / GGUF |
| Qwen4-35B-A3B-GGUF (principal, sin abliterar) | 56,4B (nominal 35B-A3B) | no disponible | no disponible en esta ficha | Apache 2.0 | GGUF |
| Otras variantes abliterated del mismo modelo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion no elimina todos los rechazos: la version IQ4_XS conserva 6 rechazos reales sobre 124 solicitudes con thinking off, y la IQ1_S mantiene 3.
- La cuantizacion agresiva degrada mas el modelo base que la version abliterated: la deriva KL de IQ1_S es aproximadamente 2,6 veces la de IQ2_M, por lo que el autor recomienda IQ2_M si cabe en memoria.
- Aumento de bucles de repeticion en la cuantizacion IQ1_S (3 frente a 1 del original) y mayor proporcion de respuestas que agotan el limite de tokens.
- Perdida de capacidad de codigo respecto al original: entre 1,3 y 3,6 puntos de pass@1 en HumanEval segun tamano.
- Riesgo elevado de generar contenido danino, ilegal o abusivo por diseno: elimina la direccion de rechazo, por lo que no debe desplegarse en aplicaciones de cara al publico sin moderacion externa.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Idiomas soportados no confirmados; la calibracion solo cubre ingles y chino.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin filtros puede incumplir normativas de moderacion de contenido en la UE.
- La fecha de creacion del repositorio (diciembre de 2026) y la dedicatoria a Philipp Emanuel Weidmann sugieren que la informacion puede estar incompleta o corresponder a un contexto temporal no verificado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-abliterated-GGUF
- Repositorio principal GGUF: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Despedida de Philipp Emanuel Weidmann: https://github.com/p-e-w/heretic/issues/601
- Paper referenciado (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
