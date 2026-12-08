# bonsaiai/gemma-4-E2B-it

## Resumen

gemma-4-E2B-it es un modelo de lenguaje de Google, en su variante instruction-tuned, que bonsaiai ha convertido para ejecutarse directamente sobre unidades de procesamiento neuronal (NPU) de consumo en lugar de sobre GPU. El repositorio no contiene un modelo en formato transformers, GGUF ni ONNX: es una exportación específica para el runtime bonsaiai, con los pesos del modelo de texto cuantizados a tablas de 6 bits y empaquetados por arquitectura de NPU. El modelo base es google/gemma-4-E2B-it (commit 4adf15748de9e1a0097b6274cee9c15836c41c37).

La relevancia de esta ficha es practica: demuestra que un modelo de la familia Gemma 4 puede ejecutarse en el silicio de un portatil moderno (AMD Ryzen AI XDNA2, Apple Neural Engine o Qualcomm Hexagon) sin GPU dedicada, con descargas de entre 4,89 y 7,59 GB y un consumo de memoria en ejecucion de aproximadamente 2,3 a 2,4 GB. Es una pieza de infraestructura de inferencia local, no un modelo nuevo.

Conviene subrayar que los ficheros solo funcionan con bonsaiai; el config.json del repositorio es la lista de contenidos de bonsaiai, no una configuración de transformers. El repositorio ocupa 18,2 GB e incluye las partes de visión y audio del modelo original, que no han sido convertidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B; exportacion para NPU) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la exportacion Core AI referencia 131072 en el nombre del artefacto) |
| Tipos de cuantizacion | tablas de 6 bits (modelo de texto); exportacion Core AI con q8/q128 y kv; paquete AMD IRON q4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (licencia propia del modelo, segun Gemma 4 license) |
| Formato de pesos | tablas safetensors propietarias de bonsaiai, exportaciones IRON (AMD), Core AI (Apple) y QNN (Qualcomm) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada; la model card remite a la ficha oficial de google/gemma-4-E2B-it para conocer que hace el modelo y con que rendimiento. Lo que si documenta esta ficha es la capa de conversion: el modelo de texto se almacena en tablas de 6 bits compartidas por todas las NPU (`any/tables.safetensors`, 3,17 GB), y sobre esa base se generan exportaciones especificas por plataforma.

Las exportaciones son: IRON para AMD XDNA2 (7,59 GB), Core AI para Apple Neural Engine (1,72 GB, compilado en el Mac la primera vez o precompilado por chip con los identificadores h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y sus variantes c/s/d), y paquetes QNN para Qualcomm Hexagon v73 (Snapdragon X) y v81 (Snapdragon X2), de 6,08 GB cada uno. Los paquetes QNN incluyen los contextos ya compilados por el driver del HTP, de modo que la maquina no descarga el checkpoint ni compila nada. El tokenizer se distribuye aparte (0,02 GB).

## Capacidades

- Generacion de texto e instrucciones: es la variante instruction-tuned del modelo base, orientada a seguir instrucciones.
- El repositorio incluye las partes de vision y audio del modelo original, pero no estan convertidas y por tanto no son utilizables a traves de esta exportacion.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Ejecucion en NPU de consumo: capacidad diferencial de esta exportacion, con seleccion automatica del artefacto segun la NPU de la maquina.

## Casos de uso

- Asistente conversacional local en portatiles: bonsaiai descarga solo el artefacto que la NPU de la maquina ejecuta (entre 4,89 y 7,59 GB) y lo ejecuta con unos 2,3-2,4 GB de memoria, lo que permite tener un asistente de texto funcionando sin GPU dedicada ni conexion a la nube.
- Desarrollo sobre Apple Silicon: en cualquier Mac con Core AI (macOS 27 o posterior) el modelo se compila la primera vez o se usa la version precompilada del chip, integrable en flujos de trabajo de escritorio con `bonsaiai-chat -m gemma-4-E2B-it`.
- Despliegue en portatiles Windows on Arm: los paquetes qnn-v73 y qnn-v81 permiten ejecutar el modelo en Snapdragon X y Snapdragon X2 sin compilacion previa, util para aplicaciones de escritorio que necesitan inferencia de texto sin depender de la GPU.
- Prototipado de aplicaciones de IA en el borde: al caber en 8 GB de maquina y consumir ~2,4 GB en ejecucion, sirve para validar funcionalidades de generacion de texto en hardware de gama media antes de invertir en infraestructura.
- Evaluacion de la familia Gemma 4 en NPU: util para equipos que quieren medir el comportamiento del modelo base en silicio neuronal frente a GPU, descargando una unica vez las tablas compartidas.
- Distribucion reproducible de modelos en flotas heterogeneas: el mecanismo de carpetas por arquitectura (amd-xdna2, coreai-<chip>, qnn-<arch>) permite que una flota mixta de portatiles AMD, Apple y Qualcomm obtenga cada uno su artefacto correcto desde el mismo repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria minima de maquina: 8 GB en las tres plataformas documentadas.
- Memoria en ejecucion: aproximadamente 2,4 GB en AMD XDNA2 y Qualcomm Hexagon; 2,3 GB en Apple Neural Engine.
- Descarga por plataforma: 7,59 GB en AMD Ryzen AI (XDNA2, Strix Point y posteriores); 4,89 GB en Apple (Core AI); 7,59 GB en Qualcomm Hexagon (qnn-v73 y qnn-v81).
- AMD: NPU XDNA2, Linux verificado; Windows a traves de XRT aun no verificado.
- Apple: cualquier Mac con Core AI y macOS 27 o posterior; carpetas por chip para M1 a M5 y variantes.
- Qualcomm: Windows on Arm con Snapdragon X (qnn-v73) o Snapdragon X2 (qnn-v81).
- Despliegue: exclusivamente mediante el runtime bonsaiai (`bonsaiai-chat -m gemma-4-E2B-it`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonsaiai/gemma-4-E2B-it | no disponible | no disponible | tablas bonsaiai, IRON, Core AI, QNN | apache-2.0 | Hugging Face, solo runtime bonsaiai |
| google/gemma-4-E2B-it (modelo base) | no disponible | no disponible | transformers | apache-2.0 | Hugging Face |
| Alternativas para NPU de consumo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos convertidos para NPU de consumo que permita una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Los ficheros solo funcionan con bonsaiai; no son cargables por transformers, llama.cpp ni ONNX, y el config.json no es una configuracion de transformers.
- Las capacidades de vision y audio del modelo base estan presentes en el repositorio pero no convertidas, por lo que no son utilizables.
- La conversion cubre solo el modelo de texto en tablas de 6 bits; no se documenta la perdida de calidad respecto al modelo original.
- El soporte en Windows para AMD XDNA2 a traves de XRT no esta verificado; solo Linux esta comprobado.
- En Apple se requiere macOS 27 o posterior; un Mac sin carpeta precompilada de su chip debe compilar Core AI la primera vez, lo que anade latencia inicial.
- La licencia apache-2.0 se hereda del modelo base; cualquier uso comercial debe atenerse a los terminos de la licencia de Gemma 4 enlazada por el autor.
- Riesgo de alucinacion y sesgos: no documentados en esta ficha; deben consultarse en la model card del modelo base.
- Idiomas soportados no declarados en el repositorio; no debe asumirse cobertura multilingue sin verificacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/gemma-4-E2B-it
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
