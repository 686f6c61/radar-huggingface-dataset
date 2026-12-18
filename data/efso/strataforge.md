# Efso/StrataForge

## Resumen
StrataForge es un conjunto de dos modelos borrador (draft models) para decodificación especulativa en el formato DFlash2, desarrollados por el usuario Efso y publicados bajo licencia Apache-2.0. No son modelos generativos completos: su función es proponer los siguientes tokens en una decodificación especulativa, que el modelo principal verifica y acepta solo si coinciden con lo que él mismo habría generado. Por tanto, afectan a la velocidad de inferencia, no al contenido de las respuestas.

Los borradores están afinados específicamente para el motor StrataForge (un fork de Strata) y para el framework Forge, y se entrenaron sobre sesiones de programación agéntica, de modo que aciertan con más frecuencia en tareas de código, llamadas a herramientas, rutas de ficheros y salida de terminal. Se distribuyen como ficheros `.pack` en formato de runtime propio de Strata (matrices Q4_0 con tablas selectoras Q4_0), no como GGUF ni safetensors, y solo son legibles por Strata/StrataForge. El repositorio ocupa 0,8 GB e incluye además una lista de vocabulario de borrador compartida por ambos modelos.

La relevancia actual radica en que la decodificación especulativa es una de las técnicas más extendidas para acelerar la inferencia de modelos grandes en hardware de consumo; estos borradores están optimizados para modelos Qwen de la familia Flash-Next y Qwen4-35B-A3B en cuantizaciones agresivas (IQ1_M, IQ2_S) sobre GPUs de 12-16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador DFlash2 para decodificación especulativa (no disponible el detalle interno de capas) |
| Parametros totales | No disponible (el fichero mayor pesa 339.694.592 bytes en Q4_0) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo principal) |
| Tipos de cuantizacion | Q4_0 con tablas selectoras Q4_0 (`--q4_0-selector`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pack` (formato de runtime de Strata/StrataForge; no es GGUF ni safetensors) |

## Arquitectura y entrenamiento
Los dos borradores son modelos DFlash2 de decodificación especulativa, afinados a partir de pesos en precisión flotante de modelos borrador existentes: el borrador para Flash-Next (`forge1-a1`) parte de `incoai/Qwen3.8-Flash-Next-DFlash2` (revisión `a22a1744e85c17364dcc54a6a420af7135d4c7f6`) y el borrador para Qwen4-35B-A3B (`forge1-a2`) parte de `RadixArk/Qwen4-35B-A3B-Dflash2`. El entrenamiento del borrador de Flash-Next se realizó sobre 62 sesiones de Forge del autor (54 usadas para entrenamiento) entre el 3 y el 6 de diciembre de 2026. No se dispone de más detalle sobre el dataset del segundo borrador ni sobre el número de tokens de entrenamiento.

Como innovación técnica destacable, los borradores leen el estado oculto (hidden state) del modelo principal, no sus pesos, por lo que funcionan con otras cuantizaciones del mismo modelo principal distintas de las probadas. El repositorio incluye una lista de vocabulario de borrador (`draft_vocab.forge-v1-clean.bin`, 114.697 tokens en int32) que amplía la lista estándar de Strata (106.299 tokens) con 8.398 tokens frecuentes en sesiones de programación agéntica; es compartida por ambos modelos porque comparten tokenizador. El borrador de Qwen4 requiere que el motor se compile con `-DSTRATA_GEOMETRY=q4_lite` y usa `--draft-tap block-input`.

## Capacidades
- Predicción de tokens siguientes para decodificación especulativa en el motor StrataForge/Strata.
- Aceleración de la inferencia del modelo principal sin alterar el contenido generado (el modelo principal verifica cada propuesta).
- Mayor tasa de acierto en tareas de programación agéntica: llamadas a herramientas, código, rutas de ficheros y salida de terminal.
- Compatibilidad con dos modelos principales: Qwen3.8 Flash-Next (y su variante Coder) y Qwen4-35B-A3B.
- Soporte de listas de vocabulario de borrador personalizadas mediante `--mtp-draft-vocab`.
- No es un modelo generativo autónomo: no tiene capacidades de razonamiento, visión, tool calling ni multilingüismo propias.

## Casos de uso
- Aceleración de inferencia en local con GPUs de consumo: el borrador de Flash-Next permite ejecutar dos chats simultáneos en 2x RTX 5060 Ti 16 GB con `--spec 5 --draft-conf 0.5 --batch 2 --batch-groups 2`, mejorando el throughput de decodificación entre un 10,6 % y un 11,3 % frente a MTP.
- Programación asistida en una sola GPU de 12 GB: con Flash-Next Coder en IQ1_M sobre una RTX 3060 12 GB, el borrador ofrece una mejora del 13,1 % frente a MTP en un run medido.
- Despliegue de Qwen4-35B-A3B en IQ2_S en una RTX 3060 12 GB: el borrador específico (`forge1-a2`) mejora el throughput de 193,5 a 207,9 tok/s y la tasa de aciertos del 69,1 % al 76,0 % frente al borrador estándar.
- Pipelines de agentes de código con Forge: al estar afinados sobre sesiones de Forge, reducen el coste de decodificación en flujos con muchas llamadas a herramientas y salida de terminal.
- Servidores de inferencia con batching: el soporte de `--batch 2 --batch-groups 2` permite atender varias conversaciones concurrentes manteniendo la ganancia de velocidad.
- Evaluación de motores de decodificación especulativa: los ficheros `.pack` y la lista de vocabulario sirven como referencia reproducible para comparar DFlash2 frente a MTP o borradores estándar en el mismo motor.

## Benchmarks y rendimiento
Mediciones realizadas con el motor 0.1.77 (commit `576216004`) en el equipo del autor, con la lista de vocabulario `forge-v1` sin limpiar. El throughput se mide en tokens de decodificación por segundo bajo una carga de agente de Forge reproducida.

| Comparativa | Resultado | Notas |
|---|---|---|
| Flash-Next, este DF2 frente a MTP (dos chats y un chat) | +10,6 % a +11,3 % | Un run de 15 minutos por brazo, 2x RTX 5060 Ti; diferencias inferiores al ~5 % no son concluyentes |
| Flash-Next, este DF2 frente a DF2 estándar | +3,2 % (dos chats) a +9,3 % (un chat) | Dos variables cambian (borrador y lista de vocabulario); el +3,2 % está dentro del ruido |
| Flash-Next Coder IQ1_M, este DF2 frente a MTP | +13,1 % | Un run en RTX 5060 Ti (el uso diario es en RTX 3060) |
| Qwen4-35B-A3B, este borrador frente al estándar | +7,5 % (193,5 → 207,9 tok/s; aciertos 69,1 % → 76,0 %) | 3 runs por lado, misma lista de vocabulario, RTX 5060 Ti, respuestas limitadas a 512 tokens, 48 peticiones no vistas en entrenamiento |
| Qwen4-35B-A3B, este DF2 frente a MTP | Aproximadamente igual (-2,3 %) | Bench de refactorización en RTX 5060 Ti; el run MTP entró en bucle y sus repeticiones se excluyeron (contándolas, -6,3 %) |

## Requisitos de hardware
- VRAM estimada para el borrador: el fichero mayor pesa 339.694.592 bytes (~324 MiB) y el menor 222.655.488 bytes (~212 MiB); el consumo efectivo de VRAM no está documentado.
- GPU recomendadas según las pruebas del autor: RTX 5060 Ti 16 GB (configuración de dos chats con Flash-Next) y RTX 3060 12 GB (configuración de un chat con Flash-Next Coder y con Qwen4-35B-A3B).
- Cabe en GPU de consumo de 12 GB junto con el modelo principal en cuantizaciones IQ1_M o IQ2_S.
- Opciones de despliegue: exclusivamente el motor StrataForge/Strata (no compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.pack` solo lo lee Strata). El borrador de Qwen4 exige compilar con `-DSTRATA_GEOMETRY=q4_lite`.
- Latencia y throughput: 207,9 tok/s con Qwen4-35B-A3B IQ2_S en RTX 5060 Ti; el resto de cifras están expresadas como mejoras porcentuales sobre MTP o borradores estándar.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StrataForge DFlash2 (este) | Borrador especulativo DFlash2 | Depende del modelo principal | +7,5 % a +13,1 % frente a borradores estándar/MTP en las pruebas del autor | Apache-2.0 | Hugging Face, formato `.pack` |
| Borrador DFlash2 estándar de RadixArk (`RadixArk/Qwen4-35B-A3B-Dflash2`) | Borrador especulativo DFlash2 | Depende del modelo principal | Base de comparación (-7,5 % frente a este en Qwen4) | No disponible | Hugging Face |
| Borrador DFlash2 estándar de incoai (`incoai/Qwen3.8-Flash-Next-DFlash2`) | Borrador especulativo DFlash2 | Depende del modelo principal | Base de comparación (-3,2 % a -9,3 % frente a este en Flash-Next) | No disponible | Hugging Face |
| MTP (multi-token prediction del modelo principal) | Mecanismo de predicción integrado | Depende del modelo principal | +10,6 % a +11,3 % a favor de este DF2 en Flash-Next; aproximadamente igual en Qwen4 | Depende del modelo principal | Integrado en el motor |

