# MatUserMTV/I.goodV1.1

## Resumen

I.good V1.1 es una minúscula modelo de lenguaje de 4.522.624 parámetros entrenada desde cero por el desarrollador independiente MatUserMTV, publicada bajo licencia Apache 2.0 y orientada exclusivamente al ruso. No es un fine-tuning ni un adaptador LoRA sobre una base existente: el autor construyó el pipeline completo, desde el parseo de diálogos y el entrenamiento de un tokenizador BPE de 32.000 tokens hasta la conversión final a formato GGUF. La arquitectura es compatible con Llama (2 capas, 4 cabezas de atención, dimensión oculta de 128 y MLP de 384), con una ventana de contexto de solo 512 tokens.

El modelo tiene un propósito declaradamente educativo: demostrar que es posible entrenar una LM conversacional completa en CPU. Todo el entrenamiento se ejecutó en un Intel Xeon E5-2690 v4 de 28 hilos sin ninguna GPU, durante aproximadamente 45 minutos, sobre 10.000 diálogos en ruso (~834.000 tokens) con una pérdida final de entrenamiento de ~5,20.

Su relevancia no radica en el rendimiento —es muy limitado y el propio autor documenta sus "enfermedades infantiles"— sino como caso de estudio reproducible de un pipeline from-scratch de extremo a extremo en hardware de servidor convencional. Resulta útil para quienes quieran entender las etapas de tokenización, entrenamiento y empaquetado GGUF, no para aplicaciones en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only compatible con Llama |
| Parametros totales | 4.522.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (se distribuye en GGUF; el nivel de cuantizacion no se especifica) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`model.gguf`) |
| Capas (n_layer) | 2 |
| Cabezas de atencion | 4 |
| Dimension oculta | 128 |
| Dimension MLP | 384 |
| Tokenizador | BPE, 32.000 tokens |
| Perdida final de entrenamiento | ~5,20 |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only con arquitectura compatible con Llama, pero de dimensiones extremadamente reducidas: 2 capas, 4 cabezas de atención, hidden de 128 y MLP de 384, lo que arroja 4.522.624 parámetros. El tokenizador es un BPE propio de 32.000 tokens entrenado por el autor. El formato de conversación es `<|user|>...<|assistant|>...<|endoftext|>`.

El entrenamiento se realizó íntegramente en CPU (Intel Xeon E5-2690 v4, 28 hilos) durante unos 45 minutos sobre 10.000 diálogos en ruso (~834.000 tokens), alcanzando una pérdida final de ~5,20. No se menciona uso de RLHF, DPO ni ninguna técnica de alineación posterior; tampoco innovaciones como decodificación especulativa o atención lineal. El pipeline completo —parseo de datos, entrenamiento del tokenizador, entrenamiento del modelo y conversión a GGUF— fue desarrollado desde cero por el autor.

## Capacidades

- Generación de texto conversacional en ruso, en formato de diálogo de un solo turno o multi-turno corto.
- Respuesta a saludos y preguntas simples presentes en el dataset de entrenamiento.
- Construcción de frases gramaticales básicas en ruso (el autor documenta ejemplos como respuesta a "привет" o "как дела?").
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; solo ruso.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Razonamiento, código y matemáticas: no disponible a nivel funcional.

## Casos de uso

- Demostración educativa de un pipeline from-scratch: sirve para ilustrar paso a paso cómo se entrena un tokenizador BPE, se entrena una LM pequeña en CPU y se convierte a GGUF, sin necesidad de GPU.
- Pruebas de integración de GGUF en KoboldCPP: permite validar la carga de un modelo GGUF mínimo, la configuración de stop sequences (`<|user|>` y `<|endoftext|>`) y parámetros de muestreo (temperature 0.3, repetition penalty 1.2).
- Benchmark de referencia para comparar con modelos tiny propios: al ser reproducible en 45 minutos en CPU, sirve como línea base para medir mejoras de arquitectura o datos en experimentos posteriores.
- Pruebas de estrés de tokenizadores y plantillas de chat: útil para verificar el comportamiento de un tokenizador de 32.000 tokens con un vocabulario muy superior al necesario para 834.000 tokens de datos.
- Docencia sobre limitaciones de modelos pequeños: ejemplifica de forma tangible fenómenos como la confusión de roles, la alucinación de bytes y el sobreajuste con pérdidas altas.
- Validación de infraestructura de despliegue ligera: permite probar pipelines de inferencia en CPU con modelos de pocos megabytes antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la pérdida final de entrenamiento (~5,20), que no es comparable con métricas estándar como MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo cabe en CPU. Con 4,5M parámetros, el peso en FP32 ronda los 18 MB y en cuantizaciones de 4 bits unos pocos megabytes.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en sistemas sin GPU.
- Opciones de despliegue: KoboldCPP (método documentado por el autor, con contexto 512), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible; el autor no publica cifras. Por el tamaño, la latencia debería ser de milisegundos en CPU, pero no hay datos confirmados.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información recibida, y las dimensiones (4,5M parámetros, solo ruso, contexto 512) no encajan en las categorías habituales de comparación publicadas.

## Limitaciones y advertencias

- Contexto muy corto (512 tokens): el modelo olvida el inicio del diálogo a medida que avanza la conversación.
- Alucinación de bytes: ante preguntas sin respuesta en el dataset, puede generar caracteres aleatorios (hebreo, ideogramas).
- Confusión de roles: con frecuencia emite `<|user|>` en sus propias respuestas porque no distingue su papel de asistente.
- Sobreajuste: con pérdida de ~5,20, memoriza fragmentos del dataset y produce frases extrañas (el autor cita alucinaciones sobre "Yandex" y "series").
- Solo ruso: no soporta otros idiomas.
- Sin alineación: no se aplicó RLHF ni DPO, por lo que no hay garantías de comportamiento seguro o coherente.
- Licencia Apache 2.0: permite uso comercial, pero el rendimiento real hace inviable su uso en producción más allá de experimentación.
- Requiere stop sequences obligatorias (`<|user|>` y `<|endoftext|>`) en el runtime para evitar generaciones desbocadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MatUserMTV/I.goodV1.1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
