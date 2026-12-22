# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_fdb32f17

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_fdb32f17 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto especializado en generacion molecular, concretamente en la representacion SMILES en modo atomwise, construido sobre la arquitectura Qwen3 con aproximadamente 4,76 millones de parametros totales.

El modelo resuelve la tarea de generar y manipular cadenas SMILES validas como texto, lo que permite su integracion en pipelines de diseno molecular, cribado virtual y generacion de candidatos en quimica computacional. Su relevancia radica en que aplica parametrizacion muP (maximal-update parameterization) con un ancho base de 384, lo que permite escalar el ancho del modelo manteniendo la transferibilidad de hiperparametros.

Es un modelo muy pequeno (repo de 0,3 GB, 4,76 M de parametros), pensado para experimentacion e investigacion en generacion molecular mas que para despliegue en produccion a gran escala. La model card no proporciona datos sobre longitud de contexto, idiomas ni cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (text-generation) |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only para generacion de texto, adaptado al dominio quimico mediante la familia NovoMolGen. El checkpoint tiene un ancho de modelo (`d_model`) de 192 y fue entrenado bajo parametrizacion muP con ancho base `d_base = 384`.

La innovacion tecnica destacable es el escalado de lectura muP: los logits deben multiplicarse por `logit_mult = 384 / d_model`. Para este checkpoint, con `d_model = 192`, el multiplicador es 2. La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar este multiplicador, ya que la temperatura efectiva de los logits seria incorrecta. Se recomienda cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto especializada en cadenas SMILES (representacion atomwise de moleculas).
- Generacion molecular: produccion de estructuras quimicas validas en formato SMILES.
- Modelo de lenguaje causal para tareas de text-generation en el dominio quimico.
- Compatible con transformers y text-generation-inference (segun tags del Hub).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (dominio quimico, no idiomas naturales).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Generacion de candidatos moleculares: el modelo puede muestrear cadenas SMILES validas para proponer nuevas estructuras en campanas de descubrimiento de farmacos, aplicando el multiplicador muP correcto para controlar la diversidad de las muestras.
- Cribado virtual asistido por lenguaje: integrado en pipelines que filtran y priorizan moleculas generadas antes de pasar a simulacion o docking, aprovechando su especializacion en SMILES atomwise.
- Aumento de datos en quimica computacional: generar variantes de moleculas conocidas para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Experimentacion con parametrizacion muP: servir como checkpoint de referencia para estudiar transferencia de hiperparametros entre anchos de modelo en el dominio quimico.
- Investigacion en modelos de lenguaje quimicos: base para fine-tuning en tareas especificas como prediccion de propiedades o generacion condicionada.
- Prototipado de pipelines de generacion molecular en entornos de investigacion con recursos limitados, dado su reducido tamano (4,76 M de parametros).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 4,76 M de parametros en float32 ocupa aproximadamente 19 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU para inferencia basica; tambien A100/H100 si se integra en infraestructura existente.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: transformers (con `load_novomolgen` para el escalado muP), text-generation-inference (segun tags); llama.cpp/Ollama/vLLM no confirmados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia general, existen otros modelos de lenguaje quimico de tamano reducido, pero no se aportan datos que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_fdb32f17 | 4,76 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: al ser un modelo generativo de SMILES, puede producir cadenas que no correspondan a moleculas quimicamente validas; se requiere validacion posterior.
- Limitaciones de contexto o idioma: no disponible; el modelo esta orientado al dominio quimico y no a idiomas naturales.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones de atribucion correspondientes.
- Caveat critico de produccion: es imprescindible aplicar el multiplicador muP (`logit_mult = 384 / d_model = 2` para este checkpoint) al muestrear; usar `AutoModelForCausalLM` directamente produce temperaturas efectivas incorrectas. Cargar siempre via `load_novomolgen`.
- El modelo tiene muy pocas descargas y likes en el Hub, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_fdb32f17
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
