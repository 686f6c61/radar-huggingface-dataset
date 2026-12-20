# bonsaiai/LFM3-1.7B

## Resumen

LFM3-1.7B es un modelo de lenguaje de 1.728.801.600 parámetros desarrollado por Liquid AI, distribuido aquí en forma de conversiones cuantizadas para unidades de procesamiento neuronal (NPU) por el usuario bonsaiai. El repositorio no contiene los pesos originales en formato estándar (safetensors de transformers), sino exportaciones específicas para NPUs de AMD (XDNA1 y XDNA2 / Ryzen AI), Apple Neural Engine (Core AI) y Qualcomm Hexagon (QNN y ggml), además de las tablas de embeddings y el tokenizador compartidos.

Su relevancia radica en que permite ejecutar un modelo de 1,7B parámetros en hardware de consumo con NPU integrada (portátiles Ryzen AI, Mac con Neural Engine, dispositivos Windows on Arm con Snapdragon X), sin necesidad de GPU dedicada y con un consumo de memoria de entre 1,7 GB y 3,3 GB según la plataforma. Está pensado para tareas de agente conversacional ligero, como el asistente OpenCode, con descargas de entre 1,49 GB y 3,13 GB.

La licencia es `lfm-open-1.0`, heredada del modelo base LiquidAI/LFM3-1.7B, con restricción de uso comercial solo por debajo de 10 millones de dólares de ingresos anuales del grupo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base LiquidAI/LFM3-1.7B, transformer; detalles no especificados) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens en algunas exportaciones (sufijo `c262144` en nombres de carpeta); otras variantes con `c64512` y `c2048` |
| Tipos de cuantizacion | 6 bits en tablas (embeddings); Q4 en exportaciones AMD IRON; 8 bits en GGUF para Hexagon con MLP up/gate en 4 bits; Q8 en exportaciones Core AI; LUT6/LUT8 en programas Core AI |
| Idiomas soportados | No disponibles |
| Licencia | lfm-open-1.0 (uso comercial solo por debajo de 10 M USD de ingresos anuales del grupo) |
| Formato de pesos | Formatos propietarios de bonsaiai: IRON (AMD), Core AI (Apple), QNN (Qualcomm), ggml-hexagon (GGUF), tablas safetensors compartidas (`any/tables.safetensors`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base LiquidAI/LFM3-1.7B. Se trata de un modelo de generación de texto de 1,7B parámetros, de tipo conversacional, según los metadatos del Hub (`pipeline_tag: text-generation`, tag `conversational`). No se especifican número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

Lo destacable de este repositorio es la capa de conversión: bonsaiai genera exportaciones precompiladas para cada NPU, incluyendo contextos compilados por el driver de Qualcomm (QNN v73 y v81), programas Core AI precompilados por chip de Apple (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d) y exportaciones IRON para AMD XDNA1 y XDNA2. Esto elimina la necesidad de compilar o convertir el modelo en la máquina del usuario. Las exportaciones incluyen variantes con distintas ventanas de contexto (2.048, 64.512 y 262.144 tokens) y distintos niveles de cuantización (Q4, Q8, LUT6/LUT8).

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Ejecución como backend de agentes, mencionado explícitamente el caso de OpenCode.
- Soporte de contexto largo: hasta 262.144 tokens en las variantes `c262144`.
- Ejecución en NPU sin GPU dedicada en AMD Ryzen AI, Apple Neural Engine y Qualcomm Hexagon.
- Funcionamiento offline tras la descarga (las exportaciones QNN y Core AI incluyen tablas, configuración y tokenizador).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Asistente de código en portátil con NPU: usar `bonsaiai-chat -m LFM3-1.7B` en un portátil Ryzen AI o Mac para autocompletado y chat de código con contexto de hasta 262.144 tokens, sin GPU dedicada y con 3,2 GB de memoria en uso.
- Agente conversacional local en Windows on Arm: desplegar la exportación `qnn-v73` en un Snapdragon X para un asistente multi-turno que no requiere conexión a la nube, con 1,49 GB de descarga y 3,3 GB en ejecución.
- Automatización de tareas de texto en Mac con Neural Engine: usar las exportaciones `coreai` o `coreai-<chip>` precompiladas para M1–M5 en macOS 27 o superior, con 1,7 GB de memoria y 3,13 GB de descarga, para resumen y clasificación de documentos.
- Integración en pipelines de CI/CD para revisión de texto: ejecutar el modelo en runners con NPU Qualcomm para tareas de análisis estático de documentación o generación de changelogs, aprovechando que la exportación QNN incluye todo lo necesario y no compila nada.
- Chat de soporte técnico con contexto largo: aprovechar las variantes `c262144` para conversaciones con historiales extensos o documentos largos adjuntos, manteniendo el modelo en el dispositivo.
- Prototipado de agentes en Linux con AMD XDNA2: usar las exportaciones IRON de `amd-xdna2` (verificado en Linux) para desarrollar y probar agentes locales antes de portarlos a Windows o macOS.
- Evaluación de modelos en hardware heterogéneo: comparar el mismo modelo base en NPU AMD, Apple y Qualcomm usando las exportaciones del repositorio, útil para estudios de rendimiento y portabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria en ejecución: 3,2 GB en AMD Ryzen AI (XDNA1/XDNA2), 1,7 GB en Apple Neural Engine, 3,3 GB en Qualcomm Hexagon (QNN y ggml).
- Máquina mínima: 8 GB de memoria RAM en todas las plataformas.
- Descarga: 2,28 GB en AMD, 3,13 GB en Apple, 1,49 GB en Qualcomm.
- GPUs dedicadas: no aplica; el repositorio está orientado exclusivamente a NPUs. No es compatible con transformers, llama.cpp ni ONNX según la model card.
- Plataformas soportadas:
  - AMD Ryzen AI NPU XDNA2 (Strix Point y posteriores): Linux verificado; Windows vía XRT no verificado.
  - AMD Ryzen AI NPU XDNA1 (Phoenix, Hawk Point): Linux y Windows no verificados (compilado en máquina XDNA2).
  - Apple Neural Engine (todo Mac con Core AI): macOS 27 o superior.
  - Qualcomm Hexagon NPU qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2): Windows on Arm.
  - Qualcomm Hexagon NPU vía ggml (todos los HTP): Windows on Arm, formato GGUF.
