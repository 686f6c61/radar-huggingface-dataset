# needmorevramog/Qwen4-35B-A3B-FITQ-4.0bpw

## Resumen

Qwen4-35B-A3B-FITQ-4.0bpw es una cuantizacion del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen, publicada por el usuario needmorevramog. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones activos por token, capaz de procesar texto e imagenes (pipeline image-text-to-text). Esta version emplea el formato propietario FITQ 1.0 con un objetivo de 4 bits por peso (4.0 bpw), lo que reduce el checkpoint original en BF16 a 30,17 GB en disco.

La relevancia de esta ficha radica en que demuestra que un modelo MoE multimodal de 35B puede servirse en una unica GPU de consumo de 24 GB (RTX 3090) con contexto de 128K, gracias a una combinacion de cuantizacion selectiva por capa, una tabla de embeddings n-grama de 4 bits mantenida en RAM del sistema y decodificacion especulativa mediante cabecera MTP integrada. El formato FITQ 1.0, el conversor y el decodificador de referencia los mantiene el proyecto Morrowmake/fitq.

El modelo base Qwen4-35B-A3B se distribuye bajo licencia Apache 2.0, y esta cuantizacion conserva la misma licencia. No se dispone de informacion publica sobre benchmarks del modelo base en la informacion proporcionada, por lo que las metricas presentadas se limitan a la fidelidad de la cuantizacion frente al BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet + atencion completa), vision tower y cabecera MTP |
| Parametros totales | 35B (34,0B en parametros de texto segun la model card) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 128K (131.072 tokens, segun el ejemplo de despliegue) |
| Tipos de cuantizacion | FITQ 1.0 a 4.0 bpw (trellis t3-t6 por capa y experto, 4,16 bits/peso medio en texto); activaciones INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (un unico archivo `model.fitq`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 35B parametros totales y 3B activos, que combina capas de atencion con proyecciones Gated DeltaNet (un mecanismo de estado lineal) y dispone de una torre de vision para entrada image-text-to-text. Incluye una cabecera MTP (multi-token prediction) que actua como drafter para decodificacion especulativa sin necesidad de un modelo auxiliar. La model card menciona tambien "hyper-connection mixers" y proyecciones PLE entre los componentes que se mantienen en BF16 exacto.

Esta cuantizacion FITQ 1.0 aplica un esquema de precision mixta: las capas del decoder usan codigos trellis t3 a t6 elegidos por capa y por experto enrutado segun sensibilidad medida (4,16 bits/peso medio sobre los 34,0B parametros de texto); las proyecciones de atencion y Gated DeltaNet usan t4-t6 y 8 bpw; los expertos compartidos, mixers, routers y normas se mantienen en BF16 exacto; la cabeza de salida y la torre de vision van a 8 bpw; y la tabla de embeddings n-grama de 4 bits (10,56 GB) se mantiene en RAM del sistema, nunca en VRAM. La calibracion se realizo con 632 filas de 2.048 tokens (1,29M tokens) en formato chat de Qwen4, con respuestas generadas por el propio modelo BF16 (675K tokens) y cobertura de chat, codigo, tool calls, tareas agenticas, razonamiento, multilingue, salida estructurada y contexto largo, con thinking activado y desactivado. No se detalla en la informacion disponible el volumen total de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 128K tokens.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text) mediante torre de vision cuantizada a 8 bpw.
- Razonamiento con modo thinking activable y desactivable (la calibracion cubre ambos modos).
- Generacion de codigo y salida estructurada (cubierto en el dataset de calibracion).
- Tool calling y function calling (incluido en la calibracion).
- Tareas agenticas y razonamiento multi-paso.
- Capacidades multilingues (la calibracion incluye datos multilingues; los idiomas concretos no estan disponibles).
- Decodificacion especulativa integrada mediante cabecera MTP, con opcion de usar el drafter DFlash2 externo.

## Casos de uso

