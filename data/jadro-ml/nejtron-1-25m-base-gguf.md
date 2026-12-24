# Jadro-ML/Nejtron-1-25M-Base-GGUF

## Resumen

Nejtron-1-25M-Base-GGUF es la distribucion en formato GGUF del modelo base Nejtron-1-25M-Base, desarrollado por Jadro-ML. Se trata de un modelo de lenguaje pequeno de 24,6 millones de parametros entrenado desde cero sobre TinyStories, un corpus de cuentos infantiles sencillos en ingles. Su proposito no es conversar ni seguir instrucciones, sino continuar textos: se le da el inicio de una historia y el modelo escribe el resto.

La relevancia de esta publicacion radica en su caracter didactico y experimental: el autor ofrece el catalogo practicamente completo de cuantizaciones de llama.cpp, desde F16 (49,5 MB) hasta 1 bit (6,5 MB), pasando por Q8_0, Q6_K, Q5_K_M, Q4_K_M e IQ. Esto lo convierte en una referencia util para comparar el efecto de la cuantizacion en modelos diminutos, donde la tabla de tokens de embeddings representa una fraccion muy alta de los pesos y altera los bits por peso efectivos.

Ademas, el modelo se puede ejecutar integramente en el navegador (la demo de chat.jadroml.com usa el archivo Q4_K_M) y los archivos GGUF estan preparados para llama.cpp, LM Studio, Ollama y similares, con compatibilidad con endpoints. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (no disponible el detalle fino en la informacion proporcionada) |
| Parametros totales | 24.648.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | en |
| Licencia | apr 2.0 | 
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors no confirmado en la informacion disponible |

Nota sobre cuantizaciones: los archivos recomendados por el autor son F16 (16,0 bits/peso, 49,5 MB), Q8_0 (8,5 bits/peso, 26,4 MB), Q5_K_M (5,8 bits/peso, 18,0 MB) y Q4_K_M (5,0 bits/peso, 15,7 MB). Las cuantizaciones fueron generadas con una matriz de importancia calculada sobre texto de entrenamiento de TinyStories (excepto F16 y Q8_0). El modelo detiene la generacion con el token de fin de historia y no anade el token de inicio en el prompt, coherente con su entrenamiento.

## Arquitectura y entrenamiento

Nejtron-1-25M-Base es un modelo de lenguaje pequeno entrenado desde cero por Jadro ML sobre el dataset TinyStories, compuesto por cuentos infantiles sencillos en ingles. El autor referencia el paper arXiv:2305.07759 (TinyStories). El modelo es un base model: predice el siguiente token y se usa para completar historias, sin etapa de ajuste por instrucciones ni de chat.

No hay informacion detallada en la ficha sobre numero de capas, dimensiones de atencion, numero de cabezas, tokens totales de entrenamiento ni composicion exacta del dataset mas alla de TinyStories. Tampoco se documenta el uso de RLHF o DPO; al ser un modelo base, no corresponde. Como innovacion practica destacable, el autor publica una matriz de importancia para las cuantizaciones y una comparativa de calidad de cuento y gramatica frente a otros modelos base pequenos, mostrando que la calidad de los datos de entrenamiento importa mas que el tamano del modelo en esta escala.

## Capacidades

- Generacion de texto en ingles por continuacion de prompt: completa cuentos infantiles sencillos.
- Generacion de historias con vocabulario y estructura gramatical simples, coherentes a escala de un cuento corto.
- Produccion de texto con fin de historia explicito (detiene la generacion al final del cuento).
- Ejecucion local en llama.cpp, LM Studio, Ollama y aplicaciones basadas en GGUF.
- Ejecucion en navegador mediante el archivo Q4_K_M (demo chat.jadroml.com).
- Capacidades multilingues: limitadas a ingles.
- Tool calling / function calling: no soportado (modelo base).
- Razonamiento multi-paso y agentes: no soportado.
- Vision, audio: no soportado.
- Chat o seguimiento de instrucciones: no soportado en la version Base.

## Casos de uso

