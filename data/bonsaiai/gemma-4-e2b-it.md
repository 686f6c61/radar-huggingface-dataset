# bonsaiai/gemma-4-E2B-it

## Resumen

`bonsaiai/gemma-4-E2B-it` es una conversion cuantizada del modelo `google/gemma-4-E2B-it` (Gemma 4, variante E2B, instruction-tuned) realizada por el usuario `bonsaiai` para ejecutarse en unidades de procesamiento neuronal (NPU) de distintos fabricantes: AMD XDNA2 (Ryzen AI), Apple Neural Engine (Core AI), Qualcomm Hexagon (QNN v73 y v81) y Hexagon a traves de ggml. No es un modelo nuevo: es un empaquetado de pesos derivados del checkpoint original de Google, con tablas cuantizadas a 6 bits para el modelo de texto y un GGUF en 8 bits para el backend Hexagon de ggml.

La relevancia de este repositorio es de despliegue, no de investigacion: permite ejecutar Gemma 4 E2B en portatiles y equipos de sobremesa con NPU integrada (Ryzen AI Strix Point o posterior, Mac con Core AI y macOS 27+, Windows on Arm con Snapdragon X o X2) sin necesidad de convertir el modelo ni de usar GPU dedicada. El repositorio ocupa 24,8 GB e incluye exports especificos por arquitectura, tablas compartidas, tokenizer y ficheros de configuracion propios de la libreria `bonsaiai`.

Conviene subrayar que estos ficheros solo funcionan con la herramienta `bonsaiai` (repositorio de shibukawa en GitHub): no son compatibles con transformers, llama.cpp ni ONNX, y el `config.json` incluido es la lista de contenidos de bonsaiai, no una configuracion de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E2B-it; el repositorio solo distribuye pesos cuantizados y exports) |
| Parametros totales | 4.647.450.147 (metadatos del Hub; el checkpoint incluye partes de vision y audio no convertidas) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los nombres de fichero Core AI sugieren 131072 y 8192, sin confirmacion en la model card) |
| Tipos de cuantizacion | 6 bits (tablas de texto), 8 bits (GGUF para Hexagon/ggml), LUT6 y LUT8 en exports Core AI |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base; enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (tablas), GGUF (ggml-hexagon), exports propietarios IRON (AMD), Core AI (Apple) y QNN (Qualcomm) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo base `google/gemma-4-E2B-it` en la informacion disponible. La model card de este repositorio remite explicitamente a la del modelo original de Google para conocer "que hace el modelo y como de bien lo hace".

Lo unico documentado en este repositorio es el proceso de conversion y empaquetado: el modelo de texto se convierte a tablas de 6 bits, se generan exports especificos para cada NPU (IRON para AMD XDNA2, Core AI para Apple Neural Engine con variantes compiladas por chip h13g a h17g y sus variantes c/s/d, contextos precompilados QNN v73 y v81 para Hexagon, y un paquete GGUF para el backend Hexagon de ggml) y se incluyen tablas compartidas (`any/tables.safetensors`, 3,17 GB) y tokenizer (`any/tokenizer`, 0,02 GB) para evitar descargar el checkpoint completo. El commit del modelo base referenciado es `4adf15748de9e1a0097b6274cee9c15836c41c37`.

## Capacidades

- Generacion de texto conversacional (el repositorio esta etiquetado como `conversational` y `text-generation`).
- El checkpoint base Gemma 4 E2B incluye partes de vision y audio, pero la model card indica explicitamente que esas partes no estan convertidas en este repositorio.
- Ejecucion en NPU sin GPU dedicada: AMD XDNA2, Apple Neural Engine, Qualcomm Hexagon (via QNN o via ggml).
- Descarga selectiva por arquitectura: `bonsaiai` detecta la NPU de la maquina y descarga solo la carpeta correspondiente.
- Compilacion anticipada (ahead-of-time) para chips Apple concretos (`coreai-<chip>`), evitando compilacion en el primer arranque.
- Contextos QNN precompilados por el driver del HTP, de modo que la maquina no compila nada en tiempo de ejecucion.
- No se documentan capacidades de tool calling, agentes, modo thinking ni multilingues en la informacion disponible.

## Casos de uso

