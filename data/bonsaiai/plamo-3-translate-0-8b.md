# bonsaiai/plamo-3-translate-0.8b

## Resumen

plamo-3-translate-0.8b es un modelo de traduccion automatica desarrollado originalmente por Preferred Networks (PFN) como parte de la familia PLaMo 3. Esta ficha concreta, publicada por bonsaiai, es una conversion cuantizada del modelo base pensada para ejecutarse sobre unidades de procesamiento neuronal (NPU) integradas en ordenadores personales, no sobre GPU convencionales. El modelo resuelve el problema de desplegar traduccion de calidad en hardware de consumo con aceleradores NPU, reduciendo requisitos de memoria y evitando conversiones manuales por parte del usuario.

La version original tiene 0.8 mil millones de parametros, lo que la situa en la gama ligera y la hace apta para maquinas con 8 GB de memoria. La conversion de bonsaiai empaqueta los pesos en formatos especificos para AMD XDNA2 (Ryzen AI), Apple Neural Engine y Qualcomm Hexagon (Snapdragon X y X2), con tamanos de descarga de entre 1,02 y 1,07 GB segun plataforma. La arquitectura subyacente es un transformer decoder-only, aunque la model card no detalla la composicion exacta del entrenamiento ni la longitud de contexto.

La relevancia actual reside en que permite inferencia de traduccion completamente local en portatiles y equipos de sobremesa con NPU, sin depender de la nube y con un consumo de memoria muy contenido. El repositorio no es un modelo de transformers ni de llama.cpp: requiere la libreria bonsaiai y sus artefactos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalle exacto no disponible) |
| Parametros totales | 0,8 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en tablas (LUT8); export q4 para AMD NPU |
| Idiomas soportados | no disponible |
| Licencia | plamo-community-license (uso comercial tras registro en PFN) |
| Formato de pesos | artefactos bonsaiai (safetensors de tablas, export IRON, Core AI, QNN) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia PLaMo 3 de Preferred Networks, orientado especificamente a traduccion automatica. La model card de esta conversion no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion tecnica disponible es que la version de bonsaiai emplea tablas de 8 bits (LUT8) para los pesos y exporta artefactos compilados para cada NPU objetivo.

La innovacion principal de este repositorio no esta en el modelo en si, sino en el empaquetado: bonsaiai precompila los contextos del driver QNN para Hexagon, exporta el grafo a IRON para AMD XDNA2 y genera un paquete Core AI para Apple Neural Engine, de modo que la maquina descarga solo lo que su NPU puede ejecutar y no compila nada en el caso de Qualcomm. El checkpoint original no se descarga; en su lugar se incluyen las tablas de embeddings y el tokenizer en la carpeta `any`.

## Capacidades

- Traduccion automatica entre idiomas (pipeline declarado: translation).
- Ejecucion local en NPU sin conexion a la nube.
- Inferencia en 8 bits con tablas LUT8, optimizada para memoria reducida.
- Despliegue en AMD Ryzen AI (XDNA2, Strix Point y posteriores) bajo Linux.
- Despliegue en Apple Neural Engine en macOS 27 o superior (chips M1 a M5 y variantes).
- Despliegue en Qualcomm Hexagon (qnn-v73 en Snapdragon X, qnn-v81 en Snapdragon X2) bajo Windows on Arm.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion de documentos en local: el modelo puede traducir textos ofimaticos o tecnicos directamente en el portatil del usuario, sin enviar contenido sensible a servicios externos, aprovechando la NPU integrada.
- Subtitulado y traduccion de reuniones: al ejecutarse en tiempo real sobre NPU con 1,2 GB de memoria, es viable integrarlo en herramientas de transcripcion y traduccion simultanea en equipos de sobremesa.
- Traduccion integrada en editores de texto: un plugin de IDE o procesador de textos puede invocar el modelo mediante bonsaiai para traducir selecciones o comentarios sin latencia de red.
- Atencion al cliente multilingue en entornos regulados: empresas con requisitos de residencia de datos pueden desplegar traduccion de tickets y correos en estaciones de trabajo con Ryzen AI o Snapdragon X.
- Traduccion de documentacion tecnica en pipelines de CI: el modelo puede incorporarse a flujos que generen documentacion en varios idiomas durante la compilacion, ejecutandose en los propios equipos de desarrollo.
- Traduccion en dispositivos de campo: en portatiles Windows on Arm con Snapdragon X, el paquete QNN precompilado permite traducir sin instalacion adicional de toolchains ni compilacion.
- Prototipado de aplicaciones de traduccion: desarrolladores que quieran validar una app de traduccion local pueden usar este repositorio como referencia de despliegue NPU sin gestionar conversion de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria en ejecucion: 1,2 GB en todas las plataformas soportadas.
- Memoria minima de maquina: 8 GB.
- AMD: NPU XDNA2 (Ryzen AI, Strix Point y posteriores); descarga de 1,02 GB; carpeta `amd-xdna2`; Linux verificado, Windows via XRT no verificado.
- Apple: Neural Engine en cualquier Mac con Core AI; macOS 27 o superior; descarga de 1,07 GB; carpetas `coreai` y `coreai-<chip>` (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d); compilacion en el primer uso si no existe carpeta especifica del chip.
- Qualcomm: Hexagon NPU qnn-v73 (Snapdragon X) o qnn-v81 (Snapdragon X2); Windows on Arm; descarga de 1,07 GB; paquetes precompilados que no requieren compilacion.
- Despliegue: exclusivamente mediante la libreria bonsaiai (`bonsaiai-chat -m plamo-3-translate-0.8b`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue NPU | Disponibilidad |
|---|---|---|---|---|---|
| bonsaiai/plamo-3-translate-0.8b | 0,8 B | no disponible | plamo-community-license | Si (AMD, Apple, Qualcomm) | Hugging Face |
| pfnet/plamo-3-translate-0.8b | 0,8 B | no disponible | plamo-community-license | No (requiere conversion) | Hugging Face |
| pfnet/plamo-3-translate-2b | 2 B (aproximado) | no disponible | plamo-community-license | No | Hugging Face |

La comparativa se limita a variantes de la misma familia PLaMo 3, ya que la informacion disponible no incluye otros modelos de traduccion con despliegue NPU comparable. Los datos de rendimiento de las alternativas no estan disponibles.

## Limitaciones y advertencias

- El repositorio solo funciona con la libreria bonsaiai; no es un modelo de transformers, llama.cpp ni ONNX, y su `config.json` no es un config de transformers.
- La licencia plamo-community-license exige registro previo en Preferred Networks para uso comercial, con condiciones por tramos de facturacion anual (grupos de hasta 1.000 millones de yenes) y obligacion de mostrar "Built with PLaMo".
- La version cuantizada se distribuye bajo la misma licencia que el modelo base, al derivarse de sus pesos.
- La model card no especifica los idiomas soportados, la longitud de contexto ni el rendimiento en benchmarks, lo que dificulta evaluar su idoneidad para casos concretos.
- Al ser una conversion cuantizada a 8 bits, es previsible cierta perdida de calidad respecto al modelo original, aunque no se cuantifica en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- El soporte en Windows para AMD via XRT no esta verificado; solo Linux esta comprobado.
- En Mac sin carpeta especifica de chip, la primera ejecucion requiere compilacion, lo que anade latencia inicial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/plamo-3-translate-0.8b
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Licencia del modelo base: https://huggingface.co/pfnet/plamo-3-translate-0.8b/blob/main/LICENSE/en
- Libreria bonsaiai: https://github.com/shibukawa/bonsaiai
