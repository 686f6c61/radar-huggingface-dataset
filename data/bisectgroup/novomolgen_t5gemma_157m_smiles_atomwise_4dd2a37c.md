# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_4dd2a37c

## Resumen

NovoMolGen_t5gemma_157m_smiles_atomwise_4dd2a37c es un punto de control de lenguaje químico preentrenado de la familia NovoMolGen, publicado por bisectgroup. Se basa en la arquitectura t5gemma (un encoder-decoder derivado de Gemma adaptado al paradigma T5) y está orientado a la generación de moléculas representadas como cadenas SMILES en modo atomwise. El modelo tiene 156.052.992 parámetros (aproximadamente 157 millones) y se distribuye bajo licencia Apache 2.0.

El checkpoint se entrenó bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`. Para este modelo, con `d_model = 768`, el multiplicador de lectura de logits es `logit_mult = 384 / 768 = 0.5`, un detalle crítico que debe aplicarse al muestrear; de lo contrario, la temperatura efectiva de los logits será incorrecta. La model card indica explícitamente que debe cargarse mediante `load_novomolgen`, que instala automáticamente el hook de escalado de lectura muP.

La relevancia de este checkpoint radica en su especialización: no es un modelo de propósito general, sino un modelo de dominio entrenado para tareas de química computacional y generación molecular, con un tamaño lo suficientemente pequeño como para ejecutarse en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5 sobre Gemma) |
| Parametros totales | 156.052.992 (aproximadamente 157 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder que adapta los bloques de Gemma al esquema de T5 para tareas de text2text-generation. Con 157 millones de parámetros y `d_model = 768`, es un modelo compacto dentro de la familia NovoMolGen. El entrenamiento se realizó bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`, lo que permite escalar hiperparámetros de forma transferible entre anchuras de modelo. La tarea es la generación de moléculas en notación SMILES con tokenización atomwise.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del escalado de lectura muP.

## Capacidades

- Generación de moléculas en notación SMILES (modo atomwise).
- Modelado de lenguaje químico especializado en dominio molecular.
- Pipeline de text2text-generation compatible con la librería transformers.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Generación de candidatos moleculares: el modelo produce cadenas SMILES válidas que pueden filtrarse y priorizarse en pipelines de descubrimiento de fármacos, aprovechando su especialización en notación química atomwise.
- Aumento de datos en química computacional: generar moléculas sintéticas para ampliar conjuntos de entrenamiento de modelos predictivos de propiedades, reduciendo la dependencia de datos experimentales costosos.
- Exploración de espacio químico: muestrear moléculas con el multiplicador muP correcto (`logit_mult = 0.5`) para controlar la temperatura efectiva y diversificar la generación.
- Integración en pipelines de transformers: al ser compatible con la librería transformers y con endpoints, puede desplegarse como servicio de generación molecular en infraestructura existente.
- Filtrado y selección de moléculas: usar el modelo como generador base en bucles de optimización donde un oráculo de propiedades evalúa los candidatos generados.
- Prototipado en hardware modesto: con 157 millones de parámetros, es viable ejecutarlo en GPU de consumo para experimentación académica o pruebas de concepto en química generativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 157 millones de parámetros, la inferencia en precisión completa (fp32) requiere aproximadamente 0,6 GB solo para pesos, más memoria para activaciones y KV cache.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: por el tamaño del modelo (157 M), es previsible que quepa en GPU de consumo, aunque no se confirma en la documentación.
- Opciones de despliegue: transformers (librería declarada), con carga mediante `load_novomolgen`; compatibilidad con endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La familia NovoMolGen incluye otros checkpoints, pero no se detallan sus características en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_157m_smiles_atomwise_4dd2a37c | 157 M | no disponible | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`logit_mult = 0.5`) produce logits con temperatura efectiva incorrecta; es obligatorio usar `load_novomolgen`.
- No se documentan sesgos conocidos, pero al ser un modelo de dominio químico entrenado con datos no especificados, puede reflejar sesgos de la distribución de entrenamiento.
- Riesgo de alucinación: como modelo generativo de SMILES, puede producir cadenas sintácticamente inválidas o moléculas químicamente inestables; se recomienda validación con herramientas de quimioinformática.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no se documentan restricciones adicionales.
- El repositorio ocupa 9,4 GB, lo que sugiere la presencia de múltiples artefactos además de los pesos; conviene revisar el contenido antes de descargar.
- La model card no documenta el pipeline ni los idiomas soportados, lo que limita la evaluación previa al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_4dd2a37c