- Asistente conversacional local en portatiles con Ryzen AI: el paquete `amd-xdna2` (7,59 GB de descarga, 2,4 GB en ejecucion) permite ejecutar Gemma 4 E2B en equipos con NPU XDNA2 (Strix Point o posterior) con 8 GB de RAM, sin GPU dedicada, usando `bonsaiai-chat -m gemma-4-E2B-it`.
- Chat privado en Mac con Apple Silicon: los exports `coreai` (0,77 GB y 1,72 GB) se ejecutan en el Neural Engine en macOS 27 o posterior, con 2,3 GB de memoria en ejecucion y compilacion anticipada por chip para evitar el coste del primer arranque.
- Despliegue en Windows on Arm con Snapdragon X: los paquetes `qnn-v73` (6,08 GB) y `qnn-v81` (6,08 GB) incluyen contextos ya compilados por el driver del HTP, con 4,6 GB de memoria en ejecucion y sin compilacion en el equipo del usuario.
- Integracion en pipelines de ggml sobre Hexagon: la carpeta `ggml-hexagon` (4,98 GB) expone el modelo como GGUF para el backend Hexagon de ggml, util si ya se dispone de una pila basada en ggml y se quiere aprovechar la NPU de Qualcomm.
- Prototipado de aplicaciones de borde (edge) con presupuesto de memoria ajustado: el requisito minimo documentado es de 8 GB de maquina y entre 2,3 y 4,6 GB en ejecucion segun plataforma, lo que encaja en portatiles de gama media sin GPU.
- Evaluacion comparativa de rendimiento NPU frente a CPU/GPU: al estar disponibles los mismos pesos en formatos especificos por acelerador, se pueden medir latencias y consumo por plataforma con la misma carga de trabajo.
- Distribucion de modelos a usuarios finales sin conversion previa: el repositorio actua como espejo listo para usar, de modo que la aplicacion cliente solo descarga la carpeta que su NPU necesita (entre 4,89 y 7,59 GB segun plataforma).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria minima de maquina: 8 GB en todas las plataformas documentadas.
- Memoria en ejecucion: 2,4 GB en AMD XDNA2, 2,3 GB en Apple Neural Engine y 4,6 GB en Qualcomm Hexagon (tanto via QNN como via ggml).
- Descarga por plataforma: 7,59 GB en AMD XDNA2, 4,89 GB en Apple Core AI, 4,99 GB en Qualcomm Hexagon (QNN y ggml).
- NPU compatibles: AMD Ryzen AI XDNA2 (Strix Point y posteriores), Apple Neural Engine en cualquier Mac con Core AI (macOS 27 o posterior), Qualcomm Hexagon qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2), y cualquier HTP de Hexagon a traves de ggml.
- Sistemas operativos: Linux verificado en AMD XDNA2 (Windows via XRT no verificado aun), macOS 27 o posterior en Apple, Windows on Arm en Qualcomm.
- No se documenta soporte para GPU dedicadas (A100, H100, RTX 4090) ni para CPU generica: el modelo esta empaquetado exclusivamente para NPU.
- Opciones de despliegue: unicamente la herramienta `bonsaiai` (comando `bonsaiai-chat -m gemma-4-E2B-it`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| bonsaiai/gemma-4-E2B-it | 4.647.450.147 (metadatos Hub) | no disponible | apache-2.0 | Exports NPU propietarios + GGUF | Solo ejecutable con `bonsaiai`; cuantizacion 6 bits en tablas y 8 bits en GGUF |
| google/gemma-4-E2B-it | no disponible en la informacion | no disponible | apache-2.0 | Checkpoint original (safetensors) | Modelo base; requiere pila de inferencia estandar |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

La unica comparacion directa posible es con el checkpoint original de Google, del que este repositorio es una conversion cuantizada: misma licencia (apache-2.0), mismos pesos de origen, pero con formatos y requisitos de ejecucion distintos (NPU frente a GPU/CPU).

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo funcionan con `bonsaiai`; no son cargables por transformers, llama.cpp, ONNX ni otras pilas estandar. El `config.json` incluido no es una configuracion de transformers.
- Plataformas no verificadas: en AMD XDNA2 solo se ha comprobado Linux; el soporte en Windows via XRT no esta verificado.
- Partes de vision y audio del modelo base incluidas en el repositorio pero no convertidas: no se pueden usar en esta distribucion.
- Cuantizacion a 6 bits en las tablas de texto: puede degradar la calidad respecto al checkpoint original; no se publican evaluaciones comparativas.
- Requisito de 8 GB de memoria de maquina y entre 2,3 y 4,6 GB en ejecucion, lo que excluye equipos con menos RAM.
- No se documentan sesgos, tasas de alucinacion ni cobertura idiomatica en la informacion disponible; al ser una conversion del modelo base, hereda las limitaciones del original.
- Licencia apache-2.0 heredada del modelo base, con enlace a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial del modelo original antes de producción.
- Repositorio de 24,8 GB: aunque la descarga por plataforma es menor (4,89 a 7,59 GB), el espacio total en disco del repositorio es considerable.
- Modelo con pocas descargas (382) y sin likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/gemma-4-E2B-it
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Herramienta de ejecucion (bonsaiai): https://github.com/shibukawa/bonsaiai
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
