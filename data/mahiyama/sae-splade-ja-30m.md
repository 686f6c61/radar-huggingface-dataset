# mahiyama/sae-splade-ja-30m

## Resumen

sae-splade-ja-30m es un codificador disperso aprendido (learned sparse retrieval) para japones, desarrollado por el usuario mahiyama y construido sobre el modelo base sbintuitions/modernbert-ja-30m. Su funcion principal es codificar consultas (queries) en vectores dispersos de 65.536 dimensiones que comparten el mismo espacio de caracteristicas que el codificador de documentos mahiyama/sae-splade-ja-310m, con el que se disena para funcionar en modo asimetrico. La idea es que la codificacion de documentos, costosa y reutilizable, se haga una sola vez con el modelo grande, mientras que la codificacion de consultas, que ocurre en cada busqueda, se delegue a este modelo pequeno.

El modelo emplea una arquitectura Transformer basada en ModernBERT japones, con una capa de salida de tipo SAETopKPooling que aplica una codificacion Top-K sobre un autoencoder disperso (SAE) y un max pooling sobre el texto. Con aproximadamente 36,7 millones de parametros en safetensors (la model card indica unos 54M incluyendo la capa de salida), es un modelo muy ligero pensado para despliegue en CPU: segun el autor, la codificacion de consultas en CPU tarda aproximadamente una sexta parte de lo que tarda sae-splade-ja-310m.

