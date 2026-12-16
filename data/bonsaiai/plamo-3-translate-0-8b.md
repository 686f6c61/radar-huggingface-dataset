# bonsaiai/plamo-3-translate-0.8b

## Resumen

`bonsaiai/plamo-3-translate-0.8b` es una conversion cuantizada del modelo de traduccion `pfnet/plamo-3-translate-0.8b` de Preferred Networks (PFN), empaquetada por el proyecto bonsaiai para ejecutarse directamente sobre NPUs de consumo en lugar de GPUs. El modelo original es un traductor de 0,8B de parametros (890.344.960 pesos reales segun los metadatos del Hub) pensado para funcionar en maquinas pequenas con 8 GB de memoria, con tablas de cuantizacion de 8 bits y exports especificos por arquitectura de acelerador.

La relevancia de este repositorio no esta en el modelo en si, sino en el formato: no es un modelo de transformers, llama.cpp ni ONNX, sino un paquete de artefactos precompilados para AMD XDNA2 (Ryzen AI Strix Point y posteriores), Apple Neural Engine (Core AI, macOS 27+), Qualcomm Hexagon (qnn-v73 para Snapdragon X y qnn-v81 para Snapdragon X2) y ggml-hexagon. Esto permite inferencia local de traduccion en portatiles con NPU sin necesidad de convertir pesos ni descargar el checkpoint completo.

