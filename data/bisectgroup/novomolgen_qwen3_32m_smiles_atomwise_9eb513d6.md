# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_9eb513d6

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado de tipo "chemical language model" desarrollado por bisectgroup. Se trata de un checkpoint de 31,9 millones de parametros basado en la arquitectura Qwen3, disenado especificamente para la generacion de moleculas representadas en formato SMILES (linea atomwise). El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con la libreria transformers.

Su relevancia radica en que aplica una parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que permite escalar la anchura del modelo manteniendo hiperparametros de entrenamiento estables. El checkpoint concreto tiene `d_model = 384`, por lo que el multiplicador de logits (`logit_mult = 384 / d_model`) es igual a 1. Es un modelo de nicho orientado a investigacion en generacion molecular, no a proposito general.

El modelo no dispone de datos publicados sobre idiomas soportados, corpus de entrenamiento ni benchmarks. La model card advierte de forma critica que debe cargarse mediante la funcion `load_novomolgen` para aplicar correctamente el hook de escalado muP, y no directamente con `AutoModelForCausalLM`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only) con parametrizacion muP |
| Parametros totales | 31.928.064 (~32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion estandar. La particularidad principal es que se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. En muP, el readout de logits se escala por el factor `384 / d_model`; para este checkpoint concreto, al coincidir `d_model = 384`, el factor es 1. Sin embargo, la model card insiste en que se debe cargar siempre mediante `load_novomolgen` (que instala automaticamente el hook de escalado del readout muP), ya que otros checkpoints de la familia con distinta anchura requeririan el factor correspondiente para no alterar la temperatura efectiva del muestreo.

La tarea de entrenamiento es generacion de moleculas en formato SMILES con tokenizacion atomwise. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo `9eb513d6` del identificador corresponde a un hash de revision o experimento, y `atomwise` indica el esquema de tokenizacion. No se han documentado innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto especializada en cadenas SMILES (representacion textual de moleculas).
- Generacion de moleculas validas en formato SMILES con tokenizacion atomwise.
- Modelado de lenguaje causal (text-generation) sobre el dominio quimico.
- Compatible con transformers y text-generation-inference (endpoints_compatible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (dominio quimico, no lenguaje natural).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede muestrear cadenas SMILES validas que se convierten a estructuras con RDKit para filtrar por propiedades fisicoquimicas (peso molecular, logP, Lipinski) antes de simulaciones de docking.
- Aumento de datos en quimioinformatica: dado que es un modelo de 32M parametros, puede generar grandes volumenes de moleculas sinteticas en poco tiempo para entrenar modelos discriminativos de prediccion de propiedades.
- Exploracion de espacio quimico en investigacion: util para generar bibliotecas combinatorias de moleculas que cubran regiones del espacio quimico poco representadas en datasets publicos.
- Fine-tuning sobre familias quimicas concretas: al ser un modelo pequeno y con licencia Apache 2.0, es viable ajustarlo con LoRA o full fine-tuning sobre un conjunto reducido de moleculas de una clase terapeutica especifica (por ejemplo, inhibidores de quinasa).
- Prototipado rapido en pipelines de descubrimiento de farmacos: su tamano (~32M) permite integrarlo en entornos con recursos limitados (una unica GPU consumer) para generar y filtrar moleculas en bucles iterativos de optimizacion.
- Investigacion academica sobre modelos de lenguaje quimico: sirve como linea base reproducible para comparar estrategias de tokenizacion (atomwise frente a otros esquemas) o el efecto de muP en el escalado de modelos de dominio.
- Generacion condicionada tras fine-tuning: partiendo del checkpoint preentrenado, se puede adaptar para generacion condicionada a propiedades o a un andamiaje (scaffold) molecular, util en diseno de analogos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 64 MB en FP32 (32M parametros x 4 bytes), ~32 MB en FP16/BF16. Con overhead de activaciones y cache, cabe holgadamente en cualquier GPU con 1 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: transformers (carga obligatoria via `load_novomolgen` para aplicar el escalado muP), text-generation-inference (endpoints_compatible), y despliegue en Hugging Face Inference Endpoints. No hay pesos GGUF publicados para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja (milisegundos por secuencia en GPU), pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen qwen3 32M (este) | ~32M | no disponible | Apache 2.0 | Especializado en SMILES, muP, dominio quimico |
| Modelos de lenguaje quimico de ~30-100M (p. ej. variantes ChemGPT) | ~30-100M | no disponible | variable | No se dispone de datos concretos verificados en la informacion proporcionada |
| Qwen3 base de tamano equivalente | ~32M (si existe) | no disponible | Apache 2.0 | Proposito general en lenguaje natural, no quimico |

No se dispone de informacion suficiente en la busqueda para establecer una comparativa cuantitativa fiable con alternativas concretas. Los modelos comparables de generacion molecular (ChemGPT, MolGPT, etc.) no han sido verificados en esta ficha y sus cifras no deben asumirse.

## Limitaciones y advertencias

- Carga obligatoria via `load_novomolgen`: usar `AutoModelForCausalLM` directamente sin el hook de escalado muP produce logits con temperatura efectiva incorrecta en checkpoints con `d_model != 384`. Aunque en este checkpoint el factor es 1, la model card advierte de no muestrear directamente con la API estandar.
- Sesgos conocidos: no disponibles; al entrenarse sobre un corpus quimico, heredara los sesgos de representacion del dataset (infrarrepresentacion de ciertas clases de moleculas, sesgo hacia farmacos aprobados, etc.).
- Riesgo de alucinacion: en generacion molecular, el riesgo se traduce en SMILES sintacticamente invalidos o estructuras quimicamente inestables; es imprescindible validar con RDKit antes de cualquier uso.
- Limitaciones de contexto o idioma: no se ha documentado la longitud de contexto; el modelo no esta orientado a lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Caveats para produccion: modelo de investigacion sin benchmarks publicados, sin garantias de validez quimica, y con documentacion minima; no recomendado para produccion sin validacion exhaustiva previa del pipeline de generacion y filtrado.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_9eb513d6
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
