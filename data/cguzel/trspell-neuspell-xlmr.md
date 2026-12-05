# cguzel/trspell-neuspell-xlmr

## Resumen

trspell-neuspell-xlmr es un modelo de corrección ortográfica del turco desarrollado por Ceren Güzel Turhan y publicado en Hugging Face bajo el identificador `cguzel/trspell-neuspell-xlmr`. Se trata de un ajuste fino de `FacebookAI/xlm-roberta-base`, el encoder multilingüe de RoBERTa, sobre el corpus NoisyWikiTr, un conjunto de 687.000 frases de Wikipedia en turco con aproximadamente un 10 % de tokens corrompidos de forma sintética. El modelo se ha entrenado con el toolkit NeuSpell, que implementa un esquema de corrección a nivel de palabra: cada token de la frase de entrada se clasifica contra un vocabulario de salida fijo construido a partir de los datos de entrenamiento, usando el contexto completo de la oración.

El modelo resuelve un problema acotado pero relevante para el procesamiento del turco: la normalización ortográfica de texto ruidoso antes de tareas posteriores de NLP. El turco presenta fenómenos morfológicos (aglutinación, armonía vocálica) que dificultan la corrección basada en reglas y en diccionarios, por lo que un enfoque neuronal contextual como este resulta interesante como alternativa a herramientas clásicas como Zemberek o JamSpell. El trabajo se publicó en PeerJ Computer Science (volumen 11, e2889, 2025).

La relevancia actual del modelo es limitada pero específica: no es un modelo generativo ni un LLM, sino un checkpoint de NeuSpell que debe cargarse con la librería adaptada al turco, no con `AutoModel` de transformers. Su tamaño de repositorio es de 3,0 GB y su licencia es MIT, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base) con cabeza de clasificación a nivel de palabra (NeuSpell `BertChecker`) |
| Parametros totales | No disponible (el modelo base XLM-RoBERTa-base tiene aproximadamente 278 M, pero la model card no lo confirma) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base XLM-RoBERTa-base soporta 512 tokens, pero la model card no lo especifica) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (`tr`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (checkpoint NeuSpell) y `vocab.pkl` (vocabulario de salida) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer basado en XLM-RoBERTa-base, el modelo multilingüe de RoBERTa preentrenado sobre 100 idiomas. Sobre este encoder, NeuSpell añade una cabeza de clasificación a nivel de token que predice, para cada palabra de entrada, la palabra correcta dentro de un vocabulario de salida fijo (`vocab.pkl`). No se trata de un modelo seq2seq: la corrección se realiza palabra a palabra, usando la frase completa como contexto, y el modelo solo puede emitir palabras presentes en ese vocabulario.

El entrenamiento se realizó con el método `BertChecker.finetune` de NeuSpell sobre el split de entrenamiento de NoisyWikiTr, compuesto por 687.000 frases de Wikipedia en turco con aproximadamente un 10 % de tokens corrompidos mediante eliminación, inserción, transposición, sustitución, errores vocálicos, faltas comunes y divisiones de palabras. La validación se hizo sobre el split de validación de NoisyWikiTr (85.000 frases). La model card no indica el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo de clasificación de tokens). Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Corrección ortográfica a nivel de palabra en turco, usando el contexto de la frase completa.
- Normalización de texto ruidoso generado sintéticamente (errores de eliminación, inserción, transposición, sustitución, vocálicos y faltas comunes).
- Procesamiento por lotes de frases mediante `checker.correct_strings([...])`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües efectivas: aunque el modelo base es multilingüe, el ajuste fino y el vocabulario de salida están orientados exclusivamente al turco.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- No corrige gramática, solo ortografía.
- No corrige errores de separación o unión de palabras, por su diseño a nivel de palabra.

## Casos de uso

- Normalización previa a pipelines de NLP en turco: el modelo puede limpiar texto de entrada antes de tareas de análisis morfológico, etiquetado POS o traducción automática, reduciendo el ruido ortográfico que degrada el rendimiento de las etapas posteriores.
- Preprocesamiento de corpus de redes sociales y foros: dado que el modelo se entrenó con errores sintéticos que imitan faltas comunes, puede aplicarse a la limpieza de comentarios y publicaciones antes de indexarlos o analizarlos.
- Limpieza de transcripciones OCR de documentos turcos: los errores de reconocimiento óptico de caracteres se parecen a los errores de sustitución e inserción del entrenamiento, por lo que el modelo puede corregir palabras mal reconocidas usando el contexto de la frase.
- Corrección de texto en editores y correctores ortográficos integrados: el modelo puede servir como motor de sugerencias en herramientas de escritura en turco, sustituyendo cada palabra por la predicción del vocabulario cuando la confianza sea alta.
- Preparación de datasets para entrenamiento de modelos turcos: antes de usar un corpus ruidoso para ajustar un LLM, se puede pasar por este corrector para reducir la tasa de errores ortográficos y mejorar la calidad del dato.
- Investigación en corrección ortográfica: el checkpoint y el vocabulario permiten reproducir los experimentos del paper y comparar con JamSpell, Zemberek o modelos seq2seq turcos en el benchmark NoisyWikiTr.
- Normalización de formularios y entradas de usuario: en aplicaciones donde el usuario escribe con errores, el modelo puede corregir nombres de ciudades, términos técnicos o palabras del dominio antes de validarlos contra una base de datos.