## Limitaciones y advertencias
- Solo funciona con el motor StrataForge/Strata: los ficheros `.pack` no son GGUF ni safetensors y no se pueden cargar en otros runners.
- Las ganancias medidas son modestas y con pocas repeticiones: el propio autor advierte que diferencias inferiores al ~5 % no son concluyentes y que varias comparativas se basan en un único run.
- El borrador de Qwen4 frente a MTP está aproximadamente al mismo nivel (-2,3 %), por lo que no aporta ventaja en ese escenario.
- El entrenamiento se hizo con sesiones del propio autor (62 sesiones, 54 de entrenamiento para Flash-Next); puede haber sesgo hacia sus patrones de código y nombres de ficheros, aunque la lista de vocabulario publicada elimina 376 tokens específicos del autor.
- La lista de vocabulario está en inglés y orientada a programación; el comportamiento en otros idiomas o dominios no está documentado.
- No hay datos publicados sobre sesgos, tasa de alucinación ni evaluación multilingüe del borrador (no genera contenido propio, pero su eficacia depende del dominio).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los datos de entrenamiento del borrador de Qwen4 están incompletos en la model card.
- Licencia Apache-2.0: uso comercial permitido, con obligación de conservar avisos de copyright y atribución (fichero `NOTICE` incluido).

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Efso/StrataForge
- Motor StrataForge: https://github.com/Efs-O/StrataForge
- Framework Forge: https://github.com/Efs-O/Forge
- Strata (proyecto original de Niko1221): https://github.com/Niko1221/Strata
- Modelo base del borrador de Flash-Next: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Modelo base del borrador de Qwen4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- GGUF de Qwen3.8 Flash-Next: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- GGUF de Qwen3.8 Flash-Next Coder: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- GGUF de Qwen4-35B-A3B: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
