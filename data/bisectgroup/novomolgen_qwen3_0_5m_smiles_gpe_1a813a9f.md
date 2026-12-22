# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_1a813a9f

## Resumen

NovoMolGen (`qwen3`) es un checkpoint de modelo de lenguaje quimico preentrenado, publicado por bisectgroup, orientado a la generacion de moleculas representadas en formato SMILES. Se distribuye en Hugging Face bajo la libreria `transformers` con pesos en `safetensors` y una licencia Apache 2.0 permisiva. El checkpoint concreto identificado como `NovoMolGen_qwen3_0_5m_smiles_gpe_1a813a9f` contiene 528.512 parametros, lo que lo situa en la categoria de modelos ultra-pequenos, y emplea una arquitectura derivada de Qwen3 con parametrizacion muP (maximal-update parameterization).

Su relevancia tecnica no reside en el rendimiento generalista, sino en dos aspectos: por un lado, es un modelo de dominio especifico para generacion molecular en SMILES; por otro, implementa muP con anchura base `d_base = 384`, lo que obliga a aplicar un multiplicador de lectura (`logit_mult = 384 / d_model`) para obtener logits correctamente escalados. En este checkpoint, con `d_model = 64`, el multiplicador es 6, y la model card advierte explicitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar dicho factor.

Es un modelo de investigacion con traccion muy baja (9 descargas, 0 likes en el momento de la consulta) y con fecha de creacion en 2026, por lo que debe tratarse como un artefacto experimental mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen3, entrenado bajo muP |
| Parametros totales | 528.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (dominio quimico, salida en SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo decoder-only basada en Qwen3, segun indican los tags del repositorio (`qwen3`, `transformers`, `text-generation`). La innovacion principal documentada es el uso de maximal-update parameterization (muP) con anchura base `d_base = 384`. Bajo muP, las funciones de lectura deben reescalarse en funcion de la anchura real del modelo: la model card especifica `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint, con `d_model = 64`, el factor es 6.

El autor proporciona una funcion de carga especifica, `load_novomolgen` (desde `src.utils.runtime`), que instala automaticamente el hook de escalado de lectura muP. La model card insiste en que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador, ya que de lo contrario la temperatura efectiva de los logits sera incorrecta en anchuras distintas de 384.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni detalles adicionales del proceso de preentrenamiento. El sufijo `smiles_gpe_1a813a9f` sugiere un dataset o configuracion de generacion molecular en SMILES, pero no se documenta su significado exacto.

## Capacidades

- Generacion de texto en dominio quimico, concretamente cadenas SMILES que representan moleculas.
- Modelado de lenguaje autorregresivo sobre secuencias de notacion molecular.
- Compatible con la libreria `transformers` y con `text-generation-inference` (segun los tags del repositorio).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en notacion molecular.
- Filtrado y priorizacion de espacios quimicos: al ser un modelo de 528.512 parametros, puede ejecutarse en CPU o en GPU de gama baja para generar grandes volumenes de candidatos antes de aplicar filtros de propiedades (Lipinski, toxicidad, sintetizabilidad).
- Aumento de datos para modelos de prediccion de propiedades: se pueden generar moleculas sinteticas en SMILES para ampliar datasets de entrenamiento de modelos downstream de QSAR o prediccion de actividad.
- Experimentos de investigacion sobre muP: el checkpoint es un caso de estudio util para validar implementaciones de maximal-update parameterization y el reescalado de logits en modelos de anchura reducida.
- Prototipado rapido en entornos con recursos limitados: su tamano minimo permite iterar en portatiles o contenedores sin GPU dedicada, siempre que se aplique correctamente el multiplicador `logit_mult = 6`.
- Educacion y docencia en modelos de lenguaje de dominio: sirve para ilustrar el preentrenamiento de modelos quimicos y el manejo de escalado muP en la practica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (528.512 parametros); en la practica, el cuello de botella es el framework y no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` con la funcion `load_novomolgen` del autor; compatible con `text-generation-inference` segun los tags; no se documentan soportes para vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas de la misma categoria. El modelo es un checkpoint de dominio quimico de 528.512 parametros bajo muP, y no se han encontrado en la informacion proporcionada modelos comparables con datos de rendimiento, contexto o licencia que permitan una tabla fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 0.5m (este checkpoint) | 528.512 | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: no muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 384 / d_model = 6` en este checkpoint), o la temperatura efectiva de los logits sera incorrecta.
- Tamano extremadamente reducido (528.512 parametros): la calidad y validez quimica de los SMILES generados sera limitada en comparacion con modelos de mayor escala.
- Sesgos conocidos: no documentados, pero al ser un modelo de dominio quimico entrenado sobre un dataset no especificado, puede reflejar sesgos del corpus de entrenamiento.
- Riesgo de alucinacion: alto en el sentido de generar cadenas SMILES sintacticamente plausibles pero quimicamente invalidas o no sintetizables.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto; el modelo no esta pensado para lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Caveat para produccion: traccion muy baja (9 descargas, 0 likes), fecha de creacion en 2026 y ausencia de benchmarks publicados; no se recomienda su uso en produccion sin validacion exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_1a813a9f
