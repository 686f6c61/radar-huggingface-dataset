# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_856a7229

## Resumen

NovoMolGen_qwen3_0_5m_smiles_atomwise_856a7229 es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo extremadamente pequeno (473.024 parametros totales segun los metadatos del Hub) basado en la arquitectura qwen3 y orientado a la generacion de moleculas representadas en formato SMILES, con un enfoque atomwise.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base `d_base = 384`, lo que obliga a aplicar un multiplicador de lectura (`logit_mult = 384 / d_model = 6` para este checkpoint con `d_model = 64`) para muestrear correctamente. Esta peculiaridad lo hace relevante para investigacion en modelos de lenguaje quimico de escala reducida y para experimentos de escalado controlado, aunque su tamano minimo y la ausencia de datos publicados de rendimiento lo sitúan en un ambito estrictamente experimental.

La licencia Apache 2.0 permite uso comercial y modificacion, pero el modelo no dispone de resultados de benchmarks publicados ni de informacion detallada sobre datos de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo qwen3 (modelo de lenguaje causal) |
| Parametros totales | 473.024 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint emplea la arquitectura qwen3, un transformer causal de generacion de texto, adaptado al dominio quimico para generar cadenas SMILES. El modelo se entrena bajo parametrizacion muP con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros entre anchuras de modelo y facilita el escalado controlado. Para este checkpoint concreto, `d_model = 64`, por lo que el multiplicador de lectura de logits es `384 / 64 = 6`.

La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, ya que la temperatura efectiva de los logits seria incorrecta en anchuras distintas de 384. Se recomienda cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente cadenas SMILES para representacion de moleculas.
- Enfoque atomwise para la generacion molecular.
- Compatibilidad con la libreria transformers y con text-generation-inference (tags del Hub: `text-generation-inference`, `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas que sirvan como punto de partida para cribado virtual, siempre que se aplique el escalado muP correcto mediante `load_novomolgen`.
- Experimentos de escalado con muP: su reducido tamano (473.024 parametros) y su configuracion muP lo hacen adecuado como punto de partida para estudios de transferencia de hiperparametros entre anchuras de modelo.
- Investigacion academica en modelos de lenguaje quimico: util como baseline de muy bajo coste computacional para comparar tecnicas de tokenizacion atomwise frente a alternativas.
- Prototipado rapido en entornos con recursos limitados: al caber en CPU y en cualquier GPU consumer, permite validar ideas de generacion molecular sin infraestructura dedicada.
- Generacion de datos sinteticos para aumento de datasets quimicos: puede producir SMILES adicionales para preentrenamiento o fine-tuning de modelos mayores, sujeto a validacion quimica posterior.
- Educacion y demos de modelos de lenguaje de dominio especifico: su tamano minimo facilita explicar el funcionamiento de un transformer causal aplicado a quimica en entornos docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado que el modelo tiene 473.024 parametros (aproximadamente 1,9 MB en fp32 y menos de 1 MB en fp16/bf16).
- GPU recomendadas: cualquier GPU, incluidas integradas; no requiere GPU dedicada.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers con la funcion `load_novomolgen` del repositorio `src.utils.runtime`; compatible con text-generation-inference segun los tags del Hub. No se confirma soporte de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_0_5m_smiles_atomwise_856a7229 | 473.024 | no disponible | no disponible | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo requiere obligatoriamente aplicar el multiplicador de lectura muP (`logit_mult = 384 / d_model = 6` para este checkpoint) mediante `load_novomolgen`; muestrear con `AutoModelForCausalLM` directamente produce logits con temperatura efectiva incorrecta.
- Con 473.024 parametros, la capacidad de generacion de moleculas quimicamente validas y diversas es muy limitada en comparacion con modelos de mayor escala.
- No hay resultados de benchmarks publicados que respalden su rendimiento en tareas de generacion molecular.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma.
- Aunque la licencia apache-2.0 permite uso comercial, la ausencia de evaluacion publicada desaconseja su uso en produccion sin validacion exhaustiva.
- El repositorio tiene un tamano de 0.0 GB y 0 descargas, lo que sugiere un modelo experimental sin adopcion verificada.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_856a7229
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
