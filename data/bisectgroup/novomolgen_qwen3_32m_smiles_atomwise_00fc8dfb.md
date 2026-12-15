# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_00fc8dfb

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_00fc8dfb es un checkpoint de un modelo de lenguaje quimico pretrained de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, con 31.928.064 parametros totales y pesos en formato safetensors, disenado especificamente para generacion molecular en representacion SMILES con tokenizacion atomwise.

El modelo resuelve el problema de generar moleculas validas y quimicamente plausibles mediante modelado autoregresivo de cadenas SMILES, un enfoque habitual en drug discovery y diseno computacional de moleculas. Su relevancia radica en que aplica parametrizacion muP (maximal-update parameterization) con ancho base d_base = 384, lo que permite escalar el ancho del modelo manteniendo hiperparametros de entrenamiento consistentes.

El checkpoint tiene un tamano de repositorio de 0,1 GB y esta publicado bajo licencia Apache 2.0, con soporte para text-generation-inference y endpoints compatibles. No se dispone de informacion sobre idiomas soportados ni sobre datos de entrenamiento detallados en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal language model) |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal de tipo decoder-only orientado a generacion de texto. En este checkpoint concreto el ancho del modelo es d_model = 384, lo que da un multiplicador de readout muP de logit_mult = 384 / 384 = 1. El entrenamiento se realiza bajo parametrizacion muP con ancho base d_base = 384, de modo que los logits se escalan como logits = raw_logits * (384.0 / d_model).

La tokenizacion es atomwise sobre representaciones SMILES, es decir, el modelo procesa cadenas de moleculas en notacion SMILES a nivel de atomo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card no detalla innovaciones tecnicas adicionales mas alla del uso de muP y la integracion con la libreria `load_novomolgen`, que instala automaticamente el hook de escalado de readout muP.

## Capacidades

- Generacion autoregresiva de cadenas SMILES para diseno de moleculas.
- Modelado de lenguaje quimico con tokenizacion atomwise.
- Generacion de texto condicionada a un prefijo o prompt (pipeline text-generation).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Integracion con la utilidad `load_novomolgen` para aplicar correctamente el escalado muP.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles (dominio quimico, no lenguaje natural general).

## Casos de uso

- Generacion de librerias de moleculas candidatas: el modelo puede muestrear cadenas SMILES validas para construir librerias virtuales destinadas a cribado virtual en drug discovery, aprovechando su entrenamiento especifico en notacion atomwise.
- Optimizacion de lead compounds: partiendo de un SMILES semilla como prefijo, el modelo puede generar analogos estructurales que sirvan como puntos de partida para estudios de relacion estructura-actividad.
- Aumento de datos en quimioinformatica: generacion de moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades moleculares.
- Exploracion de espacio quimico en pipelines de generacion condicionada: integrado en flujos donde se filtra por propiedades calculadas (LogP, QED, solubilidad) tras el muestreo.
- Prototipado rapido de modelos de lenguaje quimico: al ser un checkpoint pequeno (32M parametros, repo de 0,1 GB), es adecuado para experimentar con muP y tokenizacion atomwise en entornos de investigacion con recursos limitados.
- Fine-tuning especifico de dominio: base pretrained para ajuste posterior en tareas como generacion de moleculas con scaffolds concretos o familias quimicas objetivo.
- Integracion en servicios de inferencia ligeros: compatible con text-generation-inference y endpoints, lo que permite desplegarlo como servicio de generacion molecular en infraestructura modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 128 MB solo de pesos (32M parametros x 4 bytes), mas overhead de activaciones y KV cache; en la practica cabe holgadamente en cualquier GPU consumer.
- En fp16/bf16: aproximadamente 64 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en CPU para inferencia de baja latencia.
- Cabe en GPU consumer sin problemas dado el tamano reducido del modelo.
- Opciones de despliegue: transformers (con `load_novomolgen` para el escalado muP), text-generation-inference y endpoints compatibles. No se documenta soporte explicito de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise | 31,9M | no disponible | Quimica (SMILES) | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos comparables de generacion molecular | no disponible | no disponible | Quimica | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia de categoria, existen modelos de lenguaje quimico de tamano similar (decenas de millones de parametros) orientados a generacion SMILES, pero no se han incluido datos concretos en la informacion disponible para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Riesgo de generar moleculas quimicamente invalidas: aunque el modelo esta entrenado en SMILES, no se documenta la tasa de validez sintactica ni quimica de las generaciones.
- Sesgos derivados del dataset de entrenamiento: no se detalla la composicion del corpus, por lo que puede haber sesgo hacia ciertas familias quimicas o representaciones.
- Escalado muP critico: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de readout muP (logit_mult = 384 / d_model); para este checkpoint logit_mult = 1, pero el uso incorrecto en otros anchos produce temperaturas efectivas erroneas. Se recomienda cargar siempre via `load_novomolgen`.
- Longitud de contexto no documentada: se desconoce el maximo de tokens soportado, lo que limita el diseno de prompts largos.
- Idiomas no disponibles: el modelo opera en el dominio de notacion SMILES, no en lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de la libreria `novomolgen` y del codigo asociado (`src.utils.runtime`) para confirmar compatibilidad.
- Caveat de produccion: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un artefacto de investigacion reciente sin validacion comunitaria extensa.
- No se documentan evaluaciones de seguridad, toxicidad ni robustez frente a prompts adversarios.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_00fc8dfb
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
