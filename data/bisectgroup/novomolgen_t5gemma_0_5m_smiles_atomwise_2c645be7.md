# bisectgroup/NovoMolGen_t5gemma_0_5m_smiles_atomwise_2c645be7

## Resumen

NovoMolGen_t5gemma_0_5m_smiles_atomwise_2c645be7 es un checkpoint de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se construye sobre la arquitectura t5gemma (encoder-decoder de la familia Gemma adaptada a la libreria transformers) y esta especializado en generacion de moleculas representadas como cadenas SMILES, con tokenizacion atomwise. El modelo esta disenado para tareas text2text de quimica computacional, como la generacion condicionada de estructuras moleculares.

El checkpoint tiene un total de 485.248 parametros de pesos segun los metadatos del Hub y una anchura de modelo (d_model) de 64, lo que lo situa en la categoria de modelos muy pequenos, orientados a experimentacion, ablaciones o entrenamiento con parametrizacion muP (maximal-update parameterization). La licencia es Apache 2.0.

Su relevancia practica radica en que forma parte de una familia de modelos entrenados bajo muP con anchura base d_base = 384, lo que permite escalar la anchura sin reajustar hiperparametros. Es un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta, por lo que debe tratarse como material experimental mas que como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, text2text-generation) |
| Parametros totales | 485.248 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder de la familia Gemma integrada en la libreria transformers, configurada para generacion text2text. La anchura del modelo es d_model = 64, muy por debajo de la anchura base d_base = 384 usada durante el entrenamiento con muP (maximal-update parameterization). El checkpoint ha sido entrenado especificamente para generacion molecular con representacion SMILES y tokenizacion atomwise, dentro del proyecto NovoMolGen.

La innovacion tecnica destacable es el uso de muP con escalado de lectura de logits: `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint, el multiplicador es 384 / 64 = 6. El autor advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP, porque la temperatura efectiva de los logits seria incorrecta en anchuras distintas de 384. La carga debe hacerse mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SMILES mediante generacion text2text (seq2seq).
- Tokenizacion atomwise, orientada a la representacion de atomos y enlaces en cadenas SMILES.
- Generacion condicionada de estructuras moleculares (pipeline text2text-generation).
- Compatible con endpoints de inferencia del Hub (tag endpoints_compatible).
- Capacidad de razonamiento general, codigo, matematicas, vision, audio o tool calling: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible; el dominio es quimico, no linguistico.
- Modo thinking, agentes o multi-step reasoning: no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo recibe una descripcion o condicion en texto y genera cadenas SMILES que pueden filtrarse posteriormente con herramientas de quimioinformatica (RDKit) para propiedades ADME o docking.
- Aumento de datos para entrenamiento de modelos quimicos: al ser un modelo pequeno (485.248 parametros), puede ejecutarse en lotes masivos para generar variantes SMILES sinteticas que amplien datasets de quimica.
- Experimentacion con parametrizacion muP: el checkpoint sirve como caso de estudio para investigar el escalado de anchura y el efecto del multiplicador de lectura (384 / d_model) en modelos seq2seq pequenos.
- Ablaciones de tokenizacion atomwise frente a tokenizacion por caracteres o subwords: permite comparar el impacto de la tokenizacion atomwise en la validez de las SMILES generadas.
- Prototipado rapido en entornos con recursos limitados: su tamano minimo permite inferencia en CPU o en GPU consumer de gama baja para pruebas de concepto de generacion molecular.
- Generacion condicionada en pipelines de quimica computacional: integrable como etapa seq2seq dentro de un flujo text2text-generation para proponer estructuras a partir de prompts quimicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamano de 485.248 parametros; en la practica, el cuello de botella sera el overhead del runtime de PyTorch/transformers mas que los pesos.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en GPU integradas.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen` con el hook muP), endpoints de inferencia del Hub (tag endpoints_compatible). No se dispone de informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_0_5m_smiles_atomwise_2c645be7 | 485.248 | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Otros checkpoints NovoMolGen de la familia | no disponible | no disponible | Apache 2.0 (segun model card) | no disponible |
| Modelos quimicos SMILES de proposito general | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin el multiplicador muP (384 / d_model = 6) produce logits con temperatura efectiva incorrecta. Debe cargarse siempre con `load_novomolgen`.
- Modelo experimental: 0 descargas y 0 likes en el Hub; no hay evidencia publica de validacion en produccion.
- Tamano muy reducido (485.248 parametros, d_model = 64): la calidad de las moleculas generadas puede ser limitada frente a modelos de mayor escala.
- No se dispone de informacion sobre sesgos, tasa de alucinacion, validez quimica de las SMILES generadas ni cobertura de espacio quimico.
- No se dispone de informacion sobre longitud de contexto ni sobre el formato exacto de prompts esperado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre idoneidad para aplicaciones reguladas (farmacia, quimica industrial).
- El codigo de carga hace referencia a `src.utils.runtime`, un modulo del repositorio del autor no incluido en el Hub; es necesario obtenerlo del proyecto NovoMolGen.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_0_5m_smiles_atomwise_2c645be7
- Repositorio del proyecto NovoMolGen: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
