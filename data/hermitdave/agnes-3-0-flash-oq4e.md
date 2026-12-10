# hermitdave/Agnes-3.0-Flash-oQ4e

## Resumen

Agnes-3.0-Flash-oQ4e es una cuantizacion MLX en precision mixta de 4 bits del modelo Agnes-3.0-Flash, publicado por el usuario hermitdave sobre el modelo base de Agnes-AI. El modelo original es un transformer hibrido de 33.121.958.960 parametros que combina 54 capas recurrentes con Gated DeltaNet y 18 capas de atencion global, una arquitectura orientada a reducir el coste computacional del contexto largo manteniendo calidad de atencion completa en capas seleccionadas. Esta version anade una cabeza MTP (multi-token prediction) para decodificacion especulativa y un torre de vision injertada procedente de Qwen3.8.

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica de cuantizacion mixta (oQ4e) que preserva en mayor precision las capas sensibles mientras comprime el resto a 4 bits, reduciendo el peso del repositorio a unos 20,4 GB en 5 shards. Por otro, muestra un caso de ingenieria de pesos poco habitual: conversion de formato propietario a la arquitectura Qwen3.5 estandar, plegado de FFN paralelas en el MLP principal, renombrado de modulos y trasplante de una cabeza MTP con padding de cero matematicamente neutro.

El modelo soporta 262.144 tokens de contexto, modo thinking activable mediante la plantilla de chat original y generacion de texto conversacional en ingles y chino. La licencia Apache-2.0 del modelo base se mantiene en esta derivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 54 capas Gated DeltaNet (recurrentes) + 18 capas de atencion global, GQA 6:1 |
| Parametros totales | 33.121.958.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | oQ4e (precision mixta 4-bit, capas sensibles en mayor precision); cabeza MTP en 4-bit affine con group_size=64 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 5 shards, ~20,4 GB de repositorio |

## Arquitectura y entrenamiento

El modelo base Agnes-3.0-Flash emplea una arquitectura hibrida con 54 capas recurrentes basadas en Gated DeltaNet y 18 capas de atencion global, con atencion de consultas agrupadas en proporcion 6:1 (24 cabezas de consulta y 4 de clave-valor, dimension 256), RoPE de 3 ejes y kernel de convolucion causal de tamano 4. El tamano oculto es 5120 y el intermedio 17408 en el modelo nativo de Agnes. Esta combinacion busca un coste de atencion subcuadratico en la mayoria de capas sin renunciar a atencion global completa en una fraccion del stack.

Esta version concreta no es un reentrenamiento, sino una conversion y cuantizacion. El autor transforma los pesos originales al formato estandar de Qwen3.5: pliega las FFN paralelas en el MLP principal mediante concatenacion (intermediate_size resultante de 19456), renombra `delta_attn` a `linear_attn` y `global_attn` a `self_attn`, convierte la RMSNorm centrada en uno al formato estandar y serializa de bf16 a fp16. Ademas injerta la cabeza MTP nativa de Agnes con padding de cero en las proyecciones gate y up (+2048 filas) y down (+2048 columnas) para alcanzar el tamano 19456 esperado por Qwen3.8, y trasplanta 333 tensores de vision desde Qwen3.8-27B descritos como identicos byte a byte a los originales de Agnes. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de 262.144 tokens.
- Modo thinking activable y desactivable mediante la plantilla de chat original.
- Razonamiento multi-paso y decodificacion especulativa mediante cabeza MTP (hasta 2,46 tokens por ciclo con 85,7% de tasa de aceptacion en la medicion del autor).
- Capacidades de vision por el torre injertado de Qwen3.8 (333 tensores), habilitables con `vlm_mtp_enabled`.
- Soporte bilingue en ingles y chino.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes: no documentado en la informacion disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Procesamiento de documentos largos en local: con 262.144 tokens de contexto, el modelo puede ingerir contratos, informes o bases de codigo completas en una sola pasada sobre hardware Apple Silicon, sin necesidad de infraestructura en la nube.
- Asistente conversacional en estacion de trabajo Mac: al ejecutarse con MLX y ocupar unos 20 GB en disco, permite desplegar un asistente privado en un M3 Max de 64 GB con throughput medido de 21,7 tok/s con MTP activo.
- Analisis de imagenes con texto asociado: el torre de vision injertado permite tareas de descripcion de imagenes, extraccion de datos de capturas o lectura de diagramas tecnicos, activando `vlm_mtp_enabled`.
- Generacion de codigo asistida en local: el contexto largo permite cargar repositorios medianos como referencia; conviene validar empiricamente la calidad en tareas de codigo, ya que no hay benchmarks publicados en la informacion disponible.
- Investigacion sobre decodificacion especulativa: la cabeza MTP con tasa de aceptacion del 85,7% sirve como banco de pruebas para estudiar el impacto de MTP en latencia y throughput en arquitecturas hibridas.
- Prototipado de pipelines bilingues ingles-chino: traduccion y resumen de documentacion tecnica entre ambos idiomas en entornos sin conectividad.
- Evaluacion de tecnicas de cuantizacion mixta: comparar oQ4e frente a cuantizaciones uniformes de 4 bits para medir la perdida de calidad en capas sensibles.

