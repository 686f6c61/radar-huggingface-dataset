# bisectgroup/NovoMolGen_qwen3_0_5m_safe_gpe_856a7229

## Resumen

NovoMolGen_qwen3_0_5m_safe_gpe_856a7229 es un checkpoint preentrenado de un modelo de lenguaje químico (chemical language model) de la familia NovoMolGen, desarrollado por bisectgroup. El modelo emplea la arquitectura Qwen3 adaptada a generacion de texto con aplicaciones en quimica y generacion molecular, y se distribuye bajo licencia Apache 2.0.

Se trata de un modelo extremadamente pequeno: los metadatos del Hub indican 528.512 parametros totales, con una dimension de modelo (d_model) de 64. Fue entrenado bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que implica que la lectura de logits requiere un multiplicador de escala (logit_mult = 384 / 64 = 6) que debe aplicarse obligatoriamente para obtener una temperatura efectiva correcta durante el muestreo.

Su relevancia radica en que ejemplifica un enfoque de modelos quimicos ultraligeros entrenados con muP, pensados para generacion de moleculas validas (el sufijo "safe" sugiere un filtro o entrenamiento orientado a seguridad quimica), y en que expone una advertencia tecnica critica: no debe usarse directamente con AutoModelForCausalLM sin aplicar el multiplicador de lectura muP, sino a traves de la utilidad load_novomolgen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tags del Hub: qwen3) |
| Parametros totales | 528.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, una familia de transformers decoder-only, pero adaptada a un regimen de escala minima: d_model = 64 y 528.512 parametros totales. El entrenamiento se realizo bajo maximal-update parameterization (muP) con anchura base d_base = 384, una tecnica de reparametrizacion que permite transferir hiperparametros optimos entre anchuras de modelo y que en este caso exige escalar los logits de salida por el factor 384 / d_model = 6 para preservar la temperatura efectiva.

La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El nombre del checkpoint incluye los sufijos "safe" y "gpe", y el identificador "856a7229", que probablemente corresponden a una variante entrenada con criterios de seguridad quimica y a un hash de configuracion o experimento, pero su significado exacto no esta documentado en la informacion disponible.

## Capacidades

- Generacion de texto en el dominio quimico y de generacion molecular (chemical language model).
- Generacion de moleculas validas, segun la descripcion del autor ("molecular-generation").
- Orientacion a seguridad quimica por el sufijo "safe" del checkpoint (sin detalles publicados sobre el mecanismo).
- Compatibilidad con el ecosistema transformers y con text-generation-inference (tags endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento temprano: el modelo puede muestrear secuencias quimicas (por ejemplo, representaciones tipo SMILES) como punto de partida para cribado virtual, siempre que se aplique el multiplicador muP de lectura para controlar la temperatura de muestreo.
- Filtrado y exploracion de espacios quimicos: al ser un modelo de 528.512 parametros, puede ejecutarse en CPU o en GPU de gama baja para generar grandes volumenes de candidatos y filtrarlos posteriormente con criterios de validez y propiedades.
- Educacion e investigacion en modelos de lenguaje quimico: sirve como caso de estudio reproducible de entrenamiento con muP a escala minima, util para ensenar reparametrizacion y escalado de logits.
- Integracion en entornos con recursos muy limitados: su tamano permite desplegarlo en dispositivos embebidos o contenedores ligeros para tareas de generacion offline.
- Prototipado rapido de pipelines de generacion molecular: permite validar infraestructura (tokenizacion, carga con load_novomolgen, muestreo) antes de escalar a checkpoints mayores de la familia NovoMolGen.
- Benchmarking de tecnicas de seguridad quimica: al etiquetarse como "safe", puede emplearse como referencia en experimentos que comparen tasas de generacion de moleculas no deseadas frente a modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (528.512 parametros en float32 equivalen a ~2 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU moderna es sobrada; el modelo esta limitado por latencia de lanzamiento de kernels, no por memoria. Funciona en RTX 4090, A100, H100 y tambien en GPUs integradas o CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: transformers (carga via load_novomolgen), text-generation-inference (tag endpoints_compatible). No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles. Dado el tamano minimo, se espera una latencia dominada por el overhead de framework mas que por el computo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, otros checkpoints de la familia NovoMolGen (con distintas anchuras y sufijos) serian los comparables naturales, pero no se han facilitado sus fichas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_0_5m_safe_gpe_856a7229 | 528.512 | no disponible | Apache 2.0 | Hugging Face |
| Otros checkpoints NovoMolGen | no disponible | no disponible | no disponible | no disponible |
| Modelos quimicos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Multiplicador muP obligatorio**: no debe muestrearse directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar logit_mult = 384 / 64 = 6; de lo contrario, la temperatura efectiva sera incorrecta. Es imprescindible cargar via load_novomolgen.
- Sesgos conocidos: no documentados, pero al ser un modelo quimico entrenado con un filtro "safe" puede presentar sesgos hacia el espacio quimico representado en su dataset de entrenamiento.
- Riesgo de alucinacion: alto en el sentido de generar moleculas quimicamente invalidas o no sintetizables; requiere validacion posterior (por ejemplo, parsers de SMILES y filtros de propiedades).
- Limitaciones de contexto o idioma: no disponibles; el modelo esta orientado a notacion quimica mas que a lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no obstante, el sufijo "safe" no constituye una garantia de seguridad quimica real.
- Caveat para produccion: el modelo es experimental (0 descargas, 0 likes, creado en diciembre de 2026) y su model card no documenta dataset, tokens de entrenamiento ni evaluacion; no se recomienda su uso en produccion sin validacion exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_safe_gpe_856a7229
