# bonsaiai/LFM3-Omni-2B

## Resumen

LFM3-Omni-2B es un modelo multimodal "any-to-any" de Liquid AI, en su variante Omni, que acepta imagenes de hasta 512x512 y clips de audio/video de hasta 30 segundos y genera respuestas en texto. Este repositorio concreto, publicado por `bonsaiai`, no contiene el modelo original en formato transformers, sino una conversion cuantizada y empaquetada para ejecutarse exclusivamente en unidades de procesamiento neuronal (NPU) de AMD (XDNA2), Apple (Neural Engine) y Qualcomm (Hexagon), mediante la libreria propia `bonsaiai`.

La relevancia de esta ficha radica en que demuestra una via de despliegue en el borde (edge) para un modelo omni de unos 1.700 millones de parametros, con requisitos de memoria en torno a 3-3,8 GB y descargas de entre 2,89 GB y 6,08 GB segun la plataforma. No es un modelo para servidores GPU tradicionales: los ficheros solo funcionan con `bonsaiai` y el `config.json` incluido es el indice de la libreria, no una configuracion de transformers.

El modelo base es `LiquidAI/LFM3-Omni-2B` (commit `21d75123f86c1f7ffb4bef1ea202710c4e7ebe67`) y hereda su licencia `lfm-open-1.0`, con restriccion de uso comercial por debajo de 10 millones de dolares de ingresos anuales del grupo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Liquid AI LFM3-Omni; no se detalla en la informacion proporcionada) |
| Parametros totales | 1.728.801.600 (aproximadamente 1,73 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Exportaciones cuantizadas especificas por NPU: `amd-npu2-q4` (AMD), `lut8-grouped-p8192-c128000-q8-q128-last` (Core AI), paquetes QNN compilados (Qualcomm) y GGUF para `ggml-hexagon` |
| Idiomas soportados | no disponible |
| Licencia | `lfm-open-1.0` (uso comercial solo por debajo de 10 millones de USD de ingresos anuales del grupo) |
| Formato de pesos | Exportaciones propietarias de `bonsaiai` (IRON para AMD, Core AI para Apple, QNN para Qualcomm, GGUF para `ggml-hexagon`) y `tables.safetensors` para tablas compartidas; no es transformers, llama.cpp ni ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `LiquidAI/LFM3-Omni-2B`, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. Lo que si se deduce de la model card es que se trata de un modelo multimodal con dos codificadores diferenciados: uno de vision, que procesa imagenes de 512x512, y uno de audio, que procesa clips de hasta 30 segundos, ambos alimentando un decodificador de texto.

El repositorio de `bonsaiai` no reentrena ni modifica el modelo; realiza una conversion y cuantizacion de los pesos del modelo base para cada familia de NPU. Los artefactos incluyen exportaciones separadas para el codificador de audio (`lfm3-audio-encoder-r1-3000`), el codificador de vision (`lfm3-vision-r1-512x512`) y el decodificador (`lfm3-r1-lut8-grouped-...`), lo que confirma la separacion de componentes. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto a partir de entradas multimodales (imagen y audio/video).
- Procesamiento de imagenes de hasta 512x512.
- Procesamiento de clips de audio o video de hasta 30 segundos.
- Pipeline declarado `any-to-any` (entrada multimodal, salida en texto).
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion en NPU de AMD Ryzen AI (XDNA2), Apple Neural Engine y Qualcomm Hexagon.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de voz en portatiles con NPU: el modelo puede recibir clips de audio de hasta 30 segundos y responder en texto, ejecutandose en la NPU del equipo (Ryzen AI, Apple Silicon o Snapdragon X) sin depender de la nube, con un consumo de memoria de 3-3,8 GB.
- Analisis de imagenes en el borde: con soporte para imagenes de 512x512, es adecuado para tareas de descripcion, clasificacion o respuesta a preguntas sobre capturas y fotos en aplicaciones de escritorio que corren sobre Mac o Windows on Arm.
- Transcripcion y resumen de notas de voz: el codificador de audio permite procesar grabaciones cortas (hasta 30 segundos) y generar resumenes o respuestas en texto directamente en el dispositivo.
- Aplicaciones de accesibilidad offline: al ejecutarse en NPU local, permite asistentes que describen imagenes o transcriben audio sin conexion, util en entornos con privacidad estricta.
- Prototipado de pipelines multimodales en portatiles: desarrolladores que quieran experimentar con un modelo omni de 1,73 mil millones de parametros en hardware consumer pueden usar `bonsaiai-chat -m LFM3-Omni-2B` sin convertir pesos manualmente.
- Integracion en flujos de trabajo de Windows on Arm: los paquetes QNN compilados para Hexagon v73 (Snapdragon X) y v81 (Snapdragon X2) permiten desplegar el modelo sin compilacion en tiempo de ejecucion.
- Evaluacion comparativa de NPUs: al ofrecer exportaciones para AMD, Apple y Qualcomm, sirve como banco de pruebas para medir rendimiento de inferencia multimodal entre distintas plataformas de NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 3 GB en AMD Ryzen AI (XDNA2), 3,1 GB en Apple Neural Engine y 3,8 GB en Qualcomm Hexagon (QNN y ggml).
- Memoria minima de la maquina: 8 GB en todas las plataformas.
- Descarga por plataforma: 3,2 GB (AMD XDNA2), 2,89 GB (Apple Core AI, mas compilacion `coreai` si no hay carpeta especifica del chip), 6,08 GB (Qualcomm QNN v73/v81 y ggml-hexagon).
- GPUs recomendadas: no aplica; el modelo esta disenado exclusivamente para NPUs, no para GPU.
- Cabe en GPU consumer: no, los ficheros no son compatibles con llama.cpp, transformers ni ONNX; solo funcionan con `bonsaiai` sobre NPU.
- Plataformas soportadas: AMD Ryzen AI NPU XDNA2 (Strix Point y posteriores) en Linux (verificado) y Windows via XRT (no verificado); Apple Neural Engine en macOS 27 o superior; Qualcomm Hexagon NPU (qnn-v73 en Snapdragon X, qnn-v81 en Snapdragon X2) en Windows on Arm; Hexagon via ggml en cualquier HTP.
- Chips Apple con carpeta `coreai-<chip>` precompilada: h13g (M1), h14g (M2), h15g (M3), h16g (M4), h17g (M5) y sus variantes c/s/d.
- Opciones de despliegue: exclusivamente `bonsaiai` (`bonsaiai-chat -m LFM3-Omni-2B`); descarga selectiva con `hf download bonsaiai/LFM3-Omni-2B --include "amd-xdna2/*"`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base `LiquidAI/LFM3-Omni-2B` (1,73 mil millones de parametros, licencia `lfm-open-1.0`, multimodal con vision y audio) seria el punto de comparacion natural, pero no se han facilitado metricas de benchmarks ni de contexto que permitan una comparativa cuantitativa con alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| bonsaiai/LFM3-Omni-2B (esta ficha) | 1,73 mil millones | no disponible | lfm-open-1.0 | Solo NPU via bonsaiai |
| LiquidAI/LFM3-Omni-2B (base) | no disponible | no disponible | lfm-open-1.0 | Hugging Face (formato original) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los ficheros solo funcionan con la libreria `bonsaiai`; no son compatibles con transformers, llama.cpp ni ONNX, y el `config.json` no es una configuracion de transformers.
- La licencia `lfm-open-1.0` restringe el uso comercial a grupos con ingresos anuales inferiores a 10 millones de USD; superar ese umbral requiere otra licencia.
- El modelo base tiene 1,73 mil millones de parametros, por lo que su capacidad de razonamiento y conocimiento es limitada en comparacion con modelos de mayor tamano.
- Las entradas multimodales estan acotadas: imagenes de 512x512 y clips de hasta 30 segundos; no se especifica si se pueden encadenar varias entradas.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- La ejecucion en Windows via XRT para AMD XDNA2 no esta verificada segun la model card.
- Los Mac sin carpeta `coreai-<chip>` especifica deben compilar `coreai` la primera vez, lo que anade tiempo de arranque.
- El repositorio ocupa 16,2 GB en total, aunque cada maquina descarga solo la parte correspondiente a su NPU.
- El modelo se publica con 210 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy incipiente y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/LFM3-Omni-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Licencia: https://huggingface.co/LiquidAI/LFM3-Omni-2B/blob/main/LICENSE
- Libreria bonsaiai: https://github.com/shibukawa/bonsaiai