- Despliegue: exclusivamente mediante la herramienta `bonsaiai` (`bonsaiai-chat -m LFM3-1.7B`); descarga selectiva con `hf download bonsaiai/LFM3-1.7B --include "amd-xdna2/*"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la información proporcionada, por lo que la comparativa se limita a características estructurales frente a alternativas de tamaño similar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad en NPU |
|---|---|---|---|---|
| LFM3-1.7B (bonsaiai) | 1,728.801.600 | Hasta 262.144 tokens (variantes) | lfm-open-1.0 (comercial < 10 M USD) | AMD XDNA1/2, Apple Neural Engine, Qualcomm Hexagon |
| LiquidAI/LFM3-1.7B (original) | 1,728.801.600 | No disponible en esta ficha | lfm-open-1.0 | Pesos estándar para transformers; no NPU |
| Alternativas de 1-2B (p. ej. Llama, Qwen, Gemma) | ~1-2B | Variable | Variable | No se dispone de exportaciones NPU equivalentes en la información proporcionada |

No se han publicado resultados de benchmarks que permitan comparar el rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Los archivos solo funcionan con la herramienta `bonsaiai`; no son compatibles con transformers, llama.cpp ni ONNX. El `config.json` del repositorio es la lista de contenidos de bonsaiai, no una configuración de transformers.
- La exportación para AMD XDNA1 no se ha probado en hardware real (se compiló en una máquina XDNA2).
- El soporte de Windows en AMD XDNA2 vía XRT no está verificado; solo Linux está comprobado.
- La licencia `lfm-open-1.0` restringe el uso comercial a grupos con ingresos anuales inferiores a 10 millones de dólares; por encima, se requiere autorización.
- Los idiomas soportados no están documentados en la información disponible.
- No se documentan capacidades de tool calling, visión, audio ni modo de razonamiento; el uso previsto es texto conversacional.
- El repositorio ocupa 42,0 GB en total, aunque la descarga por plataforma es mucho menor (1,49–3,13 GB); conviene usar descarga selectiva por carpeta.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada.
- Las variantes con contexto de 262.144 tokens existen como carpetas, pero no se documenta el rendimiento ni la calidad en contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
