# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_ee18a177

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_ee18a177 es un checkpoint preentrenado de un modelo de lenguaje químico ("chemical language model") desarrollado por bisectgroup, orientado a la generación de moléculas representadas como cadenas SMILES. Se construye sobre la arquitectura Qwen3 con 158.240.256 parámetros totales y una anchura de modelo (`d_model`) de 768, y se distribuye bajo licencia Apache 2.0 en formato safetensors compatible con la librería `transformers`.

El modelo forma parte de la familia NovoMolGen y se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que implica que la lectura de logits requiere un multiplicador específico (`logit_mult = 384 / d_model = 0.5` para este checkpoint). Esta particularidad lo hace relevante para investigadores en generación molecular que necesitan modelos ligeros y ajustables en anchura sin reentrenar desde cero.

Su relevancia práctica radica en que ofrece un modelo de 157M parámetros especializado en química, con capacidad de ejecutarse en hardware modesto, y con un mecanismo de carga específico (`load_novomolgen`) que instala automáticamente el escalado muP del readout. La información pública disponible es escasa: no se detallan idiomas, benchmarks ni datos de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM), entrenado con muP (`d_base = 384`) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, secuencias SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal tipo Qwen3 con `d_model = 768` y 158.240.256 parámetros, entrenada bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Bajo muP, la lectura de logits debe escalarse como `logits = raw_logits * (384.0 / d_model)`; para este checkpoint el factor es `logit_mult = 0.5`. La model card advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar dicho multiplicador, ya que la temperatura efectiva sería incorrecta en anchuras distintas de 384; la carga debe realizarse mediante `load_novomolgen`, que instala el hook de escalado del readout.

La especialización es de dominio químico: el nombre del checkpoint indica generación de SMILES con un esquema "atomwise" (etiqueta `smiles_atomwise` en el identificador). No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en el dominio químico, específicamente secuencias SMILES de moléculas.
- Modelado de lenguaje causal autorregresivo (pipeline `text-generation`).
- Generación de moléculas "atomwise" según el identificador del checkpoint.
- Compatibilidad con `transformers` y con text-generation-inference / endpoints compatibles (tags `text-generation-inference`, `endpoints_compatible`).
- Entrenamiento con muP que permite escalar la anchura del modelo manteniendo hiperparámetros; el checkpoint es un punto de partida ajustable.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (dominio SMILES, no lenguaje natural).
- Modo "thinking", visión o audio: no disponible.

## Casos de uso

- Generación de librerías de moléculas candidatas: el modelo puede muestrear SMILES válidos de forma autorregresiva para alimentar cribados virtuales en descubrimiento de fármacos, aprovechando su tamaño reducido (157M parámetros) para generar grandes volúmenes en GPU consumer.
- Filtrado y priorización en pipelines de quimioinformática: integrar el modelo en un flujo que genere SMILES y los valide con RDKit para descartar estructuras inválidas antes de cálculos de docking o propiedades ADMET.
- Ajuste fino con muP sobre datos propietarios: gracias a la parameterización muP con `d_base = 384`, un equipo puede transferir hiperparámetros de un modelo base a anchuras mayores sin reajustar la tasa de aprendizaje, lo que simplifica la adaptación a una familia química concreta.
- Exploración de espacio químico condicionada por prefijos: al ser un LM causal, se pueden usar prefijos SMILES (fragmentos) como prompt para completar moléculas con subestructuras deseadas, útil en diseño de análogos.
- Modelo base para investigación en modelos de lenguaje químico: sirve como referencia ligera para comparar tokenizaciones atomwise frente a tokenizaciones basadas en caracteres o grafos.
- Despliegue en entornos con recursos limitados: con 158M parámetros puede ejecutarse en una sola GPU consumer o incluso en CPU para experimentos de bajo coste, integrándose vía `transformers` o endpoints compatibles con TGI.
- Generación de datos sintéticos para entrenamiento: producir conjuntos de SMILES etiquetados o no etiquetados para preentrenar o aumentar datasets de modelos más grandes de química.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 158.240.256 parámetros en FP16/BF16, aproximadamente 0,32 GB de pesos; en FP32, unos 0,63 GB. El tamaño del repositorio es de 6,3 GB, lo que sugiere que puede contener múltiples revisiones o ficheros adicionales, pero los pesos del modelo en sí ocupan menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia en precisión nativa; RTX 3060, RTX 4090, A100 o H100 son válidas, siendo las consumer las más adecuadas por coste.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (incluso GPUs integradas con suficiente memoria compartida) y en CPU.
- Opciones de despliegue: `transformers` (con `load_novomolgen` para aplicar el escalado muP), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, se trata de un LM químico de ~158M parámetros basado en Qwen3, por lo que sus alternativas naturales serían otros modelos de lenguaje químico de tamaño similar (por ejemplo, modelos tipo ChemGPT o MolGPT), pero no se han encontrado datos verificables en la información disponible para establecer una comparación numérica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise | 158.240.256 | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de escalado incorrecto de logits: si se carga con `AutoModelForCausalLM` sin aplicar `logit_mult = 0.5`, la temperatura efectiva será incorrecta y la calidad de las muestras se degradará. Es obligatorio usar `load_novomolgen`.
- Sesgos conocidos: no documentados; al ser un modelo de dominio químico entrenado sobre un dataset no especificado, puede reflejar sesgos de la distribución de SMILES usada en entrenamiento (por ejemplo, infrarepresentación de ciertas clases químicas).
- Riesgo de alucinación: como LM generativo, puede producir SMILES sintácticamente inválidos o químicamente inestables; se recomienda validación con RDKit u otras herramientas antes de uso downstream.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el modelo no está pensado para lenguaje natural multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no obstante, conviene revisar si el entrenamiento usó datos con licencias restrictivas no declaradas.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validación comunitaria; el repositorio ocupa 6,3 GB frente a los ~0,3-0,6 GB de los pesos, por lo que puede incluir artefactos adicionales que conviene inspeccionar antes de desplegar.
- La carga requiere código externo (`src.utils.runtime.download_revision`, `load_novomolgen`) que no forma parte del paquete estándar de `transformers`; es necesario disponer de ese repositorio de código para un uso correcto.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_ee18a177
- Paper, blog, repositorio de código o demos: no disponibles en la información proporcionada.
