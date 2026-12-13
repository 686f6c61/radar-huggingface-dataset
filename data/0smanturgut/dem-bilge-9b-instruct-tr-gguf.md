# 0smanturgut/Dem-Bilge-9B-Instruct-TR-GGUF

## Resumen

Dem-Bilge-9B-Instruct-TR-GGUF es la distribucion cuantizada en formato GGUF del modelo conversacional turco Dem-Bilge-9B-Instruct-TR, un ajuste fino supervisado derivado de Bilge-9B-Base, el modelo base publicado por TUBITAK BILGEM. El empaquetado lo firma el usuario 0smanturgut y esta pensado para ejecucion local en llama.cpp y Ollama, con el chat template de Dem incrustado en el propio archivo, de modo que no requiere configuracion adicional por parte del usuario.

El modelo resuelve un nicho concreto: conversacion general y asistencia de texto en turco sobre hardware de consumo. Con 9.031.693.312 parametros en bf16 y una unica cuantizacion Q4_K_M de 5,5 GB, el objetivo declarado es caber en aproximadamente 8 GB de memoria libre, incluida la memoria unificada de Apple Silicon. La ventana de contexto recomendada es de 16.384 tokens, con un maximo declarado de 40.960.

Es relevante ahora porque cubre el hueco de asistentes abiertos en turco con despliegue trivial en local, pero conviene subrayar que no es una version oficial: la propia model card aclara que no esta afiliada ni respaldada por TUBITAK ni por TUBITAK BILGEM, y que la licencia Bilge Community 1.0 impone obligaciones de atribucion ("Built with Bilge").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Bilge-9B-Base; no se detalla en la informacion proporcionada) |
| Parametros totales | 9.031.693.312 (9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens recomendados; maximo declarado 40.960 |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License, TUBITAK) |
| Formato de pesos | GGUF (repo de 5,5 GB); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Bilge-9B-Base mas alla de su tamano (9B parametros) y de que Dem-Bilge-9B-Instruct-TR es un ajuste fino conversacional del mismo. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. El resultado es un modelo de chat con identidad propia ("Dem"), un system prompt por defecto y un chat template embebido en el archivo GGUF que se activa con `--jinja` en llama.cpp o de forma automatica en Ollama.

La innovacion tecnica de esta publicacion no esta en el modelo sino en el empaquetado: se distribuye un unico GGUF Q4_K_M con el tokenizer en modo generico `llama-bpe` para mantener compatibilidad con versiones antiguas de llama.cpp y Ollama, a costa de que algunos textos puedan tokenizarse con un token de diferencia respecto al tokenizer original. Los parametros de muestreo recomendados son temperature 0.6, top_p 0.9 y repetition penalty 1.0 (desactivada).

## Capacidades

- Generacion de texto y conversacion multi-turno en turco, con identidad de asistente "Dem" cuando no se proporciona system message.
- Razonamiento aritmetico basico paso a paso (el ejemplo de la model card resuelve un descuento porcentual mostrando el calculo intermedio).
- Explicacion divulgativa: reformulacion de conceptos cientificos para audiencias no tecnicas (ejemplo de fotosintesis para un nino de 10 anos).
- Redaccion y asistencia de escritura en turco.
- Respeto de system prompts definidos por el usuario, incluido el cambio de nombre del asistente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Vision, audio o modo thinking: no disponibles; el modelo es exclusivamente de texto.
- Multilingue: limitado al turco segun los metadatos del modelo.

## Casos de uso

- Asistente conversacional local en turco: desplegado con `ollama run` o `llama-server`, sirve como chatbot de escritorio o integrado en una aplicacion propia sin depender de APIs externas, gracias a sus 5,5 GB de pesos y su ventana de 16.384 tokens.
- Atencion al cliente en turco para pymes: conversaciones multi-turno con contexto suficiente para mantener el hilo de una incidencia, ejecutandose en una unica GPU de consumo o en un portatil Apple Silicon.
- Generacion y revision de textos en turco: redaccion de correos, resumenes y parafrasis en un pipeline por lotes con llama.cpp, sin coste por token.
- Apoyo educativo: explicaciones simplificadas de conceptos para estudiantes, como demuestra el ejemplo de fotosintesis de la model card, con la advertencia de verificar los contenidos.
- Prototipado rapido de aplicaciones de chat: al exponer un endpoint compatible con OpenAI (`/v1/chat/completions`), se puede conectar a frameworks existentes sin adaptadores.
- Entornos con requisitos de soberania o privacidad de datos: al ejecutarse integramente en local y derivar de un modelo base de un organismo publico turco, encaja en escenarios donde los datos no pueden salir de la infraestructura propia.
- Base para ajustes finos posteriores en turco: al estar disponible el modelo original en safetensors, este GGUF sirve para evaluacion rapida antes de invertir en un fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 8 GB de memoria libre segun la model card (5,5 GB de pesos Q4_K_M mas overhead de contexto y cache KV).
- Memoria unificada: funciona en Apple Silicon aprovechando la memoria compartida.
- GPU de consumo: cabe en tarjetas con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070 en adelante); en GPUs de 8 GB el contexto practico queda limitado y conviene reducir `-c` por debajo de 16.384.
- GPU profesionales: A100, H100 y similares no son necesarias; el modelo esta pensado para hardware de gama media.
- Despliegue: llama.cpp (`llama-server` con `--jinja`), Ollama (`ollama run hf.co/0smanturgut/Dem-Bilge-9B-Instruct-TR-GGUF`) y cualquier runtime compatible con GGUF. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Dem-Bilge-9B-Instruct-TR-GGUF | 9B | 16.384 recomendado / 40.960 maximo | turco | bilge-community-1.0 | GGUF Q4_K_M |
| Bilge-9B-Base (TUBITAK BILGEM) | 9B | no disponible | no disponible | no disponible | safetensors |
| Dem-Bilge-9B-Instruct-TR (modelo original) | 9B | 16.384 recomendado / 40.960 maximo | turco | bilge-community-1.0 | safetensors |

No se dispone de datos de rendimiento comparativo con otras familias de modelos de 9B orientadas al turco en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 9B: puede generar informacion erronea y cometer errores en calculos largos; la model card recomienda verificar datos y cuentas importantes.
- Sin acceso a internet: no conoce eventos actuales, precios ni meteorologia.
- La cuantizacion Q4_K_M degrada ligeramente la calidad respecto a los pesos bf16 originales.
- Tokenizer generico `llama-bpe` por compatibilidad: algunos textos pueden dividirse con un token de diferencia respecto al tokenizer original del modelo base.
- Monolingue en la practica: los metadatos solo declaran turco; el rendimiento en castellano u otros idiomas no esta documentado.
- No sustituye asesoramiento medico, legal ni financiero profesional.
- Licencia bilge-community-1.0: es una licencia "other" con obligaciones de atribucion; al redistribuir hay que conservar el aviso "Built with Bilge" y el enlace a la licencia, ademas de respetar NOTICE y TRADEMARK.md. Conviene revisar el texto completo antes de un uso comercial.
- No es una version oficial de Bilge: no esta afiliada ni respaldada por TUBITAK ni TUBITAK BILGEM, lo que puede afectar a la confianza institucional en despliegues corporativos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de validacion por terceros.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/0smanturgut/Dem-Bilge-9B-Instruct-TR-GGUF
- Modelo original (safetensors): https://huggingface.co/0smanturgut/Dem-Bilge-9B-Instruct-TR
- Licencia Bilge Community: https://bilge.gov.tr/license
- Perfil del autor del ajuste conversacional: https://huggingface.co/merterbak
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
