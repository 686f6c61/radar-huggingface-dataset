# crlsswhspr/MamayLM-HW4-Math-LoRA

## Resumen

MamayLM-HW4-Math-LoRA es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario crlsswhspr sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0. Se trata, por tanto, de un ajuste fino ligero orientado a tareas matematicas sobre un modelo de 4.000 millones de parametros derivado de la familia Gemma 3 de Google. El repositorio contiene unicamente los pesos del adaptador en formato safetensors gestionados con la libreria PEFT, con un tamano total de aproximadamente 0,1 GB, lo que confirma que no se redistribuye el modelo completo sino solo las matrices de bajo rango.

El modelo base MamayLM es un desarrollo del INSAIT-Institute (Bulgaria) que parte de Gemma 3 4B IT y anade capacidades de adaptacion linguistica, particularmente orientadas a bulgaro e ingles. Este adaptador concreto anade un ajuste adicional enfocado a matematicas, presumiblemente para mejorar el razonamiento aritmetico y la resolucion de problemas numericos del modelo base.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo tipico de adaptador comunitario de bajo coste computacional, sin model card completada, sin benchmarks publicados y sin informacion sobre datos de entrenamiento. Resulta util como referencia para entender el ecosistema de adaptadores PEFT sobre modelos Gemma 3, pero no debe considerarse un modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder-only (Gemma 3) |
| Parametros totales | no disponible (el adaptador ocupa ~0,1 GB; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 4B, no confirmada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | no disponible (el modelo base MamayLM esta orientado a bulgaro e ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador sigue la formulacion clasica de LoRA descrita en el paper arXiv:1910.09700 (Hu et al., 2021): se congelan los pesos del modelo base y se insertan matrices de descomposicion de bajo rango en determinadas capas, de modo que solo se entrenan esos parametros adicionales. El repositorio usa PEFT 0.17.1 y la integracion con transformers, lo que permite cargar el adaptador sobre el modelo base con `PeftModel.from_pretrained`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos matematicos, la presencia de RLHF/DPO ni los hiperparametros del ajuste. La model card del autor es la plantilla por defecto de Hugging Face sin completar, por lo que todos los campos de entrenamiento figuran como "[More Information Needed]". Tampoco se documenta si se aplico alguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.) mas alla del propio ajuste LoRA.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Gemma 3 4B IT.
- Razonamiento matematico y resolucion de problemas aritmeticos, presumiblemente reforzados por el ajuste LoRA (no verificado con benchmarks).
- Conversacion multi-turno en formato instruct, segun el modelo base MamayLM-Gemma-3-4B-IT.
- Capacidades multilingues limitadas a las del modelo base (bulgaro e ingles documentados por INSAIT; el resto no confirmado).
- Soporte de tool calling y function calling: no disponible (no documentado para este adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Modo thinking, vision o audio: no disponible (Gemma 3 4B base no incluye vision en esta variante segun la informacion disponible).

## Casos de uso

- Experimentacion academica con LoRA: el adaptador sirve como ejemplo de ajuste fino de bajo coste sobre Gemma 3 4B para tareas de matematicas, util en cursos y talleres de fine-tuning.
- Prototipado de tutoria matematica: se puede desplegar sobre el modelo base para generar explicaciones paso a paso de problemas aritmeticos, siempre con validacion humana.
- Generacion de ejercicios y soluciones: util para crear bancos de problemas matematicos con solucion razonada en entornos educativos controlados.
- Investigacion en evaluacion de adaptadores: permite comparar el rendimiento del modelo base frente al ajustado en tareas de matematicas (GSM8K, MATH) para estudiar el efecto del LoRA.
- Base para ajustes posteriores: al ser un adaptador ligero, se puede combinar con otros LoRA o continuar el entrenamiento con datos propios sin reentrenar el modelo completo.
- Despliegue en entornos con recursos limitados: al requerir solo el modelo base de 4B mas un adaptador de 0,1 GB, cabe en GPUs de consumo medio y permite experimentar con tecnicas PEFT en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 3 4B en bf16 requiere aproximadamente 8-9 GB de VRAM; en cuantizacion de 4 bits (GGUF Q4_K_M o similar) baja a unos 3-4 GB. El adaptador LoRA anade un coste marginal (menos de 0,5 GB).
- GPU recomendadas: NVIDIA A100 40GB, H100 o L40S para despliegue en bf16 con concurrencia; RTX 4090 o RTX 3090 para inferencia en bf16 de un solo usuario.
- GPU de consumo: cabe en RTX 4070 Ti, RTX 4080, RTX 3060 12GB y superiores si se usa cuantizacion de 4 u 8 bits; en GPUs de 8 GB conviene cuantizar.
- Opciones de despliegue: transformers + PEFT (carga directa del adaptador), vLLM (soporte de adaptadores LoRA), TGI, llama.cpp/Ollama (requiere fusionar el adaptador con el modelo base y convertir a GGUF).
- Latencia y throughput estimados: no disponible (no se han publicado mediciones para este adaptador).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-HW4-Math-LoRA (este) | 4B (base) + LoRA | no disponible | Adaptador PEFT | no disponible | Hugging Face, 0 descargas |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | Modelo completo | no disponible | Hugging Face |
| google/gemma-3-4b-it | 4B | no disponible | Modelo completo | Gemma Terms of Use | Hugging Face |
| Adaptadores matematicos comunitarios sobre Gemma/Llama | variable | variable | LoRA | variable | Hugging Face |

La comparacion directa con alternativas es limitada porque no hay datos de rendimiento publicados. Frente al modelo base, este adaptador anade un ajuste especifico de matematicas sin cambiar el tamano ni el coste de inferencia de forma significativa. Frente a modelos completos de 7B-8B especializados en matematicas, el conjunto base+adaptador ofrece menor huella de memoria pero tambien menor capacidad absoluta, dado que parte de un modelo de 4B.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es la plantilla por defecto, sin datos de entrenamiento, evaluacion ni uso previsto.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; ademas, el modelo base Gemma 3 esta sujeto a los terminos de Google, que condicionan la redistribucion y el uso.
- Riesgo de alucinacion: como todo modelo generativo de 4B, puede producir soluciones matematicas incorrectas con apariencia de correccion; requiere verificacion.
- Sesgos: no documentados, pero heredados del corpus de entrenamiento del modelo base y del dataset matematico usado en el LoRA (desconocido).
- Limitaciones de idioma: el modelo base esta orientado a bulgaro e ingles; el rendimiento en castellano no esta verificado.
- Sin benchmarks: no hay evidencia cuantitativa de que el ajuste mejore realmente el rendimiento matematico respecto al modelo base.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; no hay senales de uso o validacion por parte de la comunidad.
- Contexto: la longitud de contexto efectiva no esta confirmada para este adaptador y depende del modelo base.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/crlsswhspr/MamayLM-HW4-Math-LoRA
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Paper de LoRA (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de Gemma 3: https://ai.google.dev/gemma/docs
- Calculadora de impacto ambiental (referenciada en la model card): https://mlco2.github.io/impact