## Benchmarks y rendimiento

Unicos datos publicados en la informacion disponible, medidos en M3 Max 64 GB con oMLX y temperatura 0:

| Metrica | Baseline (sin MTP) | Con MTP | Mejora |
|---|---|---|---|
| Throughput | 15,0 tok/s | 21,7 tok/s | 1,44x |
| Tasa de aceptacion | — | 85,7% | — |
| Tokens por ciclo | — | 2,46 | — |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 20 GB para los pesos en oQ4e, mas overhead de KV cache; con 262.144 tokens de contexto el consumo de cache crece de forma significativa y requiere planificacion.
- Hardware de referencia del autor: Apple M3 Max con 64 GB de memoria unificada, via oMLX.
- GPU CUDA: no hay datos de despliegue en A100, H100 o RTX 4090 en la informacion disponible; el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: no confirmado; el formato MLX no es directamente compatible con CUDA.
- Opciones de despliegue: oMLX (requiere colocar el modelo en `~/.omlx/models/hermitdave/` y activar `mtp_enabled` y `vlm_mtp_enabled`), mlx_lm. vLLM, llama.cpp, Ollama y TGI no estan documentados para este formato.
- Latencia y throughput: 21,7 tok/s con MTP en M3 Max 64 GB; 15,0 tok/s sin MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agnes-3.0-Flash-oQ4e (este) | 33,1B | 262.144 | Apache-2.0 | MLX safetensors | Hibrido Gated DeltaNet + atencion global, MTP y vision injertados |
| Agnes-AI/Agnes-3.0-Flash (base) | no disponible | 262.144 | Apache-2.0 | no disponible | Modelo original sin cuantizar ni MTP |
| Jundot/Qwen3.8-27B-oQ4e-mtp | no disponible | no disponible | no disponible | MLX | Fuente del torre de vision y referencia de formato Qwen3.5 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado con solo 16 descargas y 0 likes en el momento de la consulta: no ha pasado por validacion comunitaria extensa.
- La model card no documenta evaluaciones de calidad tras la cuantizacion; la perdida de precision respecto al modelo base es desconocida.
- El trasplante de la cabeza MTP y del torre de vision implica modificaciones estructurales sobre el modelo original; aunque el autor afirma que el padding es matematicamente neutro y los tensores de vision identicos byte a byte, conviene verificar el comportamiento en produccion.
- Soporte linguistico limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a modelos generativos de este tamano; no hay evaluaciones de factualidad publicadas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el usuario debe verificar la cadena de atribuciones (Agnes-AI, Qwen3.8 y las herramientas de conversion) y las condiciones de los componentes injertados.
- Dependencia del ecosistema MLX: no hay ruta de despliegue documentada para CUDA, vLLM o llama.cpp, lo que limita su uso en infraestructura de servidores tradicional.
- El contexto de 262.144 tokens exige memoria adicional para la cache KV; en configuraciones de 64 GB puede ser necesario limitar la longitud efectiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/Agnes-3.0-Flash-oQ4e
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.0-Flash
- Torre de vision de referencia: https://huggingface.co/Jundot/Qwen3.8-27B-oQ4e-mtp
- Herramienta de conversion Hermes Agent: https://hermes-agent.nousresearch.com
- mlx_lm: https://github.com/ml-explore/mlx-lm
- oMLX: https://omlx.ai
