# jadro-dev/Nejtron-25M-Base-GGUF

## Resumen

Nejtron-25M-Base-GGUF es la version cuantizada en formato GGUF del modelo Jadro-ML/Nejtron-25M-Base, un modelo de lenguaje de 24,6 millones de parametros entrenado desde cero por Jadro ML sobre el dataset TinyStories, una coleccion de cuentos infantiles sencillos en ingles. No se trata de un modelo conversacional ni de un asistente: es un modelo base puro, disenado para continuar texto a partir de un inicio de historia, sin capacidad de seguir instrucciones ni de mantener un dialogo.

El interes de esta publicacion reside en su caracter didactico y experimental: demuestra hasta donde llega un modelo diminuto cuando se entrena con un corpus muy acotado y sinteticamente simple. El repositorio recoge la practica totalidad de los tipos de cuantizacion que ofrece llama.cpp, desde F16 (49,5 MB) hasta Q1_0 (6,5 MB), pasando por variantes K-quant e I-quant, lo que lo convierte en un banco de pruebas ideal para estudiar el efecto de la compresion extrema en modelos de muy pocos parametros.

La relevancia practica es limitada en produccion real, pero es notable en entornos de investigacion sobre eficiencia, en docencia sobre arquitecturas transformer a pequena escala y en pruebas de infraestructura de inferencia local (llama.cpp, LM Studio, Ollama). Su licencia Apache-2.0 facilita cualquier uso derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles completos en la pagina del modelo base; no disponibles en esta ficha) |
| Parametros totales | 24.648.192 (24,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (original en safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 24,6 millones de parametros entrenado desde cero por Jadro ML sobre TinyStories, un dataset de cuentos infantiles en ingles generados y filtrados por Ronen Eldan y Yuanzhi Li (paper arXiv:2305.07759). TinyStories se diseno especificamente para estudiar el aprendizaje de lenguaje en regimenes de datos muy restringidos y vocabulario limitado, de ahi que modelos de pocas decenas de millones de parametros puedan producir texto gramaticalmente coherente dentro de ese dominio.

Esta publicacion concreta es una conversion a GGUF realizada con `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp. Las cuantizaciones distintas de F16 y Q8_0 se generaron con una importance matrix calculada sobre texto de entrenamiento de TinyStories, lo que mejora la fidelidad de las variantes de baja precision. La tabla de tokens se mantiene en mayor precision en todas las variantes, un detalle relevante porque en un modelo tan pequeno esa tabla representa una fraccion significativa del total de pesos y explica que los bits por peso reales sean superiores a los nominales del tipo de cuantizacion.

No se dispone en la informacion proporcionada de detalles sobre numero de tokens de entrenamiento, composicion exacta del dataset, uso de RLHF/DPO ni innovaciones arquitectonicas especificas mas alla de lo indicado.

## Capacidades

- Generacion de texto por continuacion (autocompletado de historias): el modelo recibe un inicio de cuento y escribe la continuacion hasta emitir el token `<|endoftext|>`.
- Dominio restringido a cuentos infantiles sencillos en ingles, con vocabulario y estructuras gramaticales simples.
- Cierre natural de historia: los ficheros estan configurados para detenerse al final de la historia y no anaden token `<s>` al principio del prompt, replicando el formato de entrenamiento.
- No soporta chat ni instrucciones: es un modelo base, no un modelo ajustado por instrucciones.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de vision, audio ni modo thinking.
- Multilingue: no; solo ingles.

## Casos de uso

- Docencia sobre modelos de lenguaje: sirve para ilustrar de forma tangible como un transformer de 24,6 M de parametros puede generar texto coherente en un dominio acotado, ejecutandose en cualquier portatil sin GPU dedicada.
- Pruebas de infraestructura de inferencia: al ofrecer 30 variantes de cuantizacion desde F16 hasta Q1_0, permite validar el comportamiento de llama.cpp, LM Studio u Ollama frente a precisiones extremas y comprobar umbrales de degradacion.
- Investigacion sobre cuantizacion extrema: util para estudiar como afecta la compresion a 1-2 bits por peso en modelos diminutos, donde la tabla de tokens domina el presupuesto de pesos y los efectos son distintos a los de modelos grandes.
- Generacion de cuentos sinteticos para pruebas: permite producir datos de relleno en ingles de estructura sencilla para pipelines de test, sin coste de API ni dependencia de servicios externos.
- Benchmark de latencia en hardware modesto: con 6,5-49,5 MB de pesos, se puede medir throughput y latencia en CPU, Raspberry Pi o moviles para comparar configuraciones de llama.cpp.
- Demostracion de despliegue local en entornos air-gapped: el tamano minimo (6,5 MB en Q1_0) permite incluirlo en imagenes de contenedor o firmware de demostracion sin apenas impacto.
- Ejemplo educativo de modelo base frente a modelo instruct: sirve para explicar por que un modelo entrenado solo para continuar texto no responde a preguntas ni sigue instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una prueba cualitativa: todas las cuantizaciones hasta IQ1_S seguian escribiendo una historia legible en una prueba rapida, y solo Q1_0 se rompio (repetia una misma palabra de forma continua).

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente despreciable; el fichero mas grande (F16) ocupa 49,5 MB y el mas pequeno (Q1_0) 6,5 MB, por lo que cabe holgadamente en cualquier GPU consumer, iGPU o incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre es suficiente; no requiere A100, H100 ni RTX 4090. Funciona en GTX 1050, iGPU Intel/AMD, Apple Silicon y similares.
- Cabe en consumer GPU: si, en todas; tambien en Raspberry Pi, moviles y entornos embebidos.
- Opciones de despliegue: llama.cpp (via `llama-completion` con `-no-cnv`), LM Studio, Ollama y cualquier aplicacion basada en llama.cpp que acepte GGUF. No es compatible con vLLM ni TGI en su forma GGUF estandar.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo, la generacion en CPU moderna deberia ser de cientos a miles de tokens por segundo, pero no se aportan cifras verificadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Nejtron-25M-Base-GGUF | 24,6 M | no disponible | en | Apache-2.0 | GGUF | Base, solo TinyStories, sin chat |
| Modelos TinyStories tipicos (p. ej. variantes de 1-30 M) | 1-30 M | variable | en | variable | safetensors/GGUF | Mismo dominio y dataset; comparativa directa por tamano y tarea |
| Modelos instruct pequenos (p. ej. Qwen2.5-0.5B-Instruct, SmolLM2-135M-Instruct) | 135-500 M | varios miles de tokens | multi | Apache-2.0 / otras | safetensors/GGUF | Conversacionales, siguen instrucciones; no comparables en dominio pero si como alternativa practica |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde a preguntas, no mantiene dialogos y no sigue comandos; usarlo en modo chat produce resultados incoherentes.
- Dominio muy restringido: entrenado solo con cuentos infantiles en ingles; fuera de ese registro genera texto degenerado o sin sentido.
- Solo ingles: no soporta castellano ni otros idiomas.
- Riesgo de alucinacion y repeticion: en cuantizaciones extremas (Q1_0 confirmado) el modelo se rompe y repite palabras; en general, la coherencia decae con precisiones muy bajas.
- Sesgos: no documentados en la informacion disponible; al derivar de un dataset sintetico de cuentos infantiles, los sesgos esperables son los del generador de TinyStories, no evaluados aqui.
- Contexto: no se especifica la longitud de contexto; asumir ventanas cortas y no disenar flujos que dependan de contexto largo.
- Licencia: Apache-2.0 permite uso comercial, pero el dataset TinyStories esta bajo CDLA-Sharing-1.0, lo que conviene revisar si se redistribuyen datos derivados.
- No apto para produccion real de cara a usuario final: su utilidad es experimental, educativa y de pruebas de infraestructura.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jadro-dev/Nejtron-25M-Base-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-25M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories: https://arxiv.org/abs/2305.07759
- llama.cpp: https://github.com/ggml-org/llama.cpp
