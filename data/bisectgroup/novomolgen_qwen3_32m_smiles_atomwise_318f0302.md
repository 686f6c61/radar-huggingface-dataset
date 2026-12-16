# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_318f0302

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_318f0302 es un checkpoint preentrenado de un modelo de lenguaje quimico (chemical language model) desarrollado por bisectgroup, construido sobre la arquitectura Qwen3 y especializado en generacion de moleculas representadas como cadenas SMILES. Con 31.928.064 parametros, se trata de un modelo de escala muy reducida pensado para tareas de generacion molecular atomwise ("smiles_atomwise"), un enfoque en el que la secuencia de salida modela la molecula atomo a atomo en lugar de token a token.

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros entre anchuras de red sin reajustar la tasa de aprendizaje. En este checkpoint concreto, `d_model = 384`, por lo que el multiplicador de lectura muP (`logit_mult = 384 / d_model`) es igual a 1. La relevancia actual reside en su uso como modelo base para fine-tuning en tareas de diseno molecular, cribado virtual y generacion condicionada, con una huella de memoria minima (repo de 0,1 GB) que permite ejecutarlo en hardware muy modesto.

La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de descubrimiento de farmacos. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) con parametrizacion muP (d_base = 384) |
| Parametros totales | 31.928.064 (~32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio: SMILES / notacion quimica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo Qwen3, con `d_model = 384` y 31,9 millones de parametros totales. La innovacion tecnica principal es el entrenamiento bajo maximal-update parameterization (muP): todos los modelos NovoMolGen se entrenan con anchura base `d_base = 384` y aplican un escalado de lectura `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint, al coincidir `d_model` con `d_base`, el multiplicador es 1, pero la model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP, ya que en anchuras distintas de 384 la temperatura efectiva de los logits seria incorrecta. La carga debe realizarse mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "smiles_atomwise" indica que la tokenizacion y el modelado se realizan a nivel de atomo sobre cadenas SMILES, lo que condiciona la generacion molecular a una representacion atomo a atomo.

## Capacidades

- Generacion de moleculas en notacion SMILES mediante modelado autorregresivo atomo a atomo.
- Modelado de lenguaje quimico de dominio: prediccion de la siguiente pieza atomica en una cadena SMILES.
- Base para fine-tuning en tareas de diseno molecular y generacion condicionada.
- Compatible con el ecosistema transformers y con text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (dominio quimico, no lenguaje natural).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo puede muestrear cadenas SMILES validas que se filtran posteriormente con RDKit para obtener moleculas parseables y evaluar propiedades fisicoquimicas, gracias a su modelado atomo a atomo.
- Fine-tuning para diseno de farmacos: al ser un checkpoint preentrenado de 32M parametros con licencia Apache 2.0, sirve como punto de partida para ajuste supervisado sobre datasets de moleculas activas de un target concreto.
- Generacion condicionada por propiedades: mediante fine-tuning o prompting con prefijos que codifiquen propiedades (por ejemplo, logP o peso molecular), el modelo puede generar moleculas sesgadas hacia un perfil deseado.
- Exploracion de espacio quimico en investigacion academica: su reducido tamano permite entrenar y evaluar variantes en una sola GPU consumer, facilitando experimentos reproducibles sobre tokenizacion atomwise frente a tokenizacion subword.
- Generacion de librerias combinatorias: el modelo puede producir grandes lotes de SMILES para enriquecer librerias virtuales antes de un cribado docking, con coste computacional muy bajo.
- Estudio de escalado muP en modelos quimicos: al estar entrenado con muP y anchura base 384, permite comparar el efecto de la anchura `d_model` en la calidad de generacion aplicando el multiplicador de lectura correspondiente.
- Integracion en pipelines de text-generation-inference: el tag `endpoints_compatible` permite desplegarlo como endpoint de generacion de texto para servir SMILES a aplicaciones downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 128 MB para los pesos (31,9M parametros x 4 bytes), mas overhead de activaciones y contexto.
- VRAM estimada en fp16/bf16: aproximadamente 64 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, y tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: transformers (via `load_novomolgen` con el hook muP), text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise | 31,9M | no disponible | Quimica (SMILES atomwise) | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos: al modelar atomo a atomo, no hay garantia de que las cadenas generadas sean moleculas quimicamente validas; es necesario validar con RDKit u otra herramienta.
- Escalado muP obligatorio: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador `384 / d_model`; hacerlo produce temperaturas efectivas incorrectas en anchuras distintas de 384. Usar siempre `load_novomolgen`.
- Sesgos conocidos: no disponible; el sesgo dependera del dataset de entrenamiento quimico, no documentado.
- Alucinacion: en el contexto de generacion molecular, el equivalente es la produccion de estructuras invalidas o no sintetizables, no documentado en la model card.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo no es multilingue en lenguaje natural, sino de dominio quimico.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia.
- Caveat para produccion: el modelo es un checkpoint preentrenado base, no un modelo afinado para una tarea concreta; su calidad en generacion condicionada dependera del fine-tuning posterior.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_318f0302
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
