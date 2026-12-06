# corysus/Qwen4-35B-A3B-Uncensored-Sushi-STQ-6bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Sushi-STQ-6bpw es una cuantizacion empaquetada del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez derivado del Qwen4-35B-A3B del equipo Qwen mediante ablacion de rechazos. El autor de la conversion es corysus, y el pack esta disenado especificamente para ejecutar un modelo MoE de gran tamano en Apple Silicon mediante el motor de inferencia sushi (version 1.9.2 o superior).

El modelo base es un Mixture of Experts de 35B parametros totales con aproximadamente 3B activos por token, capacidades de vision y una ventana de contexto nativa de 1M tokens. La cuantizacion emplea el formato propietario STQ (SPEC1, K=6.0, ventana 15, calibracion LDLQ) para los expertos enrutados y el head MTP, mientras que el tronco, lm_head y embed_tokens se mantienen en 8 bits afines; la torre de vision, routers y normas se preservan en BF16/F32.

La relevancia de este pack radica en que reduce los pesos a unos 29 GB sin la tabla n-gram (unos 65 GB completos en disco), lo que permite servir un MoE de 35B en hardware de Apple Silicon con memoria unificada, un escenario tradicionalmente fuera del alcance de este tipo de modelos. La licencia es Apache 2.0, heredada de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen4 (qwen4_moe) |
| Parametros totales | 36.267.895.443 (~36,3B) |
| Parametros activos | ~3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 1M tokens nativos (segun model card) |
| Tipos de cuantizacion | STQ SPEC1 K=6.0 para expertos enrutados y head MTP; 8-bit affine para tronco, lm_head y embed_tokens; BF16/F32 para vision, routers y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pack STQ); tabla PLE n-gram en BF16, ~41 GB, mapeada en SSD |
| Tamano del repo | 69,9 GB (pesos sin tabla n-gram: ~29 GB; pack completo en disco: ~65 GB) |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored |
| Motor de inferencia | sushi 1.9.2 o superior |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura Mixture of Experts de la familia Qwen4, con 40 capas de expertos enrutados y aproximadamente 36,3B parametros totales de los que unos 3B se activan por token. Incorpora una torre de vision, un head MTP (multi-token prediction) para decodificacion especulativa y una tabla PLE n-gram en BF16 de unos 41 GB que se mapea desde SSD. El contexto nativo es de 1M tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original en la informacion proporcionada. La variante Uncensored se obtiene mediante ablacion de rechazos sobre los pesos de Qwen4-35B-A3B, segun indica el autor del modelo base. La conversion a STQ aplica calibracion LDLQ sobre los expertos enrutados con ventana 15 y preserva en BF16/F32 los componentes sensibles a la precision (vision, routers, normas).

## Capacidades

- Generacion de texto y razonamiento general en un modelo MoE de 35B con ~3B activos por token.
- Procesamiento de vision gracias a la torre de vision preservada en BF16.
- Contexto largo: ventana nativa de 1M tokens, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificacion especulativa mediante head MTP, con cuantizacion KV de 8 bits y cuantizacion del KV del head MTP.
- Comportamiento sin rechazos (uncensored) por ablacion de los mecanismos de refusal del modelo original.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el pack esta optimizado para servirse con sushi en Macs con memoria unificada suficiente, permitiendo ejecutar un MoE de 35B en hardware de escritorio. Los pesos sin tabla n-gram ocupan unos 29 GB, lo que encaja en configuraciones de 32 GB o superiores con margen limitado.
- Procesamiento de documentos largos: la ventana de 1M tokens permite analizar contratos, informes o bases de codigo completas en una sola pasada sin troceado.
- Analisis de imagenes y documentos escaneados: la torre de vision preservada en BF16 permite tareas de descripcion, extraccion y respuesta sobre imagenes.
- Investigacion sobre alineacion y refusal: al ser una variante uncensored, resulta util para estudiar el comportamiento del modelo ante prompts que el original rechazaria, en entornos controlados de investigacion.
- Generacion de contenido sin filtros en dominios creativos o de ficcion donde los rechazos del modelo base resultan limitantes, asumiendo la responsabilidad legal y etica del despliegue.
- Prototipado de asistentes conversacionales de contexto largo en local, sin dependencia de APIs en la nube, aprovechando la decodificacion especulativa MTP para reducir latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pesos sin tabla n-gram ~29 GB; pack completo en disco ~65-70 GB. En Apple Silicon la tabla PLE n-gram (~41 GB) se mapea desde SSD, por lo que no requiere residir en memoria, pero el rendimiento dependera de la velocidad del almacenamiento.
- GPU recomendadas: el pack esta disenado para Apple Silicon (memoria unificada). No se indica compatibilidad con A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: no confirmado; el formato STQ y el motor sushi estan orientados a Apple Silicon, no a CUDA.
- Opciones de despliegue: sushi 1.9.2 o superior con los flags `--mtp --kv-quant 8 --mtp-head-kv-quant --qwen-gdn 16`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-6bpw | ~36,3B totales, ~3B activos | 1M | Apache 2.0 | Hugging Face (pack STQ para sushi) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~36,3B totales, ~3B activos | 1M | Apache 2.0 | Hugging Face (pesos sin cuantizar) |
| Qwen/Qwen4-35B-A3B | ~36,3B totales, ~3B activos | 1M | Apache 2.0 | Hugging Face (modelo original) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo uncensored: la ablacion de rechazos elimina las barreras de seguridad del modelo original, por lo que puede generar contenido danino, ilegal o sesgado. El despliegue en produccion exige filtros externos y supervision.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad para esta cuantizacion; la cuantizacion agresiva de expertos (K=6.0) puede degradar la calidad respecto al modelo en BF16.
- Idiomas soportados no documentados: no hay garantia de cobertura multilingue mas alla de la del modelo base.
- Dependencia de hardware: el pack STQ solo es servible con el motor sushi en Apple Silicon; no es portable a CUDA ni a otros runtimes sin reconversion.
- La tabla PLE n-gram (~41 GB) requiere SSD rapido; en almacenamiento lento la latencia puede degradarse de forma significativa.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo del contenido generado.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/corysus/Qwen4-35B-A3B-Uncensored-Sushi-STQ-6bpw
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor sushi: https://github.com/beamivalice/sushi
- Documentacion de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- Perfil del autor de la conversion: https://huggingface.co/corysus
