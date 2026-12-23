# flukethoughts/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt-RadixArk

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-Basalt-RadixArk es un paquete de inferencia en formato Basalt derivado de `Vladimirs6377383/Qwen4-35B-A3B-Uncensored-NVFP4`, que a su vez es la compilación NVFP4 de RadixArk del modelo Qwen4-35B-A3B con la edición de desinhibición ("uncensoring") de OpenUncensored. El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, empaquetado en precisión NVFP4 para ejecución en hardware Blackwell (DGX Spark, GB10, RTX PRO 6000).

El autor, flukethoughts, convierte el checkpoint a un archivo de modelo Basalt mediante el conversor propio de esa librería y le adjunta el drafter DFlash2 de RadixArk para decodificación especulativa. El interés práctico es que permite ejecutar un MoE de 35B con contexto de 1 millón de tokens en una única DGX Spark a unos 100 tok/s por petición, y a unos 420 tok/s en una RTX PRO 6000 alquilada. Es un artefacto experimental compartido "tal cual" (as-is), con métricas de calidad y de comportamiento medidas por el autor, no un lanzamiento oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), derivado de Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.000.000 de tokens (1M), funcional según el autor |
| Tipos de cuantizacion | NVFP4 (formato de pesos de precisión de 4 bits para Blackwell) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Archivo de modelo Basalt (librería `basalt`), con drafter DFlash2 adjunto y capa MTP opcional |
| Tamano del repositorio | 44,5 GB |
| Libreria | basalt |
| Modelo base | Vladimirs6377383/Qwen4-35B-A3B-Uncensored-NVFP4 (commit 774aa9d3) |
| Descargas / likes | 212 descargas, 0 likes |
| Fecha de creacion | 2026-12-19 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, característico de la familia Qwen4-A3B. La edición OpenUncensored aplica una modificación de desinhibición ("abliterated") sobre los pesos, y RadixArk produce la cuantización NVFP4. Sobre ese checkpoint, flukethoughts realiza una conversión de formato al archivo Basalt mediante el conversor de la librería y adjunta el drafter DFlash2 de RadixArk para decodificación especulativa; también se incluye una capa MTP (multi-token prediction) que, según el autor, funciona en Basalt v0.10.0 con `--drafter mtp`, aunque DFlash2 sigue siendo el drafter por defecto por ser más rápido en código.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original; la información proporcionada no los incluye. La innovación técnica destacable del paquete es la combinación de cuantización NVFP4 (4 bits nativo para GPUs Blackwell) con decodificación especulativa DFlash2, que permite alcanzar velocidades de 100 tok/s en DGX Spark y 420 tok/s en RTX PRO 6000 con una sola petición concurrente. El autor reporta una divergencia KL (KLD) de 0,132 frente a Qwen4 BF16 de referencia; el paquete NVFP4 original de Qwen4 tiene 0,071, por lo que aproximadamente 0,06 de la divergencia se atribuye a la edición de desinhibición.

## Capacidades

- Generación de texto y razonamiento en modo con y sin "thinking" (etiquetas think), con presets de muestreo específicos para cada modo.
- Generación de código: el autor midió 63 ejecuciones de módulos Python largos, con tasas de finalización limpia que mejoran con ajustes de sesgo de logit (ver benchmarks).
- Soporte de tool calling / function calling: 42/42 llamadas correctas con thinking off y 41/42 con thinking on en las pruebas del autor.
- Capacidades de agente y razonamiento multi-paso: probado con un "loop stress" de 12/12 estricto y con seguimiento de llamadas a herramientas.
- Contexto largo de hasta 1 millón de tokens, funcional según el autor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento ("thinking") activable y desactivable; el autor recomienda el preset no-thinking de Qwen para peticiones de código fuente sin bloque de código.
- Vision y audio: no disponibles en la información proporcionada.

## Casos de uso

