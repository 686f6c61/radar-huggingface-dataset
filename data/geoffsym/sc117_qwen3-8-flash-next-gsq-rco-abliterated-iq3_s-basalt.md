# geoffsym/SC117_Qwen3.8-Flash-Next-GSQ-RCO-abliterated-IQ3_S-basalt

## Resumen

SC117_Qwen3.8-Flash-Next-GSQ-RCO-abliterated-IQ3_S-basalt es un empaquetado en formato Basalt de un modelo Qwen3.8-Flash-Next cuantizado a IQ3_S y sometido a un proceso de abliteration (eliminacion de direcciones de rechazo) por parte de SC117. El paquete lo publica el usuario geoffsym y combina los pesos GGUF cuantizados por ISTA-DASLab con el proyector de vision, el tokenizer y el borrador MTP extraidos del paquete Basalt de jesdga. Se trata, por tanto, de un artefacto de distribucion orientado a un motor de inferencia concreto (Basalt 0.6.0 o superior), no de un modelo original.

El modelo subyacente es un transformer de tipo Mixture of Experts (MoE) con capacidades multimodales de imagen a texto, derivado de Qwen/Qwen3.8-Flash-Next. La cuantizacion IQ3_S reduce el peso a unos 81,86 GiB en disco (87.891.346.515 bytes), lo que permite ejecutarlo en configuraciones de VRAM moderada combinando memoria de GPU y RAM del sistema, tal como demuestra el autor en una RTX 5060 Ti de 16 GB.

Su relevancia actual es doble: por un lado, ilustra el ecosistema de cuantizacion y empaquetado especializado que rodea a los modelos Qwen; por otro, el proceso de abliteration elimina los mecanismos de rechazo del modelo original, lo que tiene implicaciones importantes para su uso en produccion y para el cumplimiento de las politicas de uso del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto), con borrador MTP para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE, pero no se especifica el numero de parametros activos) |
| Longitud de contexto | 262.144 tokens (segun la configuracion de servicio de ejemplo) |
| Tipos de cuantizacion | IQ3_S (GGUF de origen), empaquetado en formato Basalt; KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 para el empaquetado; el modelo base Qwen/Qwen3.8-Flash-Next queda bajo Qwen Community License 1.0 |
| Formato de pesos | Basalt (.basalt), derivado de GGUF IQ3_S en dos shards |
| Tamano del paquete | 81,86 GiB (87.891.346.515 bytes) |
| SHA-256 | 6a956c02abc4edf7162dbb8d1bd1da2b0f7d6313fa35e11d0abccc87102b42fc |
| Motor de inferencia | Basalt 0.6.0+ (requiere NVIDIA Blackwell, sm_120) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura transformer con capas de mezcla de expertos (MoE), segun la etiqueta `moe` de la model card. Incluye un proyector de vision para el procesamiento de imagenes (pipeline `image-text-to-text`) y un modulo MTP (Multi-Token Prediction) que actua como borrador para decodificacion especulativa, lo que explica la tasa de aceptacion del 76,1% reportada en las pruebas del autor. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La innovacion tecnica principal de este artefacto no reside en el entrenamiento, sino en el proceso de empaquetado: se parte de los GGUF IQ3_S cuantizados por ISTA-DASLab, se aplica abliteration por parte de SC117 y se reconstruye el paquete Basalt copiando las secciones de vision, tokenizer y borrador MTP desde el paquete de jesdga mediante la opcion `--sections-from` de la herramienta de conversion. El resultado es un unico fichero `.basalt` que integra todas las secciones necesarias para servir el modelo con vision y decodificacion especulativa en el motor Basalt.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo Qwen3.8-Flash-Next.
- Procesamiento multimodal de imagen a texto mediante el proyector de vision incluido en el paquete.
- Decodificacion especulativa con borrador MTP, que acelera la generacion (47,8 tokens/s en la configuracion medida).
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Comportamiento sin mecanismos de rechazo (abliterated): el modelo no aplica las directivas de seguridad del modelo original, lo que cambia radicalmente su perfil de respuesta.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible, aunque es plausible por herencia del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos con imagenes intercaladas: el contexto de 262.144 tokens y el proyector de vision permiten analizar informes, contratos o articulos cientificos que combinan texto extenso y figuras en una sola pasada.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated, resulta util para estudiar como cambia el comportamiento de un modelo al eliminar las direcciones de rechazo, comparandolo con el modelo base original.
- Despliegue en hardware de gama media con vision: la configuracion medida en una RTX 5060 Ti de 16 GB con 64 GB de DDR4 demuestra que es viable servir un modelo multimodal de gran tamano combinando VRAM y RAM, con un reparto de prefill en CPU del 55%.
- Generacion asistida en local para entornos con requisitos de privacidad: al ejecutarse con Basalt en hardware propio, los datos no salen del equipo, lo que encaja en flujos de trabajo con informacion sensible.
- Experimentacion con decodificacion especulativa: la integracion del borrador MTP y la tasa de aceptacion del 76,1% lo convierten en un banco de pruebas para tecnicas de aceleracion de inferencia.
- Transcripcion y descripcion de imagenes en pipelines automaticos: el pipeline image-text-to-text permite generar descripciones o extraer informacion de capturas y fotografias dentro de procesos por lotes.
- Analisis de conversaciones multi-turno con contexto muy largo: util para asistentes que deben recordar el historial completo de una sesion extensa sin truncar.

