# bisectgroup/NovoMolGen_t5gemma_71m_smiles_atomwise_8d7aee5e

## Resumen

NovoMolGen_t5gemma_71m_smiles_atomwise_8d7aee5e es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura t5gemma, desarrollado por bisectgroup dentro del proyecto NovoMolGen. El modelo aborda la generacion de moleculas representadas como cadenas SMILES mediante una tarea text2text-generation (secuencia a secuencia), lo que permite mapear representaciones textuales de moleculas a otras representaciones o generar nuevas estructuras quimicas validas.

El checkpoint tiene 75.920.384 parametros de pesos completos y una dimension de modelo (d_model) de 512, con un tamano de repositorio de 3,9 GB. Se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con la libreria transformers. La variante "atomwise" sugiere un tratamiento token a token de los atomos en la representacion SMILES.

Su relevancia radica en que aplica parametrizacion muP (maximal-update parameterization) con una anchura base de 384, lo que exige aplicar un factor de escala en la readout (logit_mult = 384 / 512 = 0,75) para muestrear correctamente. Esto lo convierte en una pieza tecnica especializada para pipelines de diseno molecular y generacion de compuestos en quimica computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder, text2text-generation) |
| Parametros totales | 75.920.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder de tipo transformer orientada a tareas de generacion secuencia a secuencia. El checkpoint corresponde a una variante de 71M de parametros con d_model = 512, entrenada bajo parametrizacion muP con anchura base d_base = 384. Esto implica que los logits deben escalarse por el factor 384 / d_model = 0,75 antes de muestrear; de lo contrario, la temperatura efectiva de los logits seria incorrecta en anchuras distintas de 384.

La model card indica que todos los modelos NovoMolGen se entrenan con muP y que la carga debe realizarse mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado de la readout. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La variante "smiles_atomwise" indica que el modelo opera sobre cadenas SMILES con tokenizacion atomo a atomo.

## Capacidades

- Generacion de moleculas en formato SMILES mediante tareas text2text.
- Transformacion entre representaciones quimicas textuales (secuencia a secuencia).
- Modelado de lenguaje quimico especializado en estructuras moleculares.
- Compatibilidad con la libreria transformers y con endpoints compatibles.
- Soporte de parametrizacion muP con escalado de readout integrado via `load_novomolgen`.
- Capacidades multilingues: no disponibles (dominio quimico).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo puede producir cadenas SMILES validas a partir de representaciones de entrada, util para ampliar librerias de compuestos antes de filtrados de docking o ADMET.
- Optimizacion de estructuras lideres: mediante tareas secuencia a secuencia, se pueden transformar moleculas de partida en variantes modificadas para explorar analogos en programas de descubrimiento de farmacos.
- Aumento de datos quimicos: generar variantes SMILES de compuestos existentes para entrenar modelos predictivos de propiedades con datasets ampliados.
- Diseno de librerias combinatorias: producir conjuntos de moleculas con patrones estructurales controlados a partir de plantillas textuales.
- Integracion en pipelines de quimica computacional: al cargarse con `load_novomolgen` y soportar transformers, puede insertarse en flujos automatizados de generacion y evaluacion de compuestos.
- Investigacion en modelado de lenguaje quimico: servir como checkpoint base para fine-tuning en tareas especificas como prediccion de propiedades o generacion condicionada.
- Prototipado de modelos muP: util como referencia para estudiar el escalado de readout en arquitecturas t5gemma de distinta anchura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 75,9M de parametros, en fp32 ocuparia aproximadamente 0,3 GB de pesos, y en fp16/bf16 alrededor de 0,15 GB, mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponibles; por tamano, el modelo es ejecutable en GPUs consumer (por ejemplo, RTX 3060, RTX 4090) y en aceleradores de datacenter (A100, H100) sin problema de memoria.
- Cabe en GPU consumer: si, dado su tamano reducido (71M).
- Opciones de despliegue: transformers con `load_novomolgen` (requerido para el escalado muP); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_71m_smiles_atomwise_8d7aee5e | 75,9M | no disponible | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Requiere aplicar el multiplicador muP de readout (logit_mult = 0,75 para d_model = 512); muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` produce logits con temperatura efectiva incorrecta.
- Debe cargarse mediante `load_novomolgen` para instalar el hook de escalado; el uso fuera de ese flujo puede degradar la calidad de generacion.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado; en generacion de SMILES, existe riesgo de producir cadenas quimicamente invalidas, por lo que se recomienda validacion con herramientas quimioinformaticas.
- Limitaciones de contexto o idioma: no disponibles; el modelo esta orientado al dominio quimico y a representaciones SMILES.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de sus terminos.
- Caveat para produccion: el checkpoint tiene 0 descargas y 0 likes en el Hub, y fecha de creacion reciente; conviene validar su comportamiento antes de desplegarlo en entornos productivos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_71m_smiles_atomwise_8d7aee5e
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
