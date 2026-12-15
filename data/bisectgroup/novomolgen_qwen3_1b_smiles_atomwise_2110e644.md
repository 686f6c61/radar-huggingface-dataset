# bisectgroup/NovoMolGen_qwen3_1b_smiles_atomwise_2110e644

## Resumen

NovoMolGen_qwen3_1b_smiles_atomwise_2110e644 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se basa en la arquitectura Qwen3 con aproximadamente 992 millones de parametros y esta orientado a la generacion de moleculas representadas en notacion SMILES, en concreto bajo un esquema de tokenizacion atomwise. El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con la libreria transformers.

El checkpoint ha sido entrenado bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que implica un multiplicador de readout logit_mult = 384 / d_model = 0,1875 para este modelo (d_model = 2048). Es un detalle critico: no debe muestrearse directamente con AutoModelForCausalLM sin aplicar el multiplicador, o la temperatura efectiva de los logits sera incorrecta. Debe cargarse mediante la funcion load_novomolgen, que instala el hook de escalado automaticamente.

El modelo es relevante para desarrolladores e investigadores que trabajan en drug discovery computacional, generacion de moleculas y modelos de lenguaje quimicos, ya que combina una arquitectura transformer moderna (Qwen3) con un esquema de parametrizacion muP que permite transferir hiperparametros entre anchuras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal language model) |
| Parametros totales | 992.388.608 (~992 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de la familia Qwen3 con 992 millones de parametros y anchura de modelo d_model = 2048. El entrenamiento se ha realizado bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que exige aplicar un factor de escalado en el readout de logits (logit_mult = 384 / 2048 = 0,1875) para obtener una temperatura efectiva correcta al muestrear. El checkpoint esta especializado en generacion de moleculas en notacion SMILES con tokenizacion atomwise.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset quimico ni si se aplicaron tecnicas de RLHF o DPO. La model card unicamente indica que se trata de un checkpoint preentrenado de NovoMolGen, sin detallar el pipeline de alineamiento.

## Capacidades

- Generacion de moleculas en notacion SMILES con tokenizacion atomwise.
- Modelado de lenguaje causal sobre secuencias quimicas.
- Compatibilidad con transformers, text-generation-inference y endpoints compatibles.
- Soporte de carga mediante load_novomolgen con escalado muP automatico.
- Capacidades multilingues: no disponibles (dominio quimico).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo puede muestrear SMILES validos como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en notacion atomwise.
- Filtrado y priorizacion de librerias quimicas: integrado en pipelines de generacion masiva de moleculas para explorar el espacio quimico antes de pasar a simulacion o sintesis.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas que alimenten modelos downstream de ADMET, solubilidad o toxicidad.
- Optimizacion guiada de moleculas: usar el modelo como generador base combinado con funciones de recompensa externas (por ejemplo, docking o scores de propiedades) en bucles de generacion y evaluacion.
- Investigacion en modelos de lenguaje quimicos: servir como baseline preentrenado para experimentos de fine-tuning en tareas especificas como retrosintesis o prediccion de reacciones.
- Exploracion de parametrizacion muP en dominios cientificos: el checkpoint permite estudiar la transferencia de hiperparametros entre anchuras en modelos de lenguaje especializados en quimica.
- Generacion de moleculas con restricciones de tokenizacion atomwise: util en escenarios donde se requiere control granular a nivel de atomo durante la decodificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 4 GB para los pesos (~992 M parametros).
- VRAM estimada en bf16/fp16: aproximadamente 2 GB para los pesos, mas memoria para KV cache y activaciones.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en precision reducida; A100, H100 o RTX 4090 son sobradas para este tamano.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con al menos 6-8 GB de VRAM.
- Opciones de despliegue: transformers con load_novomolgen (obligatorio para aplicar el escalado muP); text-generation-inference y endpoints compatibles segun los tags del Hub. No se confirma soporte de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_1b_smiles_atomwise_2110e644 | ~992 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos Qwen3 base de ~1B | ~1B | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de lenguaje quimico (p. ej. MoleculeGPT, ChemCrow) | variable | no disponible | variable | Hugging Face / repos |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El muestreo directo con AutoModelForCausalLM sin aplicar el multiplicador muP (logit_mult = 0,1875) produce logits con temperatura efectiva incorrecta; es obligatorio usar load_novomolgen.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni cobertura quimica.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir moleculas sintacticamente invalidas o quimicamente inestables; se recomienda validacion con herramientas quimicas (RDKit, etc.).
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero no se detallan restricciones adicionales especificas del dominio quimico.
- El checkpoint tiene 0 descargas y 1 like en el Hub, lo que sugiere un modelo reciente o poco validado por la comunidad.
- Tamano del repo de 35,7 GB, muy superior al de los pesos (~4 GB en fp32), lo que sugiere la presencia de artefactos adicionales (posiblemente multiples revisiones o ficheros auxiliares) que conviene revisar antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_1b_smiles_atomwise_2110e644
