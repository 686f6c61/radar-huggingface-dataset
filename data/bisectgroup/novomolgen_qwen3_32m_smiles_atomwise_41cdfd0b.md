# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_41cdfd0b

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_41cdfd0b es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo tipo GPT (arquitectura Qwen3) especializado en generacion de moleculas representadas como cadenas SMILES, con un enfoque atomwise y un total de 31.928.064 parametros (aproximadamente 32 millones). Su proposito es servir como modelo base para tareas de generacion molecular, probablemente dentro de pipelines de diseno de farmacos o quimica computacional.

El modelo se entrena bajo la parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con una anchura base de 384, lo que permite transferir hiperparametros entre escalas de anchura. Para este checkpoint concreto, `d_model = 384`, por lo que el multiplicador de readout muP es 1, aunque el autor advierte explicitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar la escala de readout correspondiente, y recomienda cargar el modelo mediante la utilidad `load_novomolgen`.

El checkpoint se publica bajo licencia Apache 2.0 y esta disponible en formato safetensors con la libreria transformers. Es relevante ahora porque representa un ejemplo reciente de aplicacion de modelos de lenguaje pequenos y especializados a dominios cientificos, donde el control de la parametrizacion (muP) y la reproducibilidad del pipeline de carga son criticos para la validez de los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (decoder-only, GPT) |
| Parametros totales | 31.928.064 (aproximadamente 32 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SMILES quimicos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Qwen3, con una anchura de modelo `d_model = 384`. Se ha preentrenado bajo parametrizacion muP con anchura base `d_base = 384`, lo que implica que la escala de readout de logits es `logit_mult = 384 / d_model`. Dado que en este checkpoint `d_model = 384`, el multiplicador es igual a 1, pero la advertencia del autor es relevante para cualquier transferencia o comparacion con variantes de distinta anchura.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion del corpus ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. La unica informacion disponible indica que el modelo es un checkpoint preentrenado de la familia NovoMolGen orientado a generacion molecular atomwise a partir de representaciones SMILES.

## Capacidades

- Generacion de texto en el dominio quimico: cadenas SMILES que representan moleculas.
- Modelado de lenguaje autorregresivo sobre tokens quimicos (atomwise).
- Generacion de moleculas validas como tarea principal.
- No se dispone de informacion sobre soporte de tool calling, function calling o agentes.
- No se dispone de informacion sobre capacidades multilingues en lenguaje natural.
- No se dispone de informacion sobre modo de razonamiento (etiquetas think) ni capacidades de vision o audio.

## Casos de uso

- Generacion de moleculas candidatas en diseno de farmacos: el modelo puede muestrear cadenas SMILES como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en representaciones moleculares.
- Aumento de datos en quimica computacional: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de propiedad molecular o de prediccion de actividad.
- Exploracion de espacio quimico: muestrear moleculas diversas dentro de una region del espacio SMILES para analisis de cobertura y novedad estructural.
- Modelo base para ajuste fino en tareas especificas: partir de este checkpoint preentrenado y ajustarlo con datos etiquetados de propiedades (solubilidad, toxicidad, afinidad) para tareas de optimizacion molecular.
- Evaluacion de pipelines de generacion molecular: servir como referencia reproducible en experimentos que comparan estrategias de muestreo o parametrizaciones muP.
- Investigacion en modelos de lenguaje cientificos: estudiar el comportamiento de transformers pequenos (32 M de parametros) en dominios especializados con vocabularios tecnicos como SMILES.
- Generacion condicionada (si se dispone de datos de condicionamiento): completar o continuar secuencias SMILES parciales para explorar derivados de un compuesto de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 128 MB para los pesos (32 M de parametros x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 64 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen` segun el autor), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` estan presentes en el Hub). No se indica soporte explicito para llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise_41cdfd0b | 31,9 M | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de generacion molecular SMILES | no disponible | no disponible | no disponible | no disponible |
| Modelos Qwen3 de mayor tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas concretas de la misma categoria (modelos de generacion molecular basados en lenguaje). La comparativa queda pendiente de datos publicados.

## Limitaciones y advertencias

- Riesgo de generar moleculas quimicamente invalidas: como modelo de lenguaje sobre SMILES, puede producir cadenas sintacticamente incorrectas o estructuras no validas; se recomienda validacion con RDKit u otra herramienta quimica.
- Sesgos del dataset de entrenamiento: no se dispone de informacion sobre la composicion del corpus, por lo que el sesgo hacia ciertas clases de moleculas es desconocido.
- Riesgo de alucinacion: el modelo puede generar moleculas plausibles pero no reales o no sintetizables; no debe interpretarse como una fuente de verdad quimica.
- Advertencia critica de carga: no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de readout muP (`logit_mult = 384 / d_model`); para este checkpoint el multiplicador es 1, pero el autor recomienda cargar siempre mediante `load_novomolgen` para garantizar la escala correcta.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos completos antes de uso en produccion.
- Longitud de contexto no documentada: limita el diseno de aplicaciones que requieran secuencias largas.
- Idiomas no documentados: el modelo esta orientado a SMILES, no a lenguaje natural multilingue.
- Sin benchmarks publicados: no es posible evaluar su rendimiento relativo frente a alternativas sin realizar evaluaciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_41cdfd0b
- Repositorio del autor en Hugging Face: https://huggingface.co/bisectgroup
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a este checkpoint.
