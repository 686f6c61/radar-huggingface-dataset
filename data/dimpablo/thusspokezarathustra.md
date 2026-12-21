# dimpablo/ThusSpokeZarathustra

## Resumen

ThusSpokeZarathustra es un modelo de lenguaje compacto de 12,3 millones de parametros publicado por el usuario dimpablo en Hugging Face. Se presenta como un modelo destilado de un profesor de difusion discreta (`DLMForMD`, basado en MiniMind-Diffusion) hacia una arquitectura causal Qwen3 en formato GGUF, orientado a la generacion de texto en avestan (transliteracion latina estandar) y en osetio (cirilico), con el ruso como tercer idioma declarado.

El modelo forma parte de un paquete mas amplio que incluye una base de datos relacional de la Avesta (`avesta.db`), diccionarios de paralelismos avestan-osetio, un checkpoint del profesor de difusion y una demo web interactiva sobre la Yasna 44. Su proposito declarado es la investigacion de paralelismos linguisticos historicos entre el avestan y el osetio, incluyendo la generacion de continuaciones de versos canonicos y de una variante simplificada denominada "Simple Avestan".

Es relevante por su enfoque poco habitual: modelos de difusion discreta destilados a arquitecturas causales para lenguas historicas de muy bajos recursos, con un tamano lo suficientemente pequeno (12,3 M de parametros, repositorio de 0,1 GB) para ejecutarse en CPU a velocidades declaradas de 220-270 tokens por segundo. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen3 (`Qwen3ForCausalLM`) obtenido por transferencia isomorfa de pesos desde un transformer de difusion enmascarada bidireccional (`MiniMind-Diffusion` / `DLMForMD`) y posterior destilacion (`CrossDLM`) |
| Parametros totales | 12.342.912 (aproximadamente 12,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 y Q8_0 (archivos GGUF publicados) |
| Idiomas soportados | Avestan (`ae`), osetio (`os`), ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`ThusSpokeZarathustra-F16.gguf`, `ThusSpokeZarathustra-Q8_0.gguf`); checkpoint del profesor en PyTorch (`avesta_dlm_ft_final.pth`) y tokenizador BPE propio (`tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo parte de un transformer de difusion enmascarada bidireccional (`DLMForMD`, de la familia MiniMind-Diffusion) y realiza una transferencia isomorfa de pesos a un esqueleto causal Qwen3 (`Qwen3ForCausalLM`), seguida de un proceso de destilacion denominado `CrossDLM`. El resultado es un modelo causal convencional en formato GGUF, compatible con `llama.cpp`, que conserva el comportamiento generativo aprendido por el profesor de difusion. El tokenizador es un BPE propio entrenado sobre el corpus, no el tokenizador estandar de Qwen3.

El entrenamiento se describe como realizado en regimen de datos limitados ("data-constrained regime") sobre un corpus pequeno de textos avesticos y paralelismos con el osetio. Las fuentes citadas son el Corpus Avesticum Berolinense (CAB) para morfologia y textos, y MiniMind / MiniMind-Diffusion (Jingyao Gong) para la arquitectura del profesor y la transferencia de pesos. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card tambien menciona una base de datos relacional (`avesta.db`) con textos canonicos, analisis morfologico CAB, diccionarios bilingues y una tabla de cognados iranios, asi como ficheros TSV de paralelismos fonetico-semanticos avestan-osetio (PMI e IPA).

## Capacidades

- Generacion de texto en avestan con transliteracion latina estandar, incluyendo continuacion de versos canonicos.
- Generacion de "Simple Avestan", una variante simplificada puenteada mediante cognados del osetio.
- Generacion de espejos foneticos en osetio cirilico.
- Aceptacion de texto avestan sin diacriticos en la entrada (por ejemplo, `tat thwa peresa ahura mazda`).
- Conversacion basica (etiqueta `conversational` en el Hub) y compatibilidad con endpoints.
- Capacidad multilingue limitada a los tres idiomas declarados: avestan, osetio y ruso.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en linguistica historica: generacion de hipotesis de continuacion de versos avesticos para comparar con el corpus CAB y estudiar patrones morfologicos y formulaicos.
- Estudio de paralelismos avestan-osetio: el modelo puede producir espejos foneticos en osetio cirilico que se contrastan con los ficheros `avesta_to_oss_pmi.tsv` e `avesta_to_oss_ipa.tsv` para validar o refutar cognados.
- Docencia y divulgacion: generacion de glosas en "Simple Avestan" para explicar pasajes de la Avesta a hablantes de osetio, aprovechando el puente de cognados.
- Demos interactivas ligeras: su tamano (12,3 M de parametros, Q8_0) permite ejecutarlo en CPU a 220-270 tokens por segundo, lo que lo hace adecuado para paginas web o talleres sin GPU, como la demo `yasna44_for_friend.html`.
- Procesamiento de texto avestan sin diacriticos: normalizacion y generacion de variantes con transliteracion completa a partir de entradas simplificadas.
- Experimentacion con destilacion de difusion a causal: el paquete incluye el profesor `DLMForMD` y el tokenizador, por lo que sirve como caso de estudio reproducible de transferencia isomorfa de pesos y destilacion `CrossDLM`.
- Generacion de material de referencia para diccionarios: produccion de formas osetias candidatas para ampliar tablas de cognados, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento declarado es la velocidad de inferencia en CPU: aproximadamente 220-270 tokens por segundo con los GGUF publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q8_0 y F16, dado que el modelo tiene 12,3 M de parametros (el repositorio completo ocupa 0,1 GB).
- GPU recomendadas: no es necesario GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) lo ejecuta con holgura. No se requieren A100 ni H100.
- Cabe en cualquier GPU consumer y tambien en CPU, que es el escenario declarado por el autor.
- Opciones de despliegue: `llama.cpp` (`llama-completion` con `-no-cnv` en los ejemplos de la model card); el Hub marca compatibilidad con endpoints. No se documenta soporte explicito de vLLM, Ollama ni TGI.
- Latencia y throughput: 220-270 tokens por segundo en CPU segun el autor; no se proporcionan datos de latencia ni de throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con modelos de la misma categoria. Como referencia estructural, el modelo se apoya en MiniMind-Diffusion y en Qwen3 como esqueleto causal, pero no se han publicado metricas comparativas frente a ellos ni frente a otros modelos especializados en lenguas historicas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThusSpokeZarathustra | 12,3 M | No disponible | Apache 2.0 | GGUF en Hugging Face |
| MiniMind-Diffusion (profesor) | No disponible | No disponible | No disponible | Citado como fuente |
| Qwen3 (esqueleto causal) | No disponible en la informacion | No disponible | No disponible | Citado como arquitectura base |

## Limitaciones y advertencias

- Riesgo alto de alucinacion: el entrenamiento se realizo en regimen de datos limitados y el modelo puede generar formas avesticas o setias gramaticalmente plausibles pero inexistentes; toda salida debe contrastarse con el corpus CAB.
- Sesgos y calidad linguistica: al ser un modelo de 12,3 M de parametros, su competencia se limita a los patrones del corpus pequeno de entrenamiento; no debe usarse como autoridad filologica.
- Contexto limitado: no se especifica la longitud de contexto, y el entrenamiento en regimen de datos limitados sugiere ventanas cortas; no es adecuado para documentos largos.
- Cobertura idiomatica restringida a avestan, osetio y ruso; no hay soporte multilingue general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud de las salidas ni sobre derechos de terceros en los textos fuente (CAB).
- Madurez del proyecto: 0 descargas y 0 likes en el Hub, creado y actualizado el 20 de diciembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- El tokenizador es un BPE propio, por lo que no es intercambiable con el de Qwen3 y puede requerir configuracion especifica en herramientas de despliegue.
- No se documentan soporte de tool calling, agentes ni modo de razonamiento; no es apto para pipelines que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimpablo/ThusSpokeZarathustra
- Corpus Avesticum Berolinense (CAB): no disponible (citado en la model card sin URL)
- MiniMind / MiniMind-Diffusion (Jingyao Gong): no disponible (citado en la model card sin URL)
- Demo web `yasna44_for_friend.html`: incluida en el repositorio del modelo, sin URL publica independiente
