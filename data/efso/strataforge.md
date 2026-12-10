# Efso/StrataForge

## Resumen

StrataForge es un conjunto de artefactos de decodificación especulativa (dos modelos drafter y una lista de vocabulario de borrador) publicado por el usuario Efso para el motor de inferencia StrataForge, un fork del proyecto Strata de Niko1221. No se trata de un modelo generativo autónomo, sino de componentes auxiliares que aceleran la inferencia de modelos Qwen concretos prediciendo los siguientes tokens candidatos, que el modelo principal verifica después. Los drafters están afinados específicamente para sesiones de programación agéntica (llamadas a herramientas, código, rutas de ficheros, salida de terminal).

El repositorio contiene dos paquetes en formato propietario de Strata (matrices Q4_0 con tablas selectoras Q4_0), no en GGUF ni safetensors, por lo que solo son legibles por los motores Strata y StrataForge. El primer drafter sirve a Qwen3.8 Flash-Next y su variante Coder; el segundo sirve a Qwen4-35B-A3B. Ambos comparten la lista de vocabulario de borrador de 114.697 tokens.

La relevancia actual es práctica: la decodificación especulativa es una de las técnicas más eficaces para aumentar el throughput en inferencia local, y estos drafters están afinados sobre tráfico real de agentes de código, lo que mejora la tasa de acierto de las conjeturas frente a los drafters estándar. El tamaño total del repo es de 0,6 GB y la licencia es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash2 (drafter de decodificación especulativa sobre modelos Qwen) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo principal) |
| Tipos de cuantización | Q4_0 con tablas selectoras Q4_0 (formato propio de Strata) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pack` propietario de Strata (no GGUF ni safetensors) |

## Arquitectura y entrenamiento

Los drafters DFlash2 son modelos auxiliares que proponen los siguientes tokens en un esquema de decodificación especulativa: el modelo principal valida cada propuesta y conserva solo las que habría generado él mismo, de modo que el drafter afecta a la velocidad pero no al contenido de la salida. Los paquetes publicados contienen matrices cuantizadas Q4_0 con tablas selectoras Q4_0, generadas con la herramienta `dflash2_pack.py --q4_0-selector` del ecosistema Strata, y leen el estado oculto del modelo principal en lugar de sus pesos, por lo que funcionan con otras cuantizaciones del mismo modelo.

El drafter de Flash-Next (`forge1-a1`) se afinó a partir de los pesos float estándar de `incoai/Qwen3.8-Flash-Next-DFlash2` (revisión `a22a1744e85c17364dcc54a6a420af7135d4c7f6`) sobre 62 sesiones de Forge del autor entre el 3 y el 6 de diciembre de 2026, de las cuales 54 se usaron para entrenamiento. El drafter de Qwen4 (`forge1-a2`) parte de `RadixArk/Qwen4-35B-A3B-Dflash2` (revisión `e2d573467f835d61d460885e34eb2b0fdd52f187`) y se entrenó sobre 102 sesiones del 2 al 8 de diciembre de 2026 (92 para entrenamiento, 10 reservadas), con 6.000 pasos y una tasa de aprendizaje de 2e-5. La lista de vocabulario de borrador parte de la lista estándar de Strata (106.299 tokens) y añade 8.398 tokens frecuentes en sesiones de programación agéntica, hasta 114.697 en total, en formato int32.

## Capacidades

- Predicción de tokens candidatos para decodificación especulativa sobre Qwen3.8 Flash-Next, Qwen3.8 Flash-Next Coder y Qwen4-35B-A3B.
- Afinado específico para tráfico de programación agéntica: llamadas a herramientas, generación de código, rutas de ficheros y salida de terminal.
- Lista de vocabulario de borrador ampliada con 8.398 tokens propios de sesiones de agentes de código.
- Compatibilidad con el motor StrataForge y con Strata (fork del que deriva).
- Soporte de ejecución por lotes (por ejemplo, dos conversaciones simultáneas con `--batch 2 --batch-groups 2`).
- Ajuste de parámetros de especulación en tiempo de ejecución: `--spec` (número de tokens propuestos), `--draft-conf` (umbral de confianza) y `--draft-tap` (punto de lectura del estado oculto).
- No genera texto de forma autónoma ni incorpora capacidades de visión, audio o tool calling por sí mismo; esas capacidades pertenecen al modelo principal.

## Casos de uso

- Aceleración de asistentes de código en local: el drafter de Qwen4-35B-A3B eleva el throughput de 193,5 a 207,9 tok/s en una RTX 5060 Ti con carga de agente reproducida, lo que reduce la latencia percibida en tareas de edición y refactorización.
- Despliegue en hardware de gama media: las configuraciones documentadas funcionan con una RTX 3060 de 12 GB (Flash-Next Coder en IQ1_M y Qwen4-35B-A3B en IQ2_S), lo que permite servir modelos grandes cuantizados con aceleración especulativa en una sola GPU de consumo.
- Servicio de dos conversaciones concurrentes: con dos RTX 5060 Ti de 16 GB y `--batch 2 --batch-groups 2` se atienden dos chats simultáneos sobre Qwen3.8 Flash-Next con una mejora del 10,6 % al 11,3 % frente a MTP.
- Pipelines de agentes de código con llamadas a herramientas: al estar afinado sobre sesiones con tool calls y salida de terminal, el drafter acierta más en esos patrones y acelera bucles de agente multi-paso.
- Integración en el motor StrataForge para equipos que ya usan Strata: los paquetes se cargan con `--draft dflash2 --draft-model <ruta>.pack --draft-fallback none` y la lista con `--mtp-draft-vocab`, sin cambiar el resto del stack.
- Evaluación comparativa de técnicas de especulación: el repositorio incluye metodología y cifras frente a MTP y frente a los drafters estándar, útil para decidir qué mecanismo de aceleración adoptar en producción.
- Sustitución de drafters genéricos en flujos de programación: la mejora del 7,5 % en Qwen4-35B-A3B (con acierto de conjeturas del 76,0 % frente al 69,1 %) se midió sobre 48 peticiones no vistas en entrenamiento, un escenario representativo de tráfico real.

## Benchmarks y rendimiento

| Comparación | Resultado | Condiciones |
|---|---|---|
| Flash-Next, este DF2 frente a MTP (dos chats y un chat) | +10,6 % a +11,3 % | Una ejecución de 15 minutos por variante, 2x RTX 5060 Ti; diferencias bajo ~5 % no concluyentes |
| Flash-Next, este DF2 frente a DF2 estándar | +3,2 % (dos chats) a +9,3 % (un chat) | Dos variables cambian (drafter y lista de palabras); +3,2 % dentro del ruido |
| Flash-Next Coder IQ1_M, este DF2 frente a MTP | +13,1 % | Una ejecución en RTX 5060 Ti |
| Qwen4-35B-A3B, este drafter frente al estándar | +7,5 % (193,5 → 207,9 tok/s; acierto 69,1 % → 76,0 %) | 3 ejecuciones por variante, misma lista de palabras, RTX 5060 Ti, respuestas limitadas a 512 tokens, 48 peticiones no vistas en entrenamiento |
| Qwen4-35B-A3B, este DF2 frente a MTP | Aproximadamente igual (-2,3 %) | Bench de refactorización, RTX 5060 Ti; la ejecución MTP entró en bucle y sus repeticiones se excluyeron (contándolas, -6,3 %) |

Todas las mediciones se realizaron con el motor 0.1.77 (commit `576216004`) y la lista de palabras `forge-v1` sin limpiar. La lista publicada elimina 376 tokens procedentes solo de nombres de fichero y ficheros de instrucciones del autor; una comprobación offline sobre 1,9 millones de tokens de las transcripciones del bench encontró 11 tokens afectados (0,0006 %), por lo que la diferencia se considera dentro del ruido. El throughput se expresa en tokens de decodificación por segundo bajo una carga de agente de Forge reproducida.

## Requisitos de hardware

- VRAM estimada para el drafter: los paquetes ocupan 339,7 MB (Flash-Next) y 222,7 MB (Qwen4), más la lista de vocabulario de 458,8 KB; el grueso de la VRAM lo consume el modelo principal.
- GPU documentadas en las configuraciones del autor: 2x RTX 5060 Ti de 16 GB para dos chats con Qwen3.8 Flash-Next; una RTX 3060 de 12 GB para Flash-Next Coder en IQ1_M y para Qwen4-35B-A3B en IQ2_S.
- Cabe en GPU de consumo: sí, con las cuantizaciones indicadas del modelo principal (UD-IQ2_XS, IQ1_M, IQ2_S).
- Opciones de despliegue: exclusivamente los motores Strata y StrataForge. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.pack` es propietario.
- La variante Qwen4 requiere compilar el motor con `-DSTRATA_GEOMETRY=q4_lite` y configurar `"drafting": "manual"` en el perfil para que el lanzador respete los flags.
- Latencia y throughput: hasta 207,9 tok/s en Qwen4-35B-A3B sobre RTX 5060 Ti con carga de agente; las cifras relativas frente a MTP y drafters estándar se detallan en la sección de benchmarks.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Aceleración frente a MTP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StrataForge (este repo) | Drafter DFlash2 afinado para código agéntico | `.pack` (Strata) | +10,6 % a +13,1 % en Flash-Next; ~nivel en Qwen4 | Apache-2.0 | Hugging Face, solo motores Strata |
| Drafter DFlash2 estándar (`incoai/Qwen3.8-Flash-Next-DFlash2`, `RadixArk/Qwen4-35B-A3B-Dflash2`) | Drafter DFlash2 genérico | Pesos float del ecosistema original | Referencia base; este repo lo supera en +3,2 % a +9,3 % (Flash-Next) y +7,5 % (Qwen4) | no disponible | Hugging Face |
| MTP (multi-token prediction) del modelo principal | Mecanismo integrado en el modelo | Parte de los pesos del modelo principal | Referencia; este repo lo supera en Flash-Next y queda a la par en Qwen4 | La del modelo principal | Integrado en los GGUF de Qwen |

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse de forma autónoma ni sustituye al modelo principal; solo acelera su decodificación.
- Formato propietario `.pack`: únicamente lo leen Strata y StrataForge. No hay conversión documentada a GGUF ni safetensors.
- Las cifras de rendimiento proceden de una sola máquina y, en varios casos, de una única ejecución por variante; el propio autor advierte que las diferencias inferiores al 5 % no son concluyentes.
- El entrenamiento se hizo sobre sesiones personales del autor (62 y 102 sesiones), lo que puede introducir sesgo hacia sus convenciones de código, rutas y flujos de trabajo.
- La lista de vocabulario publicada se limpió de 376 tokens provenientes de ficheros del autor; el impacto medido es del 0,0006 %, pero conviene validar el comportamiento en dominios distintos de la programación agéntica.
- En Qwen4-35B-A3B frente a MTP el resultado es aproximadamente neutro (-2,3 %) y la ejecución MTP entró en bucle, lo que indica variabilidad en la comparación.
- La licencia Apache-2.0 cubre los artefactos publicados, pero el uso comercial requiere verificar también las licencias de los modelos base (`incoai/Qwen3.8-Flash-Next-DFlash2` y `RadixArk/Qwen4-35B-A3B-Dflash2`), no disponibles en la información proporcionada.
- Sin datos publicados sobre sesgos, idiomas soportados ni tasas de alucinación; al no generar texto propio, estos riesgos dependen del modelo principal.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Efso/StrataForge
- Motor StrataForge: https://github.com/Efs-O/StrataForge
- Motor Strata original (Niko1221): https://github.com/Niko1221/Strata
- Herramienta Forge: https://github.com/Efs-O/Forge
- Modelo base del drafter Flash-Next: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Modelo base del drafter Qwen4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- GGUF de Qwen3.8 Flash-Next: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- GGUF de Qwen3.8 Flash-Next Coder: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- GGUF de Qwen4-35B-A3B: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