El repo ocupa 6,4 GB en total, pero cada maquina descarga solo la carpeta de su NPU (entre 0,95 GB y 1,07 GB) porque los artefactos estan separados por arquitectura y comparten las tablas y el tokenizer en el directorio `any/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de traduccion de PFN; la model card no detalla la arquitectura interna) |
| Parametros totales | 890.344.960 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | tablas de 8 bits (q8); exports precompilados por NPU (IRON para AMD, Core AI para Apple, qnn para Qualcomm, ggml-hexagon) |
| Idiomas soportados | no disponible |
| Licencia | plamo-community-license (licencia propia de PFN, categorizada como "other") |
| Formato de pesos | formatos propietarios de bonsaiai por NPU (no safetensors estandar, no GGUF estandar salvo `ggml-hexagon`, no ONNX) |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura del modelo base: remite explicitamente a la ficha de `pfnet/plamo-3-translate-0.8b` para saber "que hace y como de bien". Lo unico que se deduce del empaquetado es que el modelo usa embeddings en tablas separadas (`any/tables.safetensors`) y un tokenizer propio (`any/tokenizer`), y que la conversion aplica cuantizacion de 8 bits con nombres de artefacto que sugieren bloques de look-up table de 8 bits (`lut8`) y contextos de 512 y 262144 (`p8192-c512-q8-c512-q128-last-c262144-q8-c262144-q128-last` en el export Core AI).

No hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo original en esta ficha; la innovacion de este repositorio es de despliegue: exports compilados por arquitectura de NPU, con contextos precompilados por el driver (en el caso de Qualcomm) y compilacion en el dispositivo la primera vez (en el caso de Apple Core AI).

## Capacidades

- Traduccion automatica (pipeline declarado: `translation`), en el rango de 0,8B de parametros.
- Conversacional: el tag `conversational` y la interfaz `bonsaiai-chat -m plamo-3-translate-0.8b` indican uso mediante chat.
- Ejecucion en NPU sin conversion previa: AMD XDNA2, Apple Neural Engine, Qualcomm Hexagon (via QNN o via ggml) y ggml-hexagon.
- Descarga selectiva por arquitectura: el runtime descarga solo la carpeta correspondiente a la NPU detectada.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion local en portatiles con NPU: un usuario con Ryzen AI (Strix Point o posterior), Mac con Core AI o Snapdragon X/X2 puede traducir texto sin GPU dedicada ni conexion a la nube, descargando entre 0,95 GB y 1,07 GB.
- Traduccion en el navegador o en aplicaciones de escritorio con requisitos de privacidad: al ejecutarse sobre la NPU local, el texto no sale del dispositivo, lo que encaja en flujos con datos sensibles.
- Subtitulado o traduccion de documentos en tiempo casi real en equipos de 8 GB: el consumo declarado es de 1,2 GB en AMD y Apple y 2 GB en Qualcomm, dentro del presupuesto de memoria de un portatil basico.
- Integracion en pipelines de traduccion por lotes en Windows on Arm: el paquete `qnn-v73`/`qnn-v81` incluye contextos ya compilados por el driver, de modo que no hay coste de compilacion en el primer arranque.
- Prototipado de asistentes multilingues en macOS 27+: el export Core AI se compila una vez en la maquina y luego se reutiliza, util para demos y pruebas de concepto.
- Evaluacion comparativa de NPUs: al ofrecer el mismo modelo en cuatro backends distintos (AMD IRON, Apple Core AI, Qualcomm QNN, ggml-hexagon), sirve para medir latencia y throughput entre aceleradores con una carga de trabajo identica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base (`pfnet/plamo-3-translate-0.8b`) para datos de calidad de traduccion.

## Requisitos de hardware

- Memoria minima de maquina: 8 GB en todas las plataformas soportadas.
- Memoria en ejecucion: 1,2 GB en AMD XDNA2 y Apple Neural Engine; 2 GB en Qualcomm Hexagon (tanto QNN como ggml-hexagon).
- Descarga por plataforma: 1,02 GB en AMD XDNA2, 1,07 GB en Apple Core AI, 0,95 GB en Qualcomm Hexagon (QNN y ggml).
- AMD: Ryzen AI NPU XDNA2 (Strix Point y posteriores); Linux verificado, Windows a traves de XRT no verificado todavia.
- Apple: cualquier Mac con Core AI (macOS 27 o posterior); carpetas `coreai-<chip>` para h13g (M1), h14g (M2), h15g (M3), h16g (M4), h17g (M5) y variantes c/s/d; sin carpeta de chip, compila `coreai` la primera vez.
- Qualcomm: Hexagon NPU qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2) en Windows on Arm; ggml-hexagon cubre cualquier HTP.
- Despliegue: exclusivamente mediante el runtime `bonsaiai` (`bonsaiai-chat -m plamo-3-translate-0.8b`); no es compatible con transformers, llama.cpp estandar ni ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecucion en NPU | Disponibilidad |
|---|---|---|---|---|---|
| bonsaiai/plamo-3-translate-0.8b | 890M | no disponible | plamo-community-license | Si (AMD XDNA2, Apple ANE, Qualcomm Hexagon, ggml-hexagon) | Hugging Face, runtime bonsaiai |
| pfnet/plamo-3-translate-0.8b | 890M | no disponible | plamo-community-license | No (formato original) | Hugging Face |
| pfnet/plamo-3-translate-2b (mencionado en la card) | ~2B (inferido del nombre) | no disponible | plamo-community-license | no disponible | Hugging Face |

No se dispone de datos de rendimiento para comparar calidad de traduccion entre estas variantes.

## Limitaciones y advertencias

- El repositorio solo funciona con el runtime `bonsaiai`; no es un modelo de transformers, llama.cpp ni ONNX, y su `config.json` no es un config de transformers.
- La licencia plamo-community-license exige registro previo de PFN para uso comercial, restringido a grupos con hasta 1.000 millones de yenes de ingresos anuales, y obliga a mostrar "Built with PLaMo".
- Al ser una conversion cuantizada de los pesos originales, hereda la misma licencia y puede degradar la calidad respecto al modelo base; no se publican comparativas de calidad.
- No hay informacion sobre idiomas soportados, longitud de contexto efectiva ni sesgos conocidos.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Cobertura de plataformas desigual: Windows en AMD XDNA2 no esta verificado (solo Linux); Apple requiere macOS 27 o posterior; Qualcomm requiere Windows on Arm.
- El modelo base es de traduccion; no debe asumirse capacidad general de chat, razonamiento o codigo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/plamo-3-translate-0.8b
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Licencia: https://huggingface.co/pfnet/plamo-3-translate-0.8b/blob/main/LICENSE/en
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
