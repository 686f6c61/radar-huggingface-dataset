# Jadro-ML/Nejtron-100M-Instruct-GGUF

## Resumen

Nejtron-100M-Instruct-GGUF es la distribucion en formato GGUF de Nejtron-1-100M-Instruct, un modelo de chat en ingles de 105.404.160 parametros desarrollado por Jadro ML. El modelo se entreno desde cero sobre cuentos infantiles sencillos (dataset TinyStories) y despues se ajusto con aproximadamente 20.000 conversaciones simples en ingles, lo que le permite saludar, responder preguntas basicas, dar consejos sencillos y contar historias cortas.

Su relevancia practica no reside en el rendimiento, sino en el despliegue: los ficheros GGUF van de 19,4 MB (Q1_0) a 211,1 MB (F16), de modo que el modelo cabe en cualquier equipo, incluido un navegador web (la demo oficial ejecuta Q4_K_M en el navegador). El repositorio publica todas las cuantizaciones que ofrece llama.cpp, desde 16 bits hasta 1 bit, con una matriz de importancia calculada sobre 1.500 de los chats de entrenamiento.

El modelo esta pensado como referencia didactica de modelos de lenguaje pequenos y como base para experimentar con cuantizacion extrema, no como un asistente de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y atencion no disponibles) |
| Parametros totales | 105.404.160 (105,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base esta en el Hub como Jadro-ML/Nejtron-1-100M-Instruct |

## Arquitectura y entrenamiento

El modelo base, Nejtron-1-100M-Instruct, es un modelo de 105,4 M de parametros entrenado desde cero por Jadro ML. El preentrenamiento se realizo sobre cuentos infantiles sencillos (etiqueta TinyStories, referencia arXiv:2305.07759), seguido de un ajuste fino de instrucciones sobre unos 20.000 chats simples en ingles. La model card no detalla numero de capas, dimensiones ocultas, tokens de entrenamiento ni si se aplicaron tecnicas como RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

Las cuantizaciones GGUF (salvo F16 y Q8_0, que no la usan) se generaron con una matriz de importancia calculada sobre 1.500 de los chats de entrenamiento. La tabla de tokens se mantiene a mayor precision en todas las cuantizaciones, lo que en un modelo tan pequeno hace que los bits por peso efectivos sean superiores a los que sugiere el nombre del tipo. Los ficheros incluyen la plantilla de chat y detienen la generacion al final de cada respuesta con el token `<|end|>`; no anteponen el token `<s>` al prompt, tal como se entreno el modelo.

## Capacidades

- Generacion de texto en ingles: saludos, respuestas a preguntas simples, consejos sencillos y cuentos cortos.
- Conversacion de un solo turno o de pocos turnos con instrucciones simples.
- Narracion de historias breves, tarea para la que el modelo base muestra un rendimiento comparable a otros modelos entrenados sobre cuentos.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidad multilingue: solo ingles.
- No se documentan capacidades de vision, audio, modo thinking ni etiquetas think.

## Casos de uso

- Prototipado de aplicaciones de chat en local: el fichero Q4_K_M (64,5 MB) permite levantar un endpoint conversacional con llama.cpp u Ollama en segundos, sin GPU, para validar plantillas de chat y flujos de la aplicacion antes de pasar a un modelo mayor.
- Demos en navegador: la demo oficial ejecuta Q4_K_M dentro del navegador; el modelo sirve para incrustar un chat funcional en una pagina web sin backend, gracias a un peso de 64,5 MB.
- Experimentos de cuantizacion extrema: el repositorio ofrece 30 variantes desde F16 hasta 1 bit, lo que permite estudiar el punto de degradacion de calidad; segun la model card, hasta IQ2_XXS sigue conversando, IQ1_M e IQ1_S escriben frases pero pierden la identidad y Q2_0 y Q1_0 estan rotos.
- Generacion de cuentos infantiles cortos: el modelo se entreno sobre cuentos simples y su modelo base obtiene una calidad de historia comparable a otros modelos entrenados con el mismo tipo de datos.
- Educacion e investigacion sobre LLM: con 105,4 M de parametros y entrenamiento desde cero, es una pieza adecuada para explicar tokenizacion, preentrenamiento, ajuste de instrucciones y cuantizacion en cursos y talleres.
- Pruebas de integracion en pipelines de llama.cpp: su tamano minimo permite ejecutar tests de humo de servidores compatibles con la API de OpenAI en entornos de CI sin recursos de GPU.
- Evaluacion comparativa de formatos GGUF: los ficheros recomendados (F16, Q8_0, Q5_K_M y Q4_K_M) permiten medir el compromiso entre tamano (211,1 MB, 112,3 MB, 75,3 MB y 64,5 MB) y calidad en un caso controlado.

## Benchmarks y rendimiento

La model card incluye graficas de perdida de validacion durante el entrenamiento, de calidad de historias evaluada a ciegas frente a otros modelos base pequenos, y de resultados en HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA. No se publican cifras numericas en la informacion disponible; la propia model card indica que, en la mayoria de benchmarks estandar, el modelo base puntua cerca del azar y que "el chat es donde Nejtron 1 se queda atras" (la seccion de resultados se corta en la informacion proporcionada). No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,1 y 0,3 GB segun la cuantizacion (F16: 211,1 MB de pesos; Q8_0: 112,3 MB; Q4_K_M: 64,5 MB; Q1_0: 19,4 MB), mas la memoria del contexto y del runtime.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer, incluida una integrada, es suficiente.
- Cabe en cualquier GPU consumer y en telefonos, Raspberry Pi y navegadores.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, y cualquier aplicacion construida sobre llama.cpp. El repositorio esta marcado como compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con 105,4 M de parametros el coste por token es minimo incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-1-100M-Instruct (GGUF) | 105,4 M | No disponible | Ingles | Apache 2.0 | Hugging Face, 30 cuantizaciones GGUF |
| GPT-2 (base, referencia citada por el autor) | 124 M (version small) | No disponible | Ingles | No disponible en la informacion | Ampliamente disponible |
| Otros modelos base entrenados en TinyStories | No disponible | No disponible | Ingles | No disponible | No disponible |

La model card afirma que los modelos base Nejtron escriben cuentos simples "aproximadamente igual de bien que otros modelos entrenados con historias, y mejor que GPT-2", y que conocen mucho menos del mundo real que los modelos comparados en benchmarks estandar. No se dispone de datos numericos de esos modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Conocimiento del mundo real muy limitado: la model card indica que en la mayoria de benchmarks estandar el modelo puntua cerca del azar.
- Riesgo alto de alucinacion y de errores factuales: se entreno sobre cuentos infantiles y chats simples, no sobre datos factuales.
- El ajuste conversacional es debil: la propia model card senala que el chat es el punto flojo del modelo.
- Solo ingles; no hay soporte multilingue.
- Longitud de contexto no documentada; no debe asumirse una ventana amplia.
- Cuantizaciones por debajo de IQ2_XXS degradan gravemente la calidad: IQ1_M e IQ1_S pierden la identidad ("I am the Mosk Cloud"), Q2_0 produce ensalada de palabras y Q1_0 repite una palabra.
- Los ficheros no anteponen `<s>` al prompt; si el runtime lo anade por defecto, hay que desactivarlo para reproducir el entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es apto para tareas de produccion que requieran fiabilidad factual.
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-100M-Instruct-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Instruct
- Demo en navegador: https://chat.jadroml.com
- Paper de TinyStories: https://arxiv.org/abs/2305.07759
