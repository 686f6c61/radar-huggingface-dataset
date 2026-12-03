# AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M

## Resumen

Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1M es una cuantizacion GGUF derivada y no oficial del modelo ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF, publicada por el usuario AlGe. No se trata de un modelo nuevo: es un derivado con poda de vocabulario que elimina las filas no ASCII del vocabulario bajo la politica P1M (ASCII mas simbolos matematicos y tipograficos), manteniendo intactos los pesos cuantizados en IQ3_S con asignacion mixta GSQ-RCO. El resultado es un archivo de 11,23 GB que conserva la identidad bit a bit de cada fila superviviente respecto al fichero origen.

El modelo subyacente se apoya en la arquitectura Qwen3.8 (tag qwen3_8) con aproximadamente 26.100 millones de parametros totales, segun los datos reales de safetensors del repositorio base. El autor distribuye tres ficheros: uno estandar, uno con la cabeza MTP original (stock-MTP) y uno con una cabeza MTP reentrenada (MTP1), esta ultima pensada para decodificacion especulativa en un solo flujo y uso de escritorio. La poda de vocabulario reduce el numero de tokens de 141.141 (politica P2) a 129.272 en P1M, con el objetivo declarado de mejorar la eficiencia de tokens en tareas de codigo y agentes.

La relevancia actual radica en su orientacion a flujos agenticos y de codigo sobre hardware de consumo: un GGUF de 11,5 GB con decodificacion especulativa MTP permite ejecutar un modelo de 27B en GPUs con 12-16 GB de VRAM mediante llama.cpp u Ollama. La licencia swift-open-license-1.0 y el caracter de derivado no oficial obligan a revisar los terminos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.8 (tag qwen3_8), con cabeza MTP para decodificacion especulativa |
| Parametros totales | 26.098.922.496 (26,1B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_S con asignacion mixta GSQ-RCO (unica cuantizacion de este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | swift-open-license-1.0 (other) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del archivo | 11,227 GB (estandar) / 11,576 GB (stock-MTP y MTP1) |
| Tokens de vocabulario | 129.272 (politica P1M) |
| Tensores no-vocabulario | 849 (estandar), 864 (stock-MTP, incluye 15 de cabeza MTP), 851 (MTP1) |
| Repo total | 127,2 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia Qwen3.8, con una cabeza de prediccion multi-token (MTP) que habilita decodificacion especulativa. El modelo base incorpora post-entrenamiento propio de Swift 1.5, que esta version preserva integramente. La cuantizacion IQ3_S con asignacion mixta GSQ-RCO distribuye el presupuesto de bits de forma no uniforme entre tensores, manteniendo mayor precision en las capas mas sensibles.

La innovacion tecnica de este derivado es la poda de vocabulario en espacio cuantizado: `token_embd.weight` y `output.weight` se recolectan por filas sin desquantizar ni requantizar, de modo que cada fila superviviente es identica bit a bit al fichero fuente. El fichero estandar copia los 849 tensores no-vocabulario byte a byte. La variante stock-MTP anade los 15 tensores `blk.64.nextn.*` de la cabeza MTP original. La variante MTP1 sustituye esos 15 tensores por una cabeza reentrenada procedente de Safasfly. No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, con la pipeline text-generation.
- Codigo y trabajo agentico: el autor recomienda la politica P1G para agentes de codigo y trabajo de conocimiento, y P1M como opcion para codigo en ingles con matematicas.
- Vocabulario optimizado para eficiencia de tokens: la poda elimina filas no ASCII, reduciendo el numero de tokens necesarios para representar texto ASCII y codigo.
- Decodificacion especulativa mediante cabeza MTP; la variante MTP1 esta pensada para uso mono-flujo en escritorio.
- Soporte de inferencia en llama.cpp y Ollama, con compatibilidad con endpoints.
- Capacidades multilingues: limitadas al ingles segun la model card; el resto de idiomas no estan soportados por el vocabulario podado.
- Tool calling y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Agentes de codigo en local: con la politica P1G o P1M y la cabeza MTP1, el modelo puede ejecutarse en un portatil con GPU de 12-16 GB para tareas de edicion, refactorizacion y generacion de parches, aprovechando la decodificacion especulativa para reducir latencia.
- Asistentes de terminal y CLI: el vocabulario ASCII y la eficiencia de tokens lo hacen adecuado para herramientas que procesan salida de comandos, rutas y logs sin desperdiciar tokens en caracteres Unicode.
- Automatizacion de pipelines CI/CD: integrable via llama.cpp u Ollama para generar mensajes de commit, resumenes de diffs y revisiones de codigo en ingles, con un unico fichero GGUF de 11,5 GB.
- Prototipado de agentes con tool calling: desplegable con endpoints compatibles para pruebas de flujos multi-paso en entornos de desarrollo sin infraestructura GPU de datacenter.
- Generacion de documentacion tecnica en ingles: el modelo puede redactar READMEs, docstrings y guias, limitado a texto ASCII con simbolos matematicos basicos.
- Investigacion sobre poda de vocabulario: sirve como caso de estudio reproducible para medir el impacto de la reduccion de vocabulario en calidad y velocidad, con hashes SHA-256 publicados para cada fichero.
- Inferencia en hardware de consumo: su tamano de 11,5 GB permite ejecutarlo en GPUs consumer con cuantizacion IQ3_S, algo inviable con el modelo en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12-14 GB con cuantizacion IQ3_S (fichero de 11,2-11,6 GB mas overhead de contexto y cache KV).
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB); en datacenter, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, en modelos con 12 GB o mas de VRAM; en GPUs de 8-10 GB requeriria offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama (con tag de fichero completo), y cualquier frontend GUI que importe GGUF. El autor advierte que las GUIs no deben aceptar el fichero auto-seleccionado y recomienda elegir el fichero exacto o importarlo localmente.
- Latencia y throughput: no disponibles. La cabeza MTP1 permite decodificacion especulativa con `draft_num_predict 4` segun el fichero `params` del repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1M (este) | 26,1B | No disponible | IQ3_S GSQ-RCO | swift-open-license-1.0 | GGUF en HF |
| Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1G | 26,1B | No disponible | IQ3_S GSQ-RCO | swift-open-license-1.0 | GGUF en HF (recomendado por el autor) |
| Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P2 | 26,1B | No disponible | IQ3_S GSQ-RCO | swift-open-license-1.0 | GGUF en HF (prosa latina) |
| Modelo base ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF | 26,1B | No disponible | IQ3_S GSQ-RCO | swift-open-license-1.0 | GGUF en HF |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Derivado no oficial: no es un modelo entrenado desde cero, sino una poda de vocabulario de un GGUF existente; la calidad depende integramente del modelo base.
- Solo ingles: el vocabulario podado elimina caracteres no ASCII, por lo que el modelo no puede representar texto en castellano, acentos ni otros alfabetos. No usar para produccion multilingue.
- La politica P1M conserva ASCII mas simbolos matematicos y tipograficos; si se necesita prosa europea con acentos, el autor remite a P2 o P1G2.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo general de los modelos de lenguaje.
- Sesgos: no documentados en la model card.
- Restricciones de licencia: swift-open-license-1.0 con terminos propios; revisar el enlace de licencia antes de uso comercial, especialmente por tratarse de un derivado.
- Ambiguedad en selectores de GUI: el autor advierte que algunas aplicaciones agrupan el repo por etiqueta de cuantizacion y pueden seleccionar un fichero distinto; conviene usar los repos de fichero unico o importar el GGUF localmente.
- La cabeza MTP1 proviene de un tercero (Safasfly); su comportamiento en produccion no esta validado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/LICENSE
- Variantes: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M/blob/main/VARIANTS.md
- Repo P1 MTP1: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1-MTP1
- Repo P1M MTP1: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M-MTP1
- Repo P1G MTP1: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1
- Repo P2 MTP1: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P2-MTP1
- Repo P1G2 MTP1: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G2-MTP1
- Donante de cabeza MTP: https://huggingface.co/Safasfly/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P2-MTP1-GGUF
- Herramientas de poda: https://github.com/bsaleh03/ASCII-Condensed-prune-tools