- Generacion de cuentos infantiles: dado un inicio ("Once upon a time...") el modelo escribe una historia corta en ingles con estructuras gramaticales simples, apto para prototipos de aplicaciones educativas o de lectura para ninos.
- Pruebas de infraestructura llm: por su tamano (15,7 MB en Q4_K_M) es adecuado para validar pipelines de despliegue con llama.cpp, LM Studio, Ollama o vLLM-compatible antes de mover cargas a modelos mayores.
- Demo en navegador: ejecutar el archivo Q4_K_M dentro de WebAssembly permite ofrecer generacion de texto sin backend, util para paginas estaticas y demostraciones educativas.
- Estudio de cuantizacion: el catalogo completo de formatos (de F16 a Q1_0) permite medir la degradacion de calidad y el efecto de la matriz de importancia en un modelo donde la tabla de embeddings domina el tamano de los pesos.
- Ensenanza de conceptos de LLM: un modelo de 24,6 M de parametros entrenado en TinyStories sirve para ilustrar tokenizacion, perdida de validacion y generacion autoregresiva en cursos o talleres.
- Generacion de texto en dispositivos con recursos minimos: en su variante Q4_K_M o Q8_0 se ejecuta incluso en CPU y entornos embebidos, util para pruebas de concepto sin GPU.
- Evaluacion comparativa de base models pequenos: el autor publica comparativas ciegas frente a GPT-2 y otros modelos entrenados en cuentos, lo que hace del modelo un punto de comparacion para investigacion en modelos diminutos.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card incluye graficas (HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA frente a otros modelos base pequenos) y un grading ciego de calidad de cuentos y de chat, en el que se indica que el modelo escribe cuentos simples aproximadamente igual que otros modelos entrenados en cuentos y mejor que GPT-2, pero que en benchmarks estandar puntua cerca del azar. No se proporcionan cifras concretas extraibles.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula en F16 (49,5 MB de pesos) y entre 6,5 y 30 MB en cuantizaciones bajas; el modelo cabe en memoria de cualquier dispositivo.
- GPU recomendadas: no necesita GPU; se ejecuta en CPU moderna con baja latencia. En GPU, cualquier tarjeta consumer sirve (RTX 4090, RTX 3060, incluso iGPU).
- Caber en consumer GPU: si, en todas, y tambien en CPU y en navegador.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y aplicaciones basadas en GGUF; el autor lo presenta como compatible con endpoints; no se documenta despliegue en vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card destaca que los modelos pequenos son rapidos incluso sin tarjeta grafica, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en cuentos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-1-25M-Base-GGUF | 24,6 M | no disponible | Bueno a escala cuento; mejor que GPT-2 segun gradacion ciega del autor | Apache 2.0 | GGUF y modelo base en Hub |
| GPT-2 | 124 M | 1024 tokens (tipico) | Inferior a Nejtron en cuentos segun la model card | MIT (pesos) | safetensors, GGUF en terceros |
| SmolLM2-135M | 135 M | no confirmado | Comparado en chat; Nejtron queda por detras en chat | Apache 2.0 | safetensors, GGUF |
| TinyLlama-1.1B | 1,1 B | 2048 tokens (tipico) | Comparado en chat; Nejtron queda por detras | Apache 2.0 | safetensors, GGUF |

Los datos de esta tabla se limitan a los que aparecen en la informacion proporcionada o en conocimiento general de los modelos citados por el autor; no se dispone de cifras de benchmarks numericas comparativas en la ficha.

## Limitaciones y advertencias

- Modelo base: no sigue instrucciones ni mantiene conversaciones. No debe usarse como chatbot ni en tareas de chat sin ajuste posterior.
- Conocimiento del mundo minimo: en benchmarks estandar (HellaSwag, ARC-Easy, PIQA, BLiMP, LAMBADA) puntua cerca del azar. No es fiable para preguntas factuales, matematicas o codigo.
- Riesgo de alucinacion: presente, aunque en el dominio de cuentos infantiles el impacto es menor; fuera de ese dominio la salida puede ser incoherente.
- Idioma: solo ingles.
- Contexto: no disponible en la informacion; por su naturaleza de TinyStories es probablemente corto, por lo que no es adecuado para ventanas largas.
- Cuantizacion extrema: el archivo Q1_0 esta marcado como roto (repite una palabra sin parar). El resto, hasta IQ1_S, sigue escribiendo historias legibles segun pruebas rapidas del autor.
- Compatibilidad de prompt: el modelo espera que el prompt no empiece con el token de inicio y termina con el token de fin de historia; no anadirlo puede degradar la salida.
- Licencia comercial: Apache 2.0 permite uso comercial, pero el rendimiento limitado hace que no sea adecuado para produccion fuera de prototipos, demos o investigacion.
- Caveat de cuantizacion: la tabla de embeddings con precision alta por defecto incrementa los bits/peso efectivos respecto al nombre de la cuantizacion, lo que explica los valores de bits/peso mas altos de lo habitual.

## Enlaces

- Modelo GGUF: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper de referencia TinyStories: https://arxiv.org/abs/2305.07759
- Demo de chat en navegador: https://chat.jadroml.com
