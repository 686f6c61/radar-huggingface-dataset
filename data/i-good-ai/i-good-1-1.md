# i-good-ai/I.Good-1.1

## Resumen

I.Good-1.1 es una modelo de lenguaje de 4,5 millones de parametros desarrollada por el usuario i-good-ai y publicada bajo licencia Apache 2.0. Se trata de un experimento educativo de entrenamiento desde cero, sin fine-tuning ni LoRA, que reproduce la arquitectura Llama a una escala minima: 2 capas, 4 cabezas de atencion, dimension oculta de 128 y ventana de contexto de 512 tokens. Su relevancia no reside en el rendimiento, sino en documentar un pipeline completo y reproducible de entrenamiento sobre CPU.

El modelo se entreno exclusivamente sobre un Intel Xeon E5-2690 v4 de 28 hilos, sin GPU, durante aproximadamente 45 minutos, partiendo de 10.000 dialogos en ruso (unos 834.000 tokens) y un tokenizador BPE propio de 32.000 tokens. El resultado es una modelo conversacional en ruso que apenas construye frases coherentes y que presenta un loss final de aproximadamente 5,20, lo que refleja un ajuste muy limitado incluso sobre su propio corpus.

Por su tamano y calidad, I.Good-1.1 debe entenderse como una pieza didactica y no como una herramienta de produccion. Es util para estudiar el proceso completo de entrenamiento de una LM (tokenizacion, formato de dialogos, conversion a GGUF) y como linea base minima en experimentos academicos o de docencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only), compatible con Llama |
| Parametros totales | 4.522.624 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF (unica distribucion publicada; no se detallan variantes Q4/Q8) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (model.gguf); no se publican safetensors |
| Capas (n_layer) | 2 |
| Cabezas de atencion | 4 |
| Dimension oculta | 128 |
| Dimension MLP | 384 |
| Tokenizador | BPE propio, 32.000 tokens |
| Loss final de entrenamiento | ~5,20 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo Llama con 2 capas, 4 cabezas de atencion, hidden size de 128 y MLP de 384. No incorpora mecanismos avanzados como atencion lineal, decodificacion especulativa ni mezcla de expertos; se trata de una implementacion minima y autocontenida. El tokenizador BPE se entreno especificamente para el corpus, con un vocabulario de 32.000 tokens, y el formato de dialogo emplea las etiquetas `<|user|>`, `<|assistant|>` y `<|endoftext|>`.

El entrenamiento se realizo desde cero sobre 10.000 dialogos en ruso (aproximadamente 834.000 tokens) usando un Intel Xeon E5-2690 v4 de 28 hilos, sin GPU, durante unos 45 minutos. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion; el objetivo era completar el pipeline (parseo de dialogos, entrenamiento del tokenizador, entrenamiento del modelo y conversion a GGUF). El loss final de ~5,20 y el reducido volumen de datos apuntan a un ajuste limitado y a cierto sobreajuste sobre el corpus.

## Capacidades

- Generacion de texto conversacional breve en ruso, con respuestas de una o pocas frases.
- Construccion de frases gramaticalmente reconocibles en algunos casos, segun ejemplos de la model card.
- Formato de dialogo basado en turnos mediante las etiquetas `<|user|>` y `<|assistant|>`.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Multilingue: no; unicamente ruso.
- Capacidad de continuacion de texto dentro de la ventana de 512 tokens.

## Casos de uso

- Docencia sobre entrenamiento de LM: sirve para explicar de principio a fin como se pasa de un corpus de dialogos a un modelo GGUF ejecutable, incluyendo el entrenamiento del tokenizador BPE y el formateo de turnos.
- Linea base en experimentos academicos: util como referencia minima para comparar tecnicas de tokenizacion, curricula de datos o ajustes de arquitectura en modelos de menos de 10M de parametros.
- Pruebas de pipelines de inferencia en CPU: al ser tan pequena, permite validar integraciones con KoboldCPP, llama.cpp u otras herramientas sin consumir recursos de GPU.
- Demostracion de conversion a GGUF: ejemplo practico para verificar el flujo de exportacion de pesos a formato GGUF y su carga en runtimes compatibles.
- Pruebas de robustez y alucinacion: su tendencia a generar caracteres aleatorios o a confundir roles la hace util para estudiar fallos tipicos en modelos pequenos y desalineados.
- Prototipado de interfaces conversacionales: permite montar un chatbot de prueba en ruso con contexto corto para validar la capa de UI antes de migrar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta un loss final de entrenamiento de aproximadamente 5,20, sin evaluaciones sobre MMLU, HumanEval, GSM8K ni conjuntos equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantizacion GGUF; el modelo pesa unos pocos MB en disco y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) puede ejecutarlo, aunque es sobredimensionada para el modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU sin aceleracion.
- Opciones de despliegue: KoboldCPP (recomendado por el autor, con contexto 512, temperatura 0,3 y repetition penalty 1,2), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera una latencia muy baja en CPU, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| I.Good-1.1 | 4,5M | 512 | Ruso | Apache 2.0 | GGUF en Hugging Face |
| TinyLlama-1.1B | 1,1B | 2.048 | Ingles (principalmente) | Apache 2.0 | Multiples formatos |
| SmolLM-135M | 135M | 2.048 | Ingles (principalmente) | Apache 2.0 | Multiples formatos |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de I.Good-1.1 con alternativas de su categoria; la comparacion anterior se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Memoria de contexto muy limitada: 512 tokens, insuficiente para dialogos de varios turnos; olvida el inicio de la conversacion.
- Alucinacion de bytes: ante preguntas fuera del corpus puede generar caracteres aleatorios (hebreo, ideogramas) sin sentido.
- Confusion de roles: tiende a escribir la etiqueta `<|user|>` en sus propias respuestas, sin distinguir su papel de asistente.
- Sobreajuste: con un loss de ~5,20 y solo 10.000 dialogos, reproduce fragmentos del corpus y produce frases incoherentes.
- Cobertura linguistica limitada al ruso; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Sin alineacion: no se documenta RLHF ni DPO, por lo que no hay garantias de respuestas seguras o apropiadas.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la calidad del modelo hace inviable su uso en produccion.
- Requiere configuracion manual en KoboldCPP (stop sequences `<|user|>` y `<|endoftext|>`, temperatura 0,3, repetition penalty 1,2) para obtener resultados minimamente utilizables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i-good-ai/I.Good-1.1
- Repositorio del autor en Hugging Face: https://huggingface.co/i-good-ai
- KoboldCPP (runtime recomendado por el autor): https://github.com/LostRuins/koboldcpp
- llama.cpp (runtime compatible con GGUF): https://github.com/ggml-org/llama.cpp
