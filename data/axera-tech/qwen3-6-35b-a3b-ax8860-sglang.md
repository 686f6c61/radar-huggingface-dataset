# AXERA-TECH/Qwen3.6-35B-A3B-AX8860-SGLang

## Resumen

AXERA-TECH/Qwen3.6-35B-A3B-AX8860-SGLang es un artefacto publicado en Hugging Face por AXERA-TECH que, por su nomenclatura, corresponde a una variante del modelo Qwen3.6-35B-A3B (arquitectura Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token) adaptada para su despliegue sobre el acelerador AX8860 de AXERA mediante el motor de inferencia SGLang. El repositorio esta etiquetado con licencia BSD-3-Clause y region US, y no incluye pipeline declarado ni idiomas especificados.

La model card publicada no contiene informacion tecnica: unicamente el bloque de frontmatter con la licencia. No se documentan datos de entrenamiento, arquitectura detallada, contexto, cuantizaciones ni resultados de benchmarks. Cualquier dato sobre el modelo base Qwen3.6-35B-A3B debe consultarse en el repositorio oficial de Qwen, no en este artefacto.

El interes practico de este repositorio reside en que constituye un paquete de despliegue para hardware especifico (AX8860) con SGLang, lo que sugiere pesos precompilados o configuraciones de servicio optimizadas para ese acelerador. Para evaluacion del modelo en si, debe recurrirse a la fuente original del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por nomenclatura, Mixture of Experts del modelo base Qwen3.6-35B-A3B) |
| Parametros totales | no disponible (por nomenclatura, 35B en el modelo base) |
| Parametros activos | no disponible (por nomenclatura, ~3B en el modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | no disponible (repositorio orientado a SGLang sobre AX8860) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura ni sobre el proceso de entrenamiento en la model card de este repositorio. La denominacion "Qwen3.6-35B-A3B" sugiere un transformer con capas de mezcla de expertos (MoE) de 35.000 millones de parametros totales y en torno a 3.000 millones activos por token, pero este dato no esta confirmado en la informacion disponible. El sufijo "AX8860-SGLang" indica que el artefacto esta preparado para ejecutarse con SGLang sobre el acelerador AX8860 de AXERA, sin que se detallen las modificaciones tecnicas aplicadas.

Tampoco se documentan volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones como decodificacion especulativa o atencion lineal. Toda esta informacion debe consultarse en la documentacion del modelo base Qwen3.6-35B-A3B.

## Capacidades

No disponible. La model card no enumera capacidades y el repositorio no incluye ejemplos de uso, demos ni descripcion funcional. Las capacidades reales dependen del modelo base Qwen3.6-35B-A3B y de las posibles modificaciones de cuantizacion o compilacion aplicadas para el acelerador AX8860, que no se detallan. No se puede confirmar soporte de tool calling, agentes, vision, audio ni modo de razonamiento a partir de la informacion proporcionada.

## Casos de uso

- Despliegue en hardware AX8860: el repositorio esta pensado para servir el modelo con SGLang sobre el acelerador AXERA AX8860, por lo que su uso principal es la inferencia en ese hardware concreto.
- Evaluacion de compatibilidad: util para verificar que la pila SGLang funciona con los pesos empaquetados antes de integrarlos en un entorno de produccion.
- Pruebas de rendimiento en edge o servidor AXERA: permite medir latencia y throughput del modelo base en esta plataforma frente a alternativas en GPU.
- Integracion en pipelines internos de AXERA-TECH: adecuado para equipos que ya operan infraestructura AX8860 y necesitan un modelo MoE de gran tamano con pocos parametros activos.
- Referencia para adaptaciones similares: sirve como ejemplo de empaquetado de un modelo Qwen para un acelerador no NVIDIA con SGLang.
- Validacion de licencia: al estar bajo BSD-3-Clause, puede evaluarse para uso comercial, aunque debe verificarse la licencia del modelo base subyacente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Al tratarse de un modelo de 35B en formato MoE, el requisito depende de la cuantizacion y del soporte del acelerador AX8860, sin datos publicados.
- GPU recomendadas: el repositorio esta orientado al acelerador AXERA AX8860, no a GPU NVIDIA. No se especifican requisitos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: SGLang sobre AX8860 segun la nomenclatura del repositorio. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones suficientes para comparar con alternativas de la misma categoria. La comparacion deberia hacerse contra el modelo base Qwen3.6-35B-A3B y otros MoE de tamano similar, pero no se dispone de cifras verificables en este repositorio.

## Limitaciones y advertencias

- La model card no contiene informacion tecnica: no hay datos de arquitectura, contexto, entrenamiento ni evaluacion.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.
- Al estar orientado a un acelerador especifico (AX8860), los pesos pueden no ser portables a GPU estandar sin conversion.
- La licencia BSD-3-Clause del artefacto no garantiza que el modelo base subyacente tenga la misma licencia; debe verificarse antes de uso comercial.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas del modelo.
- No hay garantia de que el empaquetado para SGLang/AX8860 preserve el comportamiento del modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.6-35B-A3B-AX8860-SGLang
- Modelo base Qwen3.6-35B-A3B: no disponible en la informacion proporcionada
- Documentacion de SGLang: no disponible en la informacion proporcionada
- Documentacion del acelerador AXERA AX8860: no disponible en la informacion proporcionada
