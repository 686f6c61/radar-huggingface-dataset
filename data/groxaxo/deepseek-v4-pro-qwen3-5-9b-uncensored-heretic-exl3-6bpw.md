# groxaxo/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-EXL3-6bpw

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-EXL3-6bpw es una cuantizacion EXL3 de 6 bits por peso del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, publicada por el usuario groxaxo. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos orientada a inferencia eficiente con ExLlamaV3, pensada para desplegar el modelo base en GPUs de consumo con una perdida de fidelidad respecto al original muy reducida. El nombre comercial del modelo base agrega referencias a DeepSeek y Qwen, pero la ficha tecnica del repositorio no documenta la procedencia real de los pesos originales ni su proceso de entrenamiento.

El artefacto incluye componentes adicionales al cuerpo transformer: cabecera de salida, torre de vision y capas MTP (multi-token prediction), lo que sugiere que el modelo base incorpora capacidades multimodales y decodificacion especulativa. Los embeddings se conservan en BF16 y el resto de pesos lineales principales se cuantizan a 6 bits, con las capas MTP a 4 bits. El repositorio ocupa 8,7 GB y declara 4.344.958.336 parametros reales en safetensors, aunque el nombre del modelo base indica 9B, lo que apunta a una discrepancia entre el etiquetado comercial y el conteo efectivo de tensores.

