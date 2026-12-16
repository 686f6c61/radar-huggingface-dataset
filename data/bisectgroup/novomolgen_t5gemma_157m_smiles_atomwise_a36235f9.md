# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_a36235f9

## Resumen

NovoMolGen_t5gemma_157m_smiles_atomwise_a36235f9 es un checkpoint preentrenado de un modelo de lenguaje quimico (chemical language model) de tipo encoder-decoder, construido sobre la arquitectura t5gemma y publicado por el grupo bisectgroup. Con 156.052.992 parametros (~157M) y una anchura de modelo (`d_model`) de 768, el modelo esta orientado a la generacion de moleculas representadas como cadenas SMILES, lo que lo convierte en una herramienta especializada para tareas de diseno molecular computacional.

El checkpoint se ha entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, lo que implica un factor de escala en la lectura de logits de `logit_mult = 384 / 768 = 0.5`. Esta caracteristica tecnica es critica para su uso correcto: la model card advierte explicitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, ya que de lo contrario la temperatura efectiva de los logits seria incorrecta. Se recomienda cargar el modelo mediante la utilidad `load_novomolgen`, que instala automaticamente el hook de escalado.

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors y con integracion nativa en la libreria `transformers`. Su relevancia actual radica en que ofrece una alternativa abierta y ligera (~157M parametros) para generacion molecular atomwise, un nicho donde la mayoria de modelos disponibles son o bien propietarios o bien de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (t5gemma) |
| Parametros totales | 156.052.992 (~157M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: quimica, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (`d_model`) | 768 |
| Escala muP (`logit_mult`) | 0.5 (384 / 768) |
| Libreria | transformers |
| Tamano del repositorio | 8.1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una variante encoder-decoder de la familia T5 adaptada al ecosistema Gemma. Con 156M de parametros y `d_model = 768`, esta disenado para tareas de generacion texto-a-texto (pipeline `text2text-generation`), en este caso aplicadas a la generacion de moleculas en notacion SMILES mediante un esquema de tokenizacion atomwise (token a token por atomo).

El entrenamiento se ha realizado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`. Bajo muP, la escala de los logits de salida debe multiplicarse por `d_base / d_model` para preservar la temperatura efectiva al transferir hiperparametros entre anchuras. Para este checkpoint concreto, ese factor es `384 / 768 = 0.5`. La model card insiste en que la carga debe hacerse a traves de `load_novomolgen`, que instala el hook de escalado de lectura muP de forma automatica. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en notacion SMILES mediante decodificacion texto-a-texto.
- Modelado de lenguaje quimico especializado (tokenizacion atomwise).
- Compatibilidad con el pipeline `text2text-generation` de `transformers`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el dominio es quimico, no linguistico).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede producir cadenas SMILES validas a partir de prompts o condicionamientos, sirviendo como generador de bibliotecas moleculares para etapas iniciales de descubrimiento de farmacos.
- Optimizacion de moleculas guiada por propiedades: integrado en un bucle donde un modulo externo evalua propiedades (logP, solubilidad, afinidad) y reinyecta el feedback como contexto, el modelo genera variantes modificadas de una molecula semilla.
- Aumento de datos quimicos: dado que el modelo es ligero (~157M parametros), puede ejecutarse en GPU consumer para generar grandes volumenes de SMILES sinteticos que enriquezcan datasets de entrenamiento de modelos predictivos.
- Modelado de reacciones y transformaciones: usando el formato texto-a-texto, el modelo puede plantearse como generador de productos de reaccion a partir de reactivos codificados en SMILES, siempre que se haya entrenado con ese esquema.
- Prototipado en entornos de investigacion con recursos limitados: su tamano permite experimentar con generacion molecular en una unica GPU RTX 4090 o incluso en GPU de menor VRAM, algo inviable con modelos quimicos de miles de millones de parametros.
- Integracion en pipelines automatizados de diseno molecular: al ser compatible con `transformers` y con endpoints, puede desplegarse como servicio que reciba prompts SMILES y devuelva moleculas generadas, encajando en flujos de CI/CD de quimioinformatica.
- Fine-tuning especifico de dominio: el checkpoint preentrenado sirve como base para ajuste fino en tareas concretas (generacion condicionada a dianas, familias quimicas especificas) gracias a su licencia Apache 2.0 y a su tamano manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa por tamano (157M parametros), en precision fp32 serian ~0.63 GB de pesos, en fp16/bf16 ~0.31 GB y en int8 ~0.16 GB, a lo que habria que sumar el overhead de activaciones y del tokenizador.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer moderna (RTX 3060 en adelante) deberia ser suficiente para inferencia en fp16.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPU consumer con al menos 4-6 GB de VRAM, aunque el dato no esta confirmado en la documentacion.
- Opciones de despliegue: `transformers` con la utilidad `load_novomolgen` del repositorio del autor (obligatorio para aplicar el escalado muP). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria con otros modelos de lenguaje quimico basados en transformers (generacion de SMILES), pero no se han encontrado en la informacion disponible resultados que permitan una comparacion cuantitativa con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_157m_smiles_atomwise_a36235f9 | ~157M | no disponible | Apache 2.0 | safetensors | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escalado muP obligatorio: no debe muestrearse directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar `logit_mult = 384 / 768 = 0.5`; de lo contrario la temperatura efectiva de los logits sera incorrecta. Cargar siempre via `load_novomolgen`.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible de forma explicita; en generacion molecular, el riesgo se traduce en SMILES quimicamente invalidos o moleculas no sintetizables, por lo que se recomienda validacion quimica posterior.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo esta especializado en el dominio quimico y no en lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere un checkpoint muy reciente o poco validado por la comunidad; se recomienda evaluacion propia antes de uso en produccion. El tamano del repositorio (8.1 GB) es desproporcionado respecto a los 157M de parametros, lo que puede indicar la inclusion de artefactos adicionales (checkpoints intermedios, optimizador, etc.) no detallados en la model card.
- No se documenta el esquema exacto de prompts ni el formato de entrada esperado para la generacion atomwise.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_a36235f9
- Repositorio del autor (bisectgroup): no disponible en la informacion proporcionada
- Paper: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