- Generación de código en pipelines automatizados: el modelo puede escribir módulos Python completos y, con el sesgo de fin de turno +3 y el preset no-thinking de Qwen, alcanza un 93% de respuestas limpias en peticiones de código fuente sin bloque de código, lo que lo hace adecuado para pipelines que escriben la respuesta directamente a un archivo.
- Asistentes de programación con tool calling: las 42/42 llamadas a herramientas correctas en las pruebas del autor lo hacen viable para integraciones en editores y agentes de código que invocan funciones externas.
- Despliegue en hardware de borde o escritorio con DGX Spark: a unos 100 tok/s por petición y con 1M de contexto, cubre casos de asistencia local sin depender de la nube.
- Inferencia de alta velocidad en GPU profesional: en RTX PRO 6000 alcanza unos 420 tok/s por petición, adecuado para servicios interactivos de baja latencia.
- Procesamiento de documentos largos: la ventana de 1M de tokens permite analizar repositorios completos, contratos extensos o libros técnicos en una sola pasada sin troceado.
- Agentes multi-paso con contexto persistente: el soporte de razonamiento multi-paso y tool calling permite construir agentes que encadenan llamadas a herramientas manteniendo el estado en la ventana de contexto.
- Evaluación de modelos sin censura para investigación: la edición OpenUncensored permite estudiar el comportamiento de modelos desinhibidos en tareas de red teaming o análisis de sesgos, con las advertencias de uso responsable correspondientes.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| KLD vs Qwen4 BF16 | 0,132 | Paquete NVFP4 original: 0,071; ~0,06 atribuible a la edición de desinhibición |
| Velocidad en DGX Spark | ~100 tok/s | Una petición concurrente |
| Velocidad en RTX PRO 6000 | ~420 tok/s | Una petición concurrente; 451 vs 438 tok/s con y sin sesgo +3 |
| Código fuente sin bloque, thinking off, defaults | 33/63 limpio (dos conjuntos de semillas) | 22 bucles |
| Código fuente sin bloque, sesgo +3 | 49/63 y 50/63 (99/126, p = 0,00002) | 7 y 11 bucles |
| Código fuente sin bloque, preset Qwen + sesgo +3 | 60/63 y 57/63 (117/126, p = 0,002 frente al sesgo solo) | 3 y 4 bucles |
| Tool calls con sesgo +3 | 42/42 (thinking off), 41/42 (thinking on) | Igual que sin sesgo |
| Long-output gate con sesgo +3 | 8/8 estricto | — |
| Loop stress con sesgo +3 | 12/12 estricto | — |
| Proxy loopcut | 94% limpio con defaults, 97% con preset Qwen | Corta la generación tras el primer módulo completo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son mediciones propias del autor sobre comportamiento y velocidad, no evaluaciones de capacidad general.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 44,5 GB en NVFP4, por lo que se requiere aproximadamente 45-50 GB de VRAM para cargar los pesos completos, más overhead de contexto (el contexto de 1M de tokens añade memoria KV adicional).
- GPU recomendadas: DGX Spark (GB10) para ~100 tok/s por petición; RTX PRO 6000 para ~420 tok/s por petición. El formato NVFP4 requiere GPUs Blackwell con soporte nativo de FP4.
- GPU de consumo: no disponible en la información proporcionada; NVFP4 no es un formato soportado por GPUs consumer convencionales como RTX 4090 (Ada Lovelace).
- Opciones de despliegue: servidor Basalt v0.10.0 con drafter DFlash2 por defecto o `--drafter mtp` para la capa MTP; el proxy `tools/loopcut/` del repositorio para cortar bucles en peticiones de código fuente.
- Latencia y throughput: ~100 tok/s en DGX Spark y ~420-451 tok/s en RTX PRO 6000 con una petición concurrente; no se reportan datos de concurrencia múltiple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4-Basalt-RadixArk | 35B totales / 3B activos | 1M | apache-2.0 | Hugging Face (212 descargas) | Paquete Basalt con DFlash2; KLD 0,132 vs BF16 |
| Vladimirs6377383/Qwen4-35B-A3B-Uncensored-NVFP4 | 35B / 3B | no disponible | apache-2.0 | Hugging Face | Checkpoint base NVFP4 del que deriva este paquete |
| Le-Labs/Qwen4-35B-A3B-Uncensored-NVFP4 | 35B / 3B | no disponible | no disponible | Hugging Face | Edición de desinhibición distinta; el autor aclara que no es la fuente de este archivo |
| Qwen4-35B-A3B NVFP4 (stock) | 35B / 3B | no disponible | no disponible | Hugging Face | KLD 0,071 vs BF16; sin edición de desinhibición |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La edición de desinhibición ("uncensored"/"abliterated") elimina o reduce las salvaguardas del modelo original; su uso en producción requiere políticas de moderación externas y evaluación de riesgos.
- Riesgo de alucinación no cuantificado en la información disponible; el autor no reporta evaluaciones de factualidad.
- Problema conocido: en peticiones de código fuente largo sin bloque de código y con thinking off, el modelo tiende a reiniciar el módulo tras terminarlo (33/63 limpio con ajustes por defecto). Se mitiga con sesgo de fin de turno +3, el preset no-thinking de Qwen o el proxy loopcut.
- El sesgo de fin de turno +3 puede truncar respuestas de prosa larga: en 18 respuestas de prosa, una receta terminó a mitad de palabra (384 palabras en lugar de 1.027) y una historia 130 palabras antes.
- El paquete está compartido "tal cual" (as-is) y el autor indica explícitamente que todo lo no medido está en la sección "Not tested" de la model card.
- El formato NVFP4 limita el despliegue a GPUs Blackwell; no es portable a GPUs consumer convencionales.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento multilingüe.
- Licencia apache-2.0 en el paquete, pero el modelo base y la edición de desinhibición pueden tener condiciones adicionales no detalladas en la información proporcionada.
- El repositorio tiene 0 likes y 212 descargas, con lo que la validación comunitaria es muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flukethoughts/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt-RadixArk
- Modelo base: https://huggingface.co/Vladimirs6377383/Qwen4-35B-A3B-Uncensored-NVFP4
- Edición OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Librería Basalt: https://github.com/jesdga95/basalt
