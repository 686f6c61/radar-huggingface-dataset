# bonsaiai/LFM3-1.7B

## Resumen

LFM3-1.7B es un modelo de lenguaje de 1,7 mil millones de parametros desarrollado por Liquid AI, orientado a generacion de texto. Este repositorio concreto, publicado por bonsaiai, no contiene el modelo original en formato transformers ni GGUF, sino una conversion cuantizada a 6 bits empaquetada para ejecutarse directamente sobre unidades de procesamiento neuronal (NPU) de tres familias de hardware: AMD XDNA2 (Ryzen AI), Apple Neural Engine (Core AI) y Qualcomm Hexagon (QNN v73 y v81).

La relevancia de esta publicacion radica en que elimina el paso de conversion previo: los artefactos incluidos estan compilados o empaquetados para el driver o runtime de cada NPU, de modo que la maquina descarga unicamente lo que su hardware puede ejecutar y no necesita compilar nada en el caso de Qualcomm. Esto permite desplegar un modelo de 1,7B en equipos de consumo con 8 GB de memoria, sin GPU dedicada, con tamanos de descarga que van de 1,7 GB a 3,13 GB segun plataforma.

El modelo base es propiedad de Liquid AI y se distribuye bajo la licencia lfm-open-1.0, que permite uso comercial solo por debajo de 10 millones de dolares de ingresos anuales del grupo. La conversion aqui alojada es un derivado cuantizado de esos pesos y queda sujeta a los mismos terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; esta publicacion es una conversion cuantizada para NPU) |
| Parametros totales | 1,7 mil millones (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (tablas LUT6); export q4 para AMD; q8 en algunos componentes Core AI |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-1.0 (uso comercial solo por debajo de 10 M USD de ingresos anuales del grupo) |
| Formato de pesos | safetensors (tablas), exportaciones propietarias IRON (AMD), Core AI (Apple), QNN (Qualcomm); no compatible con transformers, llama.cpp ni ONNX |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base LFM3-1.7B: no se detalla si emplea un transformer convencional, una arquitectura de estado recurrente (propia de la linea Liquid) o un esquema hibrido, ni se aportan datos sobre volumen de tokens de entrenamiento, composicion del dataset o tecnicas de alineacion como RLHF o DPO. La model card de este repositorio remite explicitamente a la ficha del modelo original de Liquid AI para conocer el comportamiento y rendimiento del modelo.

Lo que si documenta esta publicacion es el proceso de conversion: los pesos se almacenan en tablas cuantizadas a 6 bits (LUT6) y se empaquetan en artefactos especificos por plataforma. Para AMD se incluye una exportacion IRON del 4 de diciembre de 2026 (2,53 GB); para Apple, exportaciones Core AI con variantes agrupadas y compiladas por chip (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y sus variantes c/s/d); para Qualcomm, paquetes QNN para las arquitecturas v73 (Snapdragon X) y v81 (Snapdragon X2) con contextos precompilados por el driver HTP. Las tablas de embeddings y el tokenizer se comparten en el directorio `any` para evitar descargar el checkpoint completo.

## Capacidades

- Generacion de texto en modo conversacional, segun el pipeline declarado (text-generation).
- Ejecucion sobre NPU sin GPU dedicada, con consumo de memoria contenido (1,7 GB en Apple Neural Engine, 2,2 GB en AMD XDNA2 y Qualcomm Hexagon).
- Integracion como motor detras de agentes de codigo, mencionado explicitamente el caso de OpenCode en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la ficha no declara idiomas.
- Vision, audio u otras modalidades: no disponibles; el modelo se describe como text only.

## Casos de uso

- Asistente de codigo en local para portatiles con NPU: el modelo puede ejecutarse tras un agente como OpenCode en equipos con 8 GB de memoria, sin GPU dedicada, aprovechando la NPU integrada de Ryzen AI, Apple Silicon o Snapdragon X.
- Autocompletado y generacion de texto en aplicaciones de escritorio: al ocupar 1,7-2,2 GB en ejecucion, cabe junto a un IDE o un navegador en maquinas de gama media, lo que permite ofrecer asistencia de escritura sin enviar datos a la nube.
- Procesamiento de texto en portatiles Windows on Arm: los paquetes QNN v73 y v81 estan precompilados para Snapdragon X y X2, de modo que el modelo arranca sin compilacion en el dispositivo y es adecuado para resumir, reescribir o clasificar documentos ofimaticos.
- Prototipado de agentes conversacionales en macOS: las exportaciones Core AI cubren todos los chips con Neural Engine desde M1, lo que facilita probar flujos de agente en un Mac de desarrollo antes de mover la logica a produccion.
- Inferencia de bajo consumo en entornos sin GPU: al delegar el computo en la NPU, el modelo libera la CPU y la GPU para otras tareas, lo que resulta util en estaciones de trabajo compartidas o en despliegues de escritorio con requisitos termicos estrictos.
- Evaluacion de hardware NPU para investigacion: el repositorio sirve como banco de pruebas reproducible para medir latencia y throughput de un modelo de 1,7B cuantizado a 6 bits en distintas familias de aceleradores, comparando las exportaciones IRON, Core AI y QNN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria en ejecucion: 1,7 GB en Apple Neural Engine; 2,2 GB en AMD Ryzen AI NPU (XDNA2) y en Qualcomm Hexagon NPU.
- Memoria minima de maquina: 8 GB en las tres plataformas segun la tabla del autor.
- Descarga por plataforma: 2,28 GB en AMD XDNA2; 3,13 GB en Apple Neural Engine; 3,13 GB en Qualcomm Hexagon.
- AMD: NPU Ryzen AI XDNA2 (Strix Point y posteriores); Linux verificado, Windows a traves de XRT aun no verificado.
- Apple: cualquier Mac con Neural Engine y Core AI sobre macOS 27 o posterior; chips h13g (M1), h14g (M2), h15g (M3), h16g (M4), h17g (M5) y variantes c/s/d.
- Qualcomm: NPU Hexagon qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2) sobre Windows on Arm.
- Despliegue: exclusivamente mediante el runtime bonsaiai (`bonsaiai-chat -m LFM3-1.7B`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de la misma categoria, y este repositorio es una conversion especifica para NPU que no puede contrastarse en igualdad de condiciones con publicaciones estandar en transformers o GGUF.

## Limitaciones y advertencias

- Los archivos solo funcionan con el runtime bonsaiai; no son cargables por transformers, llama.cpp ni ONNX, y el `config.json` incluido no es un config de transformers.
- La licencia lfm-open-1.0 restringe el uso comercial a empresas o grupos con ingresos anuales inferiores a 10 millones de dolares; por encima de ese umbral se requiere licencia adicional de Liquid AI.
- La conversion es un derivado cuantizado a 6 bits de los pesos originales, por lo que puede presentar degradacion respecto al modelo en precision completa; no se documenta la magnitud de esa perdida.
- No se declaran idiomas soportados, sesgos conocidos ni tasas de alucinacion; la ficha remite al modelo original para esos datos.
- El soporte de Windows en AMD XDNA2 a traves de XRT no esta verificado por el autor.
- En macOS, un equipo cuyo chip no tenga carpeta `coreai-<chip>` precompilada debera compilar la exportacion `coreai` la primera vez, lo que anade latencia inicial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica del funcionamiento en hardware real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