La relevancia de esta publicacion es practica: ofrece una variante lista para ExLlamaV3 y TabbyAPI con evaluaciones de divergencia KL y velocidad de generacion publicadas por el autor, lo que permite estimar el coste de cuantizar a 6 bpw frente a 5 bpw y 8 bpw. La licencia Apache 2.0 facilita su uso comercial, aunque las advertencias sobre sesgos y alucinacion del modelo base no desaparecen con la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5, segun etiqueta del modelo base); incluye torre de vision y capas MTP |
| Parametros totales | 4.344.958.336 (conteo real en safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (limite configurado en las pruebas del autor; no se valido el contexto completo) |
| Tipos de cuantizacion | EXL3 6 bpw en pesos lineales principales, cabecera y torre de vision; 4 bits en capas MTP; embeddings en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

La informacion disponible no documenta el entrenamiento del modelo base: no se especifican tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Lo que si describe el repositorio es el proceso de cuantizacion: conversion con ExLlamaV3 converter 1.6.6, codebook mul1, calibracion con un corpus empaquetado de 250 filas de 2048 tokens, escalas de salida en modo automatico y preservacion del tokenizer y la plantilla de chat originales. Los pesos de origen corresponden a la revision e4bfa83c72896cbb4990c909967d6f27bb97bac4 del modelo base, sin adaptador LoRA.

El artefacto conserva la torre de vision y las capas MTP del modelo original, lo que implica que la arquitectura subyacente soporta entrada multimodal y decodificacion multi-token. La cuantizacion no altera el limite de contexto configurado por la arquitectura, pero el consumo de memoria depende de la longitud de contexto y de que componentes se carguen. El autor advierte que las pruebas de humo registradas no constituyen un benchmark de codigo ni validan la ventana de contexto completa, la torre de vision ni las capas MTP.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat original preservada.
- Razonamiento con modo thinking habilitado en la plantilla original, mediante etiquetas think.
- Generacion de codigo, segun las pruebas de replay con ejercicios de HumanEval y TerminalBench realizadas por el autor.
- Soporte de tool calling y uso de agentes: las pruebas se ejecutaron con OpenCode en modo auto/YOLO con permisos de herramientas.
- Capacidades multimodales potenciales por la presencia de torre de vision, aunque no se validaron en las pruebas publicadas.
- Decodificacion multi-token potencial por las capas MTP, no evaluada en los resultados publicados.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en editores o CLIs tipo OpenCode para resolver ejercicios de programacion y tareas de refactorizacion, aprovechando su soporte de tool calling y su contexto configurado de 131.072 tokens. Las pruebas del autor muestran 5/10 ejercicios estrictos superados, lo que orienta su uso hacia tareas asistidas con supervision humana.
- Despliegue en GPU de consumo: con 8,7 GB de pesos en formato EXL3, cabe en GPUs de 12 GB como la RTX 3060 usada en las mediciones, lo que permite montar un servidor de inferencia personal con TabbyAPI o ExLlamaV3.
- Prototipado de agentes multi-paso: la combinacion de tool calling, modo thinking y ventana de contexto amplia permite construir pipelines de agentes que encadenen busquedas, ejecucion de codigo y verificacion, con la advertencia de validar cada paso.
- Generacion de texto conversacional: la plantilla de chat original y la licencia Apache 2.0 facilitan su uso en chatbots internos o demos de producto sin restricciones comerciales.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas de divergencia KL y throughput comparando 5, 6 y 8 bpw, lo que lo convierte en un caso de estudio util para equipos que calibren el equilibrio entre fidelidad y velocidad.
- Experimentacion con vision y MTP: aunque no validadas, la presencia de torre de vision y capas MTP permite a investigadores probar flujos multimodales o de decodificacion especulativa, asumiendo el riesgo de comportamiento no verificado.
- Fine-tuning ligero sobre la variante cuantizada no es posible directamente en EXL3; para adaptaciones conviene partir del modelo base en BF16.

## Benchmarks y rendimiento

| EXL3 | KL media (nats, menor es mejor) | Acuerdo top-1 con referencia | Aprobados estrictos | Tokens/s de generacion | Minutos tarea principal |
|---|---:|---:|---:|---:|---:|
| 8 bpw | 0,000132 | 99,54% | 5/10 | 34,9 | 45,4 |
| 6 bpw | 0,001128 | 98,38% | 5/10 | 42,4 | 47,7 |
| 5 bpw | 0,003654 | 97,74% | 5/10 | 44,7 | 42,1 |

Las metricas de KL se midieron sobre 8.192 posiciones de siguiente token, con 4.096 de prosa (WikiText-2) y 4.096 de codigo Python (HumanEval), con vocabulario completo de 248.077 tokens y cache Q8 simulado. Las pruebas de correccion usaron diez ejercicios duros de HumanEval y TerminalBench con OpenCode v2.2.7, temperatura 0,6, top-p 0,95, top-k 20, semilla 3407 y 8.192 tokens de salida por respuesta. El autor advierte que los totales de aprobados ocultan fallos distintos y no establecen correccion general equivalente, y que las mediciones son ejecuciones unicas en una RTX 3060 de 12 GB compartida. No se publicaron resultados de MMLU, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan aproximadamente 8,7 GB; con cache KV Q8 y contexto moderado, el consumo total se situa en torno a 10-12 GB. Contextos largos incrementan la memoria de forma proporcional.
- GPU recomendadas: RTX 3060 12 GB (usada en las mediciones del autor), RTX 4070 Ti, RTX 4080, RTX 4090, A100 y H100 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB de VRAM para contextos moderados; 16 GB o mas dan margen para contexto extendido.
- Opciones de despliegue: ExLlamaV3 1.6.6 o superior, TabbyAPI como backend compatible. No es compatible con llama.cpp, Ollama ni vLLM en este formato EXL3.
- Latencia y throughput: 42,4 tokens/s de generacion a 6 bpw en una RTX 3060 12 GB, frente a 34,9 tokens/s a 8 bpw y 44,7 tokens/s a 5 bpw, segun las mediciones del autor con lote de tamano 1 y chunk de 512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (EXL3 6 bpw) | 4,34B reales | 131.072 configurado | EXL3 6 bpw | Apache 2.0 | 42,4 tok/s en RTX 3060; 5/10 ejercicios estrictos |
| Mismo modelo en EXL3 5 bpw | 4,34B reales | 131.072 configurado | EXL3 5 bpw | Apache 2.0 | Mayor throughput (44,7 tok/s) y mayor divergencia KL (0,003654) |
| Mismo modelo en EXL3 8 bpw | 4,34B reales | 131.072 configurado | EXL3 8 bpw | Apache 2.0 | Menor divergencia KL (0,000132) y menor throughput (34,9 tok/s) |
| Modelo base en BF16 | no disponible | 131.072 configurado | BF16 | Apache 2.0 | Referencia de fidelidad; requiere mas VRAM |

No se dispone de datos publicados para comparar con otras familias de modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base se presenta como "UNCENSORED" y "heretic", lo que implica ausencia o reduccion de filtros de seguridad; puede generar contenido inapropiado, ofensivo o danino sin rechazo.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion a 6 bpw introduce ademas una divergencia KL media de 0,001128 nats respecto al original, que puede afectar a tareas sensibles.
- Solo se superaron 5 de 10 ejercicios estrictos de codigo en las pruebas del autor, con fallos en casos limite; no debe asumirse correccion general.
- La ventana de contexto de 131.072 tokens es el limite configurado, no una capacidad validada: las pruebas usaron un presupuesto de 80.000 tokens en OpenCode y no se ejercio el contexto completo.
- La torre de vision y las capas MTP no fueron evaluadas; su comportamiento en produccion es desconocido.
- No se documentan idiomas soportados ni sesgos conocidos del modelo base.
- El formato EXL3 limita el despliegue a ExLlamaV3 y TabbyAPI; no es portable a otros runtimes sin reconversion.
- El nombre del modelo base sugiere 9B, pero el conteo real de parametros es de 4,34B; conviene verificar la procedencia y las capacidades reales antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre la legalidad del contenido generado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/groxaxo/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-EXL3-6bpw
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Revision del modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic/tree/e4bfa83c72896cbb4990c909967d6f27bb97bac4
- Manifiesto KL: evaluation/kl-manifest.json (dentro del repositorio)
- Configuracion de conversion: conversion.json (dentro del repositorio)
- Pruebas de humo: smoke-test.json (dentro del repositorio, si esta presente)
