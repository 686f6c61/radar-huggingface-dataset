# bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_3d9aeb08

## Resumen

NovoMolGen es un modelo de lenguaje químico de tipo encoder-decoder (arquitectura t5gemma) entrenado para la generación de moléculas representadas como cadenas SMILES. Lo desarrolla el grupo bisectgroup y se publica bajo licencia Apache 2.0 en Hugging Face. El checkpoint concreto, `NovoMolGen_t5gemma_5m_smiles_atomwise_3d9aeb08`, tiene 4.855.040 parámetros de pesos completos y un tamaño de repositorio de 0,3 GB, lo que lo sitúa en la categoría de modelos muy pequeños, aptos para entrenamiento e inferencia en hardware modesto.

La particularidad técnica principal es que todos los modelos NovoMolGen se entrenan bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Para este checkpoint, con `d_model = 160`, el multiplicador de logits es `logit_mult = 384 / 160 = 2.4`. Esto implica que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar dicho multiplicador, ya que la temperatura efectiva de los logits sería incorrecta. La carga debe hacerse mediante `load_novomolgen`, que instala automáticamente el hook de escalado de lectura muP.

El modelo está orientado a la generación de moléculas en formato SMILES con una variante "atomwise" (según el nombre del checkpoint) y se distribuye como pesos safetensors compatibles con la librería `transformers`. Es relevante para flujos de descubrimiento de fármacos y diseño molecular asistido por IA donde se necesita un modelo ligero, reproducible y con licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer) |
| Parametros totales | 4.855.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de dominio químico, SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder de la familia T5/Gemma adaptada a tareas de text2text-generation. El checkpoint tiene `d_model = 160` y 4.855.040 parámetros totales de pesos. Se entrenó bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que permite transferir hiperparámetros entre anchuras de modelo. El nombre del checkpoint indica un entrenamiento "atomwise" sobre representaciones SMILES, orientado a la generación molecular a nivel de átomo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal. La única innovación documentada es el escalado de lectura muP (`logit_mult = 384 / d_model`), que debe aplicarse al muestrear.

## Capacidades

- Generación de texto de dominio químico en formato SMILES (text2text-generation).
- Generación molecular "atomwise" según la denominación del checkpoint.
- Compatible con la librería `transformers` (tags: transformers, safetensors, t5gemma).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (dominio químico, no lenguaje natural).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Generación de moléculas candidatas en pipelines de descubrimiento de fármacos: el modelo produce cadenas SMILES a partir de entradas de texto, útil para proponer estructuras en fases tempranas de cribado virtual.
- Aumento de datos químicos: generar variantes SMILES para ampliar datasets de entrenamiento de modelos predictivos de propiedades moleculares.
- Diseño molecular condicionado: usar el encoder-decoder para generar moléculas a partir de descripciones o restricciones textuales en flujos de optimización molecular.
- Prototipado e investigación en modelos de lenguaje químico: al ser un checkpoint pequeño (4,85 M de parámetros) y con licencia Apache 2.0, es adecuado para experimentar con muP y arquitecturas t5gemma en dominio químico.
- Integración en servicios ligeros: su tamaño reducido permite desplegarlo en CPU o GPU consumer para tareas de generación molecular de baja latencia.
- Reproducción de experimentos NovoMolGen: sirve como checkpoint de referencia para validar el escalado de lectura muP (`logit_mult = 2.4`) en anchuras `d_model != 384`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño (4,85 M de parámetros, repo de 0,3 GB) es previsible que quepa en GPU consumer, pero no se confirma.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no confirmado explícitamente; el tamaño del modelo sugiere que sí, pero no hay dato oficial.
- Opciones de despliegue: carga mediante `load_novomolgen` (hook de escalado muP) sobre `transformers`; compatible con endpoints. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. No disponible.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`logit_mult = 384 / d_model = 2.4` para este checkpoint) produce logits con temperatura efectiva incorrecta. Es obligatorio cargar con `load_novomolgen`.
- Modelo de dominio químico: no está pensado para lenguaje natural general ni para tareas fuera de la generación molecular en SMILES.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no documentado; en generación molecular implica riesgo de producir SMILES inválidos o químicamente implausibles, aunque no se detalla en la model card.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial con atribución y avisos correspondientes.
- Caveat para producción: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta y fue creado/actualizado en diciembre de 2026; verificar estabilidad y soporte del código de carga (`src.utils.runtime`) antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_3d9aeb08
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
