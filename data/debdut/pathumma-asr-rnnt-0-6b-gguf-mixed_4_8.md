# debdut/pathumma-asr-rnnt-0.6b-gguf-mixed_4_8

## Resumen

Pathumma ASR RNNT 0.6B (GGUF Mixed 4/8) es una cuantizacion en formato GGUF del modelo de reconocimiento automatico del habla `nectec/Pathumma-asr-rnnt-0.6b`, desarrollado originalmente por NECTEC (National Electronics and Computer Technology Center, Tailandia) y empaquetado por el usuario `debdut` para su uso con `transcribe-cpp`. El modelo emplea una arquitectura FastConformer-RNNT de aproximadamente 618 millones de parametros y esta disenado para transcripcion de voz, con soporte principal para tailandes y capacidad secundaria de ingles en escenarios de code-switching.

La relevancia de esta ficha radica en que se trata de una version cuantizada de un modelo ASR especializado en una lengua de bajos recursos como el tailandes, con un peso en disco de 529,8 MB que permite ejecutarlo en hardware modesto. La cuantizacion mezcla precisiones (`Q4_K` para las capas FFN y `Q8_0` para las capas de atencion), lo que reduce el tamano manteniendo la precision en los componentes mas sensibles del modelo.

No se dispone de informacion sobre el pipeline declarado, la licencia ni los idiomas oficiales en los metadatos del Hub, por lo que varios campos de esta ficha quedan marcados como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT (transducer) |
| Parametros totales | 618.048.001 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixto: Q4_K (FFN) y Q8_0 (atencion) |
| Idiomas soportados | Tailandes (`th`) y ingles (`en`, code-switching) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura FastConformer-RNNT, es decir, un encoder Conformer acelerado combinado con un decoder de tipo Recurrent Neural Network Transducer (RNNT). Este diseno es habitual en sistemas ASR modernos porque el transducer permite transcripcion streaming sin necesidad de un modelo de lenguaje externo, y la variante FastConformer reduce el coste computacional del encoder mediante downsampling de la secuencia de entrada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en modelos ASR). La version proporcionada es una cuantizacion GGUF con precision mixta: `Q4_K` en las capas feed-forward y `Q8_0` en las capas de atencion, una estrategia que prioriza la fidelidad de la atencion sobre el tamano total del archivo. El modelo esta empaquetado para su uso con `transcribe-cpp`, una implementacion en C++ para inferencia de modelos de transcripcion.

## Capacidades

- Transcripcion de voz a texto en tailandes como idioma principal.
- Reconocimiento de ingles en escenarios de code-switching (mezcla de tailandes e ingles en la misma locucion).
- Inferencia streaming gracias a la arquitectura RNNT (transducer).
- Ejecucion en CPU mediante `transcribe-cpp` y formato GGUF.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).
- No se ha documentado soporte de vision, audio multimodal ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de audio en tailandes en entornos con recursos limitados: el modelo, con 529,8 MB en disco, puede ejecutarse en CPU mediante `transcribe-cpp`, lo que lo hace adecuado para desplegar transcripcion local sin GPU en aplicaciones de dictado o grabacion de reuniones en tailandes.
- Procesamiento de conversaciones con code-switching tailandes-ingles: el modelo declara soporte para mezcla de idiomas, util en contextos laborales o academicos en Tailandia donde se alterna entre ambas lenguas.
- Integracion en pipelines de subtitulado offline: con un RTFx de 2,8, el modelo procesa audio a aproximadamente 2,8 veces la velocidad real en el entorno de benchmark del autor, suficiente para generar subtitulos por lotes.
- Prototipado de asistentes de voz para mercados tailandeses: al ser una version cuantizada y ligera, permite validar rapidamente un pipeline ASR antes de invertir en infraestructura mayor.
- Transcripcion de audio para analisis posterior con modelos de lenguaje: el texto generado puede alimentar pipelines de resumen, busqueda o clasificacion en tailandes.
- Evaluacion comparativa de cuantizaciones GGUF: esta ficha sirve como referencia de rendimiento (WER/CER, RTFx, tiempo de carga de 0,46 s) para comparar la cuantizacion mixta 4/8 frente a otras variantes del mismo modelo base.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano en disco | 529,8 MB |
| Memoria pico | no disponible |
| Tiempo de carga | 0,46 s |
| RTFx | 2,8 |
| WER global | 15,85 % |
| CER global | 4,53 % |
| WER ingles | 5,13 % |
| CER ingles | 2,73 % |
| WER tailandes | 77,78 % |
| CER tailandes | 6,24 % |

Los datos provienen de la model card del autor de la cuantizacion. Destaca la discrepancia entre el WER y el CER en tailandes (77,78 % frente a 6,24 %), un patron tipico en idiomas con escritura sin separacion explicita de palabras o con tokenizacion compleja, donde el error a nivel de palabra se dispara aunque el error a nivel de caracter sea bajo. No se dispone de comparativas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo GGUF ocupa 529,8 MB en disco, por lo que la huella en memoria es del orden de 0,5-1 GB segun el runtime.
- GPU recomendadas: no disponible; el modelo esta orientado a `transcribe-cpp`, que permite ejecucion en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM, aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: `transcribe-cpp` (runtime declarado en los tags del Hub). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 2,8 y tiempo de carga de 0,46 s segun el benchmark del autor; no se especifica el hardware utilizado para esas mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pathumma ASR RNNT 0.6B (GGUF Mixed 4/8) | 618 M | no disponible | WER global 15,85 %; CER global 4,53 % | no disponible | GGUF en Hugging Face |
| nectec/Pathumma-asr-rnnt-0.6b (upstream) | 618 M (aprox.) | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Otras variantes GGUF del mismo modelo | 618 M (aprox.) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de otros desarrolladores (por ejemplo, modelos ASR multilingues de gran alcance) en la informacion proporcionada.

## Limitaciones y advertencias

- El WER en tailandes es muy alto (77,78 %), aunque el CER es bajo (6,24 %); esto puede indicar problemas de segmentacion de palabras o de normalizacion en la evaluacion, y debe tenerse en cuenta al interpretar la calidad real de la transcripcion.
- La licencia no esta declarada en los metadatos del Hub, por lo que no se puede confirmar si el uso comercial esta permitido; es necesario consultar la licencia del modelo upstream `nectec/Pathumma-asr-rnnt-0.6b`.
- El modelo esta especializado en tailandes e ingles; no se ha documentado soporte para castellano ni otros idiomas.
- Al ser una cuantizacion mixta 4/8, puede existir una degradacion de precision respecto al modelo original en fp32/bf16, aunque no se han publicado metricas comparativas.
- El pipeline y los idiomas no estan declarados en los metadatos del Hub, lo que dificulta la integracion automatizada en herramientas que dependan de esos campos.
- El modelo esta empaquetado especificamente para `transcribe-cpp`; su uso con otros runtimes GGUF (como llama.cpp) no esta garantizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- Riesgo de alucinacion en audio con ruido, silencios largos o acentos no representados en el entrenamiento: no se han publicado analisis especificos al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/pathumma-asr-rnnt-0.6b-gguf-mixed_4_8
- Modelo upstream: `nectec/Pathumma-asr-rnnt-0.6b` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
