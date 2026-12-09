# Jadro-ML/Nejtron-100M-Base-GGUF

## Resumen

Nejtron-100M-Base-GGUF es la distribucion en formato GGUF del modelo base Nejtron-100M-Base, desarrollado por Jadro ML. Se trata de un modelo de lenguaje pequeno de 105.404.160 parametros entrenado desde cero sobre el dataset TinyStories, un corpus de cuentos infantiles sencillos en ingles. No es un modelo conversacional ni sigue instrucciones: es un modelo base disenado para continuar texto a partir de un inicio dado.

La relevancia de esta publicacion no reside en su capacidad bruta, sino en servir como ejemplo didactico y banco de pruebas de cuantizacion extrema. El repositorio incluye todas las variantes de cuantizacion que ofrece llama.cpp, desde F16 (211,1 MB) hasta Q1_0 (19,4 MB), pasando por tipos IQ1, IQ2, IQ3 y IQ4. El autor documenta que incluso las variantes de 1,9 bits por peso (IQ1_S) siguen generando historias legibles, lo que convierte al modelo en una referencia practica para estudiar el limite inferior de la compresion de pesos.

El modelo esta pensado para ejecutarse en llama.cpp y en las aplicaciones construidas sobre el (LM Studio, Ollama y similares). Su licencia Apache-2.0 y su reducido tamano lo hacen accesible para experimentacion en hardware muy modesto, incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla en la informacion disponible) |
| Parametros totales | 105.404.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16, Q8_0, K-quants, I-quants y Q1_0) |

## Arquitectura y entrenamiento

La model card indica que Nejtron-100M-Base es un modelo de lenguaje pequeno entrenado desde cero por Jadro ML sobre TinyStories, un dataset de cuentos infantiles simples en ingles creado por Ronen Eldan y Yuanzhi Li (paper arXiv:2305.07759). No se proporcionan detalles sobre el numero de capas, dimensiones ocultas, numero de cabezas de atencion, tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; esa informacion remite a la pagina del modelo base, no incluida en los datos disponibles.

El aspecto tecnico mas destacable de esta publicacion es el proceso de cuantizacion. Los archivos cuantizados (todos salvo F16 y Q8_0) se generaron con una matriz de importancia (importance matrix) calculada sobre texto de entrenamiento de TinyStories, lo que mejora la calidad de las variantes de baja precision. La tabla de tokens se mantiene a mayor precision en todas las variantes, lo que explica que los bits por peso reales sean superiores a los que sugiere el nombre del tipo de cuantizacion: en un modelo tan pequeno, esa tabla representa una fraccion significativa de los pesos. Los archivos detienen la generacion al final de una historia (`<|endoftext|>`) y no anaden un token `<s>` delante del prompt, replicando el esquema de entrenamiento.

## Capacidades

- Generacion de texto por continuacion: dado el inicio de una historia, el modelo escribe el resto.
- Generacion de cuentos infantiles sencillos en ingles, el dominio exacto de TinyStories.
- Capacidad de generar texto legible incluso en cuantizaciones extremas (hasta IQ1_S, 1,9 bits por peso, segun las pruebas del autor).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo conversacional: no sigue instrucciones ni mantiene dialogos.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Experimentacion con cuantizacion extrema: el repositorio permite comparar la calidad de salida entre F16 y IQ1_S sobre el mismo prompt, util para investigar los limites de la compresion de pesos con llama.cpp.
- Educacion en modelos de lenguaje: sirve para ilustrar el funcionamiento de un modelo base y la diferencia entre continuacion de texto y chat, con un coste computacional minimo.
- Pruebas de integracion de llama.cpp y aplicaciones derivadas: validar pipelines en LM Studio, Ollama u otras interfaces antes de desplegar modelos mayores.
- Generacion de cuentos sinteticos para datasets: puede producir historias infantiles simples en ingles que sirvan como datos de aumento o prueba en pipelines de generacion de datos.
- Benchmarking de hardware modesto: medir throughput y latencia en CPU o GPUs de gama baja con un modelo de 100M parametros y ficheros de hasta 19,4 MB.
- Demostraciones docentes de inferencia local: ejecutar un modelo de lenguaje completo en un portatil sin GPU, mostrando el ciclo prompt-generacion de forma reproducible.
- Pruebas de regresion de herramientas de cuantizacion: verificar que nuevas versiones de `llama-quantize` o de las matrices de importancia mantienen la coherencia en modelos de muy pocos parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una observacion cualitativa: en una prueba rapida, todas las cuantizaciones hasta IQ1_S siguieron escribiendo una historia legible, y solo Q1_0 fallo repitiendo una palabra ("fit fit fit…").

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las variantes; la F16 ocupa 211,1 MB y la IQ1_S apenas 25,8 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo esta pensado para CPU y no requiere acelerador.
- Cabe en cualquier GPU de consumo, incluida las integradas, y en Raspberry Pi y dispositivos similares.
- Opciones de despliegue: llama.cpp (`llama-completion` con `-no-cnv`), LM Studio, Ollama y cualquier aplicacion basada en llama.cpp.
- Latencia y throughput: no disponibles de forma medida; por el tamano del modelo, la generacion en CPU es viable en tiempo real, aunque no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| Nejtron-100M-Base-GGUF | 105,4 M | no disponible | Cuentos infantiles en ingles (TinyStories) | Apache-2.0 | GGUF |
| TinyStories-1M / 33M (Eldan y Li) | 1 M - 33 M | no disponible | TinyStories | no disponible en la informacion | safetensors / otros |
| Modelos base de ~100M (p. ej. GPT-2 small, 124 M) | 124 M | 1024 tokens (referencia externa) | Texto general en ingles | MIT (referencia externa) | safetensors, GGUF |

La comparacion con TinyStories-1M/33M es la mas directa por dominio de entrenamiento; la comparacion con GPT-2 small lo es por orden de magnitud. Los datos de esos modelos no forman parte de la informacion proporcionada y se indican solo como referencia de categoria.

## Limitaciones y advertencias

- No es un modelo de instrucciones: no responde a preguntas ni mantiene conversaciones; usarlo en modo chat produce resultados sin sentido.
- Entrenado exclusivamente con cuentos infantiles en ingles; su vocabulario y estilo estan muy acotados y no generaliza a otros dominios.
- Riesgo alto de alucinacion y de incoherencia fuera del dominio de TinyStories.
- Las cuantizaciones por debajo de 4 bits degradan la calidad; Q1_0 esta documentada como rota.
- Solo soporta ingles; no hay capacidades multilingues.
- Sesgos: no documentados en la informacion disponible; al derivarse de cuentos infantiles, es probable que refleje los sesgos de ese corpus.
- Licencia Apache-2.0 permite uso comercial, pero el dataset TinyStories esta bajo CDLA-Sharing-1.0, lo que conviene revisar si se redistribuyen derivados del entrenamiento.
- No apta para produccion en tareas de usuario final: su utilidad es experimental y educativa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-100M-Base-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-100M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories: https://arxiv.org/abs/2305.07759
- llama.cpp: https://github.com/ggml-org/llama.cpp
