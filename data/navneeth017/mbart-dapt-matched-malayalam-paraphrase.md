# Navneeth017/mbart-dapt-matched-malayalam-paraphrase

## Resumen

`mbart-dapt-matched-malayalam-paraphrase` es un modelo seq2seq derivado de `facebook/mbart-large-50` (611 millones de parametros) afinado por Navneeth017 para la generacion de parafrasis en malayalam. Forma parte del trabajo *Malayalam Summarisation and Paraphrasing through Domain-Adaptive Pretraining* (SPELLL 2026), donde se evalua si el preentrenamiento adaptado al dominio (DAPT) con datos culturales aporta mejoras medibles frente a un control sin DAPT.

El modelo resuelve una tarea concreta de un idioma de bajos recursos: reescribir una frase en malayalam manteniendo su significado. Se entrena sobre el dataset `Navneeth017/Malayalam_paraphrasing` y se evalua sobre 7.767 pares retenidos, con resultados de BLEU 25,73, chrF 64,45 y BERTScore 95,67. Su relevancia es doble: por un lado ofrece un punto de partida practico para parafrasis en malayalam; por otro, el hallazgo central del paper es negativo, ya que ninguna de las variantes de DAPT documentadas supera de forma estadisticamente distinguible al control sin DAPT.

La arquitectura es la de mBART-50 large, un transformer encoder-decoder multilingue con 611.129.542 parametros y ventana de 512 tokens en el ejemplo de uso publicado. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50 large) |
| Parametros totales | 611.129.542 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en el ejemplo de la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | malayalam (`ml`, codigo `ml_IN`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | facebook/mbart-large-50 |
| Dataset de entrenamiento | Navneeth017/Malayalam_paraphrasing |
| Tamano del repositorio | 1,2 GB |
| Pipeline declarado | text-generation (en la practica, seq2seq) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/mbart-large-50`, un transformer encoder-decoder multilingue preentrenado con denoising objectives sobre 50 idiomas. Sobre esa base se aplica un ajuste fino para parafrasis en malayalam, con un tratamiento de DAPT (domain-adaptive pretraining) que, segun la model card, incorpora datos culturales. El paper asociado compara varias condiciones de DAPT contra un control sin DAPT dentro de la misma familia de modelos.

El resultado experimental principal es que ninguna de las variantes de DAPT produce una ganancia estadisticamente distinguible frente al control, evaluado con bootstrap emparejado al 95 % de confianza. Es decir, el modelo es funcional para parafrasis, pero la evidencia publicada no respalda que el DAPT aporte una mejora real sobre el ajuste fino estandar. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO (en un seq2seq de parafrasis no seria lo habitual).

## Capacidades

- Generacion de parafrasis en malayalam: reescritura de frases manteniendo el significado, con control de copia medido mediante self-BLEU.
- Generacion de texto seq2seq condicionada por idioma (`src_lang` y `tgt_lang` fijados a `ml_IN`).
- Decodificacion con busqueda por haces (`num_beams=4` en el ejemplo publicado).
- Trabajo con entradas de hasta 512 tokens (truncado en el ejemplo).
- No hay soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue limitada en la practica: aunque la base mBART-50 es multilingue, este ajuste esta orientado exclusivamente a malayalam.

## Casos de uso

- Generacion de parafrasis para aumento de datos: dado un corpus en malayalam, el modelo produce reformulaciones que amplian la diversidad lexica y sintactica de datasets de entrenamiento para tareas posteriores (clasificacion, resumen, traduccion).
- Normalizacion de consultas en buscadores en malayalam: reescribir una consulta de usuario en variantes equivalentes para mejorar el recall de un motor de busqueda o de un sistema de recuperacion.
- Redaccion asistida en malayalam: ofrecer al usuario alternativas de una frase para evitar repeticiones en textos largos, con la ventaja de que el modelo esta ajustado especificamente a la tarea.
- Generacion de variantes para evaluacion de sistemas NLP: crear conjuntos de pares fuente-parafrasis para medir robustez de clasificadores o sistemas de resumen en malayalam.
- Preprocesado en pipelines de resumen: el paper aborda conjuntamente resumen y parafrasis; el modelo puede usarse para reformular frases de un resumen candidato antes de una etapa de seleccion o puntuacion.
- Investigacion sobre DAPT en idiomas de bajos recursos: como artefacto reproducible del estudio SPELLL 2026, sirve para replicar el experimento de comparacion DAPT frente a control.
- Prototipado de asistentes de escritura en malayalam: integrado en una interfaz que sugiera reformulaciones de un parrafo, siempre con revision humana dado el riesgo de deriva semantica.

## Benchmarks y rendimiento

Resultados publicados en la model card (paper SPELLL 2026), sobre 7.767 pares de test retenidos:

| Metrica | Valor |
|---|---|
| BLEU | 25,73 |
| chrF | 64,45 |
| BERTScore | 95,67 |
| self-BLEU (salida frente a fuente) | 50,38 |

El self-BLEU mide la similitud entre la salida y la frase fuente; valores mas bajos indican menos copia literal. No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de parafrasis en malayalam, ni metricas de MMLU, HumanEval o GSM8K (no aplicables a esta tarea).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,4 GB solo para pesos (611 M parametros), mas overhead de activaciones y cache; en la practica, entre 3 y 4 GB.
- En fp16/bf16: alrededor de 1,2 GB de pesos, con un total estimado de 2 a 3 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090). En CPU es viable aunque mas lento.
- GPU recomendadas para produccion: A100, H100 o L4 para servir en lote; RTX 4090 o A10G para cargas moderadas.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (metodo documentado en la model card); tambien es compatible con TGI y con exportacion a ONNX. No hay GGUF publicado en el repositorio, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con `num_beams=4` y entradas de hasta 512 tokens, la decodificacion por haces incrementa el coste frente a decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mbart-dapt-matched-malayalam-paraphrase | 611 M | 512 tokens | Parafrasis en malayalam | MIT | Hugging Face (0 descargas, 0 likes) |
| facebook/mbart-large-50 | 611 M | 1024 tokens (mBART-50) | Traduccion multilingue y generacion seq2seq | MIT | Hugging Face, muy usado |
| facebook/mbart-large-50-many-to-many-mmt | 611 M | 1024 tokens | Traduccion multilingue | MIT | Hugging Face, muy usado |
| IndicBART | ~244 M | 512 tokens | Generacion y traduccion en idiomas indios | MIT | Hugging Face (AI4Bharat) |

La comparativa se limita a modelos de la misma familia o del mismo ambito linguistico; no se dispone de resultados de benchmarks de parafrasis en malayalam para el resto de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El hallazgo central del paper es negativo: el DAPT no aporta una mejora estadisticamente distinguible frente al control. No debe asumirse que este checkpoint sea mejor que un ajuste fino estandar de mBART-50 para parafrasis.
- Riesgo de copia: el self-BLEU de 50,38 indica que una parte sustancial de las salidas se parece a la fuente; en algunos casos el modelo puede devolver la frase original con cambios minimos.
- Riesgo de alucinacion y deriva semantica: como todo modelo generativo seq2seq, puede introducir cambios de significado, especialmente en frases largas o con terminologia especializada.
- Ventana de contexto de 512 tokens: las entradas mas largas se truncan, lo que afecta a parrafos completos.
- Cobertura linguistica restringida a malayalam; el ajuste no esta pensado para otros idiomas aunque la base sea multilingue.
- Repositorio practicamente sin uso comunitario (0 descargas, 0 likes al momento de la consulta), sin validacion independiente conocida.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de la licencia de `facebook/mbart-large-50` y citar el paper segun indica el autor.
- El pipeline declarado en el Hub es `text-generation`, pero el modelo es seq2seq; hay que cargarlo con `AutoModelForSeq2SeqLM` y no con clases de generacion causal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navneeth017/mbart-dapt-matched-malayalam-paraphrase
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset: https://huggingface.co/datasets/Navneeth017/Malayalam_paraphrasing
- Paper (SPELLL 2026, Springer CCIS vol. 3283): https://doi.org/10.1007/978-3-032-47180-2_15
