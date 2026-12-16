# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_4bf15dd5

## Resumen

NovoMolGen_t5gemma_157m_smiles_atomwise_4bf15dd5 es un checkpoint de un modelo de lenguaje quimico basado en la arquitectura t5gemma (encoder-decoder tipo T5 con inicializacion Gemma), desarrollado por bisectgroup dentro del proyecto NovoMolGen. Con 156.052.992 parametros, esta especializado en generacion molecular: traduce representaciones textuales a cadenas SMILES de atomos, lo que permite generar moleculas validas a partir de descripciones o condiciones de entrada.

El modelo se entrena bajo maximal-update parameterization (muP) con ancho base d_base = 384, una eleccion de diseno que permite escalar hiperparametros de forma transferible entre anchos. En este checkpoint, con d_model = 768, el multiplicador de readout es logit_mult = 384 / 768 = 0.5. Este detalle es critico: cargar el modelo con AutoModelForSeq2SeqLM sin aplicar el hook de escalado muP produce logits con temperatura efectiva incorrecta.

Es relevante para investigacion en drug discovery y quimica computacional que quiera modelos ligeros (157M) desplegables en GPU consumer, con licencia Apache 2.0 y pipeline de transformers. El checkpoint fue creado el 16 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, inicializacion Gemma) |
| Parametros totales | 156.052.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio: quimica, cadenas SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Ancho del modelo (d_model) | 768 |
| Base muP (d_base) | 384 |
| Multiplicador logit muP | 0.5 (384 / 768) |
| Tamano del repo | 6.9 GB |
| Libreria | transformers |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder de T5 inicializada a partir de Gemma, orientada a tareas text2text-generation. El checkpoint pertenece a la familia NovoMolGen y esta especializado en generacion molecular atomwise a partir de SMILES, es decir, la tarea de generar cadenas SMILES token a token (por atomo) condicionadas por una entrada textual.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con ancho base d_base = 384. En muP, los logits se escalan como logits = raw_logits * (384.0 / d_model). Para este checkpoint con d_model = 768, el multiplicador es 0.5. La model card advierte explicitamente que no se debe muestrear con AutoModelForCausalLM ni AutoModelForSeq2SeqLM sin aplicar dicho multiplicador, ya que la temperatura efectiva de los logits seria incorrecta. La carga correcta se realiza mediante la funcion load_novomolgen, que instala el hook de escalado muP de forma automatica. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en dominio quimico: produccion de cadenas SMILES validas a partir de entradas textuales.
- Generacion molecular atomwise: construccion de moleculas token a token por atomo.
- Tarea text2text-generation con pipeline de transformers.
- Integracion con el ecosistema NovoMolGen mediante load_novomolgen para aplicar el escalado muP.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible; el dominio es SMILES y notacion quimica.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo produce cadenas SMILES validas condicionadas por una descripcion textual, util para ampliar librerias quimicas antes de cribado virtual.
- Filtrado y enriquecimiento de datasets quimicos: dado un conjunto de descripciones o propiedades objetivo, el modelo genera moleculas adicionales que se pueden validar con RDKit para construir datasets de entrenamiento.
- Prototipado de pipelines de generacion molecular en GPU consumer: con 157M de parametros y pesos safetensors, el checkpoint cabe en GPUs de gama media, lo que permite iterar rapido en entornos de investigacion sin infraestructura de datacenter.
- Experimentos de escalado muP: al estar entrenado bajo muP con d_base = 384, sirve como referencia para estudiar transferencia de hiperparametros y comportamiento de readout a distintos anchos d_model.
- Generacion condicionada en tareas de optimizacion molecular: el modelo puede integrarse en bucles de optimizacion donde la entrada textual codifica restricciones (por ejemplo, fragmentos o propiedades) y la salida es una molecula SMILES candidata.
- Evaluacion comparativa de modelos quimicos ligeros: como baseline de 157M con licencia Apache 2.0, es adecuado para comparar frente a modelos mayores en tareas de validez y diversidad de SMILES generados.
- Educacion y demostraciones: su tamano reducido y la integracion con transformers facilitan demostraciones reproducibles de generacion molecular en notebooks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,6-0,8 GB solo para pesos (156M parametros), mas overhead de activaciones y KV cache; en la practica cabe holgadamente en 2-4 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,3-0,4 GB de pesos; en 4 bits, alrededor de 0,15-0,2 GB (cuantizacion no documentada por el autor, valores estimados).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, siendo las consumer suficientes para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: transformers con load_novomolgen (metodo documentado por el autor). vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint; al ser t5gemma encoder-decoder y requerir el hook muP, el despliegue con esos motores no esta garantizado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_157m (este) | 156M | no disponible | Generacion molecular (SMILES) | Apache 2.0 | Hugging Face |
| Modelos quimicos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia de categoria, este checkpoint compite con modelos de lenguaje quimico de rango 100-500M, pero no se han identificado alternativas concretas con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- Escalado muP obligatorio: cargar el modelo con AutoModelForSeq2SeqLM o AutoModelForCausalLM sin aplicar logit_mult = 384 / 768 = 0.5 produce logits con temperatura efectiva incorrecta. Es imprescindible usar load_novomolgen.
- Riesgo de alucinacion quimica: como modelo generativo, puede producir cadenas SMILES sintacticamente invalidas o quimicamente inestables; se recomienda validacion con RDKit y filtros de propiedades.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del dataset, por lo que se desconocen sesgos hacia clases quimicas concretas.
- Limitaciones de contexto: la longitud de contexto no esta documentada; entradas largas pueden truncarse o degradar la calidad.
- Dominio restringido: el modelo esta especializado en quimica y SMILES; no debe esperarse buen rendimiento en tareas generales de lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no documenta condiciones adicionales ni avisos de responsabilidad sobre moleculas generadas.
- Caveat de produccion: el checkpoint tiene 0 descargas y 0 likes y fue creado recientemente; no hay evidencia de validacion externa ni de estabilidad en produccion.
- Tamano del repo: 6.9 GB frente a 156M parametros sugiere artefactos adicionales en el repositorio; conviene revisar el contenido antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_4bf15dd5
- Paper, blog, repositorio y demos: no disponibles en la informacion proporcionada.
