# FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B-GGUF

## Resumen

FahadPrimeX-HexaQwen4-28B-A3B-GGUF es la distribucion en formato GGUF del modelo FahadPrimeX-HexaQwen4-28B-A3B, un derivado podado del Qwen4-35B-A3B. El autor, FahadPrimeX, ha aplicado una poda fisica del 20 % sobre el modelo original, reduciendo el numero de expertos por capa de 256 a 200, y ha realizado un refit con regresion Ridge protegiendo cuatro dominios de codigo. El resultado es un modelo de arquitectura Mixture of Experts (MoE) con 48.467.047.552 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura A3B.

El modelo se publica bajo licencia Apache 2.0 y esta orientado a generacion de codigo y soporte del idioma arabe, segun las etiquetas de la model card. Esta version GGUF incluye dos cuantizaciones, Q4_K_M y Q8_0, pensadas para su uso con llama.cpp y compatible con endpoints. La fecha de creacion del repositorio es diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni interacciones.

La relevancia de este modelo radica en su propuesta de compresion agresiva de un MoE grande manteniendo un contexto nativo de 1 millon de tokens y un refit selectivo para preservar capacidades de codigo. No obstante, la informacion publica disponible es muy limitada: no hay model card detallada, ni datos de benchmarks, ni especificacion de idiomas soportados mas alla de las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivado de Qwen4-35B-A3B |
| Parametros totales | 48.467.047.552 |
| Parametros activos | Aproximadamente 3.000 millones (nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo segun la model card) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | No disponible (etiquetas mencionan codigo y arabe) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts. Segun la model card, el autor ha aplicado una poda fisica del 20 % sobre Qwen4-35B-A3B, reduciendo el numero de expertos por capa de 256 a 200. Sobre ese modelo podado se ha realizado un refit con regresion Ridge de 512x512 protegiendo cuatro dominios de codigo, una tecnica que busca reconstruir los pesos de los expertos eliminados o afectados minimizando la perdida de capacidades en tareas de programacion.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si el modelo incorpora innovaciones como decodificacion especulativa o atencion lineal. El contexto nativo declarado es de 1 millon de tokens, lo que sugiere que hereda el soporte de contexto largo del Qwen4 original, aunque no se especifica la tecnica de extension de contexto empleada.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo Qwen4 base.
- Generacion de codigo, con especial enfasis en cuatro dominios de codigo protegidos durante el refit Ridge.
- Soporte del idioma arabe, segun las etiquetas del repositorio.
- Contexto largo de hasta 1 millon de tokens, adecuado para documentos extensos o repositorios de codigo completos.
- Compatibilidad con llama.cpp y endpoints compatibles con la API de OpenAI.
- No se ha confirmado soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistencia de programacion en IDE: el modelo puede autocompletar y explicar codigo en los cuatro dominios protegidos durante el refit, con contexto suficiente para incluir varios ficheros de un proyecto en la ventana de 1 millon de tokens.
- Revision de repositorios completos: gracias al contexto nativo de 1M tokens, es posible cargar un repositorio mediano y solicitar auditorias de seguridad o refactorizaciones globales.
- Generacion de codigo en pipelines de CI/CD: la cuantizacion Q4_K_M (29,09 GiB) permite desplegar el modelo en infraestructura con GPU de 40-48 GB y ejecutar tareas de generacion de tests o parches.
- Procesamiento de documentacion tecnica en arabe: el modelo puede resumir y traducir documentacion tecnica en arabe, aprovechando su soporte de idioma declarado.
- Analisis de contratos o expedientes largos: la ventana de 1M tokens permite ingerir documentos legales extensos y formular preguntas sobre ellos en una sola pasada.
- Despliegue local en estaciones de trabajo: la version Q4_K_M puede ejecutarse con llama.cpp en equipos con 32 GB de RAM/VRAM combinados, lo que facilita prototipado sin infraestructura cloud.
- Chatbot especializado en programacion: integrable mediante endpoints compatibles con la API de OpenAI para asistentes de codigo en entornos corporativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 29,09 GiB de pesos mas overhead de contexto KV; se recomienda un minimo de 32-36 GB.
- VRAM estimada para Q8_0: aproximadamente 48,03 GiB de pesos mas overhead; se recomienda 56-64 GB.
- GPU recomendadas para Q4_K_M: A100 40 GB, L40S 48 GB, RTX 6000 Ada 48 GB; en consumer, RTX 4090 24 GB no es suficiente para cargar todos los pesos en VRAM, aunque es posible el offloading parcial a RAM con llama.cpp.
- GPU recomendadas para Q8_0: A100 80 GB, H100 80 GB, o configuraciones multi-GPU.
- Despliegue: llama.cpp es el runtime principal; tambien es compatible con servidores que expongan endpoints compatibles con la API de OpenAI. No se confirma soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| FahadPrimeX-HexaQwen4-28B-A3B-GGUF | 48,47 B | ~3 B | 1M | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (modelo base) | No disponible | ~3 B | No disponible | No disponible | No disponible |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos alternativos de la misma categoria. El unico punto de referencia documentado es el modelo base Qwen4-35B-A3B, del que no se detallan especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- La poda del 20 % de expertos puede degradar capacidades no cubiertas por el refit Ridge, especialmente en dominios distintos de los cuatro dominios de codigo protegidos.
- No hay benchmarks publicados que permitan verificar la calidad real del modelo tras la poda y el refit.
- El repositorio no registra descargas ni interacciones, lo que impide validar su comportamiento en produccion por parte de la comunidad.
- Riesgo de alucinacion inherente a los modelos generativos, sin datos especificos sobre su mitigacion.
- La model card no detalla sesgos conocidos ni evaluaciones de seguridad.
- El soporte de idiomas no esta documentado formalmente; solo las etiquetas mencionan codigo y arabe.
- Aunque la licencia es Apache 2.0, el modelo deriva de Qwen4, por lo que conviene verificar las condiciones de la licencia del modelo base antes de un uso comercial.
- El contexto de 1M tokens puede implicar un consumo elevado de memoria KV y latencias altas en prompts largos.
- No se confirma soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B-GGUF
- Modelo base: https://huggingface.co/FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B
