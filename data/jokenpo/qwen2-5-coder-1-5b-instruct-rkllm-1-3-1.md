# JoKenPo/Qwen2.5-Coder-1.5B-Instruct-RKLLM-1.3.1

## Resumen

Este repositorio distribuye un artefacto RKLLM preconvertedo identificado por el proveedor como un derivado cuantizado de Qwen/Qwen2.5-Coder-1.5B-Instruct, el modelo de codigo de 1.500 millones de parametros desarrollado por Qwen (Alibaba Cloud). No se trata de un modelo nuevo ni de un entrenamiento adicional, sino de una conversion de los pesos originales al formato propietario RKLLM de Rockchip, cuantizados en W8A8 y dirigidos especificamente al SoC RK3588. La redistribucion corre a cargo del usuario de Hugging Face JoKenPo y no esta afiliada a Qwen ni a Rockchip.

El interes practico de esta ficha es distinto al de un modelo convencional: aqui no se evalua una arquitectura nueva, sino la viabilidad de ejecutar un modelo de codigo de 1,5B en hardware de borde basado en NPU Rockchip. El artefacto pesa 2,1 GB en el repositorio y solo puede cargarse con el runtime RKLLM 1.3.1; no es compatible con Transformers, llama.cpp ni GGUF.

La relevancia es acotada pero real para quien despliega inferencia local en placas RK3588 (por ejemplo, SBC tipo Orange Pi 5 o Rock 5B) y necesita un modelo de codigo pequeno con plantilla Instruct. Conviene subrayar que el autor declara explicitamente que no ha realizado pruebas de inferencia, benchmarks ni mediciones de memoria o throughput sobre el artefacto redistribuido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct); empaquetada en formato RKLLM |
| Parametros totales | 1,5 mil millones (segun el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el autor indica que el limite compilado de contexto no fue suministrado) |
| Tipos de cuantizacion | W8A8 (pesos y activaciones a 8 bits), segun el nombre del fichero |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | RKLLM (`Qwen2.5-Coder-1.5B-Instruct_w8a8_rk3588.rkllm`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1,5B parametros afinado para instrucciones y especializado en codigo, desarrollado por Qwen (Alibaba Cloud). La model card de esta redistribucion no aporta detalles sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo RLHF o DPO; esa informacion corresponderia a la model card original de Qwen, no incluida aqui.

La innovacion tecnica de este repositorio no reside en el modelo, sino en el pipeline de conversion: los pesos se han transformado al formato RKLLM y cuantizado a W8A8 para su ejecucion sobre la NPU del RK3588. El autor declara que el binario se redistribuye sin modificar sus bytes, pero no proporciona el autor del conversion, la revision exacta del checkpoint original, el comando de conversion, el dataset de calibracion ni los parametros de cuantizacion. Tampoco se ha validado de forma independiente la identidad del modelo fuente ni la correccion de la inferencia.

## Capacidades

- Generacion de codigo y texto: hereda las capacidades del modelo base Qwen2.5-Coder-1.5B-Instruct, orientado a completado y generacion de codigo en multiples lenguajes.
- Seguimiento de instrucciones: el checkpoint es la variante Instruct, por lo que acepta indicaciones en formato conversacional.
- Razonamiento sobre codigo: explicacion, refactorizacion y respuesta a preguntas tecnicas, en la medida en que lo permite un modelo de 1,5B parametros.
- Tool calling y function calling: no confirmado para este artefacto; depende de la plantilla de prompt y del runtime RKLLM, y el autor no lo documenta.
- Soporte de agentes y razonamiento multi-paso: no documentado ni validado para este artefacto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el modelo base es solo texto.

## Casos de uso

- Asistente de codigo en placa RK3588: desplegar el artefacto en una SBC con RK3588 para autocompletado y generacion de fragmentos de codigo en local, sin conexion a la nube, aprovechando el bajo consumo de la NPU.
- Revision de codigo en el borde: integrar el modelo en un flujo local que detecte patrones problematicos o sugiera refactorizaciones antes de enviar cambios a un repositorio central.
- Documentacion tecnica automatizada: generar docstrings y comentarios a partir de funciones existentes en un pipeline local de CI, siempre que se revise la salida por el riesgo de alucinacion.
- Ensenanza y prototipado: usar la placa como entorno de demostracion de inferencia LLM local para estudiantes o talleres, con un modelo pequeno y licencia permisiva.
- Traduccion de pseudocodigo a un lenguaje concreto: pedir al modelo la conversion de fragmentos entre lenguajes en un entorno aislado, verificando despues el resultado con tests.
- Pruebas de concepto de despliegue en hardware Rockchip: validar el runtime RKLLM 1.3.1 y la cadena de conversion antes de invertir en modelos mayores o en hardware mas potente.
- Generacion de tests unitarios basicos: producir esqueletos de pruebas a partir de firmas de funciones, con revision humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no ha realizado pruebas de inferencia, benchmarks de calidad, mediciones de memoria ni de throughput sobre el artefacto redistribuido.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3588 (NPU integrada), segun el nombre del fichero y la model card.
- VRAM/RAM estimada: no disponible; el autor no ha medido el consumo de memoria del artefacto. El repositorio ocupa 2,1 GB.
- GPU recomendadas: no aplica; el artefacto esta pensado para la NPU del RK3588 y no para GPU convencionales.
- Compatibilidad con GPU de consumo: no; el formato RKLLM no se carga en CUDA ni en ROCm.
- Opciones de despliegue: exclusivamente el runtime RKLLM 1.3.1, siguiendo las instrucciones del proyecto oficial airockchip/rknn-llm. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han realizado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Qwen2.5-Coder-1.5B-Instruct RKLLM W8A8) | 1,5B | no disponible | RKLLM | Apache 2.0 | Hugging Face, solo RK3588 |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (original) | 1,5B | no disponible en esta ficha | safetensors | Apache 2.0 | Hugging Face, multiplataforma |
| Qwen2.5-Coder-1.5B-Instruct en GGUF (derivados de la comunidad) | 1,5B | no disponible en esta ficha | GGUF | Apache 2.0 | Hugging Face, CPU/GPU via llama.cpp |

La comparativa se limita al modelo base y a sus derivados de cuantizacion, ya que la informacion proporcionada no incluye datos de rendimiento que permitan contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El autor no ha validado la inferencia en hardware RK3588: no hay pruebas de correccion, calidad, memoria ni throughput.
- No se ha verificado de forma independiente la identidad del checkpoint original ni los parametros de cuantizacion; el dataset de calibracion y el comando de conversion no se suministraron.
- El limite de contexto compilado y la integracion del tokenizer no estan documentados; hay que comprobarlos en el dispositivo antes de depender de una longitud de contexto concreta.
- El artefacto solo funciona con RKLLM 1.3.1; usar otra version del runtime puede romper la compatibilidad.
- Riesgo de alucinacion inherente a un modelo de 1,5B parametros; el codigo generado debe revisarse y probarse antes de usarlo.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la atribucion a Qwen/Alibaba Cloud debe mantenerse y conviene revisar la licencia del modelo base original.
- El binario se distribuye sin cambios de bytes, pero la cadena de custodia desde el checkpoint original es incompleta, lo que limita su uso en entornos con requisitos de trazabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JoKenPo/Qwen2.5-Coder-1.5B-Instruct-RKLLM-1.3.1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Proyecto oficial Rockchip RKLLM: https://github.com/airockchip/rknn-llm
- Origen del binario declarado por el autor: https://drive.google.com/file/d/1EKjRwQyAJOkthD1BaYrqErEYCxYwzBpI/view
