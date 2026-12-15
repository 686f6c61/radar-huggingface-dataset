# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_32ef7ac6

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_32ef7ac6 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup sobre la arquitectura Qwen3. Con 31.928.064 parametros (aproximadamente 32 millones), esta disenado para generacion de texto en el dominio de la quimica, concretamente para generacion molecular en representacion SMILES con tokenizacion atomwise.

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que permite escalar hiperparametros de forma transferible entre distintos tamanos de modelo de la misma familia. Se distribuye como checkpoint de transformers en formato safetensors con licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de descubrimiento de farmacos o diseno molecular.

Su relevancia radica en ser un modelo pequeno y especializado (32M) que puede ejecutarse en hardware modesto, orientado a tareas de generacion y exploracion de moleculas mas que a proposito general. El repositorio ocupa aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 31.928.064 (aprox. 32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal de tipo decoder-only, con dimension de modelo d_model = 384 y aproximadamente 32 millones de parametros totales. Se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, de modo que la readout de logits aplica un multiplicador logit_mult = 384 / d_model. Para este checkpoint concreto, d_model = 384, por lo que logit_mult = 1; sin embargo, la model card advierte de que no se debe muestrear directamente con AutoModelForCausalLM sin aplicar el multiplicador de muP, ya que en anchuras distintas de 384 la temperatura efectiva de los logits seria incorrecta. La carga recomendada es mediante la funcion load_novomolgen, que instala el hook de escalado de readout automaticamente.

La especializacion del modelo es la generacion molecular en notacion SMILES con tokenizacion atomwise. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset quimico ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico, orientada a cadenas SMILES de moleculas.
- Generacion molecular con tokenizacion atomwise, adecuada para exploracion de espacio quimico.
- Modelado de lenguaje causal autoregresivo (text-generation).
- Compatible con text-generation-inference y endpoints compatibles segun los tags del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles; el dominio efectivo es la notacion SMILES, no lenguaje natural multilingue.

## Casos de uso

- Generacion de librerias moleculares para cribado virtual: el modelo puede muestrear cadenas SMILES validas para construir librerias combinatorias que alimenten pipelines de docking o cribado de alto rendimiento, aprovechando su especializacion atomwise y su bajo coste computacional.
- Exploracion de espacio quimico en diseno de farmacos: dado un prefijo o contexto quimico, el modelo autocompleta moleculas candidatas que luego se filtran por propiedades ADMET en etapas posteriores.
- Aumento de datos para modelos predictivos de propiedades: se pueden generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de prediccion de actividad o toxicidad.
- Prototipado rapido en investigacion academica: con 32M de parametros cabe en GPU de consumo, lo que permite experimentar con decodificacion, temperaturas y prompts quimicos sin infraestructura dedicada.
- Filtrado y priorizacion de candidatos: integrado en un pipeline de generacion-filtrado, el modelo propone estructuras y un modulo posterior evalua su validez sintetica y propiedades fisicoquimicas.
- Educacion y demostraciones de modelos de lenguaje quimicos: su tamano reducido y licencia Apache 2.0 lo hacen util para ensenar tecnicas de modelado de lenguaje aplicado a quimica y para reproducir experimentos de muP.
- Generacion condicionada por contexto en quimica computacional: como LM causal, puede condicionarse con prefijos SMILES para explorar derivados de un esqueleto molecular dado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 32M de parametros en fp16, aproximadamente 64 MB de pesos; en fp32, unos 128 MB. El consumo total con overhead de runtime suele situarse por debajo de 1 GB.
- GPU recomendadas: cualquier GPU moderna; el modelo cabe holgadamente en GTX 1660, RTX 3060, RTX 4090, A100 o H100. No requiere GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM, e incluso en CPU para inferencia de baja latencia relativa.
- Opciones de despliegue: transformers (con load_novomolgen para aplicar el escalado muP), text-generation-inference (segun tags) y endpoints compatibles. No se documenta soporte explicito de llama.cpp, Ollama o vLLM, aunque al ser un checkpoint transformers estandar podria convertirse.
- Latencia y throughput estimados: no disponibles. Por el tamano (32M) se espera una latencia muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise | 31,9M | no disponible | Quimica / SMILES | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos quimicos tipo ChemLM / MolT5 | no disponible en esta ficha | no disponible | Quimica / moleculas | variable | no disponible |
| Qwen3 base de 32M (si existiera) | ~32M | no disponible | Proposito general | Apache 2.0 | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas; los modelos comparables de la misma categoria (LMs quimicos de ~32M especializados en SMILES) no estan documentados en la fuente.

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o moleculas quimicamente inestables; se recomienda validacion con RDKit u otras herramientas antes de usar las salidas.
- La model card advierte explicitamente de no muestrear con AutoModelForCausalLM sin aplicar el multiplicador muP (logit_mult = 384 / d_model); hacerlo en anchuras distintas de 384 produce temperaturas efectivas incorrectas. Usar load_novomolgen.
- Sesgos conocidos: no documentados; al entrenarse en un dataset quimico concreto, puede reflejar sesgos de la distribucion de moleculas de entrenamiento (sobrerrepresentacion de ciertas familias quimicas).
- Limitaciones de contexto e idioma: no se documenta longitud de contexto ni soporte multilingue; el uso previsto es SMILES, no lenguaje natural.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar atribuciones y avisos del autor.
- Caveats para produccion: modelo muy pequeno (32M) y de investigacion; no hay benchmarks publicados que respalden calidad en tareas concretas. Verificar validez quimica y propiedades antes de cualquier uso real.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_32ef7ac6
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
