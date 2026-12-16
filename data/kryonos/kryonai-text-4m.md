# KryonOS/KryonAI-Text-4M

## Resumen

KryonAI-Text-4M es un transformer autoregresivo de solo decodificador (estilo GPT) con 4.010.000 parametros, desarrollado por KryonOS para inferencia local en microcontroladores con recursos muy limitados, en concreto el ESP32-S3 (N16R8) con PSRAM octal de 8 MB ejecutando KryonOS. Con una longitud de contexto de 128 tokens y un vocabulario BPE de 4.096 subpalabras, el modelo esta disenado para funcionar integramente en flash y PSRAM, sin dependencia de la nube.

Su relevancia reside en el nicho: es un ejemplo de LLM sub-10M empaquetado en un formato binario propio (`.krai`) alineado a 16 bytes para los kernels SIMD de ESP-NN, con cuantizacion INT8 y escalas FP32, y con Quantization-Aware Training aplicado en el tramo final del entrenamiento. El modelo se entreno sobre 245,76 millones de tokens durante 7.500 pasos en una GPU NVIDIA L4, combinando datos conversacionales (smol-smoltalk, oasst2), problemas matematicos (orca-math-word-problems-200k) y un curriculo aritmetico sintetico.

La ficha describe un modelo experimental y de nicho, con licencia Apache 2.0, pensado para aplicaciones de chat basico y automatizacion ligera en dispositivos embebidos, no para cargas de trabajo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT) |
| Parametros totales | 4.010.000 (4M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | INT8 con escalas FP32 (formato `.krai` alineado a SIMD de 16 bytes); entrenamiento en bfloat16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.krai` (binario propio con cabecera de 64 bytes, tabla de vocabulario UTF-8 y payload de pesos alineado a 16 bytes); repositorio en PyTorch |
| Dimension oculta (`dim`) | 192 |
| Dimension intermedia FFN | 768 (4 x `dim`) |
| Capas | 6 |
| Cabezas de atencion | 6 (dimension por cabeza de 32) |
| Embeddings posicionales | Aprendidos (`wpe`) |
| Normalizacion | LayerNorm |
| Activacion | GELU |
| Vocabulario | 4.096 subpalabras BPE (pre-tokenizador por espacios) |
| Hardware objetivo | ESP32-S3 / ESP32-S3 N16R8 con PSRAM octal (8 MB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only clasica: 6 capas, dimension oculta de 192, FFN de 768 con activacion GELU, 6 cabezas de atencion de 32 dimensiones cada una, LayerNorm y embeddings posicionales aprendidos. No emplea mecanismos de atencion lineal ni decodificacion especulativa; el foco de optimizacion esta en el empaquetado binario y en la eficiencia de ejecucion sobre ESP32.

El entrenamiento se realizo en precision mixta (`bfloat16`) sobre una GPU NVIDIA L4 en Google Colab, durante 7.500 pasos, lo que supone aproximadamente 245,76 millones de tokens procesados, con un scheduler de learning rate de tipo cosine annealing. El conjunto de datos combina cinco fuentes: anclas conversacionales y de identidad de KryonOS (sobre-muestreadas), un curriculo aritmetico sintetico de 16.000 muestras (sumas, restas, multiplicaciones y divisiones), `HuggingFaceTB/smol-smoltalk`, `OpenAssistant/oasst2` (muestras mejor valoradas) y `microsoft/orca-math-word-problems-200k` filtrado para caber en la ventana de 128 tokens. Como innovaciones tecnicas destacan la aplicacion de Quantization-Aware Training con Straight-Through Estimators en el ultimo 15% del entrenamiento (desde el paso 6.375) para pre-adaptar los pesos a INT8, y un label smoothing de 0,03 para mitigar los bucles de generacion sobreconfiada tipicos de modelos por debajo de 10M de parametros. El formato `.krai` incluye una cabecera de 64 bytes con dimensiones y offsets, una tabla de vocabulario UTF-8 terminada en nulo con 4.096 entradas y un payload de pesos con relleno a fronteras de 16 bytes para aprovechar las instrucciones vectoriales de ESP32.

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada a conversaciones cortas dentro de la ventana de 128 tokens.
- Seguimiento basico de instrucciones conversacionales, entrenado con smol-smoltalk y oasst2.
- Aritmetica elemental (sumas, restas, multiplicaciones y divisiones) reforzada mediante curriculo sintetico y problemas de palabras de orca-math.
- Respuestas sobre identidad, capacidades y acciones basicas de interfaz de KryonOS, gracias a las anclas sobre-muestreadas.
- Ejecucion local en microcontrolador con PSRAM, sin conectividad de red.
- Integracion en aplicaciones JavaScript personalizadas para KryonOS.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingue: unicamente ingles.

## Casos de uso

- Chat local en dispositivo ESP32-S3: el modelo puede gestionar conversaciones cortas de una o varias interacciones dentro de los 128 tokens de contexto, ejecutandose integramente en PSRAM sin salida a red, lo que resulta adecuado para prototipos de asistente de bolsillo y demos de IA en microcontrolador.
- Automatizacion de interfaz en KryonOS: las anclas de identidad y acciones de UI permiten que el modelo responda a preguntas del tipo "que puedes hacer" o "abre el chat" y active comandos basicos desde la app Local AI Chat.
- Asistencia aritmetica embebida: con el curriculo sintetico y orca-math, el modelo puede resolver operaciones y problemas de palabras sencillos en dispositivos sin conexion, util en calculadoras inteligentes o herramientas de campo.
- Educacion y prototipado: sirve como banco de pruebas para ensenar conceptos de transformers, cuantizacion INT8 y despliegue en microcontroladores, dado su tamano reducido y su formato binario documentado.
- Desarrollo de aplicaciones JavaScript en KryonOS: los desarrolladores pueden integrar el modelo en apps propias mediante la documentacion de KryonOS, por ejemplo para generar respuestas contextuales en menus o asistentes de configuracion.
- Investigacion en eficiencia energetica: al ejecutarse en un ESP32-S3 con PSRAM, permite medir consumo y latencia de inferencia de un LLM real en un microcontrolador, un escenario util para estudios de edge AI.
- Filtrado y clasificacion de texto muy corto: con 128 tokens de contexto y vocabulario de 4.096 subpalabras, puede emplearse en tareas de etiquetado o respuesta breve en pipelines embebidos donde no cabe un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el modelo pesa aproximadamente 4 MB en INT8 (4,01M parametros x 1 byte) mas escalas FP32 y la tabla de vocabulario; el repositorio completo ocupa 0,1 GB. En ESP32-S3 N16R8 se ejecuta desde PSRAM octal de 8 MB.
- GPU recomendadas: no aplica para inferencia objetivo; el entrenamiento se realizo en una NVIDIA L4 (Google Colab). Para experimentacion en escritorio, cualquier GPU consumer moderna es sobrada.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual e incluso en CPU, dado su tamano de 4M de parametros.
- Opciones de despliegue: en dispositivo, mediante el formato `.krai` y la app Local AI Chat de KryonOS, o integrado en apps JavaScript de KryonOS. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KryonAI-Text-4M | 4,01M | 128 tokens | Ingles | Apache 2.0 | Hugging Face, formato `.krai` para ESP32-S3 |
| SmolLM2-135M | 135M | no disponible en esta ficha | no disponible | no disponible | Hugging Face |
| TinyStories-1M / 33M | 1M-33M | no disponible en esta ficha | Ingles | no disponible | Hugging Face |
| GPT-2 small | 124M | 1.024 tokens | Ingles | no disponible | Hugging Face |

La comparativa se limita a ordenes de magnitud: KryonAI-Text-4M es aproximadamente 30 veces menor que SmolLM2-135M y GPT-2 small, y esta especificamente empaquetado para microcontroladores, una categoria en la que los modelos publicados son escasos. No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (128 tokens): no admite conversaciones largas ni documentos; las respuestas se truncan o pierden coherencia fuera de ese limite.
- Solo ingles: no hay soporte multilingue, por lo que no es adecuado para usuarios en castellano u otros idiomas.
- Riesgo alto de alucinacion: con 4M de parametros y 245,76M de tokens de entrenamiento, el conocimiento factual es minimo; el propio autor aplica label smoothing para contener bucles de generacion, lo que indica fragilidad en la coherencia.
- Sesgos: los datasets de origen (smol-smoltalk, oasst2, orca-math) introducen sesgos propios de datos conversacionales en ingles; no se documentan analisis de sesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el formato `.krai` y la app Local AI Chat dependen de KryonOS; verificar terminos de la plataforma antes de distribuir.
- Dependencia de PSRAM: el dispositivo debe tener PSRAM para cargar el modelo; sin ella no es ejecutable.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con fecha de creacion en 2026; se trata de un proyecto reciente y sin validacion externa publicada.
- No apto para produccion general: no hay benchmarks, ni soporte de tool calling, ni integracion con frameworks de inferencia estandar (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Hugging Face: https://huggingface.co/KryonOS/KryonAI-Text-4M
- Descarga directa del modelo `.krai`: https://huggingface.co/KryonOS/KryonAI-Text-4M/resolve/main/kryonai-text-4m.krai
- Documentacion de KryonOS: https://kryonos.harislab.tech/docs
- Documentacion de modelos de texto on-device: https://kryonos.harislab.tech/docs/on-device-ai/text-models
