# hameduddin/benchwork-claim-tagger

## Resumen

`benchwork-claim-tagger` es un etiquetador morfológico (POS tagging) de Penn Treebank entrenado específicamente para la sintaxis de reivindicaciones de patentes en inglés. Lo desarrolla el usuario de Hugging Face `hameduddin` y se publica con pipeline `token-classification` y licencia Apache 2.0. Su objetivo es corregir los errores sistemáticos que los etiquetadores generalistas cometen sobre leguleyo de patentes, como `"said"`, `"wherein"`, `"comprising"` o `"means"`, y sobre compuestos participio-sustantivo como `"sliding friction"` o `"printed circuit"`.

Técnicamente no es una red neuronal: es un perceptrón promediado de enteros con pesos `Int32` escalados por 10.000 y desempate alfabético determinista, empaquetado en un fichero binario `claim-tagger.b64` de 30,3 MB en formato `PTCT` v1 codificado en base64. El autor destaca dos propiedades: se ejecuta en aritmética entera pura con etiquetas bit-idénticas entre Python y Swift en cualquier sistema operativo, y no requiere PyTorch, Core ML ni GPU. En el conjunto de evaluación retenido `g2` (2.372 tokens) declara un 96,04 % de precisión POS exacta (98,5 % tolerante a ambigüedad, 93,9 % en la distinción verbo/no verbo), frente al 89,5 % de Stanza 1.11 y el 91,5 % de spaCy `en_core_web_trf`.

Es relevante ahora porque el repo se creó en diciembre de 2026 y, pese a su tamaño pequeño y a sus métricas declaradas, tiene 0 descargas y 0 likes en Hugging Face: es un artefacto recién publicado y sin validación independiente de la comunidad. Su atractivo para desarrolladores es la combinación de precisión específica de dominio con un despliegue trivial, sin dependencias y determinista, apto para pipelines legales auditables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Perceptrón promediado de enteros (averaged perceptron), no neuronal; pesos `Int32` escalados por 10.000 |
| Parámetros totales | No disponible en número; fichero de pesos de 30,3 MB (`claim-tagger.b64`) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; funciona sobre secuencias de tokens a nivel de frase o reivindicación |
| Tipos de cuantización | No aplica; pesos enteros `Int32` en escala fija y poda `\|w\| >= 2` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario `claim-tagger.b64` en formato `PTCT` v1, base64; el repo de Hugging Face ocupa 0.0 GB y los pesos se dejan en `weights/` fuera de Git |

## Arquitectura y entrenamiento

El modelo es un etiquetador de secuencias basado en un perceptrón promediado con características discretas: pesos enteros `Int32` escalados por 10.000 con desempate alfabético determinista, de modo que la salida es reproducible bit a bit entre Python y Swift. No hay red neuronal, tensor framework ni aceleración por GPU; la inferencia se ejecuta en aritmética entera pura. El autor aplica una poda de pesos con umbral `|w| >= 2`, que es la versión evaluada en el benchmark principal, y serializa las tablas entrenadas a `PTCT` v1 mediante el script `scripts/build-claim-tagger`.

Los datos proceden de USPTO con un diseño de partición *family-disjoint* (familias de patentes separadas entre train y evaluación) descrito en `docs/DATASET-CARD.md`, con atribución de datos y profesores en `THIRD-PARTY-NOTICES.md`. El número de tokens de entrenamiento, la composición completa del dataset y si hubo destilación desde otros etiquetadores no están cuantificados en la información disponible más allá de la referencia a "teacher" en esas notas. La receta de entrenamiento se documenta como `L3 R1–R13` en `docs/MODEL-CARD.md`, y las pautas de anotación POS de reivindicaciones en `docs/tagging-guideline.md`. No se menciona RLHF, DPO ni fine-tuning generativo: es entrenamiento supervisado de etiquetado.

## Capacidades

- Etiquetado POS Penn Treebank a nivel de token para inglés de reivindicaciones de patente.
- Tratamiento correcto de leguleyo de patentes: `said`, `wherein`, `comprising`, `means`.
- Tratamiento de compuestos participio-sustantivo como `sliding friction` y `printed circuit`.
- Ejecución determinista con salida bit-idéntica entre implementaciones Python y Swift.
- Funcionamiento en aritmética entera sin dependencias de runtime (Python "zero runtime dependencies", SwiftPM sin dependencias).
- Soporte de CLI (`benchwork-claim-tagger --model ...`) y de carga desde Hugging Face Hub con el extra `benchwork-claim-tagger[hub]`.
- No soporta generación de texto, razonamiento, matemáticas, visión, audio, tool calling, function calling ni agentes: es un clasificador de tokens, no un modelo generativo.

## Casos de uso

- Preprocesado de reivindicaciones en pipelines de análisis de patentes: el etiquetador marca categorías gramaticales de cada token para alimentar extracción de términos, dependencias y estructuras de "comprising" en herramientas de prior art.
- Normalización de `said`, `wherein` y `means` en sistemas de búsqueda de patentes: al etiquetar correctamente esas formas, un motor puede aplazarlas o tratarlas como marcadores estructurales en lugar de tratarlas como tokens léxicos raros.
- Detección de límites de elemento en reivindicaciones: la distinción verbo/no verbo (93,9 % declarado) permite separar el verbo de transición ("comprising") del cuerpo del elemento sin un parser completo.
- Despliegue embebido o de escritorio para herramientas legales: al no requerir GPU ni PyTorch y funcionar en Swift puro, puede integrarse en una app macOS/iOS o en un portátil sin entorno Python.
- Auditoría reproducible de resultados lingüísticos: el determinismo bit a bit entre Python y Swift es adecuado cuando el etiquetado forma parte de un expediente que debe poder re-ejecutarse y dar el mismo resultado.
- Construcción de datasets anotados para entrenar otros modelos de dominio legal: el fichero de 30,3 MB y el código de serialización `PTCT` v1 permiten reutilizarlo como etiquetador auxiliar en anotación asistida de patentes USPTO.
- Clasificación previa en un pipeline de cumplimiento legal: usar las etiquetas POS como metadato de enrutado (por ejemplo, detectar si una cláusula contiene `comprising` frente a formulaciones cerradas) antes de pasar el texto a un modelo generativo.