## Benchmarks y rendimiento

Resultados sobre el test set de NoisyWikiTr (accuracy / word correction rate, Tabla 5 del paper):

| Modelo | Ruido uniforme | Ruido realista |
|---|---|---|
| XLM-RoBERTa-base (este modelo) | 0,9286 / 0,4478 | 0,9421 / 0,5003 |
| T5-efficient-TRsmall | 0,7015 / 0,4185 | 0,9688 / 0,8129 |
| JamSpell | 0,9606 / 0,8156 | 0,9500 / 0,6735 |
| Zemberek | 0,9173 / 0,6130 | 0,8770 / 0,4740 |

El modelo mantiene una accuracy de frase alta (0,94 en ruido realista) pero corrige menos palabras erróneas que el modelo seq2seq turco T5-efficient-TRsmall y que JamSpell en ruido realista. En ruido uniforme, JamSpell obtiene el mejor word correction rate (0,8156) frente al 0,4478 de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño del checkpoint (3,0 GB) y la arquitectura XLM-RoBERTa-base, se puede inferir en CPU y en GPUs de gama baja, pero no se documentan cifras oficiales.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `device="cpu"`, lo que sugiere que la inferencia en CPU es viable para volúmenes moderados.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base, pero no se confirma en la documentación.
- Opciones de despliegue: la única vía documentada es la librería NeuSpell adaptada al turco (`pip install git+https://github.com/cgturhan/trspell`), cargando el checkpoint con `BertChecker`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la model card advierte explícitamente de que no debe cargarse con `AutoModel`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trspell-neuspell-xlmr | Encoder + clasificación de palabras (NeuSpell) | No disponible (base XLM-RoBERTa-base) | No disponible | MIT | Hugging Face |
| T5-efficient-TRsmall | Seq2seq | No disponible | No disponible | No disponible | No disponible en la información proporcionada |
| JamSpell | Corrector estadístico basado en n-gramas | No aplica | No aplica | No disponible | No disponible en la información proporcionada |
| Zemberek | Herramienta de NLP turca basada en reglas y morfología | No aplica | No aplica | No disponible | No disponible en la información proporcionada |

La comparativa se limita a los modelos incluidos en la tabla de evaluación del paper. No se dispone de datos de parámetros, contexto ni licencia para las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado con errores sintéticos: el rendimiento sobre erratas reales puede diferir del reportado en el paper.
- Solo corrige ortografía, no gramática.
- El modelo solo puede emitir palabras presentes en `vocab.pkl`; las palabras raras o no vistas pueden no corregirse o sustituirse incorrectamente.
- Modelo a nivel de palabra: no puede corregir errores que separan o unen palabras (errores de separación).
- Requiere normalización previa de la entrada según las reglas del entrenamiento: minúsculas con reglas turcas (I → ı, İ → i), sin dígitos, puntuación ni apóstrofos.
- No es un modelo de `transformers` estándar: debe cargarse con NeuSpell, no con `AutoModel`; esto limita su integración en pipelines que esperan la API de transformers.
- Aunque la licencia es MIT y permite uso comercial, no se documentan sesgos específicos ni evaluaciones de robustez fuera del dominio de Wikipedia.
- Riesgo de alucinación: al ser un clasificador sobre un vocabulario cerrado, no genera texto libre, pero puede sustituir palabras correctas por otras del vocabulario si el contexto es ambiguo.
- El modelo está orientado exclusivamente al turco; no debe usarse con otros idiomas aunque el encoder base sea multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cguzel/trspell-neuspell-xlmr
- Paper (PeerJ Computer Science): https://doi.org/10.7717/peerj-cs.2889
- Código (fork de NeuSpell adaptado al turco): https://github.com/cgturhan/trspell
- Dataset NoisyWikiTr: https://huggingface.co/datasets/cguzel/NoisyWikiTr
- Modelo base XLM-RoBERTa-base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Repositorio original de NeuSpell: https://github.com/neuspell/neuspell
