# jakejharris/jjh-hy4-exl3

## Resumen

JJH HY4 1.0 es una cuantización de terceros (derivative work) del checkpoint completo Tencent Hy4, publicada por el usuario jakejharris. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 169.304 millones de parámetros totales según los pesos en safetensors del repositorio, y la model card del autor menciona 774B parámetros para la configuración completa servida, lo que sugiere que el recuento de safetensors del repo no cubre todos los tensores del pack final. Es un modelo multimodal: el runtime de texto se sirve desde el pack cuantizado y la torre de visión viaja aparte en BF16.

La receta está optimizada para ejecutarse en cuatro NVIDIA DGX Spark conectadas por un anillo RoCE directo, un escenario doméstico o de laboratorio pequeño. Los expertos enrutados se cuantizan a EXL3 `mul1` a 3,00 bits por peso, mientras que el tronco (atención y expertos compartidos) se empaqueta a `4b6b` en la configuración por defecto o se mantiene en BF16 en la variante "lossless trunk". El pack completo ocupa 346,31 GiB en 251 ficheros.

Su relevancia es práctica: demuestra que un modelo de escala frontera puede servirse en hardware de consumo profesional de gama alta (cuatro cajas pequeñas) con velocidades de decodificación de entre 19 y 55 tok/s según el tipo de salida, a costa de una pérdida de fidelidad respecto al checkpoint original que el propio autor documenta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión), con drafter DFly2 para decodificación especulativa |
| Parámetros totales | 169.304.156.030 (safetensors del repo); 774B según la model card para el modelo completo servido |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona pruebas de prefill a 8K, 32K y 64K) |
| Tipos de cuantización | EXL3 `mul1` a 3,00 bpw (expertos enrutados), EXL3 `4b6b` (tronco por defecto), BF16 (tronco en variante lossless, embeddings, capa densa de entrada, torre de visión), FP32 (iHC, routers, escalas) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | safetensors (pack EXL3 propio), torre de visión en BF16 en carpeta `vit-bf16/` |

## Arquitectura y entrenamiento

El modelo base Tencent Hy4 es un transformer de mezcla de expertos con atención y expertos compartidos ("tronco") más expertos enrutados por capa. Esta receta no reentrena nada: parte del checkpoint `c10c0de5` de Tencent y aplica una cuantización post-entrenamiento con EXL3. Los expertos enrutados de las capas 1 a 19 y 77 se empaquetan a 3,00 bpw solicitados (`-b 3`); los de las capas 20 a 76 usan 3,00 bpw en la receta congelada. Las escalas Hadamard enrutadas se guardan en FP16 con marcador `i32`.

La innovación técnica principal es la doble configuración desde los mismos ficheros: "full quant" (por defecto), donde tronco y expertos están empaquetados, y "lossless trunk", donde el tronco y la caché KV quedan a precisión de origen. Además, se incluye un drafter DFly2 en copia EXL3 de 4 bits para decodificación especulativa, servido por defecto, y la torre de visión se mantiene intacta en BF16 (649 tensores, 2,47 GB) para no degradar la parte visual. Las matrices `down_proj` de los expertos compartidos en las capas 75 y 76 se mantienen en BF16 en todas las configuraciones porque su entrada desborda FP16 con tokens ordinarios.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activado por defecto, controlable mediante `thinking_budget` y `reasoning_effort` (`no_think`).
- Generación de código: la model card reporta pruebas en tareas largas de programación.
- Salidas estructuradas: el benchmark de decodificación incluye una categoría "structured" con 54,58 tok/s.
- Procesamiento multimodal de imágenes mediante la torre de visión separada en BF16 (se lee en el rango 0 cuando la visión está activa).
- Decodificación especulativa con drafter DFly2 integrado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Servicio de inferencia local de gran escala: cuatro DGX Spark en anillo RoCE permiten servir un modelo de escala frontera sin depender de la nube, con 300,07 GB de pesos de texto en el pack por defecto y 79,74 GB por nodo.
- Generación de código asistida en estación de trabajo: la decodificación en modo código alcanza 37,69 tok/s de mediana en un solo stream, adecuada para autocompletado interactivo y refactorizaciones guiadas.
- Procesamiento de documentos largos con contexto extendido: el prefill a 64K tokens se mantiene en 420,89 tok/s, lo que permite analizar contratos, informes o bases de código extensas en una sola pasada.
- Extracción de datos estructurados: la categoría "structured" decodifica a 54,58 tok/s, el régimen más rápido medido, apropiado para pipelines de parsing y generación de JSON.
- Análisis de imágenes con descripción textual: la torre de visión en BF16 permite tareas de captioning, VQA o extracción de información de capturas y documentos escaneados.
- Laboratorio de investigación en cuantización: la receta publica calibración congelada, elecciones de bits por proyección y recibos en `receipts/`, lo que la convierte en una base reproducible para estudiar el impacto de EXL3 a 3 bpw en un MoE grande.
- Despliegue con razonamiento controlado: el modo thinking con presupuesto ajustable permite tareas de análisis profundo cuando la latencia no es crítica.

