# Jorlen/GLM-4.6-oQ4e

## Resumen

GLM-4.6-oQ4e es una cuantizacion de 4 bits del modelo zai-org/GLM-4.6, un transformer MoE de 357.000 millones de parametros totales y 32.000 millones activos con 200K de contexto, desarrollado por Z.ai (zai-org). La cuantizacion la firma el usuario Jorlen mediante la herramienta oMLX 0.8.7 y aplica el formato oQ4e, que asigna mayor precision a las capas sensibles y reajusta los pesos por minimos cuadrados frente a las activaciones de calibracion, en lugar de una cuantizacion uniforme de 4 bits.

El resultado es un checkpoint de unos 202,36 GB en disco con ~4,7 bits por peso, pensado para inferencia en Macs con Apple Silicon de 256 GB de memoria unificada y compatible tanto con oMLX como con mlx-lm. Es relevante porque permite ejecutar localmente un MoE de escala frontier en hardware Apple, aunque el checkpoint no incluye la cabeza MTP del modelo original y queda limitado a decodificacion estandar de un token por paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (glm4_moe), derivado de zai-org/GLM-4.6 |
| Parametros totales | 357B (segun la model card del checkpoint base) |
| Parametros activos | 32B |
| Longitud de contexto | 200K tokens |
| Tipos de cuantizacion | oQ4e (4 bits con precision mixta sensible y reajuste por minimos cuadrados), ~4.7 bpw |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), libreria mlx |
| Tamano del repo | 207.0 GB (huella en disco/RAM reportada: 202.36 GB) |
| Herramienta de cuantizacion | oMLX 0.8.7 |
| Dtype de pesos no cuantizados | bfloat16 |
| Pesos MTP | No incluidos |
| Muestreo por defecto | temperature 1.0, top_p 0.95, top_k 40 |
| Motores compatibles | oMLX, mlx-lm |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de 357B parametros totales con 32B activos por token, identificado en el repositorio como arquitectura glm4_moe, con una ventana de contexto de 200K tokens. El checkpoint original incluye una cabeza de Multi-Token Prediction (capa layers.92), pero el loader de glm4_moe en mlx-lm y oMLX elimina esa capa durante la conversion y no soporta decodificacion especulativa nativa con MTP, por lo que esta build opera en modo de decodificacion estandar de un token por paso.

La cuantizacion oQ4e se aplico sobre el checkpoint bfloat16 original con oMLX 0.8.7 usando la imatrix por defecto de oMLX como configuracion de calibracion. A diferencia de una cuantizacion uniforme de 4 bits, asigna mayor precision a las capas sensibles y reajusta los pesos contra las activaciones de calibracion, manteniendo compatibilidad con oMLX y mlx-lm. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y resolucion de problemas de varios pasos, al ser un MoE de escala frontier con 32B parametros activos.
- Generacion de codigo y matematicas (capacidad esperable del modelo base; no se detalla en la model card).
- Contexto largo de hasta 200K tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada para esta build.
- Decodificacion especulativa MTP: no soportada en esta cuantizacion.

## Casos de uso

- Inferencia local en Mac de 256 GB: ejecutar un MoE de 357B en Apple Silicon con memoria unificada, usando oMLX o mlx-lm, para experimentacion y desarrollo sin depender de GPU en la nube.
- Analisis de documentos largos: aprovechar la ventana de 200K tokens para resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo extensas en una sola pasada.
- Asistencia de programacion en local: generar y revisar codigo en entornos con requisitos de privacidad, donde los datos no pueden salir de la maquina.
- Prototipado de agentes conversacionales: servir el modelo mediante la API local compatible con OpenAI de oMLX para integrarlo en aplicaciones de chat multi-turno.
- Investigacion en cuantizacion: usar esta build como referencia para evaluar el impacto de oQ4e frente a cuantizaciones uniformes de 4 bits en un MoE de gran escala.
- Traduccion y generacion bilingue ingles-chino: tareas de traduccion o redaccion en los dos idiomas soportados oficialmente.
- Evaluacion comparativa de motores MLX: probar diferencias de rendimiento entre oMLX y mlx-lm con el mismo checkpoint cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada: Mac con Apple Silicon y 256 GB de memoria unificada, segun la model card, para dejar margen a la cache KV y contextos largos.
- Huella del modelo: 202,36 GB en disco/RAM; el repositorio ocupa 207,0 GB.
- GPU recomendadas: no aplica directamente; esta build es para MLX en Apple Silicon. No se indica compatibilidad con GPU NVIDIA (A100, H100, RTX 4090).
- Cabe en GPU consumer: no, ni en RTX 4090 ni en GPUs consumer convencionales, dado el tamano de ~202 GB.
- Opciones de despliegue: oMLX (dashboard con descarga desde Hugging Face y API local compatible con OpenAI) y mlx-lm (comando mlx_lm.generate).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.6-oQ4e (esta build) | 357B totales / 32B activos | 200K | oQ4e, ~4.7 bpw, 202.36 GB | MIT | Hugging Face (Jorlen) |
| zai-org/GLM-4.6 (base) | 357B totales / 32B activos | 200K | bfloat16 sin cuantizar | MIT | Hugging Face (zai-org) |
| Cuantizaciones uniformes de 4 bits de GLM-4.6 en MLX | 357B totales / 32B activos | 200K | 4 bits uniforme | MIT | No disponible en la informacion proporcionada |

La diferencia principal frente al checkpoint base es el tamano (202,36 GB frente al bfloat16 completo) y la perdida de la cabeza MTP; frente a cuantizaciones uniformes de 4 bits, oQ4e preserva mayor precision en capas sensibles. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente en ingles y chino, el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo LLM de gran escala, puede generar contenido incorrecto con aparente confianza.
- Limitaciones de contexto o idioma: solo ingles y chino declarados; contexto de 200K pero con requisitos de memoria elevados para aprovecharlo.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero conviene verificar la licencia del modelo base zai-org/GLM-4.6.
- Sin MTP: la decodificacion especulativa nativa no esta disponible en esta build, lo que limita el throughput.
- Hardware muy especifico: requiere Mac con Apple Silicon de 256 GB; no es desplegable en GPUs NVIDIA ni en equipos consumer convencionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; build personal sin validacion comunitaria publicada.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Jorlen/GLM-4.6-oQ4e
- Modelo base: https://huggingface.co/zai-org/GLM-4.6
- Repositorio oMLX: https://github.com/jundot/omlx
