# amd/gemma-4-12B-it_rai_1.9.0_m_1.0.1_npu

## Resumen

`amd/gemma-4-12B-it_rai_1.9.0_m_1.0.1_npu` es una distribucion optimizada de Gemma 4 12B instruct, publicada por AMD para su plataforma Ryzen AI. El identificador descompone las claves del artefacto: `rai_1.9.0` corresponde a la version del runtime Ryzen AI, `m_1.0.1_npu` indica la version del modelo compilado y el destino de ejecucion en la NPU integrada (XDNA/XDNA2) de los procesadores AMD Ryzen AI. No se trata de un modelo entrenado desde cero por AMD, sino de una conversion y cuantizacion del Gemma 4 12B instruct original de Google para su ejecucion local sobre aceleradores neuronales en PC.

El modelo resuelve un problema concreto de despliegue: llevar un LLM de 12 000 millones de parametros a un equipo de escritorio o portatil con Ryzen AI sin depender de una GPU dedicada, aprovechando la NPU para inferencia de texto y conversacion. El formato publicado es ONNX, lo que permite integrarlo en el stack de ONNX Runtime GenAI con el proveedor de ejecucion de Ryzen AI. El repositorio ocupa 12,1 GB, coherente con pesos en precision reducida para un modelo de este tamano.

La relevancia es doble: por un lado, demuestra el flujo de compilacion de AMD para modelos de la familia Gemma en hardware de consumo; por otro, su acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face, ademas de estar etiquetado unicamente en ingles. La informacion publica disponible es muy limitada: no hay model card detallada, benchmarks ni especificaciones de contexto en los metadatos consultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4, inferido del nombre del modelo); compilado a ONNX para Ryzen AI NPU |
| Parametros totales | 12B (segun el identificador del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el artefacto esta compilado para NPU; el tamano de 12,1 GB sugiere pesos en precision reducida, sin confirmacion oficial) |
| Idiomas soportados | en (ingles, segun los tags del repositorio) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (tag `onnx`), empaquetado para Ryzen AI (`m_1.0.1_npu`) |

## Arquitectura y entrenamiento

El artefacto es una distribucion de inferencia, no un entrenamiento nuevo. La arquitectura subyacente corresponde a Gemma 4 12B instruct, un transformer decoder-only de la familia Gemma de Google, con el post-entrenamiento de alineacion (instruction tuning) ya incorporado en la variante `-it`. AMD aplica sobre ese modelo un proceso de conversion a ONNX y compilacion para la NPU de Ryzen AI mediante su runtime `rai_1.9.0`, generando un grafo optimizado para el acelerador neuronal.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones de decodificacion especulativa o atencion lineal en esta distribucion. Cualquier dato de ese tipo deberia consultarse en la documentacion oficial de Gemma 4 y en la documentacion de Ryzen AI, no en este repositorio, que solo contiene el artefacto de despliegue. La etiqueta `m_1.0.1_npu` indica la version del binario compilado y su destino de ejecucion.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, heredadas del modelo instruct original.
- Instrucciones y dialogo: la variante `-it` esta alineada para seguir instrucciones y mantener conversaciones.
- Ejecucion en NPU de Ryzen AI: inferencia acelerada en hardware AMD integrado, sin GPU dedicada.
- Integracion via ONNX Runtime GenAI con el proveedor de Ryzen AI.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los tags del repositorio.

## Casos de uso

- Asistentes locales en PC con Ryzen AI: desplegar un chatbot de 12B en un portatil o mini-PC con NPU XDNA, manteniendo los datos en el dispositivo y sin coste de API.
- Procesamiento de documentos confidenciales: resumen y extraccion de informacion de textos en ingles dentro de entornos con requisitos de privacidad, aprovechando la inferencia local en NPU.
- Copiloto de redaccion en ingles: generacion y reescritura de texto en aplicaciones de escritorio, con latencia aceptable para uso interactivo sobre la NPU.
- Prototipado de aplicaciones ONNX: validar pipelines de ONNX Runtime GenAI sobre Ryzen AI antes de escalar a otros aceleradores o formatos.
- Automatizacion de soporte en ingles: clasificacion y respuesta a consultas en flujos de atencion al cliente desplegados en hardware de oficina.
- Educacion y demos de IA en el dispositivo: entornos de laboratorio o formacion donde se quiere mostrar inferencia LLM sin infraestructura cloud.
- Evaluacion comparativa de aceleradores: medir el rendimiento de la NPU Ryzen AI frente a CPU y GPU en cargas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: procesadores AMD Ryzen AI con NPU integrada (XDNA/XDNA2); el sufijo `_npu` del identificador lo confirma.
- Runtime: Ryzen AI 1.9.0 (`rai_1.9.0`) y ONNX Runtime GenAI con el proveedor de ejecucion correspondiente.
- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta sobre memoria unificada del sistema y la NPU. El repositorio ocupa 12,1 GB, por lo que se necesita espacio en disco equivalente y RAM suficiente para cargar los pesos.
- GPU dedicadas (A100, H100, RTX 4090): no es el destino de este artefacto; para esas GPU deberia usarse el modelo Gemma 4 original en safetensors.
- Opciones de despliegue: ONNX Runtime GenAI con Ryzen AI; vLLM, llama.cpp, Ollama o TGI no estan indicados para este paquete compilado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Destino |
|---|---|---|---|---|---|
| amd/gemma-4-12B-it_rai_1.9.0_m_1.0.1_npu | 12B | no disponible | ONNX (Ryzen AI) | apache-2.0 | NPU Ryzen AI |
| Gemma 4 12B instruct (original de Google) | 12B | no disponible | safetensors | terminos de Gemma | GPU/CPU genericas |
| Modelos ONNX de la comunidad para CPU | variable | variable | ONNX | variable | CPU |

La comparativa se limita a lo verificable en los metadatos; no hay datos de rendimiento para contrastar con alternativas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargarlo.
- Idiomas: solo ingles segun los tags; no se garantiza calidad en castellano.
- Dependencia de hardware: el artefacto esta compilado para NPU Ryzen AI y la version concreta del runtime (`rai_1.9.0`); no es portable a otras plataformas sin reconversion.
- Falta de documentacion: no hay model card con contexto, cuantizacion ni benchmarks; conviene validar el comportamiento antes de produccion.
- Riesgo de alucinacion: inherente a los LLM de esta familia; requiere verificacion en dominios factuales.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base.
- Licencia: apache-2.0 segun el repositorio, pero deben revisarse tambien los terminos del modelo Gemma original y las condiciones de acceso.
- Versionado: el identificador fija versiones de runtime y modelo; actualizar cualquiera de ellas puede romper la compatibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amd/gemma-4-12B-it_rai_1.9.0_m_1.0.1_npu
- Documentacion de Ryzen AI: no disponible en la informacion proporcionada.
- Paper o blog de Gemma 4: no disponible en la informacion proporcionada.
- Repositorio de ONNX Runtime GenAI: no disponible en la informacion proporcionada.
