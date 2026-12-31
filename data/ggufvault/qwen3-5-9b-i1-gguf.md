# ggufvault/Qwen3.5-9B-i1-GGUF

## Resumen

Qwen3.5-9B-i1-GGUF es una cuantizacion GGUF del modelo Qwen/Qwen3.5-9B, publicada por ggufvault. Se trata de una version optimizada para inferencia local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, generada mediante cuantizacion ponderada por matriz de importancia (imatrix) con los formatos IQ4_NL e IQ4_XS. El modelo base pertenece a la familia Qwen3.5 de Alibaba, con 9.650 millones de parametros (9,65B) y arquitectura Qwen3_5ForConditionalGeneration, orientada a generacion de texto conversacional y multimodal (image-text-to-text).

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 10.000 millones de parametros en hardware de consumo con cuantizaciones de 4 bits, manteniendo el chat template ChatML de Qwen con soporte de modo thinking y tool calling. El repositorio ocupa 13,0 GB e incluye el fichero de calibracion imatrix.dat, lo que facilita reproducir o auditar el proceso de cuantizacion. La licencia es Apache 2.0, permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 9,65B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con imatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 13,0 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal capaz de procesar texto e imagenes (pipeline image-text-to-text) y con plantilla de chat ChatML preparada para modo thinking. El repositorio cuantizado no aporta detalles sobre la composicion del dataset de preentrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original Qwen/Qwen3.5-9B y no estan disponibles en la informacion proporcionada.

La innovacion principal de esta publicacion es el metodo de cuantizacion: cuantizacion ponderada por matriz de importancia (imatrix) con proteccion de tensores criticos (sota_protect), calibrada con el corpus bartowski_v6 (GGUFVault v6 Hybrid, que combina chat multi-turno, tool calling, codigo y chain-of-thought). La calibracion uso 40 chunks de 512 tokens (unos 20.480 tokens) y el fichero imatrix.dat se incluye en el repositorio. El chat template (7.756 caracteres) esta embebido en cada GGUF con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional multi-turno con formato ChatML.
- Modo thinking (etiquetas think) segun la plantilla "Thinking-Ready".
- Tool calling / function calling con bloques `<tool_call>` y definicion de herramientas en el prompt de sistema.
- Capacidades multimodales de imagen y video (image-text-to-text), con tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`.
- Razonamiento matematico y generacion de codigo reforzados por el corpus de calibracion (gsm8k, instrucciones de codigo Python).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Compatible con endpoints y despliegue en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente local de escritorio: el modelo puede ejecutarse en Ollama o LM Studio con cuantizacion IQ4_XS para conversaciones multi-turno con formato ChatML, sin enviar datos a la nube.
- Atencion al cliente automatizada: el soporte de tool calling y bloques `<tool_call>` permite integrar consultas a bases de datos o APIs internas en flujos conversacionales.
- Generacion de codigo en pipelines de desarrollo: su calibracion con instrucciones Python y tool calling lo hace adecuado para asistentes de autocompletado o revision en editores y CI/CD.
- Analisis de documentos con imagenes: la arquitectura image-text-to-text permite extraer informacion de capturas, diagramas o facturas en aplicaciones de back office.
- Prototipado de agentes multi-paso: el modo thinking y el formato de herramientas facilitan cadenas de razonamiento con llamadas a funciones en entornos de investigacion.
- Evaluacion de cuantizaciones: el repositorio incluye imatrix.dat y resultados de evaluacion (tag eval-results), util para comparar calidad IQ4_NL frente a IQ4_XS en tareas de chat, codigo y matematicas.
- Despliegue en entornos con GPU limitada: al ocupar 13,0 GB el repositorio completo, las variantes de 4 bits permiten servir el modelo en tarjetas de consumo con 8-12 GB de VRAM.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks copiada de Qwen/Qwen3.5-9B (figura `qwen3.5_small_size_score.png`), pero no se transcriben valores numericos en la informacion proporcionada. No se han publicado resultados de benchmarks en texto en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repo completo pesa 13,0 GB, por lo que las variantes IQ4_NL e IQ4_XS de 4 bits deberian situarse aproximadamente en el rango de 5-6 GB de pesos, mas overhead de contexto y vision.
- GPU recomendadas: no especificadas en la informacion; por tamano, tarjetas con 8-12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) son candidatas razonables para las cuantizaciones de 4 bits.
- Cabe en GPU de consumo: previsiblemente si con IQ4_NL/IQ4_XS; no confirmado para Q8_0 o Q6_K en tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B-i1-GGUF (este) | 9,65B | no disponible | apache-2.0 | GGUF, cuantizacion iMatrix IQ4 |
| Qwen/Qwen3.5-9B (base) | 9,65B | no disponible | apache-2.0 | Pesos originales en Hugging Face |
| ggufvault/Qwen3.5-9B-GGUF | 9,65B | no disponible | apache-2.0 | GGUF con K-Quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones especificas de esta cuantizacion.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se detallan en la ficha; la plantilla ChatML no incluye restricciones de idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia.
- Caveats de produccion: la cuantizacion a 4 bits puede degradar ligeramente tareas sensibles (matematicas, codigo); se recomienda validar con el conjunto de evaluacion antes de desplegar. El soporte multimodal depende de que el runtime (llama.cpp/Ollama) implemente los tokens de vision, algo no garantizado en todas las versiones.
- El repositorio corresponde a una cuantizacion de terceros (ggufvault), no al modelo oficial de Qwen; conviene verificar la integridad de los ficheros.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/ggufvault/Qwen3.5-9B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio con K-Quants estandar: https://huggingface.co/ggufvault/Qwen3.5-9B-GGUF
- Fichero de calibracion: https://huggingface.co/ggufvault/Qwen3.5-9B-i1-GGUF/resolve/main/imatrix.dat
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