## Benchmarks y rendimiento

Los unicos datos publicados son los del autor, medidos en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.6.2.271.g695c8ab7f:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Precision del borrador | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | int8 | 2.048 | 457,7 | 47,8 | 76,1% | 14,04 | 52,55 | `--vision dynamic --prefill-cpu-share 0.55` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,04 GiB en la configuracion medida con contexto de 262.144 tokens y KV cache en int8, con `--vram-reserve-mib 1024`.
- RAM del sistema: 52,55 GiB en la misma configuracion, con un reparto de prefill en CPU del 55%.
- GPU recomendadas: el motor Basalt 0.6.0+ requiere NVIDIA Blackwell (sm_120), por lo que las opciones son RTX 50xx (por ejemplo, RTX 5060 Ti, 5070, 5080, 5090) y GPUs profesionales Blackwell. No es compatible con arquitecturas anteriores segun la model card.
- Cabe en GPU de consumo: si, en una RTX 5060 Ti de 16 GB, aunque con apoyo sustancial de RAM del sistema (mas de 52 GiB).
- Opciones de despliegue: exclusivamente Basalt (`basalt-inference serve`). No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI en el formato empaquetado.
- Latencia y throughput: 457,7 tokens/s de prefill y 47,8 tokens/s de decode en la configuracion indicada, con una precision del borrador especulativo del 76,1%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (SC117 Qwen3.8-Flash-Next IQ3_S Basalt) | no disponible (MoE) | 262.144 | Basalt | Apache 2.0 (empaquetado) / Qwen Community 1.0 (base) | Hugging Face, requiere Basalt y Blackwell |
| SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF | no disponible (MoE) | no disponible | GGUF | Apache 2.0 | Hugging Face, compatible con llama.cpp y derivados |
| jesdga/Qwen3.8-Flash-Next-Basalt | no disponible (MoE) | no disponible | Basalt | no disponible | Hugging Face, requiere Basalt |
| Qwen/Qwen3.8-Flash-Next (original) | no disponible (MoE) | no disponible | safetensors | Qwen Community License 1.0 | Hugging Face |

La comparativa completa de rendimiento con alternativas de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido que el modelo original bloquearia. No es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Requiere hardware NVIDIA Blackwell (sm_120) y el motor Basalt 0.6.0+, lo que limita enormemente su portabilidad frente a formatos GGUF estandar.
- El formato `.basalt` no es compatible con llama.cpp, Ollama, vLLM ni otras herramientas habituales; el ecosistema de herramientas disponibles es muy reducido.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento adecuado en castellano sin pruebas propias.
- La licencia del empaquetado es Apache 2.0, pero el modelo base Qwen/Qwen3.8-Flash-Next esta bajo Qwen Community License 1.0, cuyos terminos pueden imponer restricciones adicionales al uso comercial. Conviene revisar ambas licencias antes de desplegar.
- El proceso de cuantizacion IQ3_S introduce perdida de precision respecto al modelo original; no se han publicado evaluaciones de calidad que cuantifiquen esa degradacion.
- El modelo tiene solo 1 like y procede de un autor no verificado, lo que reduce la confianza en su mantenimiento y soporte a largo plazo.
- El uso de 52,55 GiB de RAM del sistema implica requisitos de memoria considerables incluso cuando la VRAM es suficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geoffsym/SC117_Qwen3.8-Flash-Next-GSQ-RCO-abliterated-IQ3_S-basalt
- Modelo base GGUF (SC117): https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Cuantizacion original (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Paquete Basalt de referencia (jesdga): https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen3.8 Flash Next: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md
