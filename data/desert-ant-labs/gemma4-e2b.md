# desert-ant-labs/gemma4-e2b

## Resumen

Gemma 4 E2B es un modelo de lenguaje compacto de tipo "edge" (2B de parametros efectivos) desarrollado originalmente por Google DeepMind, del que Desert Ant Labs publica una conversion de pesos al formato `.antk` para su SDK de inferencia local. El modelo base es `google/gemma-4-E2B-it` (version instruction-tuned) y la conversion esta pensada para ejecucion nativa en Apple Silicon, iPhone, CUDA, Vulkan y CPU.

La propuesta de Desert Ant Labs no es un nuevo entrenamiento, sino un empaquetado optimizado: cuantizacion no lineal de 4 bits (edicion Standard NL4) y una edicion sub-4-bit (Silver) que combina 3 bits en las capas FFN con 4 bits en la atencion, reduciendo el peso activo en GPU a 1,16 GB mediante embeddings por capa mapeados en memoria. Incluye ademas cabezas de decodificacion especulativa (Assistant MTP y EAGLE-3) para acelerar la generacion.

El interes practico reside en la combinacion de tamano reducido, consumo de memoria muy bajo y velocidades de decodificacion altas en hardware de consumo, con una licencia Apache-2.0 permisiva que facilita su integracion en productos comerciales. El estado del proyecto es Beta y el repositorio no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 E2B-it; detalles internos no disponibles) |
| Parametros totales | No disponible de forma explicita; el autor indica "2B effective" |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NL4 (Standard, con embeddings PLE de 8 bits); sub-4-bit Silver (3-bit FFN AWQ+GPTQ + 4-bit NL4 en atencion) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (formato propio del SDK Desert Ant); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es una conversion del checkpoint `google/gemma-4-E2B-it` de Google DeepMind, que no ha sido entrenado por Desert Ant Labs. La arquitectura subyacente es la de Gemma 4 E2B en su variante instruction-tuned; la model card no detalla el numero de capas, dimensiones ni el regimen de entrenamiento (tokens, composicion del dataset, RLHF/DPO), por lo que esos datos figuran como no disponibles.

La innovacion tecnica del paquete reside en la cuantizacion y el runtime. La edicion Standard aplica cuantizacion no lineal de 4 bits por capa con embeddings PLE de 8 bits. La edicion Silver emplea una mezcla de 3 y 4 bits (3-bit FFN con AWQ+GPTQ y 4-bit en atencion) y mapea en memoria los embeddings por capa, de modo que solo 1,16 GB permanecen activos en GPU. Se distribuyen dos cabezas de decodificacion especulativa (Assistant MTP de 50,2 MB y EAGLE-3 de 48,9 MB) que el autor reporta con paridad greedy token a token del 100 % frente a la decodificacion no especulativa (1024/1024 tokens en escritorio, 512/512 en iPhone).

## Capacidades

- Generacion de texto y chat multi-turno (el SDK menciona sesiones multi-turno y modo de razonamiento o "thinking mode").
- Resumen de documentos y respuestas instantaneas locales.
- Razonamiento matematico: 79,00 % en GSM8K (200 problemas, greedy) con la edicion Silver.
- Generacion de codigo: 64,02 % pass@1 en HumanEval (164 problemas) con Silver; 69,51 % con Standard NL4.
- Conocimiento general: 46,84 % en MMLU (570 preguntas, 5-shot) con Silver.
- Decodificacion especulativa integrada mediante cabezas MTP y EAGLE-3.
- Ejecucion en iOS, macOS, tvOS, visionOS, Linux y Windows.
- Capacidades multimodales: no incluidas; el repositorio solo contiene pesos de texto.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de texto en movil: el modelo cabe en iPhone con 1,16 GB de memoria activa y ofrece 46-77 tok/s en decodificacion simple (62-108 tok/s con especulativa), adecuado para respuestas instantaneas sin conexion.
- Resumen local en portatiles: con 6 GB de RAM o mas, se puede resumir correo, notas o articulos sin enviar datos a la nube, lo que resulta util por privacidad.
- Autocompletado y generacion de codigo en IDE: el rendimiento de 64-69 % en HumanEval y la baja latencia permiten sugerencias de codigo en local sobre GPU de consumo.
- Chat de atencion al cliente en dispositivos: conversaciones multi-turno con modo de razonamiento, ejecutables en escritorio o movil sin infraestructura de servidor.
- Evaluacion y prototipado de pipelines de IA: el CLI `da bench` y la comparativa integrada permiten medir calidad y velocidad antes de desplegar en produccion.
- Inferencia en hardware modesto: la edicion Silver corre en AMD Radeon 780M (Vulkan) a 53,6 tok/s simples y 131,2 tok/s especulativos, habilitando despliegues en equipos sin GPU dedicada.
- Procesamiento de tareas matematicas basicas: 79 % en GSM8K lo hace viable para tutoria o resolucion de problemas escolares en local.