## Benchmarks y rendimiento

Evaluado sobre el conjunto de oro retenido `g2` de 2.372 tokens (datos reportados en la model card del autor):

| Modelo | Exact POS | Ambiguous-Tolerant | Verb / Non-Verb |
|---|---:|---:|---:|
| Stanza 1.11 | 89,5 % | 91,5 % | 76,3 % |
| spaCy `en_core_web_trf` | 91,5 % | 94,2 % | 75,7 % |
| `benchwork-claim-tagger`, poda `\|w\| >= 2` | 96,04 % | 98,5 % | 93,9 % |

En el conjunto de desarrollo `g1` de 2.537 tokens, la precisión POS exacta es del 97,99 %. No hay otros benchmarks (MMLU, HumanEval, GSM8K u otros) porque el modelo no es generativo ni realiza esas tareas. Estas cifras son declaraciones del autor, no verificadas de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo no usa GPU y corre en CPU con aritmética entera.
- GPU recomendadas: ninguna; no es necesario acelerador.
- Cabe en cualquier hardware consumer, incluidos portátiles sin GPU y dispositivos móviles (la implementación Swift permite ejecución en Apple Silicon y potencialmente iOS).
- Huella en disco: 30,3 MB para `claim-tagger.b64`; la memoria en ejecución queda determinada por las tablas de características del perceptrón, no cuantificadas en la información disponible.
- Opciones de despliegue: paquete Python sin dependencias de runtime (`pip install -e .`), extra de Hugging Face Hub (`pip install "benchwork-claim-tagger[hub]"`), CLI `benchwork-claim-tagger`, y SwiftPM (`import BenchworkClaimTagger`). No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de clasificador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Precisión POS exacta en `g2` | Idiomas | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| `benchwork-claim-tagger` | Perceptrón entero, dominio patentes | 96,04 % | Inglés | Apache 2.0 | Hugging Face (0 descargas, 0 likes, repo de 0.0 GB; pesos no incluidos en el repo) |
| Stanza 1.11 | Etiquetador neuronal generalista | 89,5 % | Multilingüe | No disponible en esta ficha | Paquete público de Stanford NLP |
| spaCy `en_core_web_trf` | Transformer generalista | 91,5 % | Inglés | No disponible en esta ficha | Paquete público de spaCy |

La ventaja declarada de `benchwork-claim-tagger` es específica de dominio y de despliegue (sin dependencias, determinista, 30,3 MB) frente a los etiquetadores generalistas, que lo superan en cobertura de idiomas y de dominios fuera de patentes. Los datos de Stanza y spaCy se toman del propio benchmark del autor y no se han contrastado de forma independiente.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento en corpus USPTO 1976–2026 lo limita a la redacción y convenciones de patentes estadounidenses.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de etiquetado erróneo en construcciones fuera de la distribución de entrenamiento (por ejemplo, patentes no estadounidenses, inglés jurídico de otras jurisdicciones o texto técnico no patentario).
- Limitación de idioma: solo inglés; no hay soporte multilingüe.
- Idiomas y contexto: no hay longitud de contexto declarada; no está pensado para documentos completos sin segmentación previa.
- Licencia: Apache 2.0 permite uso comercial y modificación, con obligaciones de atribución y aviso de cambios; debe consultarse `THIRD-PARTY-NOTICES.md` por la atribución de datos USPTO y de los modelos "teacher".
- Manifestación del autor: las etiquetas POS son metadatos lingüísticos para herramientas de flujo de trabajo y NLP, y no constituyen asesoramiento legal.
- Los pesos no están publicados en el repositorio de Hugging Face (el repo ocupa 0.0 GB y el autor indica que `weights/claim-tagger.b64` está en gitignore y debería publicarse en el Hub o en GitHub Releases); hay que verificar su disponibilidad efectiva antes de desplegar.
- Métricas no auditadas de forma independiente; el modelo tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción.
- No apto para tareas generativas, razonamiento, matemáticas, visión, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hameduddin/benchwork-claim-tagger
- Documentación del modelo (`docs/MODEL-CARD.md`): referenciada en la model card, sin URL absoluta disponible
- Documentación del dataset (`docs/DATASET-CARD.md`): referenciada en la model card, sin URL absoluta disponible
- Guía de anotación (`docs/tagging-guideline.md`): referenciada en la model card, sin URL absoluta disponible
- Script de construcción de pesos (`scripts/build-claim-tagger`): referenciado en la model card, sin URL absoluta disponible
- Atribución de terceros (`THIRD-PARTY-NOTICES.md`): referenciado en la model card, sin URL absoluta disponible
- Guía de contribución (`CONTRIBUTING.md`): referenciada en la model card, sin URL absoluta disponible
- Paper, blog, demo o repositorio externo: no disponible en la información proporcionada
