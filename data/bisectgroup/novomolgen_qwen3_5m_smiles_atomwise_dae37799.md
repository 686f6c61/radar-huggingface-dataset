# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_dae37799

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_dae37799 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, publicado por bisectgroup. Emplea la arquitectura Qwen3 con 192 dimensiones de modelo y 4.755.840 parametros totales, y esta especializado en generacion de moleculas representadas como cadenas SMILES en formato atomwise. El modelo se distribuye en formato safetensors bajo libreria transformers y licencia Apache 2.0.

El checkpoint se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que obliga a aplicar un multiplicador de lectura logit_mult = 384 / d_model = 2 para este modelo concreto (d_model = 192). Sin esa correccion, la temperatura efectiva de los logits es incorrecta, por lo que la model card insiste en cargarlo mediante la funcion load_novomolgen en lugar de con AutoModelForCausalLM o AutoModelForSeq2SeqLM directamente.

Su relevancia actual radica en que permite generar moleculas validas en SMILES con un modelo de menos de 5 millones de parametros, apto para inferencia en CPU o GPU de gama baja, y con una licencia permisiva que facilita su integracion en pipelines de descubrimiento de farmacos y quimica computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only) |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 192 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de lectura logit_mult | 2 (384 / 192) |
| Tamano del repositorio | 0.3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only de tipo causal para generacion de texto, en una configuracion muy reducida con d_model = 192 y 4.755.840 parametros. La tarea de especializacion es la generacion de moleculas en notacion SMILES con tokenizacion atomwise, es decir, token a nivel de atomo. El entrenamiento se realiza bajo parametrizacion muP con anchura base 384: los logits en bruto se escalan por 384 / d_model, de modo que en este checkpoint el factor aplicado es 2.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es precisamente el uso de muP con escalado de lectura dependiente de la anchura, que permite trasladar hiperparametros de un modelo base de anchura 384 a modelos mas estrechos como este (d_model = 192) manteniendo el comportamiento de la temperatura efectiva. La carga correcta requiere la funcion load_novomolgen, que instala automaticamente el hook de escalado muP.

## Capacidades

- Generacion de moleculas en notacion SMILES con tokenizacion atomwise.
- Generacion de texto autoregresiva en el dominio de la quimica computacional.
- Modelo de lenguaje causal apto para completar y muestrear secuencias SMILES condicionadas a un prompt.
- Capacidad de ejecucion en hardware muy modesto por su tamano inferior a 5 millones de parametros.
- Compatibilidad con transformers y text-generation-inference (endpoints_compatible segun los tags del Hub).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de bibliotecas de moleculas candidatas: el modelo puede muestrear secuencias SMILES desde prompts iniciales para producir conjuntos amplios de moleculas que despues se filtran por propiedades fisicoquimicas en un pipeline de cribado virtual.
- Aumento de datos en quimica computacional: al ser un modelo pequeno y rapido, puede generar variantes de SMILES para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, solubilidad, toxicidad).
- Exploracion de espacio quimico en entornos con recursos limitados: sus menos de 5 millones de parametros permiten ejecutarlo en CPU o en GPUs de consumo, lo que facilita experimentos de generacion masiva sin infraestructura dedicada.
- Prototipado de modelos de lenguaje quimicos: sirve como punto de partida para fine-tuning sobre conjuntos SMILES especificos (por ejemplo, familias de farmacos o materiales) gracias a su licencia Apache 2.0 y a su reducido coste de entrenamiento.
- Integracion en pipelines de descubrimiento de farmacos: el modelo puede actuar como generador de propuestas dentro de un bucle de optimizacion donde un oraculo externo evalua las moleculas generadas y realimenta el prompt.
- Investigacion sobre parametrizacion muP: el checkpoint es un caso practico de transferencia de hiperparametros muP entre anchuras (d_base 384 frente a d_model 192) y puede usarse para estudiar el efecto del escalado de lectura en modelos pequenos.
- Generacion condicionada por prefijos estructurales: al ser un modelo causal, permite completar fragmentos SMILES dados como prompt, util para decorar scaffolds o proponer sustituciones sobre una estructura base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4,75 millones de parametros en fp32 ocupan aproximadamente 19 MB de pesos, mas el estado de la cache KV segun la longitud de contexto). Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien es viable en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier tarjeta moderna (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas.
- Opciones de despliegue: transformers con load_novomolgen (metodo recomendado por la model card), text-generation-inference (endpoints_compatible segun los tags). No se documentan soportes para vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia muy baja, pero no hay cifras publicadas.
- Nota critica de despliegue: es obligatorio aplicar el multiplicador muP logit_mult = 2; cargar con AutoModelForCausalLM sin ese escalado produce una temperatura efectiva incorrecta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_dae37799 | 4.755.840 | no disponible | SMILES atomwise (quimica) | Apache 2.0 | Hugging Face (bisectgroup) |
| Otros checkpoints NovoMolGen de la misma familia | no disponible | no disponible | SMILES (quimica) | Apache 2.0 (segun la model card) | Hugging Face (bisectgroup) |
| Modelos de lenguaje quimicos de mayor tamano | no disponible | no disponible | SMILES / quimica | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la familia NovoMolGen y a la categoria general de modelos de lenguaje quimicos.

## Limitaciones y advertencias

- Riesgo de generar SMILES sintacticamente invalidos o moleculas quimicamente inestables; se recomienda validacion con RDKit u otra herramienta de quimica antes de cualquier uso downstream.
- La carga directa con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP (logit_mult = 2) produce logits con temperatura efectiva incorrecta; es imprescindible usar load_novomolgen.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre datos quimicos, su comportamiento fuera del dominio SMILES no esta caracterizado.
- Longitud de contexto no documentada; secuencias SMILES muy largas pueden exceder la ventana efectiva del modelo.
- Idiomas soportados no disponibles; el modelo esta orientado a notacion SMILES, no a texto natural multilingue.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de notificacion de cambios.
- El modelo tiene 0 descargas y 0 likes en el Hub y fue creado en diciembre de 2026; no hay evidencia publica de validacion por terceros.
- No se documentan resultados de benchmarks, por lo que no se puede garantizar su rendimiento frente a alternativas.
- La model card hace referencia a codigo externo (src.utils.runtime) no incluido en el repositorio del modelo; es necesario obtenerlo del proyecto NovoMolGen.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_dae37799
- Repositorio del proyecto NovoMolGen: no disponible en la informacion proporcionada
- Paper: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
