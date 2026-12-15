# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_3831e8af

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_3831e8af es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3 con aproximadamente 31,9 millones de parametros, especializado en la generacion de moleculas representadas como cadenas SMILES mediante un enfoque atomwise.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para tareas de generacion molecular y modelado de lenguaje quimico. Su relevancia radica en que aplica parametrizacion muP (maximal-update parameterization) con una anchura base de 384, lo que permite escalar el modelo a distintas anchuras manteniendo la consistencia en la temperatura efectiva de los logits.

El checkpoint tiene un tamano de repositorio de 0,1 GB y se distribuye en formato safetensors compatible con la libreria transformers. El modelo no registra descargas ni likes en el Hub en el momento de la consulta, lo que sugiere un lanzamiento reciente o de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo Qwen3 para generacion de texto causal, con un total de 31.928.064 parametros. La anchura del modelo es `d_model = 384`, que coincide con la anchura base `d_base = 384` de la parametrizacion muP empleada en el entrenamiento.

Un aspecto tecnico destacable es el uso de muP (maximal-update parameterization) con un multiplicador de lectura de logits definido como `logit_mult = 384 / d_model`. Para este checkpoint concreto, al ser `d_model = 384`, el multiplicador es 1. La model card advierte de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, ya que en anchuras distintas de 384 la temperatura efectiva de los logits seria incorrecta. Se recomienda cargar el modelo mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El enfoque de generacion es atomwise sobre representaciones SMILES.

## Capacidades

- Generacion de texto especializada en quimica y generacion molecular.
- Generacion de moleculas en notacion SMILES mediante enfoque atomwise.
- Modelado de lenguaje quimico preentrenado (pretrained checkpoint, no necesariamente ajustado para instrucciones).
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues no disponibles (idiomas no especificados).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en lenguaje quimico.
- Aumento de datos para quimioinformatica: generar moleculas sinteticas en SMILES para ampliar datasets de entrenamiento de modelos predictivos de propiedades, con la precaucion de validar la validez quimica de cada cadena generada.
- Exploracion atomwise de espacio quimico: el enfoque atomwise permite construir moleculas paso a paso, util para estudiar transiciones locales en la estructura molecular.
- Fine-tuning para tareas quimicas especificas: al ser un checkpoint preentrenado pequeno (32M parametros), es adecuado como base para ajuste fino en tareas como prediccion de propiedades o generacion condicionada.
- Prototipado en entornos con recursos limitados: su tamano reducido permite experimentar con generacion molecular en GPU de consumo o incluso CPU.
- Investigacion en parametrizacion muP: sirve como caso de estudio para validar el escalado de temperatura efectiva en modelos de lenguaje quimico con distintas anchuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 31,9 millones de parametros, la inferencia en precision completa (fp32) requeriria aproximadamente 128 MB de pesos, mas overhead de activaciones y contexto. En fp16/bf16 rondaria los 64 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere hardware de datacenter. Funciona en GPU de consumo como RTX 3060, RTX 4090, e incluso en CPU.
- Cabe holgadamente en cualquier GPU de consumo actual y en la mayoria de GPUs integradas.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen`), text-generation-inference y endpoints compatibles segun los tags del Hub. No se documenta soporte explicito de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise_3831e8af | 31,9M | no disponible | Apache 2.0 | Generacion molecular SMILES atomwise |
| no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP; hacerlo produce una temperatura efectiva incorrecta en anchuras distintas de 384. Es obligatorio usar `load_novomolgen`.
- Al ser un checkpoint preentrenado (no ajustado para instrucciones), no se garantiza un comportamiento conversacional ni de seguimiento de instrucciones.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre datos quimicos podria reflejar sesgos de la distribucion de moleculas del dataset de entrenamiento.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas quimicamente invalidas; se requiere validacion con herramientas de quimioinformatica antes de cualquier uso en produccion.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que limita la planificacion de despliegue.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento, no documentada.
- El modelo no registra descargas ni likes en el Hub, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_3831e8af