## Benchmarks y rendimiento

Datos de rendimiento medidos por el autor en cuatro DGX Spark con reloj de gráficos limitado a 2.200 MHz, drafts activados y thinking desactivado:

| Métrica | Valor |
|---|---|
| Prefill en frío, 8K | 467,72 tok/s |
| Prefill en frío, 32K | 444,41 tok/s |
| Prefill en frío, 64K | 420,89 tok/s |
| Decodificación un stream, código (mediana de 3) | 37,69 tok/s |
| Decodificación un stream, prosa (mediana de 3) | 19,07 tok/s |
| Decodificación un stream, estructurado (mediana de 3) | 54,58 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card incluye una tabla de fidelidad frente al checkpoint original que queda truncada en el material proporcionado.

## Requisitos de hardware

- Cuatro NVIDIA DGX Spark en anillo RoCE directo, con SSD local para los pesos y margen de memoria para la caché KV en BF16 y el índice de tokens.
- VRAM/almacenamiento: el pack completo ocupa 346,31 GiB en disco (251 ficheros); la descarga es de 371,84 GB (346,31 GiB) porque una carpeta contiene ambas configuraciones. Cada Spark aloja 79,74 GB: 75,69 GB propios y 4,05 GB compartidos por los cuatro.
- Pesos de texto servidos: 300,07 GB en full quant (3,12 bits por peso) y 331,69 GB en lossless trunk (3,45 bits por peso). El equivalente en BF16 sería de 1.539,81 GB (16,00 bits por peso).
- Torre de visión: 2,47 GB adicionales en el rango 0 cuando la visión está activa.
- No cabe en una GPU de consumo convencional (RTX 4090, 24 GB) ni en una única A100/H100 de 80 GB; el diseño está pensado para agregación de memoria entre nodos.
- Opciones de despliegue: motor propio de la receta (jakejharris/jjh-hy4-dgx-spark) con compilación fijada; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ver tabla de benchmarks. El autor advierte que las cifras se midieron antes de un arreglo de muestreo (`ef8ebb7c`) y que en la compilación corregida las peticiones greedy dieron los mismos tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JJH HY4 1.0 (esta ficha) | 169,3B en safetensors del repo; 774B según model card | no disponible | tencent-hy-license | Hugging Face, 63 descargas | Cuantización EXL3 para 4 DGX Spark |
| Tencent Hy4 (original) | no disponible | no disponible | tencent-hy-license | Hugging Face (tencent/Hy4) | Checkpoint BF16 de referencia, 1.539,81 GB en BF16 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La configuración full quant no es lossless: la salida difiere de la del tronco a precisión de origen, según reconoce el propio autor.
- El recuento de 169,3B parámetros de los safetensors no coincide con los 774B que declara la model card; conviene verificar el manifiesto `SHA256SUMS` antes de desplegar.
- El modo thinking está activado por defecto y puede consumir todo el presupuesto de respuesta (8.192 tokens en una prueba de código) antes de empezar a responder. Con temperatura 0 la tarea terminó con `thinking_budget` 4096 o `reasoning_effort` `no_think`; con temperatura 0,9 o 0,7 no terminó. Otros valores y tareas no se han medido.
- Las matrices `down_proj` de los expertos compartidos en las capas 75 y 76 desbordan FP16 con tokens ordinarios y deben permanecer en BF16; alterar esta asignación degrada la calidad.
- Licencia `tencent-hy-license` (other): es imprescindible revisar los términos antes de cualquier uso comercial; es una obra derivada sujeta a la licencia del modelo base.
- Idiomas soportados no documentados: no hay garantía de calidad fuera de los idiomas del entrenamiento original de Tencent Hy4.
- No se han publicado evaluaciones de sesgo, alucinación ni seguridad en la información disponible.
- El despliegue exige hardware específico (cuatro DGX Spark) y un motor propio; no hay integración documentada con stacks estándar de inferencia.
- La model card está truncada en la tabla de fidelidad, por lo que no se puede evaluar la degradación cuantitativa frente al original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jakejharris/jjh-hy4-exl3
- Modelo base: https://huggingface.co/tencent/Hy4/tree/c10c0de5
- Repositorio de la receta: https://github.com/jakejharris/jjh-hy4-dgx-spark
- Recibos de la receta: https://github.com/jakejharris/jjh-hy4-dgx-spark/tree/main/receipts
- Documento de hallazgos: `FINDINGS.md` en el repositorio de la receta
- Configuración de cuantización: `quant/README.md` en el repositorio de la receta
