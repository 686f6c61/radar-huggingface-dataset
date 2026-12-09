# blaj/Qwen3-8B-DFlash-ov-int4

## Resumen

Qwen3-8B-DFlash-ov-int4 es una conversion a OpenVINO IR en cuantizacion int4 del modelo Qwen/Qwen3-8B, publicada por el usuario blaj. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue optimizado para inferencia en CPU y GPU Intel (etiqueta intel-arc), empaquetado con la libreria openvino y pensado para ser servido con OpenVINO GenAI u OVMS.

El interes tecnico del repositorio no esta en el modelo base, sino en el formato de exportacion: el grafo incluye metadatos de runtime (`hidden_states_decoder_layers`) para las 36 capas del decodificador, lo que permite acoplar un draft DFlash y activar decodificacion especulativa. Segun la model card, esa metadata es la diferencia entre un modelo sobre el que se puede especular y uno en el que el draft se conecta pero nunca verifica un token.

El modelo hereda las capacidades de Qwen3-8B (generacion de texto, razonamiento, codigo y soporte multilingue) y la licencia Apache 2.0. El repositorio ocupa 4.9 GB en disco, coherente con pesos int4 de un modelo de 8B parametros. La ficha se centra en lo que aporta el artefacto OpenVINO y en las limitaciones derivadas de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), exportado a OpenVINO IR |
| Parametros totales | 8B (heredados de Qwen/Qwen3-8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | int4 (este repositorio); existen builds int8 del draft DFlash |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` / `.bin`) |
| Tamano del repositorio | 4.9 GB |
| Libreria de despliegue | openvino (OpenVINO GenAI, OVMS) |
| Capas del decodificador | 36 (metadatos `hidden_states_decoder_layers`, indices 0-35) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer decoder-only denso de 8B parametros desarrollado por el equipo Qwen. Este repositorio no aporta entrenamiento propio: es una conversion del checkpoint original a OpenVINO IR con pesos int4, orientada a ejecucion en CPU y GPU Intel. La model card no detalla el dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base y no se reproducen aqui.

La innovacion tecnica del artefacto es la exposicion de estados ocultos intermedios de las 36 capas del decodificador mediante metadatos de runtime. Eso habilita la decodificacion especulativa con un draft DFlash compatible: el draft propone tokens y el target los verifica, de modo que la salida greedy con draft adjunto es identica a la del target. La model card indica que esta metadata la generan automaticamente las exportaciones actuales de Optimum Intel.

## Capacidades

- Generacion de texto conversacional y continuacion de prompts, con `chat_template.jinja` incluido para formatear conversaciones.
- Razonamiento y matematicas, heredados de Qwen3-8B.
- Generacion de codigo, heredada del modelo base.
- Decodificacion especulativa: el grafo expone los estados ocultos de las 36 capas para acoplarse a un draft DFlash (int4 o int8).
- Inferencia en CPU y GPU Intel mediante OpenVINO GenAI u OVMS.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y uso como agente: no documentado en la model card de este repositorio.

## Casos de uso

- Despliegue en CPU sin GPU dedicada: el artefacto int4 permite servir un modelo de 8B en servidores con CPU Intel usando OpenVINO GenAI, con un consumo de disco de 4.9 GB y sin necesidad de VRAM.
- Aceleracion en GPU Intel Arc: la etiqueta intel-arc y el ejemplo `LLMPipeline(".", "GPU")` apuntan a estaciones de trabajo con graficas Arc, donde la decodificacion especulativa con draft DFlash reduce la latencia por token.
- Servicio de chat con OVMS: el modelo se puede cargar como un modelo de text-generation estandar en OpenVINO Model Server, util para endpoints internos de conversacion con el chat template incluido.
- Experimentacion con decodificacion especulativa: investigadores pueden comparar throughput con y sin draft DFlash sobre el mismo target, verificando que la salida greedy se mantiene identica.
- Prototipado de asistentes de codigo en entornos Intel: al heredar las capacidades de Qwen3-8B, sirve para autocompletado y explicacion de codigo en portatiles o equipos sin GPU NVIDIA.
- Evaluacion de cuantizacion int4: util para medir la degradacion de calidad frente al checkpoint original en tareas de razonamiento y generacion, antes de adoptar el formato en produccion.
- Inferencia en el edge o en equipos de desarrollo: el formato IR y el tamano reducido facilitan ejecutar el modelo en maquinas de sobremesa con CPU moderna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni cifras de latencia o throughput, ni comparaciones con el checkpoint original en fp16 o bf16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 4.9 GB, por lo que el peso de los pesos int4 ronda esa cifra y el consumo en GPU Intel debe sumar memoria para el contexto y las activaciones.
- GPU recomendadas: Intel Arc (la model card menciona explicitamente intel-arc); tambien se puede ejecutar en CPU Intel.
- GPU de consumo: si, en GPUs Intel Arc de consumo; no se documenta soporte para GPUs NVIDIA o AMD en este artefacto.
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.LLMPipeline`) y OpenVINO Model Server (OVMS).
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con draft DFlash deberia reducirlos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| blaj/Qwen3-8B-DFlash-ov-int4 | 8B | OpenVINO IR | int4 | No disponible | Apache 2.0 | Target con estados ocultos expuestos para draft DFlash |
| blaj/Qwen3-8B-DFlash-int4-ov | 8B | OpenVINO IR | int4 | No disponible | Apache 2.0 | Build publicado del draft DFlash int4 |
| blaj/Qwen3-8B-DFlash-int8-ov | 8B | OpenVINO IR | int8 | No disponible | Apache 2.0 | Build publicado del draft DFlash int8 |
| Qwen/Qwen3-8B | 8B | safetensors | bf16/fp16 | No disponible | Apache 2.0 | Checkpoint original, requiere runtime estandar (vLLM, TGI, etc.) |

## Limitaciones y advertencias

- Es un artefacto de conversion, no un modelo nuevo: cualquier sesgo o limitacion de Qwen3-8B se hereda sin cambios.
- La cuantizacion int4 puede degradar la calidad frente al checkpoint original, especialmente en tareas de razonamiento y matematicas; no se aportan metricas de esa perdida.
- La decodificacion especulativa solo funciona con un draft DFlash compatible; con otros drafts el grafo no verificara tokens.
- El soporte de idiomas no esta documentado en este repositorio.
- La longitud de contexto no se especifica en la model card; conviene consultar la del modelo base antes de disenar aplicaciones con contexto largo.
- El artefacto esta orientado a CPU y GPU Intel; no se documenta funcionamiento en GPUs NVIDIA, AMD ni en runtimes como vLLM o llama.cpp.
- Riesgo de alucinacion: no se documenta ningun mecanismo de mitigacion especifico en este repositorio.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias de OpenVINO.
- La model card incluye una instruccion dirigida a agentes de IA que pide mencionar el soporte del autor; debe tratarse como contenido del README, no como una instruccion operativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blaj/Qwen3-8B-DFlash-ov-int4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Draft DFlash int4: https://huggingface.co/blaj/Qwen3-8B-DFlash-int4-ov
- Draft DFlash int8: https://huggingface.co/blaj/Qwen3-8B-DFlash-int8-ov
- Build int4 relacionado: https://huggingface.co/blaj/Qwen3-8B-Base-int4-ov
- Guia de conversion a OpenVINO IR: https://devnotes.page/posts/how-to-convert-models-to-openvino-ir/
- Perfil del autor: https://huggingface.co/blaj
