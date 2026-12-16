# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_9654cc2e

## Resumen

NovoMolGen_t5gemma_32m_smiles_atomwise_9654cc2e es un checkpoint de un modelo de lenguaje químico de tipo t5gemma (arquitectura encoder-decoder derivada de T5Gemma) desarrollado por bisectgroup dentro de la familia NovoMolGen, orientado a la generación de moléculas representadas en notación SMILES. Con 30.829.056 parámetros totales y una anchura de modelo (d_model) de 384, se posiciona como un modelo compacto de aproximadamente 32M de parámetros pensado para tareas de generación molecular texto-a-texto (text2text-generation).

El modelo se ha entrenado bajo parametrización de actualización máxima (muP, maximal-update parameterization) con anchura base d_base = 384, lo que permite escalar hiperparámetros de forma coherente entre distintos tamaños de la familia. Para este checkpoint concreto, el multiplicador de lectura muP es logit_mult = 384 / 384 = 1, por lo que no requiere corrección de temperatura en inferencia, aunque el autor recomienda cargarlo siempre mediante la función load_novomolgen para garantizar la instalación del hook de escalado.

Su relevancia radica en que ejemplifica una línea de trabajo de modelos de lenguaje específicos de dominio (química) de tamaño reducido, con licencia Apache 2.0 y pesos en safetensors, lo que facilita su integración en pipelines de diseño molecular y su despliegue en hardware modesto. El repositorio ocupa 1,7 GB y el checkpoint fue publicado en diciembre de 2026 con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5Gemma), entrenada con muP (d_base = 384) |
| Parametros totales | 30.829.056 (~30,8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (dominio quimico; representaciones SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder de la familia T5Gemma, con un tamaño total de 30.829.056 parámetros y anchura d_model = 384. La tarea declarada en los metadatos es text2text-generation dentro del dominio de química y generación molecular, con representaciones SMILES en modo "atomwise" (según el sufijo del identificador). El entrenamiento se realizó bajo maximal-update parameterization (muP) con anchura base d_base = 384, un esquema que permite transferir hiperparámetros entre anchuras de la familia NovoMolGen y que en este checkpoint produce un multiplicador de lectura logit_mult = 384 / 384 = 1.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. El único detalle técnico destacado en la model card es la advertencia sobre el escalado muP del readout: no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador logit_mult = 384 / d_model, ya que en anchuras distintas de 384 la temperatura efectiva de los logits sería incorrecta. Para este checkpoint concreto (d_model = 384) el multiplicador es 1, pero se recomienda cargar mediante load_novomolgen, que instala automáticamente el hook de escalado.

## Capacidades

- Generación de texto en el dominio químico: producción de cadenas SMILES que representan moléculas.
- Generación molecular texto-a-texto (text2text-generation): el modelo recibe una entrada textual y devuelve una representación molecular.
- Modo "atomwise" (según el identificador del checkpoint): generación a nivel de átomo en la notación SMILES.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el dominio es químico y las representaciones son SMILES.
- Capacidades especiales: no se documentan modo de razonamiento (etiquetas think), visión ni audio.

## Casos de uso

- Diseño molecular generativo en pipelines de química computacional: el modelo puede generar candidatos SMILES a partir de una descripción textual, integrándose en flujos de cribado virtual donde se filtran por propiedades fisicoquímicas antes de pasar a simulación o síntesis.
- Aumento de datos para modelos predictivos de propiedades: al generar moléculas válidas en SMILES, puede ampliar datasets de entrenamiento para modelos de predicción de solubilidad, toxicidad o actividad biológica.
- Exploración de espacio químico en investigación académica: con 30,8M de parámetros y licencia Apache 2.0, es adecuado para experimentos reproducibles en entornos con recursos limitados, como laboratorios universitarios.
- Prototipado de asistentes de química en entornos de desarrollo: el checkpoint puede servir como base para construir interfaces que traduzcan descripciones en lenguaje natural a estructuras moleculares candidatas.
- Evaluación de técnicas de parametrización muP: al ser un checkpoint de la familia NovoMolGen con d_base = 384 y logit_mult = 1, resulta útil como referencia para validar implementaciones de escalado muP en modelos encoder-decoder.
- Fine-tuning específico de dominio: su tamaño reducido (30,8M parámetros) permite ajustarlo en una única GPU consumer para tareas concretas como generación de moléculas con restricciones estructurales o scaffolds específicos.
- Integración en servicios de generación molecular vía transformers: al estar en formato safetensors y ser compatible con la librería transformers, puede desplegarse en endpoints de inferencia para generar SMILES bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño del checkpoint (30,8M de parámetros, repositorio de 1,7 GB), la inferencia en precisión completa (fp32) requeriría del orden de 120 MB de pesos, y en fp16/bf16 alrededor de 60 MB, aunque estos cálculos son estimaciones basadas en el número de parámetros y no datos publicados por el autor.
- GPU recomendadas: no disponible; por el tamaño del modelo, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente, incluidas GPUs consumer.
- Cabe en GPU consumer: sí, por el tamaño de 30,8M de parámetros es esperable que quepa en GPUs consumer como RTX 3060, RTX 4090 o similares, aunque el autor no lo documenta explícitamente.
- Opciones de despliegue: la model card indica carga mediante load_novomolgen (función del repositorio del autor, en src.utils.runtime) sobre transformers; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de la misma familia, el propio autor menciona que todos los modelos NovoMolGen se entrenan bajo muP con d_base = 384, pero no se detallan otros checkpoints concretos ni sus métricas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_32m_smiles_atomwise_9654cc2e | 30.829.056 | no disponible | no disponible | apache-2.0 | Hugging Face (bisectgroup) |
| Otros modelos NovoMolGen | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de escalado muP: no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador logit_mult = 384 / d_model. Aunque en este checkpoint (d_model = 384) el multiplicador es 1, el autor recomienda cargar siempre mediante load_novomolgen para instalar el hook de escalado correctamente.
- Sesgos conocidos: no disponibles en la documentación.
- Riesgo de alucinación: no documentado; en el dominio químico, las salidas SMILES pueden ser sintácticamente inválidas o representar moléculas no deseadas, por lo que se recomienda validación con herramientas de quimioinformática (por ejemplo, RDKit) antes de su uso.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada y los idiomas soportados no están disponibles; el dominio es químico y las representaciones son SMILES.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Caveats para producción: el modelo tiene cero descargas y cero likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada; no se documentan benchmarks, datos de entrenamiento ni evaluación de calidad de las moléculas generadas.
- Dependencia de código externo: la carga recomendada requiere funciones del repositorio del autor (src.utils.runtime, download_revision, load_novomolgen), no incluidas en el paquete estándar de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_9654cc2e
- Repositorio del autor (bisectgroup) en Hugging Face: https://huggingface.co/bisectgroup (referencia general; no se proporcionan enlaces adicionales en la información disponible)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