## Benchmarks y rendimiento

Calidad (CUDA, greedy, mismos token IDs y harness para todos los motores):

| Motor | Precision / Tamano | MMLU (570, 5-shot) | GSM8K (200, greedy) | HumanEval (164, pass@1) |
|---|---|---:|---:|---:|
| Upstream BF16 | BF16 | 47,02 % (268/570) | 81,50 % (163/200) | 68,29 % (112/164) |
| llama.cpp Q4_K_M | 4-bit (3,11 GB) | 48,60 % (277/570) | 78,00 % (156/200) | 65,24 % (107/164) |
| Desert Ant Standard (NL4) | 4-bit (3,78 GB) | 45,61 % (260/570) | 75,00 % (150/200) | 69,51 % (114/164) |
| Desert Ant Silver | Sub-4-bit (3,65 GB, 1,16 GB activos) | 46,84 % (267/570) | 79,00 % (158/200) | 64,02 % (105/164) |

Velocidad de decodificacion (B=1, edicion Silver salvo indicacion):

| Dispositivo (backend) | Simple (tok/s) | Especulativa (tok/s) | Cabeza | Memoria |
|---|---:|---:|---|---|
| NVIDIA RTX 5090 (CUDA) | 645,9 | 1.008,3 | EAGLE-3 | 4,02 GB VRAM (Standard NL4: 688,0 tok/s) |
| Apple M6 (Metal) | 118,3 | 236,6 | Assistant MTP | 1,16 GB mmap, 164 MB RAM sucia |
| Apple M3 Ultra (Metal) | 248,3 | 372,4 | Assistant MTP | 1,16 GB mmap, 399 MB RAM sucia |
| iPhone 18 Pro (Metal) | 77,7 burst (46,0 estable) | 108,4 burst (62,7 estable) | EAGLE-3 | 1,16 GB mmap, 186 MB RAM sucia |
| AMD Radeon 780M (Vulkan) | 53,6 | 131,2 | Assistant MTP | 1,16 GB mmap |

## Requisitos de hardware

- Memoria: 6 GB de RAM o mas en el dispositivo; 1,16 GB de pesos activos en GPU con la edicion Silver y 4,02 GB de VRAM en RTX 5090 con la edicion Standard.
- GPU recomendadas: NVIDIA RTX 5090 (CUDA) para maximo rendimiento; Apple M3 Ultra y M6 (Metal); AMD Radeon 780M (Vulkan); iPhone 18 Pro.
- GPU de consumo: si, la edicion Silver esta disenada para caber en iGPU y moviles; la Standard NL4 requiere mas VRAM (3,78 GB de archivo).
- Despliegue: SDK Desert Ant (Swift package `desert-ant-core` desde 7.0.0, CLI `da run` / `da bench`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; la comparativa con llama.cpp Q4_K_M es solo de referencia de calidad.
- Latencia y throughput: ver tabla de rendimiento; la decodificacion especulativa multiplica por 1,5-2,4 la velocidad simple segun dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (MMLU / GSM8K / HumanEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B-it (upstream BF16) | 2B efectivos | No disponible | 47,02 % / 81,50 % / 68,29 % | Apache-2.0 | Hugging Face (Google) |
| Desert Ant Standard NL4 | 2B efectivos (4-bit) | No disponible | 45,61 % / 75,00 % / 69,51 % | Apache-2.0 | Hugging Face (Desert Ant Labs) |
| Desert Ant Silver | 2B efectivos (sub-4-bit) | No disponible | 46,84 % / 79,00 % / 64,02 % | Apache-2.0 | Hugging Face (Desert Ant Labs) |
| llama.cpp Q4_K_M | 2B efectivos (4-bit) | No disponible | 48,60 % / 78,00 % / 65,24 % | Apache-2.0 (modelo base) | Conversion comunitaria |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos cuantizados a 4 bits y sub-4-bit (Silver) son con perdida respecto al checkpoint BF16 original; en GSM8K la edicion Standard cae 6,5 puntos frente al upstream.
- El repositorio solo contiene pesos de texto: no se incluyen los codificadores multimodales del checkpoint Gemma 4 original.
- La model card se interrumpe en la seccion de limitaciones ("Capability boundaries, factual accuracy..."), por lo que no se detallan sesgos, riesgo de alucinacion ni restricciones adicionales.
- El estado del proyecto es Beta; el SDK requiere Desert Ant 7.0.0 o superior y el formato `.antk` es propietario, lo que limita la portabilidad fuera de ese runtime.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de Google DeepMind y pueden aplicar terminos adicionales del upstream no reflejados en esta ficha.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/desert-ant-labs/gemma4-e2b
- Pesos version v0.2.0: https://huggingface.co/desert-ant-labs/gemma4-e2b/tree/v0.2.0
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- SDK Desert Ant: https://github.com/Desert-Ant-Labs/desert-ant-core
- Guia LLM del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
