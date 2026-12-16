# bisectgroup/NovoMolGen_t5gemma_157m_safe_atomwise_b9a39d00

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico (chemical language models) preentrenados sobre la arquitectura `t5gemma`, desarrollada por bisectgroup. El checkpoint concreto `NovoMolGen_t5gemma_157m_safe_atomwise_b9a39d00` tiene 156.052.992 parametros y esta orientado a la generacion de moleculas validas y seguras mediante representaciones atomwise, es decir, cadenas de texto que codifican atomos y enlaces en lugar de SMILES convencionales. Resuelve el problema de generar estructuras quimicas sintacticamente validas y quimicamente plausibles para cribado virtual y diseno generativo de farmacos.

La relevancia tecnica del checkpoint radica en que se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Para este modelo, con `d_model = 768`, la escala de lectura de logits es `logit_mult = 384 / 768 = 0.5`, por lo que no puede muestrearse directamente con `AutoModelForSeq2SeqLM` sin aplicar ese multiplicador, o la temperatura efectiva sera incorrecta. El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors y con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, text2text-generation) |
| Parametros totales | 156.052.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, no lenguaje natural general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `t5gemma`, un transformer encoder-decoder derivado de la familia Gemma adaptado al esquema T5 para tareas de generacion texto-a-texto. El checkpoint esta especializado en generacion molecular atomwise, una representacion secuencial de moleculas en la que cada token corresponde a un atomo o enlace, lo que permite al modelo construir estructuras paso a paso con restricciones de validez quimica.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. En muP, la escala de los logits de salida debe multiplicarse por `d_base / d_model`; para este checkpoint (`d_model = 768`) el factor es 0.5. La model card insiste en que la carga debe hacerse mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en representacion atomwise a partir de prompts textuales o condicionantes.
- Generacion de estructuras quimicas validas y seguras (variante `safe_atomwise`), orientada a filtrar moleculas con problemas de validez o seguridad.
- Modelado de lenguaje quimico para tareas de text2text-generation en el dominio molecular.
- Compatibilidad con el pipeline `text2text-generation` de `transformers`.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Cribado virtual de farmacos: generar bibliotecas de moleculas candidatas en representacion atomwise a partir de un prompt de condicionamiento, filtrando por validez quimica antes de pasar a docking molecular. El modelo es adecuado porque su entrenamiento especifico en atomwise reduce la tasa de estructuras invalidas frente a modelos genericos de SMILES.
- Diseno generativo de compuestos seguros: usar la variante `safe_atomwise` para proponer moleculas con menor riesgo de toxicidad o inestabilidad, integrandola en un pipeline de filtrado previo a sintesis.
- Aumento de datos quimicos: generar variantes estructurales de moleculas existentes para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, solubilidad, afinidad).
- Exploracion de espacio quimico: muestrear moleculas condicionadas por prompts para explorar regiones del espacio quimico poco representadas en bases de datos publicas.
- Integracion en pipelines de descubrimiento: servir el modelo mediante endpoints compatibles con `transformers` para que equipos de quimica computacional lancen generaciones por lotes desde scripts de Python.
- Prototipado de modelos de lenguaje quimico: servir como checkpoint base preentrenado para fine-tuning en tareas especificas como generacion condicionada por propiedades o por dianas terapeuticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint tiene 156 M de parametros; en precision completa (fp32) ocupa aproximadamente 0,6 GB de pesos, y en fp16/bf16 alrededor de 0,3 GB, mas el overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; se recomienda RTX 3060, RTX 4060, RTX 4090 o superiores para generacion por lotes. En entornos de servidor, A100 o H100 no son necesarias para inferencia individual, pero permiten throughput alto en lotes grandes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: carga mediante `load_novomolgen` (obligatorio para aplicar el escalado muP) sobre `transformers`; despliegue como endpoint compatible con `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_157m_safe_atomwise | 156 M | no disponible | Apache 2.0 | Hugging Face |
| Modelos de lenguaje quimico basados en SMILES (p. ej. ChemGPT, MolT5) | no disponible | no disponible | variable | Hugging Face |
| Modelos genericos t5gemma | variable | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento entre este checkpoint y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForSeq2SeqLM` o `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 0.5` para `d_model = 768`) produce logits con temperatura efectiva incorrecta; es obligatorio cargar con `load_novomolgen`.
- No hay informacion publicada sobre sesgos, tasa de alucinacion ni validez quimica cuantificada en la model card.
- El modelo esta especializado en dominio quimico; no debe usarse como modelo de lenguaje general ni para tareas fuera de la generacion molecular.
- No se documentan idiomas soportados; se asume que el dominio es quimico y no linguistico.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta garantias de validez quimica ni de seguridad de las moleculas generadas; cualquier molecula propuesta debe validarse con herramientas quimicas externas antes de uso experimental.
- No se documentan limitaciones de contexto; la longitud de contexto no esta disponible y debe consultarse en la configuracion del checkpoint antes de planificar lotes largos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_safe_atomwise_b9a39d00
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
