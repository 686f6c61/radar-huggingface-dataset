# bisectgroup/NovoMolGen_qwen3_0_5m_safe_atomwise_f4dc57ff

## Resumen

NovoMolGen_qwen3_0_5m_safe_atomwise_f4dc57ff es un checkpoint de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, especializado en generacion de moleculas representadas como cadenas de texto (lenguaje quimico). Con 473.024 parametros totales, es un modelo de escala muy reducida, disenado para tareas de generacion molecular en dominios quimicos.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, lo que permite escalar hiperparametros entre distintos tamanos de modelo. Para este checkpoint concreto, `d_model = 64`, por lo que el multiplicador de logits en la lectura es `384 / 64 = 6`. Esto implica que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar dicho multiplicador, ya que la temperatura efectiva de los logits seria incorrecta.

Su relevancia radica en que forma parte de una familia de modelos quimicos preentrenados con una receta reproducible (muP, tokenizacion atomwise, variante "safe") que permite generar moleculas validas y quimicamente plausibles mediante modelos de lenguaje de transformer estandar, facilitando su integracion en pipelines de descubrimiento de farmacos y diseno molecular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal language model) |
| Parametros totales | 473.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo especializado en lenguaje quimico, no en lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion causal de generacion de texto, adaptada al dominio quimico mediante tokenizacion atomwise (cada atomo o fragmento atomico se representa como token). El checkpoint tiene una anchura de modelo (`d_model`) de 64 y un total de 473.024 parametros, lo que lo situa en la escala de modelos de juguete o de investigacion para experimentos de escalado.

El entrenamiento se realiza bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`. Esto permite transferir hiperparametros optimos entre distintos tamanos de la familia NovoMolGen sin reajuste. La variante "safe" y el sufijo "atomwise" indican un regimen de entrenamiento orientado a generar moleculas quimicamente validas a nivel de atomo. El numero de tokens de entrenamiento, la composicion del dataset y si se aplicaron tecnicas de RLHF/DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en el dominio del lenguaje quimico (cadenas que representan moleculas).
- Generacion molecular atomwise, orientada a producir estructuras quimicamente validas.
- Modelo causal de generacion auto-regresiva compatible con la libreria `transformers`.
- Compatible con text-generation-inference y endpoints compatibles segun las etiquetas del Hub.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponibles.
- Capacidades multilingues en lenguaje natural: no disponibles (modelo de dominio quimico).
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas moleculares validas como punto de partida para cribado virtual, gracias a su entrenamiento atomwise en lenguaje quimico.
- Exploracion de espacio quimico en investigacion academica: al ser un modelo de 473.024 parametros, es adecuado para experimentos reproducibles de escalado (muP) y comparacion de recetas de tokenizacion en entornos con recursos limitados.
- Generacion condicionada de fragmentos moleculares: puede usarse para completar o extender estructuras parciales en pipelines de diseno basado en fragmentos.
- Benchmarking de tecnicas de modelado de lenguaje aplicadas a quimica: sirve como baseline ligero para evaluar metricas de validez, unicidad y novedad molecular frente a modelos de mayor tamano.
- Prototipado rapido en CPU o GPU consumer: su reducido tamano permite iterar sobre prompts y configuraciones de muestreo en portatiles o GPUs de gama baja antes de escalar a modelos mayores de la familia.
- Integracion en pipelines de generacion aumentada: al ser compatible con text-generation-inference y endpoints, puede desplegarse como servicio ligero dentro de flujos de generacion molecular automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (473.024 parametros), y aun menor en cuantizacion de 8 o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para aplicar el multiplicador muP), text-generation-inference y endpoints compatibles segun las etiquetas del Hub. No se documentan soportes especificos para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, la familia NovoMolGen incluye variantes con distintos tamanos y configuraciones (atomwise, safe), pero no se han facilitado sus cifras concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_0_5m_safe_atomwise_f4dc57ff | 473.024 | no disponible | Apache 2.0 | Hugging Face |
| Otras variantes NovoMolGen | no disponible | no disponible | no disponible | no disponible |
| Modelos quimicos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo requiere obligatoriamente cargarse mediante `load_novomolgen` para aplicar el multiplicador muP (`logit_mult = 384 / d_model = 6` en este checkpoint). Usar `AutoModelForCausalLM` directamente produce logits con temperatura efectiva incorrecta.
- Al tratarse de un modelo de 473.024 parametros, su capacidad de generalizacion y coherencia quimica es limitada en comparacion con modelos de mayor escala.
- No hay informacion sobre sesgos, tasa de alucinacion ni validez molecular medida; debe validarse quimicamente cualquier molecula generada antes de su uso.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de prompts largos o generaciones extensas.
- El modelo esta especializado en lenguaje quimico; no debe esperarse rendimiento en tareas de lenguaje natural ni multilingues.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad o seguridad de las moleculas generadas.
- El repositorio tiene un tamano de 0.0 GB y 0 descargas en el momento de la consulta, lo que sugiere un checkpoint reciente o de baja difusion; conviene verificar su mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_safe_atomwise_f4dc57ff