Su relevancia practica reside en la economia de computo en pipelines de recuperacion de informacion: permite reutilizar indices de documentos ya construidos con el modelo de 310M y acelerar la fase de consulta sin reindexar. La licencia MIT facilita su integracion en productos comerciales. Esta orientado exclusivamente al japones y su uso previsto es la recuperacion asimetrica, no la codificacion de documentos de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ModernBERT japones) + SAETopKPooling (codificacion Top-K sobre SAE y max pooling) |
| Parametros totales | 36.705.536 (safetensors); la model card indica unos 54M incluyendo la capa de salida (base ~37M + salida ~17M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens maximos de entrada (entrenado con hasta 1.024 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors; exportacion ONNX disponible en mahiyama/sae-splade-ja-30m-onnx |
| Dimensiones de salida | 65.536 (espacio de caracteristicas SAE compartido con sae-splade-ja-310m) |
| Similitud | producto escalar (dot product) |
| Framework | SparseEncoder de sentence-transformers (probado con 6.2.0) |
| Codificador de documentos previsto | mahiyama/sae-splade-ja-310m |
| Top-K por defecto | 40 dimensiones para consulta, 400 para documento (configurable) |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/modernbert-ja-30m, un Transformer ModernBERT de 256 dimensiones en la capa oculta final. Sobre esas representaciones se aplica la misma capa de salida SAE que emplea sae-splade-ja-310m: un codificador SAE de 65.536 x 768 que conserva solo las 16 caracteristicas de mayor valor por token y toma el maximo de cada caracteristica sobre todo el texto. Durante el entrenamiento se inserto una proyeccion lineal de 256 a 768 dimensiones, manteniendo congelados los pesos del codificador SAE. En los pesos publicados esa proyeccion queda plegada dentro del codificador SAE, formando una unica matriz de 65.536 x 256.

El entrenamiento es de tipo asimetrico y esta disenado en combinacion con sae-splade-ja-310m: las consultas se codifican con este modelo y los documentos con el grande. Los datos de entrenamiento, segun los tags de la model card, provienen de conjuntos como auto-wiki-qa, mqa-ja, mmarco-ja, miracl-retrieval, mrtydi, quiz-works, quiz-no-mori, amagasaki-qna, kosodate-faq-pairs-ja, anlp-meeting-retrieval, JMTEB, MINTARA y Wikipedia. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La innovacion tecnica principal es el uso compartido del espacio de caracteristicas SAE entre un codificador de consultas ligero y un codificador de documentos pesado, lo que permite reutilizar indices ya construidos.

## Capacidades

- Codificacion de consultas en vectores dispersos de 65.536 dimensiones para recuperacion de informacion en japones.
- Recuperacion asimetrica: consultas con este modelo y documentos con sae-splade-ja-310m, con puntuacion por producto escalar.
- Compatibilidad con indices de documentos ya construidos con sae-splade-ja-310m, sin necesidad de reindexar.
- Codificacion de documentos con encode_document, aunque con perdida notable de precision frente al modelo de 310M.
- Control del grado de dispersion mediante top-k configurable (40 para consulta y 400 para documento por defecto; 0 elimina el limite).
- Extraccion de caracteristicas (pipeline feature-extraction) y uso como SparseEncoder en sentence-transformers.
- Exportacion ONNX para inferencia mas rapida en CPU.
- Soporte de integracion con text-embeddings-inference y endpoints compatibles.
- Capacidades multilingues: limitadas al japones.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; es un modelo puramente de representacion.

## Casos de uso

- Busqueda semantica y lexica en japones sobre grandes corpus: se indexan los documentos una vez con sae-splade-ja-310m y cada consulta se codifica con este modelo ligero, reduciendo el coste de la fase de consulta a aproximadamente una sexta parte en CPU.
- Motores de busqueda interna en empresas japonesas: permite desplegar la codificacion de consultas en servidores sin GPU, manteniendo el indice de documentos construido con el modelo grande.
- Preguntas y respuestas sobre documentacion (RAG): la consulta del usuario se codifica en tiempo real con este modelo y se recuperan pasajes del indice de documentos, alimentando despues un modelo generativo.
- Atencion al cliente basada en FAQ: los pares pregunta-respuesta de conjuntos como kosodate-faq-pairs-ja o amagasaki-qna pueden indexarse con el modelo de 310M y las consultas de usuarios resolverse con este modelo de 30M.
- Recuperacion en dominios especializados como actas de reuniones (anlp-meeting-retrieval): el modelo permite buscar en transcripciones o actas indexadas previamente sin reindexar al cambiar el codificador de consultas.
- Despliegue en entornos con recursos limitados o en el borde: gracias a su tamano reducido y a la exportacion ONNX, puede ejecutarse en CPU para busqueda en aplicaciones moviles o de escritorio con corpus japoneses.
- Experimentacion e investigacion en recuperacion dispersa: sirve como codificador de consultas barato para comparar estrategias de recuperacion asimetrica frente a modelos densos o sparse tradicionales.

## Benchmarks y rendimiento

La model card incluye evaluacion en las 11 tareas de recuperacion de JMTEB v2 lite (denominado JMTEB-lite(v1) en MTEB), con nDCG@10. Los documentos se codificaron con hasta 8.192 tokens y las consultas sin truncar; se puntuaron los 1.000 mejores resultados por consulta. MultiLongDocRetrieval usa el split dev y el resto el test. La informacion proporcionada solo incluye el encabezado de la tabla y la primera fila parcial, por lo que no es posible reproducir los valores numericos completos.

| Configuracion (consulta / documento) | Descripcion |
|---|---|
| 30m / 310m | Uso previsto de este modelo (consulta con 30m, documento con 310m) |
| 310m / 310m | Recuperacion solo con sae-splade-ja-310m |
| 30m / 30m | Recuperacion solo con este modelo |

Los valores numericos por tarea no estan disponibles en la informacion proporcionada. La model card indica cualitativamente que la precision de recuperacion cae significativamente cuando los documentos se codifican con este modelo (30m / 30m) frente a usar sae-splade-ja-310m como codificador de documentos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 36,7M de parametros en safetensors (unos 0,15 GB en fp32) cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (RTX 3060 en adelante, A100, H100) puede ejecutarlo, pero su uso previsto es CPU.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas.
- Opciones de despliegue: sentence-transformers (SparseEncoder, probado con 6.2.0), exportacion ONNX (mahiyama/sae-splade-ja-30m-onnx), text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: en CPU, la codificacion de consultas tarda aproximadamente una sexta parte de lo que tarda sae-splade-ja-310m, segun el autor. No se proporcionan cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Tipo | Licencia | Notas |
|---|---|---|---|---|---|---|
| sae-splade-ja-30m (este) | ~37M (safetensors) / ~54M segun model card | 8.192 tokens | japones | Sparse (SAE + Top-K) | MIT | Codificador de consultas asimetrico |
| sae-splade-ja-310m | no disponible | no disponible | japones | Sparse (SAE + Top-K) | no disponible en la informacion | Codificador de documentos del mismo espacio de 65.536 dimensiones |
| sbintuitions/modernbert-ja-30m | ~30M (modelo base) | no disponible | japones | Transformer denso | no disponible en la informacion | Modelo base sobre el que se construye este |
| SPLADE tradicional | variable | variable | multilingue | Sparse lexico aprendido | variable | Referencia conceptual; no se dispone de comparativa numerica |

No se dispone de resultados de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado para codificar consultas, no documentos: usarlo como codificador de documentos reduce significativamente la precision de recuperacion.
- Depende de sae-splade-ja-310m para construir el indice de documentos; no es autonomo para un pipeline completo de alta calidad.
- Solo soporta japones; su rendimiento en otros idiomas no esta documentado y previsiblemente sera deficiente.
- La longitud de contexto maxima es de 8.192 tokens, pero el entrenamiento se realizo con hasta 1.024 tokens, lo que puede afectar a la calidad en entradas muy largas.
- El limite top-k por defecto (40 para consulta, 400 para documento) reduce el coste pero puede descartar informacion relevante; es configurable.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo de representacion, el riesgo de alucinacion se traslada al sistema generativo que lo acompanie.
- La licencia MIT permite uso comercial, pero se recomienda verificar las licencias de los datasets de entrenamiento y del modelo base.
- Para produccion, conviene fijar la version de sentence-transformers (probado con 6.2.0) y usar trust_remote_code, ya que la capa de pooling requiere codigo personalizado.
- No se han publicado cifras completas de benchmarks en la informacion disponible, lo que dificulta una evaluacion cuantitativa previa al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahiyama/sae-splade-ja-30m
- README en japones: https://huggingface.co/mahiyama/sae-splade-ja-30m/blob/main/README_ja.md
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-30m
- Codificador de documentos: https://huggingface.co/mahiyama/sae-splade-ja-310m
- Exportacion ONNX: https://huggingface.co/mahiyama/sae-splade-ja-30m-onnx
- Paper de referencia SPLADE (arXiv:2004.05665): https://arxiv.org/abs/2004.05665
- Dataset JMTEB: https://huggingface.co/datasets/sbintuitions/JMTEB
- Dataset MINTARA: https://huggingface.co/datasets/AmazonScience/mintaka
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
