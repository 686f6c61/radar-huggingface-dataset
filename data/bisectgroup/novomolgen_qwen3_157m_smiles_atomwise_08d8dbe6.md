# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_08d8dbe6

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup, orientados a la generacion de moleculas representadas como cadenas SMILES. Este checkpoint concreto, `NovoMolGen_qwen3_157m_smiles_atomwise_08d8dbe6`, emplea la arquitectura Qwen3 (transformer decoder-only) con 158.240.256 parametros totales y una anchura de modelo (`d_model`) de 768, y ha sido entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`.

El modelo resuelve el problema de la generacion y modelado de moleculas validas mediante un enfoque de lenguaje natural aplicado a quimica: se entrena sobre representaciones SMILES con tokenizacion atomwise, lo que permite generar estructuras quimicas token a token. Es relevante porque los modelos de lenguaje quimico de este tipo se usan en descubrimiento de farmacos, diseno molecular generativo y filtrado de candidatos, y este checkpoint forma parte de una familia disenada para escalar de forma consistente gracias a muP.

La particularidad tecnica mas importante es que el modelo requiere aplicar un multiplicador de lectura muP (`logit_mult = 384 / d_model = 0.5` para este checkpoint) para que la temperatura efectiva de los logits sea correcta; no debe muestrearse directamente con `AutoModelForCausalLM` sin esa correccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de lenguaje quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 768 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de lectura muP | 0.5 (384 / 768) |
| Libreria | transformers |
| Tamano del repositorio | 3.2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal estandar. El checkpoint pertenece a la familia NovoMolGen, entrenada bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`. En muP, los hiperparametros de inicializacion, tasas de aprendizaje y escalado de salida se definen en funcion de la anchura del modelo, lo que permite transferir hiperparametros entre distintos tamanos de la familia sin reajuste. En concreto, la capa de lectura aplica `logits = raw_logits * (384.0 / d_model)`; para `d_model = 768`, el factor es 0.5.

El sufijo `smiles_atomwise` indica que el entrenamiento se realizo sobre representaciones SMILES con tokenizacion a nivel de atomo, una estrategia habitual en modelos de lenguaje quimico para preservar la validez sintactica de las cadenas generadas. El sufijo `08d8dbe6` corresponde al identificador de revision o experimento del checkpoint. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de moleculas en formato SMILES token a token.
- Modelado de lenguaje quimico con tokenizacion atomwise.
- Generacion autoregresiva condicionada por prefijo (prompt de SMILES parcial).
- Integracion con el ecosistema `transformers` y `text-generation-inference`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.
- No se documentan capacidades multilingues de lenguaje natural; el dominio es quimico.

## Casos de uso

- Generacion de candidatos moleculares en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas a partir de un prompt parcial para proponer estructuras candidatas que luego se filtran con criterios de docking o ADMET.
- Exploracion de espacio quimico: dado un prefijo SMILES que define un fragmento o esqueleto, el modelo completa la estructura, lo que permite generar analogos de un compuesto conocido.
- Filtrado generativo previo a simulacion: al producir moleculas en SMILES, se pueden validar rapidamente con RDKit antes de pasar a costosos calculos de dinamica molecular o DFT.
- Aumento de datos para modelos predictivos de propiedades: el modelo puede generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos QSAR o de prediccion de toxicidad.
- Diseno de librerias combinatorias: muestreando multiples veces con temperatura controlada se obtienen librerias diversas de moleculas para cribado virtual.
- Prototipado de pipelines de quimica generativa: al estar en formato `transformers` y ser compatible con TGI, se puede desplegar rapidamente como servicio de generacion para experimentos internos de investigacion.
- Investigacion en parametrizacion muP: el checkpoint sirve como caso de estudio para validar el escalado de logits en modelos de lenguaje quimico de distinta anchura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0.63 GB solo de pesos (158 M parametros x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 0.32 GB de pesos.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 0.16 GB de pesos.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 0.08 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas para produccion: cualquier GPU con al menos 2-4 GB de VRAM libre; A100 o H100 no son necesarias para este tamano.
- Opciones de despliegue: `transformers` (via `load_novomolgen` para aplicar el hook de escalado muP), `text-generation-inference` (tag `endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise_08d8dbe6 | 158 M | no disponible | Apache 2.0 | Modelo de lenguaje quimico SMILES atomwise, muP |
| Otros checkpoints NovoMolGen de la familia | no disponible | no disponible | Apache 2.0 | Misma familia, distinta anchura y revision |
| Modelos de lenguaje quimico SMILES de otros autores | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Requiere aplicar el multiplicador de lectura muP (`logit_mult = 0.5` para `d_model = 768`); muestrear directamente con `AutoModelForCausalLM` produce logits con temperatura efectiva incorrecta. Debe cargarse via `load_novomolgen`.
- El modelo genera cadenas SMILES que pueden no ser quimicamente validas; es imprescindible validar con RDKit u otra herramienta antes de usar las moleculas en pipelines downstream.
- Riesgo de alucinacion quimica: puede producir estructuras con valencias incorrectas, atomos improbables o fragmentos no sintetizables.
- No se documentan sesgos especificos, pero el modelo hereda los sesgos del dataset de entrenamiento (no disponible), lo que puede sesgar la generacion hacia regiones concretas del espacio quimico.
- No se documenta la longitud de contexto ni el numero de tokens de entrenamiento, lo que limita la planificacion de prompts largos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la validez quimica de las salidas.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere que es un experimento reciente o poco validado por la comunidad.
- No se documenta soporte de cuantizacion ni de motores de inferencia alternativos (llama.cpp, Ollama, vLLM).

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_08d8dbe6
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
