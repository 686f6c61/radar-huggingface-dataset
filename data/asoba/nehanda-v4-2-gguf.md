# asoba/nehanda-v4.2-GGUF

## Resumen

Nehanda v4.2 GGUF (identificado en el Hub como `asoba/nehanda-v4.2-GGUF`, generado a partir de `asoba/nehanda-v4.3-27B`) es una exportacion cuantizada en GGUF de un modelo causal de lenguaje de 27B de parametros desarrollado por asoba. Su proposito declarado es la sintesis fundamentada en evidencia: consume registros de fuentes ordenadas por credibilidad y produce una tesis factica que corrige premisas falsas, pondera fuentes y declara explicitamente cuando las fuentes no contienen la respuesta.

El modelo base deriva de `huihui-ai/Huihui-Qwen3.8-27B-abliterated` tras un curriculum QLoRA de cinco etapas (SFT y DPO) con el adaptador fusionado. Esta version se distribuye unicamente como exportacion de texto, sin proyector de vision, y esta pensada para inferencia local en una sola estacion de trabajo mediante llama.cpp y aplicaciones compatibles.

Su relevancia actual radica en dos factores: la disciplina epistemica como objetivo de entrenamiento (separacion explicita de lo conocido, lo inferido y lo desconocido) y su empaquetado en Q4_K_M/Q3_K_L con licencia Apache 2.0, lo que permite desplegar un 27B en GPU de consumo o en maquinas de memoria unificada sin dependencia de servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal (transformador), exportado en GGUF; linaje Qwen3.8-27B abliterated |
| Parametros totales | 27.320.697.856 (27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Entrenamiento con 2.048 tokens (etapas 1, 2 y 5) y 4.096 tokens (etapas 3 y 4); ejemplo de servicio con `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (4 bits K-quant) y Q3_K_L |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base 16 bits) |
| Tamano del repositorio | 65,8 GB |
| Libreria | gguf (llama.cpp) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje causal de tipo transformador de 27B de parametros. El linaje declarado parte de `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, sobre el que se aplico un curriculum QLoRA de cinco etapas combinando SFT y DPO, con fusion posterior del adaptador en el checkpoint de 16 bits denominado `asoba/nehanda-v4.3-27B`. El entrenamiento se realizo con secuencias de hasta 2.048 tokens en las etapas 1, 2 y 5, y de hasta 4.096 tokens en las etapas 3 y 4. No se informa del numero total de tokens de entrenamiento ni de la composicion del dataset.

La exportacion GGUF se genero desde el checkpoint fusionado en 16 bits con la funcion `save_pretrained_gguf(..., "q4_k_m")` de Unsloth. El modelo fue entrenado con un formato de texto plano `### Task / ### Response`, sin plantilla de chat y sin token BOS, por lo que el endpoint de Completions reproduce con mayor fidelidad el setup de entrenamiento y evaluacion. La model card menciona etiquetas think para el modo de razonamiento, desactivables mediante `--chat-template-kwargs '{"enable_thinking": false}'` en llama-server. Esta exportacion es solo de texto: no incluye proyector de vision.

## Capacidades

- Generacion de texto en formato de sintesis de investigacion sobre registros de fuentes ordenadas.
- Disciplina epistemica: correccion explicita de premisas falsas o no soportadas antes de responder, y separacion entre lo conocido, lo inferido y lo desconocido.
- Sintesis RAG ponderada por credibilidad: prioriza la evidencia mas fuerte frente a priors debiles.
- Preservacion de conflictos entre fuentes en lugar de forzar una respuesta unica.
- Citacion inline de titulos de fuente entre corchetes.
- Reduccion de invencion de hechos, fechas, estadisticas y citas, segun el diseno declarado.
- Modo de razonamiento controlable (etiquetas think, desactivables por parametro de plantilla).
- Compatibilidad con el servidor OpenAI-compatible de llama.cpp, y con LM Studio, Jan y Ollama.
- Capacidades multilingues: no disponible.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Vision, audio y otras modalidades: no disponibles (exportacion exclusivamente de texto).

## Casos de uso

- Sintesis de investigacion profunda: el modelo recibe un conjunto de articulos y registros ordenados por credibilidad y devuelve una tesis factica con citas inline entre corchetes, lo que se ajusta directamente a su entrenamiento en formato `### Task / ### Response`.
- Pipelines RAG autocontenidos: desplegado con llama-server en una estacion local, se integra como ultimo paso de un pipeline de recuperacion que entrega fragmentos rankeados y exige respuesta con citas y conflictos preservados.
- Analisis de inteligencia economica: con fuentes mixtas (datos economicos, resumenes, noticias), el modelo compara cifras divergentes y presenta ambas posiciones con su peso de credibilidad en lugar de elegir una sola.
- Verificacion de afirmaciones: como verificador de premisas en un flujo editorial o de fact-checking, el modelo corrige errores del usuario antes de continuar, segun la instruccion de sistema documentada.
- Asistencia a analistas con soberania de datos: al ejecutarse en local con llama.cpp sobre GPU unica o memoria unificada, permite procesar documentacion sensible sin salida a servicios de terceros.
- Entornos de investigacion sin filtros heredados: la base abliterated elimina comportamientos de rechazo heredados de los desarrolladores originales, lo que encaja en flujos de investigacion academica que requieren evaluar el contenido sin bloqueos.
- Prototipado rapido en aplicaciones GGUF: carga directa desde el Hub con `ollama run hf.co/asoba/nehanda-v4.3-GGUF:Q4_K_M` o con LM Studio/Jan para pruebas de escritorio.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalle |
|---|---|---|
| google/FACTS-grounding-public | 87,21% (750/860) | Medido en el modelo base fusionado de 16 bits, no en los GGUF; voto mayoritario de 3 jueces (gemini-3.5-flash-lite 95,93%, gpt-4o-mini 73,60%, claude-sonnet-5 63,72%); 48,49% unanime |
| Comparacion con Nehanda v3.1 | 82,21% | Mejora de +5,00 puntos porcentuales |
| MMLU, HumanEval, GSM8K | no disponible | No publicados en la informacion proporcionada |

Nota: la model card indica expresamente que FACTS Grounding no se ha evaluado de forma separada sobre las cuantizaciones Q4_K_M ni Q3_K_L.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card describe un export de 4 bits pensado para caber en una unica GPU de estacion de trabajo o en una maquina de memoria unificada; no se publican cifras exactas de VRAM por cuantizacion. El repositorio completo ocupa 65,8 GB, aunque cada archivo individual de Q4_K_M es menor.
- GPU recomendadas: no se especifican modelos concretos en la documentacion; el flag `-ngl 99` descarga todas las capas a GPU, y se recomienda reducirlo si hay falta de VRAM.
- GPU de consumo: no se confirma compatibilidad con tarjetas concretas; el criterio operativo es la VRAM disponible frente al tamano del archivo de cuantizacion elegido.
- Opciones de despliegue: llama-server y llama-cli (build reciente de llama.cpp), LM Studio, Jan y Ollama.
- Latencia y throughput estimados: no disponibles.

Ejemplo de servicio documentado por el autor:

```shell
llama-server \
  -hf asoba/nehanda-v4.3-GGUF:Q4_K_M \
  --alias nehanda-v4.3-27b \
  -c 8192 \
  -ngl 99 \
  --host 127.0.0.1 --port 8080 \
  --jinja \
  --chat-template-kwargs '{"enable_thinking": false}'
```

El contexto de 8.192 tokens deja margen para entradas de fuentes rankeadas mas una respuesta de 1.024 tokens, dado que el entrenamiento uso secuencias de hasta 4.096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (entrenamiento) | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nehanda v4.2/v4.3 GGUF | 27B | 2.048-4.096 tokens | FACTS Grounding 87,21% (base 16 bits) | Apache 2.0 | GGUF en Hub, texto |
| Nehanda v3.1 | no disponible | no disponible | FACTS Grounding 82,21% | no disponible | no disponible |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B | no disponible | no disponible | no disponible | Hub |
| asoba/nehanda-v4.3-27B | 27B | 2.048-4.096 tokens | FACTS Grounding 87,21% | Apache 2.0 | safetensors 16 bits |

No se dispone de datos publicados de terceros en la informacion proporcionada para comparar frente a otros modelos de 27B de la misma categoria.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al checkpoint fusionado de 16 bits; no hay evaluacion independiente de las cuantizaciones Q4_K_M ni Q3_K_L, por lo que el rendimiento real convertido puede degradarse respecto al 87,21%.
- La longitud de entrenamiento es de hasta 4.096 tokens; contextos mayores quedan fuera de la distribucion de entrenamiento y su calidad no esta garantizada.
- El formato de entrenamiento es texto plano `### Task / ### Response`, sin plantilla de chat ni BOS; usar el endpoint de Completions reproduce mejor el setup, y los endpoints de Chat pueden introducir deriva de formato.
- El modelo no esta evaluado en un benchmark multilingue y los idiomas soportados no se declaran.
- Riesgo de alucinacion: aunque el diseno persigue evitar invencion de hechos, fechas y citas, no existen garantias formales; conviene verificar citas en produccion.
- La base declarada como abliterated elimina comportamientos de rechazo heredados; implicaciones de seguridad y cumplimiento deben evaluarse por el operador antes de un despliegue.
- Exportacion solo de texto: sin capacidades de vision ni de audio.
- La model card de este repositorio se refiere a `nehanda-v4.3-GGUF` mientras que el identificador del Hub es `nehanda-v4.2-GGUF`; conviene verificar la correspondencia exacta entre version y archivos descargados.
- Soporte de tool calling y de flujos de agente multi-paso no documentado.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de la ascendencia albertada/abliterated al distribuirlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/asoba/nehanda-v4.2-GGUF
- Modelo base (16 bits): https://huggingface.co/asoba/nehanda-v4.3-27B
- Seccion Design Choice (abliterated base): https://huggingface.co/asoba/nehanda-v4.3-27B#design-choice-abliterated-base
- Homepage: https://asoba.co
- Substack Power Brief: https://asobapowerbrief.substack.com/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Benchmark referenciado: google/FACTS-grounding-public (no se proporciona URL directa en la informacion disponible)
