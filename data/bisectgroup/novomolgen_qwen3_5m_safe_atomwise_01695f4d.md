# bisectgroup/NovoMolGen_qwen3_5m_safe_atomwise_01695f4d

## Resumen

NovoMolGen_qwen3_5m_safe_atomwise_01695f4d es un checkpoint preentrenado de un modelo de lenguaje quimico (chemical language model) desarrollado por bisectgroup dentro del proyecto NovoMolGen. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, con 4.755.840 parametros totales y un ancho de modelo (d_model) de 192, disenado especificamente para la generacion de moleculas representadas como texto.

El modelo se entrena bajo maximal-update parameterization (muP) con un ancho base de 384, lo que implica que la lectura de logits debe escalarse con un factor `logit_mult = 384 / d_model = 2` para este checkpoint. Esta caracteristica es critica: si se muestrea directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP, la temperatura efectiva de los logits sera incorrecta.

Su relevancia radica en que ofrece un modelo pequeno (menos de 5 millones de parametros) especializado en generacion molecular atomwise, con licencia Apache 2.0, lo que facilita su integracion en pipelines de descubrimiento de farmacos y quimica computacional en entornos con recursos limitados. El sufijo "safe_atomwise" sugiere un entrenamiento orientado a la generacion atomo a atomo con restricciones de validez quimica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (text-generation), parametrizacion muP con ancho base 384 |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de la familia Qwen3 orientada a generacion de texto, adaptada al dominio quimico como chemical language model. Cuenta con 4.755.840 parametros y un ancho de modelo d_model = 192, lo que lo situa en la categoria de modelos ultrapequenos.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con ancho base d_base = 384, una tecnica que permite transferir hiperparametros de forma consistente entre modelos de distinto tamano. Para este checkpoint concreto, el factor de escala de lectura de logits es `logit_mult = 384 / 192 = 2`. La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar este multiplicador, ya que la temperatura efectiva de los logits seria incorrecta en anchos distintos de 384. Se debe cargar mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto especializada en representaciones moleculares (generacion atomwise de moleculas).
- Generacion de moleculas quimicamente validas segun el sufijo "safe_atomwise" del checkpoint.
- Modelado de lenguaje quimico para tareas de descubrimiento molecular y diseno de farmacos.
- Compatibilidad con la libreria transformers y con text-generation-inference (endpoints_compatible).
- Soporte de inferencia en GPU mediante `load_novomolgen` con escalado muP automatico.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos especiales como thinking o vision.

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo puede muestrear secuencias moleculares atomo a atomo para proponer estructuras candidatas que se filtran posteriormente por propiedades fisicoquimicas, aprovechando su entrenamiento especifico en quimica.
- Aumento de datos para modelos predictivos de propiedades: dado su bajo coste computacional, puede generar grandes volumenes de moleculas sinteticas para entrenar o aumentar datasets de modelos QSAR/QSPR.
- Exploracion de espacio quimico en entornos con recursos limitados: con menos de 5 millones de parametros, puede ejecutarse en CPU o en GPUs de consumo para prototipado rapido de pipelines de diseno molecular.
- Generacion condicionada en pipelines de optimizacion molecular: integrado en bucles de optimizacion (por ejemplo, algoritmos geneticos o Bayesian optimization) donde el modelo propone nuevas estructuras a partir de prefijos o prompts quimicos.
- Investigacion academica en modelado de lenguaje quimico: sirve como linea base reproducible bajo licencia Apache 2.0 para comparar tecnicas de parametrizacion muP y generacion atomwise.
- Prototipado de servicios de generacion molecular via text-generation-inference: al ser endpoints_compatible, puede desplegarse como endpoint de generacion de texto para aplicaciones de quimica computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4,76 millones de parametros en FP32 equivalen a unos 19 MB de pesos; el repo ocupa 0,3 GB incluyendo ficheros auxiliares). Cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso CPU es suficiente; tambien es compatible con A100 o H100 aunque no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers con `load_novomolgen` (obligatorio para aplicar el escalado muP), text-generation-inference (endpoints_compatible). No se ha confirmado compatibilidad con llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia estructural, se trata de un transformer Qwen3 de 4,76 millones de parametros especializado en quimica, categoria en la que existen otros chemical language models (como variantes de ChemGPT o MolGPT), pero no se dispone de datos verificados de sus especificaciones para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Escalado muP obligatorio: muestrear directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / 192 = 2` produce logits con temperatura efectiva incorrecta. Es imprescindible cargar con `load_novomolgen`.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: al ser un modelo generativo de moleculas, puede producir estructuras quimicamente invalidas o no sintetizables; el sufijo "safe_atomwise" sugiere mitigaciones, pero no se dispone de datos cuantitativos de validez.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos completos de la licencia.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria; no se han publicado benchmarks ni evaluaciones de calidad; la longitud de contexto no esta documentada, lo que dificulta planificar prompts largos.
- Dependencia de codigo externo: la carga requiere utilidades del repositorio (`src.utils.runtime.download_revision` y `load_novomolgen`), no incluidas en el propio checkpoint del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_safe_atomwise_01695f4d
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
