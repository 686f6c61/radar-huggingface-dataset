# bisectgroup/NovoMolGen_qwen3_12m_smiles_atomwise_0cf55351

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup para la generacion de moleculas representadas como cadenas SMILES. Este checkpoint concreto, `NovoMolGen_qwen3_12m_smiles_atomwise_0cf55351`, emplea una arquitectura basada en Qwen3 con aproximadamente 11,8 millones de parametros totales y una anchura de modelo (`d_model`) de 256. El modelo esta orientado a la generacion de texto en el dominio de la quimica, con la etiqueta especifica `atomwise`, lo que sugiere un enfoque de tokenizacion o prediccion a nivel de atomo sobre representaciones SMILES.

El checkpoint se distribuye bajo licencia Apache 2.0 en formato safetensors compatible con la libreria `transformers`, y esta preparado para su uso con text-generation-inference y endpoints compatibles. Su relevancia radica en que permite experimentar con modelos generativos quimicos pequenos y entrenados bajo una parametrizacion muP (maximal-update parameterization) que facilita el escalado de hiperparametros entre anchuras de modelo.

Un aspecto tecnico critico es que el modelo requiere aplicar un factor de escala en la lectura de logits (`logit_mult = 384 / d_model`, que para `d_model = 256` resulta en 1,5). La model card advierte explicitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar dicho multiplicador, y recomienda cargar el modelo mediante la funcion `load_novomolgen`, que instala el hook de escalado automaticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM), entrenado con muP |
| Parametros totales | 11.847.616 (~11,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, representaciones SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 para generacion de texto causal, con una anchura de modelo (`d_model`) de 256 y un total de 11.847.616 parametros. Se ha entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que implica que la lectura de logits debe escalarse por `384 / d_model` (en este caso 1,5) para obtener una temperatura efectiva correcta. Esta parametrizacion permite transferir hiperparametros entre modelos de distinta anchura, lo que resulta util para experimentar con variantes de tamano reducido.

La especializacion del checkpoint es la generacion de moleculas en notacion SMILES, con un enfoque `atomwise` (a nivel de atomo). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente cadenas SMILES que representan moleculas.
- Generacion de moleculas validas orientada a tareas de diseno molecular.
- Tokenizacion o prediccion atomwise sobre representaciones SMILES (segun la etiqueta del checkpoint).
- Compatible con el ecosistema `transformers` y con text-generation-inference.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues generales ni modos especiales (thinking, vision, audio).

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede muestrear cadenas SMILES que posteriormente se validan y filtran con herramientas quimioinformaticas (RDKit) para obtener bibliotecas de compuestos candidatos en fases tempranas de descubrimiento de farmacos.
- Aumento de datos para modelos predictivos: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de propiedades moleculares (solubilidad, toxicidad, actividad biologica).
- Exploracion de espacio quimico: muestrear variantes alrededor de scaffolds conocidos para estudiar regiones poco representadas del espacio quimico.
- Prototipado de pipelines de generacion molecular: al ser un modelo de ~12 M de parametros, permite iterar rapidamente en entornos de investigacion con recursos limitados.
- Educacion y experimentacion con muP: sirve como caso practico para estudiar el escalado de hiperparametros y la lectura de logits bajo muP en modelos pequenos.
- Integracion en servicios de generacion de texto: al ser compatible con text-generation-inference y endpoints, puede desplegarse como endpoint de generacion para aplicaciones quimicas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~11,8 M de parametros, la inferencia en precision completa (fp32) requiere aproximadamente 50 MB de pesos; en fp16/bf16, unos 25 MB. La VRAM total dependera del contexto y del framework, pero cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` (con la carga via `load_novomolgen` para aplicar el escalado muP), text-generation-inference y endpoints compatibles. Otras opciones como llama.cpp, Ollama o vLLM no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia general de la categoria, existirian otros modelos de lenguaje quimico para generacion de SMILES (por ejemplo, variantes de ChemGPT o modelos basados en GPT-2 adaptados a quimica), pero no se han proporcionado datos de parametros, contexto, rendimiento ni licencia que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos: como todo modelo generativo de moleculas, puede producir cadenas que no correspondan a moleculas quimicamente validas; se recomienda validacion con RDKit u otras herramientas.
- Requisito critico de escalado muP: no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / d_model` (1,5 en este checkpoint), o la temperatura efectiva sera incorrecta. Cargar siempre via `load_novomolgen`.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible; el modelo esta especializado en representaciones SMILES, no en lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Caveats para produccion: el checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere que no ha sido ampliamente validado por la comunidad; conviene evaluar su calidad antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_12m_smiles_atomwise_0cf55351
