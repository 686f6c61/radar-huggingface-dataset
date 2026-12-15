# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_72a86864

## Resumen

NovoMolGen es un modelo de lenguaje quimico basado en la arquitectura Qwen3, desarrollado por bisectgroup y publicado en Hugging Face con licencia Apache 2.0. Con 31.928.064 parametros totales, es un modelo pequeno especializado en generacion de moleculas representadas como cadenas SMILES, entrenado bajo parametrizacion muP (maximal-update parameterization) con ancho base d_model = 384. Su proposito es servir como modelo de lenguaje de dominio especifico para tareas de quimica computacional, como generacion de moleculas validas y exploracion de espacio quimico.

El checkpoint se presenta como un modelo pretrained de la familia NovoMolGen, orientado a generacion de texto con aplicaciones en quimica y generacion molecular. Su relevancia actual radica en la tendencia de modelos de lenguaje especializados en dominios cientificos que, pese a su reducido tamano, permiten despliegue en hardware modesto y sirven como base para fine-tuning en tareas quimicas concretas. El modelo se distribuye en formato safetensors compatible con la libreria transformers y con text-generation-inference.

La informacion publicada es limitada: no se detallan datos de entrenamiento, composicion del dataset ni resultados de benchmarks. El autor advierte de un aspecto critico: el modelo debe cargarse mediante la funcion `load_novomolgen` para aplicar correctamente el escalado muP del readout, ya que la inferencia directa con `AutoModelForCausalLM` puede producir temperaturas efectivas incorrectas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (orientado a notacion SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de la familia Qwen3, con un ancho de modelo (d_model) de 384 y 31.928.064 parametros totales. Se ha entrenado bajo parametrizacion muP (maximal-update parameterization) con ancho base d_base = 384. Esta eleccion permite escalar hiperparametros de forma transferible entre distintos anchos de modelo, lo que sugiere que el checkpoint forma parte de una familia de modelos NovoMolGen de distintos tamanos entrenados de forma coordinada.

Un detalle tecnico critico es el escalado del readout: los logits se multiplican por el factor `logit_mult = 384 / d_model`. Para este checkpoint, con d_model = 384, el factor es 1, por lo que el escalado es neutro. Sin embargo, el autor advierte de que la carga debe realizarse mediante `load_novomolgen`, que instala automaticamente el hook de escalado muP, para garantizar consistencia con el resto de la familia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio de la quimica, orientada a la produccion de cadenas SMILES que representan moleculas.
- Generacion molecular atomwise segun indica el identificador del checkpoint (`smiles_atomwise`).
- Modelo causal de lenguaje compatible con la interfaz de transformers y con text-generation-inference.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue explicita; el dominio de salida es notacion SMILES.
- No se documenta modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede muestrear cadenas SMILES validas que sirvan como punto de partida para pipelines de docking molecular o filtrado por propiedades fisicoquimicas.
- Fine-tuning en quimica medicinal: al ser un modelo pequeno y con licencia permisiva, puede adaptarse con datasets propios de moleculas bioactivas para tareas de generacion condicionada.
- Aumento de datos en pipelines de descubrimiento de farmacos: la generacion de moleculas sinteticas puede complementar bases de datos existentes para entrenar modelos discriminativos.
- Optimizacion de moleculas guiada por propiedades: integrado en bucles de optimizacion (por ejemplo, con modelos de prediccion de propiedades como oraculos), el modelo propone variantes estructurales.
- Prototipado e investigacion academica: su tamano reducido permite experimentar en una unica GPU de consumo, facilitando la reproducibilidad en entornos academicos.
- Educacion y demostraciones de modelos de lenguaje cientifico: sirve como ejemplo didactico de modelos de dominio especifico con parametrizacion muP y notacion SMILES.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,13 GB en precision completa (fp32) para los 31,9 millones de parametros, mas memoria para el contexto y activaciones; en fp16/bf16 alrededor de 64 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (via `load_novomolgen`), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` estan presentes). No se documenta soporte explicito de llama.cpp, Ollama ni vLLM, aunque al ser un modelo transformers estandar podria convertirse.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 32m smiles atomwise | 31,9 M | no disponible | Apache 2.0 | Hugging Face |
| Qwen3 base (familia) | no disponible | no disponible | no disponible | Hugging Face |
| Modelos de quimica tipo ChemGPT / MolGPT | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria. El modelo comparte arquitectura con la familia Qwen3, pero se especializa en generacion molecular, por lo que la comparacion directa con modelos generalistas no resulta informativa.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con RDKit u otras herramientas antes de su uso.
- Escalado muP: es imprescindible cargar el modelo mediante `load_novomolgen`; el uso directo de `AutoModelForCausalLM` puede producir una temperatura efectiva incorrecta si se reutiliza el checkpoint en anchos distintos de d_model = 384.
- Sesgos conocidos: no documentados, pero al entrenarse sobre datos quimicos puede reflejar sesgos del espacio quimico cubierto (por ejemplo, sobrerrepresentacion de ciertas familias de compuestos).
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto; el dominio de salida es notacion SMILES, no lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el uso en aplicaciones farmaceuticas reales requiere validacion regulatoria adicional.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un checkpoint reciente o poco validado por la comunidad; se recomienda evaluacion exhaustiva antes de su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_72a86864
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
