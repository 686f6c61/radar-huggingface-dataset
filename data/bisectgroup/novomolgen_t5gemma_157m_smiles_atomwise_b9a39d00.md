# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_b9a39d00

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico (chemical language models) preentrenados por bisectgroup para la generacion de moleculas a partir de representaciones SMILES. Este checkpoint concreto, `NovoMolGen_t5gemma_157m_smiles_atomwise_b9a39d00`, emplea la arquitectura T5Gemma (un encoder-decoder basado en Gemma adaptado al paradigma T5) con aproximadamente 156 millones de parametros y se distribuye bajo licencia Apache 2.0.

El modelo resuelve la tarea de text2text-generation aplicada a quimica: dado un texto o una representacion de entrada, genera secuencias SMILES validas en modo "atomwise". Su relevancia tecnica radica en que se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que exige aplicar un multiplicador de lectura (`logit_mult = 384 / d_model`) para muestrear correctamente. Este checkpoint tiene `d_model = 768`, por lo que `logit_mult = 0.5`.

Es un modelo muy reciente (creado en diciembre de 2026), sin descargas ni likes registrados en el Hub en el momento de la consulta, y pensado para flujos de generacion molecular en investigacion quimica y drug discovery.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer) |
| Parametros totales | 156.052.992 (~157M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico; SMILES como "lenguaje") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en T5Gemma, una variante encoder-decoder derivada de la familia Gemma que combina el preentrenamiento de un modelo tipo Gemma con el paradigma seq2seq de T5. El checkpoint tiene `d_model = 768` y ~156M de parametros totales, y esta especializado en generacion molecular en representacion SMILES con un esquema de tokenizacion "atomwise" (tokenizacion a nivel de atomo en lugar de a nivel de caracter o de fragmento).

El entrenamiento se realizo bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Esto implica que los logits deben reescalarse como `logits = raw_logits * (384.0 / d_model)`; para este checkpoint, `logit_mult = 0.5`. La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar este multiplicador, ya que la temperatura efectiva de muestreo seria incorrecta. Se recomienda cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SMILES a partir de texto o representaciones de entrada (text2text-generation).
- Tokenizacion atomwise, adecuada para preservar la validez sintactica de las cadenas SMILES.
- Modelado de lenguaje quimico preentrenado, orientado a tareas de generacion y exploracion de espacio molecular.
- Compatibilidad con la libreria `transformers` y con endpoints de Hugging Face (`endpoints_compatible`).
- Entrenamiento bajo muP, lo que facilita el escalado de hiperparametros entre anchuras de modelo de la misma familia.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo "thinking".
- Capacidades multilingues: no disponibles (dominio quimico).

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo produce cadenas SMILES validas que pueden filtrarse posteriormente con herramientas de quimioinformatica (RDKit) para propiedades ADME o docking, acelerando la exploracion inicial del espacio quimico.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas en SMILES para ampliar datasets de entrenamiento de modelos QSAR o de prediccion de toxicidad.
- Diseno de librerias combinatorias: usar el modelo como generador condicionado para producir variantes estructurales alrededor de scaffolds conocidos, manteniendo la validez SMILES gracias a la tokenizacion atomwise.
- Investigacion en modelos de lenguaje quimico: servir como checkpoint de referencia para estudiar el efecto de muP y de la tokenizacion atomwise frente a tokenizaciones a nivel de caracter o de fragmento.
- Prototipado rapido en pipelines de generacion molecular: al ser un modelo de 157M parametros, puede ejecutarse en GPUs de consumo para iterar rapidamente sobre prompts y esquemas de muestreo antes de escalar a modelos mayores de la familia NovoMolGen.
- Fine-tuning especifico de dominio: partir de este checkpoint preentrenado y ajustarlo con datasets propietarios de moleculas (por ejemplo, familias de compuestos de una empresa farmaceutica) para tareas de generacion condicionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~157M parametros, en fp32 ocuparia aproximadamente 0,6 GB de pesos; en fp16/bf16 unos 0,3 GB; en cuantizacion de 8 bits o 4 bits, por debajo de 0,2 GB. El tamano del repo en el Hub es de 6,9 GB, lo que sugiere que incluye multiples artefactos o checkpoints adicionales, pero no se detalla su composicion.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en precision reducida; modelos como RTX 3060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna (incluso integradas con suficiente memoria).
- Opciones de despliegue: la model card indica carga mediante `load_novomolgen` desde el repositorio del proyecto (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI). Es importante respetar el hook de escalado muP para no degradar la calidad del muestreo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas como ChemGPT, MolT5 o modelos de la familia NovoMolGen de mayor tamano. La unica comparacion estructural posible es dentro de la propia familia NovoMolGen, donde este checkpoint de 157M y `d_model = 768` puede contrastarse con otros checkpoints de distinta anchura, todos ellos entrenados bajo muP con `d_base = 384`.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen t5gemma 157M (este) | ~157M | no disponible | Apache 2.0 | Hugging Face |
| Otras variantes NovoMolGen | no disponible | no disponible | Apache 2.0 (segun familia) | Hugging Face |
| Alternativas de generacion molecular SMILES | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion quimica: como modelo generativo en SMILES, puede producir cadenas sintacticamente validas pero quimicamente inverosimiles o inestables; se recomienda validacion con RDKit u otras herramientas antes de cualquier uso experimental.
- Escalado muP obligatorio: muestrear con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar `logit_mult = 0.5` produce una temperatura efectiva incorrecta y degrada la calidad de las muestras. Es imprescindible usar `load_novomolgen`.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del corpus, por lo que el modelo puede estar sesgado hacia las clases quimicas dominantes en los datos de preentrenamiento.
- Idiomas y contexto: no se dispone de informacion sobre longitud de contexto ni sobre capacidades fuera del dominio quimico.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo no ha sido validado para aplicaciones regulatorias (farmacia, quimica industrial) y carece de garantias de idoneidad.
- Madurez: checkpoint muy reciente, sin descargas ni validacion comunitaria en el Hub en el momento de la consulta; conviene tratar los resultados como preliminares.
- No se documentan mecanismos de seguridad, filtros de contenido ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_b9a39d00
- Repositorio del proyecto NovoMolGen (referenciado en la model card como `src.utils.runtime`): no disponible como URL publica en la informacion proporcionada.
- Paper, blog o demo: no disponibles.
