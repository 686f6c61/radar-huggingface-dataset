# Juanpab07/beto-16-ner-spanish-2026_JP07

## Resumen

`beto-16-ner-spanish-2026_JP07` es un modelo de reconocimiento de entidades nombradas (NER) en espanol, obtenido mediante fine-tuning de `dccuchile/bert-base-spanish-wwm-uncased` (BETO) sobre el corpus `eriktks/conll2002`. Lo publica el usuario Juanpab07 en Hugging Face como un experimento de entrenamiento generado con la libreria `transformers` (pipeline `token-classification`), con 109.267.209 parametros y un repositorio de 0,4 GB en formato safetensors.

El modelo resuelve la tarea de etiquetado de tokens a nivel de entidad sobre texto en espanol: identifica y clasifica menciones de personas, organizaciones y lugares, entre otras categorias presentes en CoNLL-2002. Su relevancia es acotada: se trata de un checkpoint de investigacion o prueba, con 34 descargas y sin documentacion tecnica completada, por lo que debe evaluarse como una linea base reproducible mas que como un modelo listo para produccion.

La model card declara metricas de evaluacion sobre el conjunto de validacion (F1 de 0,8353, precision de 0,8316, recall de 0,8391 y accuracy de 0,9643), pero no incluye descripcion del modelo, usos previstos, limitaciones ni detalles del conjunto de datos, que aparecen como "More information needed".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only), base `dccuchile/bert-base-spanish-wwm-uncased` |
| Parametros totales | 109.267.209 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BETO base usa habitualmente 512 tokens, dato no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | espanol (`es` segun la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Dataset de entrenamiento | eriktks/conll2002 |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers 5.24.1 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de BETO (`bert-base-spanish-wwm-uncased`), un encoder BERT preentrenado con whole word masking sobre corpus en espanol. La cabeza de clasificacion es de tipo token classification, adecuada para etiquetado BIO de entidades nombradas. No hay innovaciones arquitectonicas: se trata de un ajuste supervisado estandar sobre el dataset CoNLL-2002 en espanol.

Los hiperparametros declarados son: learning rate 2e-05, batch de entrenamiento y evaluacion de 16, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal, 6 epocas y precision mixta nativa (AMP). El entrenamiento se ejecuto con PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3. La curva de validacion muestra sobreajuste moderado a partir de la epoca 3: la perdida de validacion baja hasta 0,1357 en la epoca 2 y sube hasta 0,1771 en la epoca 6, mientras que el F1 mejora de forma marginal (0,8234 en la epoca 2 frente a 0,8353 en la epoca 6). No se documenta el uso de tecnicas de regularizacion adicionales, RLHF ni decodificacion especulativa.

## Capacidades

- Etiquetado de entidades nombradas en espanol sobre texto plano (personas, organizaciones, lugares y categorias definidas por el esquema de CoNLL-2002).
- Clasificacion a nivel de token con salida BIO, integrable en pipelines de extraccion de informacion.
- Procesamiento de texto en espanol exclusivamente; no se declaran capacidades multilingues.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas: es un modelo encoder-only de clasificacion.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (etiquetas think), vision ni audio.

## Casos de uso

- Extraccion de entidades en documentos legales o administrativos en espanol: el modelo puede etiquetar nombres de personas, organismos y localidades en contratos o expedientes para alimentar un indice estructurado, aprovechando su F1 de 0,8353 en validacion.
- Anonimizacion previa a comparticion de datos: al detectar menciones de personas y organizaciones, puede servir como primer filtro para sustituir entidades por marcadores antes de publicar textos, aunque requiere revision humana por su tasa de error.
- Enriquecimiento de noticias y articulos: extraccion de entidades para construir grafos de conocimiento o etiquetas tematicas en un CMS, usando el pipeline `token-classification` de `transformers` con inferencia por lotes.
- Linea base en investigacion de NER en espanol: punto de partida reproducible (semilla 42, hiperparametros documentados) para comparar tecnicas de fine-tuning o esquemas de etiquetado alternativos sobre CoNLL-2002.
- Preprocesado para sistemas de busqueda: indexar entidades detectadas en un corpus para mejorar la recuperacion por nombre de persona u organizacion, con un coste de inferencia bajo al ser un BERT base.
- Clasificacion de menciones en formularios o correos: detectar lugares y organizaciones en texto libre de atencion al cliente para enrutar tickets, siempre con validacion posterior por la ausencia de documentacion sobre dominios fuera de CoNLL-2002.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor (conjunto de evaluacion, no benchmark estandar comparativo). El `model-index` declara una entrada sin resultados (`results: []`).

| Metrica | Valor (epoca 6) |
|---|---|
| Loss | 0,1771 |
| Precision | 0,8316 |
| Recall | 0,8391 |
| F1 | 0,8353 |
| Accuracy | 0,9643 |

Evolucion por epoca declarada por el autor:

| Epoca | Validation loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|
| 1 | 0,1420 | 0,7985 | 0,7694 | 0,7837 | 0,9578 |
| 2 | 0,1357 | 0,8217 | 0,8251 | 0,8234 | 0,9635 |
| 3 | 0,1401 | 0,8207 | 0,8459 | 0,8331 | 0,9641 |
| 4 | 0,1580 | 0,8101 | 0,8264 | 0,8182 | 0,9625 |
| 5 | 0,1754 | 0,8326 | 0,8321 | 0,8323 | 0,9643 |
| 6 | 0,1771 | 0,8316 | 0,8391 | 0,8353 | 0,9643 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,45 GB de pesos (109 M de parametros), mas overhead de activaciones; en FP16/BF16 alrededor de 0,22 GB.
- Cabe con holgura en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequenos.
- GPU recomendadas para produccion de alto throughput: A100, H100 o L4, aunque el modelo es lo suficientemente pequeno para servirse en T4.
- Opciones de despliegue: `transformers` con pipeline `token-classification`, servidores de inferencia compatibles con endpoints (`endpoints_compatible` en los tags), y exportacion a ONNX si se necesita. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a modelos encoder-only de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beto-16-ner-spanish-2026_JP07 | 109,3 M | no disponible | NER en espanol (CoNLL-2002) | no disponible | Hugging Face, 34 descargas |
| dccuchile/bert-base-spanish-wwm-uncased (BETO base) | ~110 M | 512 (habitual) | Modelo base preentrenado en espanol | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Modelos NER en espanol basados en BETO o RoBERTa | ~110-125 M | 512 (habitual) | NER en espanol | variable segun autor | Hugging Face |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La model card esta incompleta: las secciones de descripcion, usos previstos, limitaciones y datos de entrenamiento indican "More information needed".
- La licencia no esta declarada, lo que impide confirmar si el uso comercial es admisible; debe consultarse con el autor antes de cualquier despliegue.
- El modelo se entrena sobre CoNLL-2002, un corpus periodistico de dominio acotado; su rendimiento fuera de ese dominio (texto clinico, legal, redes sociales) no esta evaluado y probablemente sea inferior.
- El sobreajuste observado a partir de la epoca 3 sugiere que la perdida de validacion empeora mientras el F1 apenas mejora; conviene validar sobre datos propios antes de usar el checkpoint final.
- Riesgo de alucinacion de entidades: como todo modelo NER, puede etiquetar falsos positivos o fragmentar menciones; se recomienda umbral de confianza y revision humana en flujos sensibles.
- Sesgos: no se documenta analisis de sesgos por genero, origen o etnia en las entidades detectadas.
- No soporta otros idiomas distintos del espanol segun la model card.
- Al ser un modelo encoder-only, no puede generar texto ni mantener conversaciones; no debe emplearse en tareas generativas.
- El numero de descargas (34) y likes (0) indica que no ha sido validado por la comunidad; tratese como experimento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juanpab07/beto-16-ner-spanish-2026_JP07
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased
- Dataset CoNLL-2002: https://huggingface.co/datasets/eriktks/conll2002
