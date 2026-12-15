# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_167b0df0

## Resumen

NovoMolGen (`qwen3`) es un checkpoint de un modelo de lenguaje quimico preentrenado, desarrollado por el grupo bisectgroup, orientado a la generacion de moleculas representadas como cadenas SMILES en notacion atomwise. Se trata de un modelo de arquitectura tipo Qwen3 (transformer decoder-only) con un total de 473.024 parametros de pesos segun los metadatos del Hub, entrenado bajo maximal-update parameterization (muP) con ancho base `d_base = 384`.

El problema que resuelve es la generacion de moleculas validas y quimicamente plausibles mediante modelado de lenguaje sobre secuencias SMILES, un enfoque habitual en drug discovery y diseno molecular generativo. Su relevancia radica en que aplica muP para permitir el escalado controlado de hiperparametros entre anchos de modelo, lo que facilita el entrenamiento de variantes de distinto tamano con la misma receta.

El checkpoint es de muy pequeno tamano (473.024 parametros, `d_model = 64`), por lo que debe entenderse como una pieza de una familia de modelos mas que como un modelo de produccion autonomo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 (text-generation) |
| Parametros totales | 473.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only, con `d_model = 64` y entrenamiento bajo maximal-update parameterization (muP) con ancho base `d_base = 384`. La model card especifica que la lectura de logits requiere un multiplicador muP: `logits = raw_logits * (384.0 / d_model)`, que para este checkpoint equivale a `logit_mult = 384 / 64 = 6`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La unica innovacion tecnica documentada es el uso de muP con escalado de readout, que debe aplicarse obligatoriamente mediante `load_novomolgen` para no alterar la temperatura efectiva del muestreo.

## Capacidades

- Generacion de texto en el dominio quimico: secuencias SMILES en notacion atomwise.
- Generacion de moleculas validas y plausibles para diseno molecular.
- Modelado de lenguaje autoregresivo estandar (pipeline `text-generation`).
- Compatible con `transformers` y con text-generation-inference segun los tags del Hub.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (dominio SMILES).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo muestrea cadenas SMILES que pueden filtrarse por validacion quimica y propiedades calculadas (peso molecular, logP, Lipinski) para priorizar candidatos.
- Aumento de datos para quimica computacional: generar variantes SMILES de una familia quimica para ampliar datasets de entrenamiento de modelos de propiedades.
- Exploracion de espacio quimico en pipelines de optimizacion: integrar el muestreo como operador de mutacion en algoritmos geneticos o de busqueda guiada.
- Prototipado de modelos de lenguaje quimico: al ser un checkpoint pequeno con muP, sirve para validar recetas de entrenamiento y escalado antes de lanzar variantes mayores.
- Investigacion sobre muP en modelos de dominio: permite estudiar el efecto del escalado de readout (`logit_mult = 384 / d_model`) en la calidad de las moleculas generadas.
- Filtrado y scoring de SMILES: usar la log-probabilidad del modelo para puntuar y ordenar moleculas candidatas generadas por otros sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 473.024 parametros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier modelo actual.
- Opciones de despliegue: `transformers` (via `load_novomolgen`), text-generation-inference segun tags del Hub; llama.cpp, Ollama y vLLM no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de generacion molecular SMILES con los que contrastar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Es obligatorio aplicar el multiplicador muP de readout (`logit_mult = 384 / d_model = 6`); muestrear con `AutoModelForCausalLM` sin el hook de `load_novomolgen` produce logits con temperatura efectiva incorrecta.
- El checkpoint tiene solo 473.024 parametros, por lo que su capacidad generativa es muy limitada y no es adecuado para produccion sin evaluacion previa.
- Riesgo de generar SMILES invalidos o quimicamente implausibles; se requiere validacion con RDKit u otra herramienta.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles; el modelo esta especializado en SMILES, no en lenguaje natural.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias.
- No hay informacion sobre datos de entrenamiento, por lo que no puede evaluarse el sesgo quimico del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_167b0df0
