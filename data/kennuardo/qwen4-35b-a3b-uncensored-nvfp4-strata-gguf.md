# kennuardo/Qwen4-35B-A3B-Uncensored-NVFP4-Strata-GGUF

## Resumen

Este repositorio contiene una conversión a GGUF de Qwen4-35B-A3B con las direcciones de rechazo eliminadas (modelo "abliterated") y cuantización NVFP4, empaquetada para el motor de inferencia Strata. El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de Qwen con 35.000 millones de parámetros totales y 3.000 millones activos por token; sobre él, OpenUncensored aplica una edición de rango 2 (`W' = W − 1.5·B·Bᵀ·W`) sobre 78 tensores para suprimir los comportamientos de rechazo. La relevancia de esta build concreta es técnica: la cuantización a 4 bits degrada esa edición (conserva solo ~0,5x de la componente de rechazo), por lo que el autor recalibra la fuerza de la edición por capa (1,75–1,80 en lugar de 1,5) sobre los 26 tensores de expertos enrutados para recuperar el efecto original tras el redondeo.

Es una build no oficial, realizada por aficionados y sin afiliación con Qwen, OpenUncensored, RadixArk, NVIDIA ni el equipo de Strata. Incluye además una capa de borrador MTP (multi-token prediction) para decodificación especulativa, un proyector de visión en BF16 y una tabla PLE de n-gramas, lo que permite ejecutar el modelo completo (texto + visión) desde terminal con el motor Strata en Linux y GPU NVIDIA. El repositorio ocupa 35,9 GB y acumula 17.362 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura GGUF `qwen4exp`, 40 bloques) |
| Parametros totales | 20.480.395.008 (metadatos del Hub); el nombre indica 35B-A3B |
| Parametros activos | 3B (según el nombre del modelo; no disponible en metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (pesos densos), BF16 (proyector de visión), IQ4_NL (tabla PLE) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (más JSON, tokenizer y perfil de expertos binario) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con 40 bloques y 256 expertos enrutados por capa. Sobre los pesos originales, OpenUncensored aplica una edición de rango 2 que modifica 78 tensores (los escritores residuales de las capas 8 a 33): 52 tensores densos y 26 tensores de expertos enrutados (`experts.down_proj`). Esta build parte de la conversión sin pérdida de RadixArk/Qwen4-35B-A3B-NVFP4, conserva los tensores densos editados en BF16/Q8_0 y vuelve a redondear los tensores de expertos editados a NVFP4 usando las escalas de bloque originales de RadixArk, con una fuerza calibrada por capa (1,75–1,80) para que la componente de rechazo quede en 0,49–0,51x tras el redondeo a 4 bits (sin calibración quedaría en ~0,75x). El archivo `edit-calibration.json` documenta los valores por capa.

La build incluye una capa de borrador MTP (`mtp/Qwen4-35B-A3B-MTP-Q8_0.gguf`, 0,96 GB) para decodificación especulativa, actualizada el 2026-12-07 con los pesos MTP reeditados por Qwen. En una RTX 5070 Ti, el autor reporta un aumento de decodificación de 212–216 a ~221 tok/s (+2,5–4,5 %) con la nueva cabeza, aunque la tasa de borradores aceptados baja del ~76 % al ~71 %. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 35B totales / 3B activos.
- Decodificación especulativa mediante capa MTP incluida en el repositorio.
- Capacidades de visión: incluye proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` (0,9 GB) para entrada de imágenes.
- Tabla PLE de n-gramas (IQ4_NL, 11,5 GB) para el motor Strata.
- Comportamiento sin rechazos: responde a peticiones que el modelo original declina, incluidas potencialmente dañinas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la edición de rango 2 y su interacción con la cuantización NVFP4 afectan al comportamiento de rechazo, con datos de calibración por capa (`edit-calibration.json`) para reproducir el análisis.
- Evaluación de cuantización en MoE: sirve para medir cómo el redondeo a 4 bits degrada ediciones de pesos de baja magnitud y cómo la recalibración de escalas de bloque recupera el efecto, un caso de estudio para pipelines de cuantización.
- Inferencia local de alto rendimiento en GPU de consumo: con 3B activos y decodificación especulativa MTP, el modelo alcanza ~221 tok/s en una RTX 5070 Ti, adecuado para prototipado interactivo en estación de trabajo.
- Procesamiento de documentos con imágenes: el proyector de visión BF16 permite pasar capturas, diagramas o páginas escaneadas junto con texto en un flujo de extracción o resumen.
- Generación de contenido sin restricciones de filtro: para casos donde el equipo necesita un modelo que no aplique rechazos automáticos (por ejemplo, investigación creativa o análisis de contenido sensible), bajo responsabilidad del operador.
- Benchmarking de motores de inferencia: la build está pensada para el motor Strata (versiones 0.2.27/0.2.28) y permite comparar rendimiento de NVFP4 + MTP frente a otras configuraciones de cuantización.
- Estudio de decodificación especulativa: la capa MTP con tasas de aceptación documentadas (~71 %) permite analizar el compromiso entre velocidad y tasa de aceptación de borradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta únicamente mediciones de decodificación en su propia máquina (RTX 5070 Ti): 212–216 tok/s con la cabeza MTP anterior y ~221 tok/s con la actualizada, sobre 1.844 respuestas evaluadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo GGUF principal ocupa 21,5 GB, la tabla PLE 11,5 GB, el proyector de visión 0,9 GB y la capa MTP 0,96 GB, con un total de descarga de ~35 GB y ~19 GB adicionales en disco para el paquete del motor.
- GPU recomendadas: no disponible; el autor ha probado en una RTX 5070 Ti (16 GB de VRAM) con el motor Strata en Linux.
- Compatibilidad con GPU de consumo: sí, según la prueba del autor en RTX 5070 Ti.
- Opciones de despliegue: motor Strata (versiones 0.2.27/0.2.28) desde terminal en Linux; no es compatible con la aplicación de escritorio de Strata (que solo carga archivos `.strata`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~221 tok/s de decodificación en RTX 5070 Ti con MTP; latencia no disponible.
- Plataformas: solo Linux probado; no probado en Windows ni macOS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (kennuardo/Qwen4-35B-A3B-Uncensored-NVFP4-Strata-GGUF) | 20,48B (metadatos) / 35B-A3B (nombre) | no disponible | NVFP4 + Q8_0 + BF16 | apache-2.0 | Build no oficial para Strata, con edición de rechazo recalibrada |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B-A3B | no disponible | BF16 (base) | no disponible | Modelo editado en BF16; su card advierte que cuantizar expertos a 4 bits debilita la edición |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B-A3B | no disponible | NVFP4 | no disponible | Conversión NVFP4 sin edición de rechazo; fuente de las escalas de bloque |
| Qwen/Qwen4-35B-A3B | 35B-A3B | no disponible | BF16 (original) | no disponible | Modelo original con alineación de seguridad intacta |

## Limitaciones y advertencias

- El modelo tiene los rechazos eliminados: responderá a peticiones que el original declina, incluidas potencialmente dañinas. No debe colocarse frente a usuarios que esperen un asistente con alineación de seguridad.
- Build no oficial y de aficionados: sin afiliación con Qwen, OpenUncensored, RadixArk, NVIDIA ni el equipo de Strata, y sin soporte.
- Solo funciona desde terminal con el motor Strata en Linux; no es compatible con la aplicación de escritorio de Strata ni está probado en Windows o macOS.
- La cuantización NVFP4 degrada la edición de rechazo; la recalibración la recupera solo parcialmente (0,49–0,51x de la componente original frente a 0,50x del modelo BF16).
- Riesgo de alucinación: no disponible en la información proporcionada, pero es un riesgo general de los modelos de lenguaje.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: apache-2.0, pero el autor declara que el modelo se ofrece solo para fines de investigación y educativos y declina responsabilidad por su uso.
- Idiomas y longitud de contexto: no disponibles, lo que impide evaluar su idoneidad multilingüe o para contextos largos.
- La build, los tests y la model card fueron generados por agentes de IA (Claude Opus 5.5 y Claude Fable 5.2) en una estación de trabajo doméstica, lo que añade un caveat de fiabilidad de la documentación.
- El repositorio solo contiene pesos, JSON y texto; no incluye código.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kennuardo/Qwen4-35B-A3B-Uncensored-NVFP4-Strata-GGUF
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Conversión NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build no censurada del mismo autor en Strata: https://huggingface.co/kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF
- Tabla PLE de referencia: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
