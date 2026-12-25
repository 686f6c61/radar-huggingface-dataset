# bonsaiai/gemma-4-E2B-it

## Resumen

`bonsaiai/gemma-4-E2B-it` es un reempaquetado y cuantización de `google/gemma-4-E2B-it`, el modelo de lenguaje con instrucciones de Google perteneciente a la familia Gemma 4 (variante E2B), orientado a su ejecución en unidades de procesamiento neuronal (NPU) de equipos de consumo. Lo publica el usuario `bonsaiai` dentro del ecosistema homónimo, una librería de inferencia que gestiona la descarga y ejecución de pesos precompilados para NPU de AMD (XDNA2 en Ryzen AI), Apple Neural Engine, Qualcomm Hexagon y ggml sobre Hexagon.

El problema que resuelve es la ausencia de rutas de ejecución maduras para modelos grandes en NPU: en lugar de requerir una conversión previa por parte del usuario, el repositorio contiene exportaciones listas para cada arquitectura de NPU, con tablas de embeddings y tokenizador compartidos bajo el directorio `any`. El peso total del checkpoint original según los metadatos del Hub es de 4.647.450.147 parámetros, y el repositorio ocupa 25,3 GB por contener múltiples exportaciones redundantes para distintas plataformas.

Es relevante ahora porque demuestra una estrategia de distribución de modelos en NPU a escala de bit bajo (tablas de 6 y 8 bits) y porque Gemma 4 E2B, en su versión instruction-tuned, incorpora partes de visión y audio, aunque este repositorio solo convierte la rama de texto. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 E2B; detalles de arquitectura no disponibles) |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la nomenclatura de los ficheros Core AI sugiere ventanas de 8192 y 131072, sin confirmación en la model card) |
| Tipos de cuantizacion | Tablas de 6 bits (texto en NPU Apple/AMD); GGUF en 8 bits (ggml Hexagon); exportaciones Q4 en AMD XDNA2; formato LUT6 y LUT8 en Core AI |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (licencia de Gemma 4) |
| Formato de pesos | Exportaciones propietarias `bonsaiai` (`.amd-npu2-q4`, `.coreai`, paquetes QNN `qnn-v73`/`qnn-v81`, `ggml-hexagon`); no es safetensors estándar de transformers ni GGUF convencional salvo en la ruta `ggml-hexagon` |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: parte del checkpoint `google/gemma-4-E2B-it` en el commit `4adf15748de9e1a0097b6274cee9c15836c41c37` y lo transforma en exportaciones cuantizadas para NPU. En el directorio `any/tables.safetensors` se guardan las tablas de embeddings y el tokenizador (0,02 GB) que consumen todas las plataformas, de modo que ninguna máquina descarga el checkpoint completo. Sobre esa base se generan exportaciones específicas: `amd-xdna2/gemma-4-E2B-it.amd-npu2-q4` (IRON, 7,59 GB), varias variantes `coreai` con tablas LUT6/LUT8 y ventanas configuradas a 8192 y 131072 tokens, y paquetes `qnn-v73`/`qnn-v81` (6,08 GB) con contextos ya compilados por el driver del HTP correspondiente.

La rama de texto se convierte a tablas de 6 bits; las partes de visión y audio del modelo original están descargadas en el repositorio pero no convertidas. En Snapdragon, la ruta alternativa usa un GGUF en 8 bits sobre el backend Hexagon de ggml, con un paquete `ggml-hexagon/chat/v2` de 4,98 GB. No hay información sobre datos de entrenamiento, número de tokens, composición del corpus ni fases de RLHF/DPO: esa información corresponde a la model card de Google, no a este repositorio.

## Capacidades

- Generación de texto conversacional en modalidad *instruction-tuned*, según el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Razonamiento y conversación multi-turno implícitos en la variante `it` del modelo base, aunque la model card no detalla capacidades concretas.
- Visión y audio: el modelo base las incluye, pero este repositorio **no** las convierte; la ejecución por bonsaiai es solo de texto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Ejecución en NPU como capacidad operativa destacada: AMD Ryzen AI XDNA2, Apple Neural Engine (Core AI), Qualcomm Hexagon v73/v81 y ggml-Hexagon.

## Casos de uso

