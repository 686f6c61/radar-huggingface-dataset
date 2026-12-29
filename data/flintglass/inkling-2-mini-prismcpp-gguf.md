# flintglass/Inkling-2-Mini-PrismCpp-GGUF

## Resumen

Inkling-2-Mini-PrismCpp-GGUF es la version cuantizada en GGUF (Q4_K_M, 16,28 GB) del ajuste fino Inkling-2-Mini-PrismCpp, publicado por el usuario flintglass sobre el modelo base thinkingmachines/Inkling-2-Mini. Se trata de un especialista en C++20 de sistemas: el ajuste fino se ha entrenado sobre el corpus sintetico flintglass/PrismCpp-Hard-Corpus, donde cada solucion se valida en vivo con GCC `g++` bajo `-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG`.

El modelo resuelve un problema muy concreto: la generacion de codigo C++20 que compile sin avisos y pase pruebas unitarias ocultas con sanitizadores activos. Segun la model card, el ajuste eleva el Pass@1 en el conjunto `hard_test` (n=500) del 0,60 % al 69,00 %, y la tasa de compilacion sin avisos del 0,6 % al 87,0 %, reduciendo ademas la longitud media de salida un 37,7 %.

Es relevante ahora porque demuestra que un ajuste fino pequeno y verificado por compilador sobre un modelo abierto puede superar en una tarea de nicho a modelos mucho mayores (Gemma-4-31B-IT, GPT-OSS-120B, DeepSeek-V3.2), y porque se distribuye en formato GGUF listo para llama.cpp y Ollama con licencia Apache-2.0. El repositorio tiene 17,5 GB y los metadatos del Hub registran 26.070.385.152 parametros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base se describe como MoE en la tabla de benchmarks de la model card) |
| Parametros totales | 26.070.385.152 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Inkling-2-Mini-PrismCpp-Q4_K_M.gguf`, 16,28 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base thinkingmachines/Inkling-2-Mini mas alla de que la tabla comparativa de la model card lo etiqueta como "Inkling-2-Mini MoE". El artefacto publicado es una conversion a GGUF con cuantizacion Q4_K_M del adaptador PEFT LoRA flintglass/Inkling-2-Mini-PrismCpp (Wave 50), fusionado sobre el modelo base.

El entrenamiento se realizo exclusivamente sobre flintglass/PrismCpp-Hard-Corpus, con 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de `hard_test` retenido. La seleccion de checkpoint fue estricta sobre validacion (`best_epoch=2`). Cada solucion del corpus se verifico en vivo con GCC `g++` en modo C++20 con `-Werror`, UBSan y `_GLIBCXX_DEBUG`, tanto contra pruebas visibles como contra pruebas unitarias adversariales ocultas. El corpus se genero con profesores Apache-2.0, y la model card declara que todo el proceso es 100 % Apache-2.0. No se mencionan detalles de RLHF, DPO ni de composicion detallada del dataset mas alla de lo anterior.

## Capacidades

- Generacion de codigo C++20 orientado a sistemas: cabeceras pure-STL, estructuras concurrentes y utilidades de bajo nivel.
- Cumplimiento de compilacion estricta: el ajuste persigue compilacion sin avisos con `-Wall -Wextra -Werror`.
- Codigo compatible con UBSan y `_GLIBCXX_DEBUG`, es decir, sin comportamiento indefinido detectable ni violaciones de contenedores en modo debug.
- Razonamiento de un solo turno o conversacional (tag `conversational` en el Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad multilingue: no disponible.
- Tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de cabeceras C++20 en un pipeline de integracion continua: el modelo produce codigo que se compila con `-Werror` y UBSan, por lo que puede colocarse como paso previo a la revision humana en un flujo de CI que compile y ejecute pruebas unitarias sobre cada propuesta.
- Implementacion de estructuras de datos concurrentes: la model card lo ejemplifica con un ring buffer lock-free header-only; es adecuado porque el entrenamiento cubre precisamente utilidades de sistemas verificadas con sanitizadores.
- Reduccion de avisos en bases de codigo existentes: con una tasa de compilacion sin avisos del 87,0 % frente al 0,6 % del modelo base, sirve para reescribir fragmentos que fallan bajo `-Wall -Wextra -Werror`.
- Asistente de codigo para equipos de sistemas con requisitos de memoria y concurrencia: al generar soluciones mas cortas (1121,2 tokens de media frente a 1799,9 del base), encaja en revisiones rapidas y en entornos con presupuesto de contexto limitado.
- Evaluacion comparativa de modelos de codigo: el conjunto `hard_test` de 500 problemas con pruebas ocultas permite medir de forma reproducible Pass@1 y tasa de compilacion limpia entre candidatos.
- Despliegue local con Ollama o llama.cpp para prototipado sin GPU de gama alta: al estar en GGUF Q4_K_M, se puede ejecutar con `ollama run hf.co/flintglass/Inkling-2-Mini-PrismCpp-GGUF:Q4_K_M` en estaciones de trabajo.
- Generacion de ejercicios y pruebas de compilacion para formacion en C++ moderno: el modelo puede producir soluciones que luego se validan automaticamente con GCC y sanitizadores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto `hard_test` retenido (n=500), con la misma configuracion para el modelo base y el ajustado:

| Modelo | All-Cpp20 Pass@1 | Compilacion sin avisos | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/Inkling-2-Mini-PrismCpp (Inkling-2-Mini MoE) | 69,00 % | 87,0 % | 84,4 % | 69,0 % | 1121,2 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 61,40 % | 73,8 % | 73,6 % | 61,4 % | 1323,0 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 57,60 % | 79,4 % | 76,8 % | 57,6 % | 2090,0 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 45,80 % | 73,4 % | 66,2 % | 45,8 % | 1200,9 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 29,40 % | 50,6 % | 46,4 % | 29,4 % | 1621,9 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 25,20 % | 49,6 % | 42,8 % | 25,2 % | 1432,6 |
| Base identico (thinkingmachines/Inkling-2-Mini) | 0,60 % | 0,6 % | 0,6 % | 0,6 % | 1799,9 |

Mejora del ajuste respecto al base: +68,40 puntos de Pass@1, +86,4 puntos de compilacion sin avisos y -37,7 % de tokens de salida. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M pesa 16,28 GB; con KV cache y activaciones, el uso de memoria se situa por encima de los 16 GB, aunque la cifra exacta no esta disponible.
- GPU recomendadas: no disponibles en la model card; por tamano del fichero, una GPU de 24 GB o mas es el minimo razonable, y configuraciones de 40-80 GB permiten mayor contexto y paralelismo.
- GPU de consumo: cabe en tarjetas de 24 GB (por ejemplo, la clase RTX 4090) con contexto acotado; en tarjetas de 16 GB no cabe en su totalidad sin descarga parcial a memoria de sistema.
- Opciones de despliegue: llama.cpp (`llama-cli -hf flintglass/Inkling-2-Mini-PrismCpp-GGUF:Q4_K_M`) y Ollama (`ollama run hf.co/flintglass/Inkling-2-Mini-PrismCpp-GGUF:Q4_K_M`), ambos documentados en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Pass@1 All-Cpp20 | Compilacion sin avisos | Tokens medios | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Inkling-2-Mini-PrismCpp-GGUF (Q4_K_M) | 26.070.385.152 (pesos completos) | 69,00 % | 87,0 % | 1121,2 | Apache-2.0 | GGUF en el Hub |
| Gemma-4-31B-IT | no disponible | 61,40 % | 73,8 % | 1323,0 | no disponible | no disponible |
| GPT-OSS-120B | no disponible | 57,60 % | 79,4 % | 2090,0 | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | 45,80 % | 73,4 % | 1200,9 | no disponible | no disponible |
| Inkling-2-Mini (base sin ajustar) | 26.070.385.152 (pesos completos) | 0,60 % | 0,6 % | 1799,9 | Apache-2.0 | modelo base en el Hub |

La comparativa se limita a la tarea y conjunto evaluados por el autor (C++20 verificado con GCC, UBSan y `_GLIBCXX_DEBUG`); no hay datos de benchmarks generales para comparar en otras dimensiones.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: elevado fuera del dominio de entrenamiento; el modelo esta ajustado sobre cabeceras pure-STL y puede fallar en proyectos con varias unidades de traduccion o dependencias de terceros, que la propia model card excluye de la distribucion evaluada.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial; el corpus y el ajuste se declaran 100 % Apache-2.0, generados con profesores Apache-2.0.
- Caveats para produccion: los benchmarks son autoinformados por el autor, con distribucion sintetica y sin evaluacion independiente; el repositorio registra 0 descargas y 0 likes en el momento de la consulta; el modelo no cuenta con validacion fuera del conjunto de problemas C++20 descrito.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al adaptador original en precision completa; no se han publicado metricas de la version cuantizada frente al adaptador PEFT.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/flintglass/Inkling-2-Mini-PrismCpp-GGUF
- Adaptador PEFT LoRA de origen: https://huggingface.co/flintglass/Inkling-2-Mini-PrismCpp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