- Asistente conversacional de contexto largo: con 128K tokens de ventana puede mantener conversaciones multi-turno extensas o procesar documentos completos sin truncar, adecuado para atencion al cliente o analisis de contratos.
- Analisis de imagenes y documentos: al ser image-text-to-text, permite extraer informacion de capturas, diagramas o formularios combinados con texto en un mismo prompt.
- Generacion de codigo en produccion: soporta tool calling y salida estructurada, lo que facilita integrarlo en pipelines de CI/CD o asistentes de IDE que invocan funciones externas.
- Agentes autonomos multi-paso: la combinacion de razonamiento, tool calling y contexto largo lo hace apto para orquestar tareas que requieren varias llamadas a herramientas manteniendo el estado.
- Despliegue en hardware de consumo: al caber en una RTX 3090 de 24 GB con 128K de contexto y KV cache de 8 bits (unos 19,6 GiB de VRAM), sirve para prototipado local y entornos de desarrollo sin GPU de datacenter.
- Procesamiento por lotes de bajo coste: la cuantizacion a 4 bpw y la decodificacion especulativa reducen el coste por token en servicios de inferencia con restricciones de VRAM.
- Razonamiento con thinking controlable: util en tareas de matematicas o logica donde conviene activar el modo thinking, y en respuestas rapidas donde conviene desactivarlo.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base. Solo se publican metricas de fidelidad de la cuantizacion frente al BF16 original, medidas con `fitq eval` sobre un conjunto de chat reservado de 164 filas de 4.096 tokens (135.985 posiciones), con activaciones INT8:

| Metrica | FITQ 4.0 bpw | BF16 batch size 2 (suelo de ruido) |
|---|---|---|
| Mismo token top-1 que BF16 | 95,47% | 97,61% |
| KLD media | 0,0372 | 0,0116 |
| KLD percentil 95 | 0,161 | 0,055 |
| KLD percentil 99 | 0,629 | 0,210 |
| Perplejidad (BF16: 1,3266) | 1,3552 (+2,16%) | +0,03% |

La KLD es exacta sobre todo el vocabulario. La perplejidad es baja porque los tokens evaluados son respuestas escritas por el propio modelo original. La decodificacion especulativa (cabecera MTP o drafter DFlash2) no altera las salidas, ya que cada token propuesto se verifica.

## Requisitos de hardware

- VRAM estimada: unos 19,6 GiB en una RTX 3090 de 24 GB con contexto de 128K y KV cache de 8 bits, segun la model card.
- GPU recomendadas: RTX 3090 (validada por el autor); GPUs de 24 GB o mas en general. No se detallan resultados en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, al menos en RTX 3090 de 24 GB. No se confirma en GPUs de 16 GB o menos.
- RAM del sistema: necesita al menos 10,56 GB adicionales para la tabla de embeddings n-grama, que se mantiene fuera de VRAM.
- Opciones de despliegue: exclusivamente `tensorfold-native serve` con una build de TensorFold que soporte archivos FITQ de Qwen4-35B-A3B (familia Flash Next). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa con MTP o DFlash2 deberia mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de modelos comparables en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa fiable. Como referencia estructural, el propio checkpoint BF16 Qwen4-35B-A3B (35B totales, 3B activos, contexto 128K, Apache 2.0) seria la alternativa directa, con mayor precision pero mayor huella de VRAM. El drafter DFlash2 FITQ 6.00bpw del mismo autor es un complemento, no una alternativa. Cualquier comparacion con otros MoE multimodales requeriria datos que no estan disponibles.

## Limitaciones y advertencias

- Dependencia de un runtime propietario: solo se sirve con TensorFold; no hay soporte para ecosistemas estandar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- Perdida de fidelidad medible: 95,47% de coincidencia top-1 con BF16 y KLD media de 0,0372, con cola de hasta 0,629 en el percentil 99; puede afectar a tareas sensibles a la precision.
- Requiere 10,56 GB de RAM del sistema para la tabla n-grama, ademas de la VRAM; no es un modelo puramente GPU-only.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar del modelo base, arrastra los sesgos de este.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas de veracidad.
- Idiomas soportados: no estan listados; la cobertura multilingue real no puede confirmarse.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del formato FITQ por separado.
- Repositorio con 0 descargas y creado recientemente (5 de diciembre de 2026): no hay validacion comunitaria ni informes independientes de calidad.
- No hay resultados de benchmarks estandar del modelo base, por lo que su rendimiento real en tareas concretas no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/needmorevramog/Qwen4-35B-A3B-FITQ-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/needmorevramog/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Repositorio del formato FITQ (conversor y decodificador de referencia): https://github.com/Morrowmake/fitq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