- Asistente local en portátiles Copilot+ con Snapdragon X/X2: el paquete `qnn-v81` o `ggml-hexagon` permite conversación de texto sin GPU, con 4,6 GB de memoria en ejecución y descarga de 4,99 GB.
- Asistente en Mac con Apple Silicon: la exportación `coreai` compilada bajo demanda (o precompilada por chip con `coreai-<chip>`) ocupa 2,3 GB en memoria y 4,89 GB en disco, adecuada para uso offline en macOS 27+.
- Integración en equipos Ryzen AI (Strix Point o posteriores): el export IRON de 7,59 GB (2,4 GB en memoria) permite ejecutar Gemma 4 en la NPU del chip sin depender de la GPU integrada.
- Prototipado de agentes locales de texto: el modelo instruction-tuned puede gestionar conversaciones con estado persistente; el formato de paquetes de bonsaiai cubre el ciclo descarga-ejecución en una sola orden (`bonsaiai-chat -m gemma-4-E2B-it`).
- Evaluación de cuantización en NPU: investigadores puede comparar las variantes LUT6, LUT8 y Q4 del mismo checkpoint en tres plataformas distintas sin reconvertir.
- Despliegue embebido en Windows on Arm: los paquetes `qnn-v73`/`qnn-v81` incluyen contextos compilados, de modo que el equipo no recompila la red al primer arranque, lo que reduce el tiempo de puesta en marcha en entornos de producción con muchos clientes.
- Validación de pipelines de inferencia sin GPU: permite probar Gemma 4 E2B en máquinas solo con NPU, útil para entornos de desarrollo con restricciones de aceleración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del modelo base (`google/gemma-4-E2B-it`) para conocer el comportamiento del modelo; este repositorio solo contiene lo necesario para ejecutarlo en NPU sin conversión previa.

## Requisitos de hardware

- Memoria mínima de máquina: 8 GB en todas las plataformas soportadas.
- Memoria en ejecución:
  - AMD Ryzen AI (XDNA2): 2,4 GB; descarga de 7,59 GB.
  - Apple Neural Engine (Core AI): 2,3 GB; descarga de 4,89 GB.
  - Qualcomm Hexagon (qnn-v73/qnn-v81): 4,6 GB; descarga de 4,99 GB.
  - Qualcomm Hexagon vía ggml: 4,6 GB; descarga de 4,99 GB.
- Chips qualificados: Ryzen AI Strix Point o posterior (Linux verificado, Windows vía XRT no verificado); Apple Neural Engine en todo Mac con Core AI (macOS 27+; M1–M5 y sus variantes c/s/d); Snapdragon X (v73) y Snapdragon X2 (v81) en Windows on Arm.
- No requiere GPU dedicada; no se indica compatibilidad con A100, H100 ni RTX 4090.
- Despliegue: exclusivamente mediante la librería `bonsaiai` (`bonsaiai-chat -m gemma-4-E2B-it`). No es compatible con vLLM, llama.cpp, TGI, Ollama ni transformers; el `config.json` del repositorio es un manifiesto de bonsaiai, no una configuración de transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Ejecucion en NPU |
|---|---|---|---|---|---|
| `bonsaiai/gemma-4-E2B-it` | 4,65 B | no disponible | bonsaiai (IRON, Core AI, QNN, ggml-hexagon) | Apache 2.0 | Sí, NPU AMD, Apple, Qualcomm |
| `google/gemma-4-E2B-it` | 4,65 B | no disponible | pesos originales | Apache 2.0 | Solo vía conversión externa |
| Alternativas de ~3-5 B instruction-tuned | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentable es con el modelo base: `gemma-4-E2B-it` de Google ofrece los pesos sin cuantizar y sin exportaciones por plataforma; el paquete de `bonsaiai` añade cuantizaciones y compilaciones específicas para NPU a costa de un repositorio de 25,3 GB y de la dependencia exclusiva de su librería.

## Limitaciones y advertencias

- **Dependencia total de bonsaiai**: los ficheros solo se ejecutan con la librería `bonsaiai`; no son modelos de transformers, llama.cpp ni ONNX. El `config.json` contiene un manifiesto propio, no una configuración de transformers.
- **Solo texto**: las partes de visión y audio del modelo original están presentes en el repositorio pero no convertidas; no se pueden usar con esta publicación.
- **Riesgo de alucinación**: inherente a modelos de generación de texto de 4,65 B; no hay evaluación publicada en este repositorio.
- **Sesgos y multilingüismo**: no hay información sobre idiomas ni sobre sesgos en la documentación disponible; el campo de idiomas del Hub está vacío.
- **Contexto**: no se confirma la longitud de contexto real; los nombres de fichero sugieren configuraciones de 8192 y 131072 tokens, pero la model card no lo especifica como capacidad oficial.
- **Licencia**: Apache 2.0 permite uso comercial, pero la model card enlaza la licencia específica de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`); conviene revisar el texto completo antes de uso comercial.
- **Plataformas verificadas**: solo Linux está marcado como comprobado en AMD Ryzen AI; Windows vía XRT no se ha verificado. macOS requiere macOS 27 o superior.
- **Tamaño del repositorio**: 25,3 GB frente a una descarga efectiva de 4,89–7,59 GB por plataforma; conviene usar el filtro `--include` para no descargar exportaciones innecesarias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/gemma-4-E2B-it
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Librería bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
