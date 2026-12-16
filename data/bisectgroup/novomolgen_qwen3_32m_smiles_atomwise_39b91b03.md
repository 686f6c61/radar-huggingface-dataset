# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_39b91b03

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_39b91b03 es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup, orientado a la generacion de moleculas representadas en formato SMILES. Se trata de un modelo de tipo decoder-only basado en la arquitectura Qwen3, con 31,9 millones de parametros y un enfoque de tokenizacion "atomwise" sobre cadenas SMILES.

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que permite transferir hiperparametros entre distintos tamanos de la familia. En este checkpoint concreto `d_model = 384`, por lo que el multiplicador de readout `logit_mult = 384 / d_model` es igual a 1; sin embargo, el autor advierte que la carga debe hacerse mediante `load_novomolgen` para instalar automaticamente el hook de escalado muP y mantener la temperatura efectiva correcta en variantes de distinta anchura.

Su relevancia radica en ser un modelo pequeno (32M) y especializado en quimica, adecuado para generacion de moleculas en entornos con recursos limitados y como base para experimentos de diseno molecular generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 31.928.064 (aproximadamente 32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo especializado en SMILES, no lenguaje natural general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint emplea una arquitectura transformer decoder-only de la familia Qwen3, con `d_model = 384` y 31,9 millones de parametros. El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, una tecnica que permite escalar hiperparametros de forma consistente entre modelos de distinto tamano dentro de la misma familia. El readout aplica un multiplicador `logit_mult = 384 / d_model` sobre los logits brutos; en este checkpoint ese factor es 1, pero el autor insiste en cargar el modelo con `load_novomolgen` para garantizar el hook de escalado en cualquier variante.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La tokenizacion es "atomwise" sobre cadenas SMILES, lo que implica un vocabulario orientado a simbolos atomicos y de estructura molecular en lugar de texto general.

## Capacidades

- Generacion de moleculas en representacion SMILES.
- Modelado de lenguaje quimico especializado (probabilidad de secuencias SMILES).
- Compatible con `transformers` y con text-generation-inference segun los tags del repositorio.
- Soporte de endpoints compatibles (tag `endpoints_compatible`).
- No consta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No consta soporte multilingue de lenguaje natural; el dominio es SMILES.
- No consta modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento temprano: el modelo muestrea cadenas SMILES validas que pueden filtrarse y evaluarse con docking o propiedades ADMET.
- Aumento de datos quimicos: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico local: muestreo condicionado por prefijos SMILES para generar analogos de un compuesto de referencia.
- Fine-tuning como base para tareas quimicas especificas: al ser un modelo de 32M con licencia Apache-2.0, es viable ajustarlo en una unica GPU consumer para tareas como generacion dirigida o prediccion de propiedades.
- Prototipado e investigacion en modelos generativos de moleculas: su tamano reducido permite iterar rapidamente en experimentos academicos sobre tokenizacion atomwise y muP.
- Evaluacion de tecnicas de escalado muP: sirve como punto de partida para comparar comportamiento con variantes de mayor `d_model` de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 128 MB para los pesos (32M parametros x 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 64 MB para pesos, mas overhead.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen`, text-generation-inference (tag `text-generation-inference`), y endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise | 31,9M | no disponible | SMILES / quimica | Apache-2.0 | Hugging Face |
| Modelos quimicos generativos de ~30M comparables | no disponible | no disponible | quimica | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- La carga directa con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP de readout produce temperaturas efectivas incorrectas en variantes con `d_model != 384`. Debe usarse `load_novomolgen`.
- Modelo especializado en SMILES: no es apto para generacion de texto general ni para tareas fuera del dominio quimico.
- Riesgo de generar SMILES sintacticamente invalidos o moleculas quimicamente inestables; se recomienda validacion posterior con RDKit u otra herramienta.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluacion de calidad de las moleculas generadas.
- Aunque la licencia es Apache-2.0 y permite uso comercial, no se especifican restricciones adicionales en la model card.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que sugiere un modelo reciente o poco adoptado; no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_39b91b03
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
