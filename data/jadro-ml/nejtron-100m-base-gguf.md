# Jadro-ML/Nejtron-100M-Base-GGUF

## Resumen

Nejtron-100M-Base-GGUF es la distribucion en formato GGUF del modelo base Jadro-ML/Nejtron-1-100M-Base, un modelo de lenguaje de 105,4 millones de parametros entrenado desde cero por Jadro ML sobre el conjunto de datos TinyStories, que contiene cuentos infantiles sencillos en ingles. El modelo es un modelo base: dada una frase inicial, continua la historia, pero no mantiene conversaciones ni sigue instrucciones.

La relevancia de esta publicacion reside en su caracter didactico y experimental: el autor ofrece todas las cuantizaciones que soporta llama.cpp, desde F16 (16 bits por peso, 211,1 MB) hasta IQ1_S (1,9 bits por peso, 25,8 MB), incluyendo una variante de 1 bit (Q1_0) que el propio autor documenta como rota. Esta variedad permite estudiar el efecto de la cuantizacion en modelos muy pequenos, donde la tabla de tokens de mayor precision representa una fraccion considerable de los pesos.

El repositorio tiene un tamano total de 1,8 GB, cuenta con 1.908 descargas y se publica bajo licencia Apache 2.0. El modelo esta orientado exclusivamente al ingles y su uso practico se limita a generacion de texto narrativo simple, experimentacion con cuantizacion y despliegue en entornos con recursos minimos, incluido el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no disponible el detalle exacto de capas y dimensiones) |
| Parametros totales | 105.404.160 (105,4 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original se distribuye en formato no especificado en esta ficha |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo decoder-only con 105,4 millones de parametros, entrenada desde cero por Jadro ML sobre el dataset TinyStories, formado por cuentos infantiles en ingles de vocabulario y sintaxis sencillos. La model card indica que el entrenamiento consistio en prediccion del siguiente token de forma iterativa, sin mencionar tecnicas de ajuste por instrucciones, RLHF ni DPO; se trata, por tanto, de un modelo estrictamente base.

Como innovacion tecnica destacable en la distribucion, las cuantizaciones (excepto F16 y Q8_0) se generaron con una importance matrix calculada sobre texto de entrenamiento de TinyStories, lo que mejora la preservacion de calidad en tipos de baja precision. La tabla de tokens se mantiene a mayor precision en todas las variantes, de modo que los bits por peso reales son superiores a los que sugiere el nombre de la cuantizacion. Los archivos terminan en el token de fin de historia (`<|endoftext|>`) y no anaden un token `<s>` al inicio del prompt, replicando el formato de entrenamiento.

## Capacidades

- Generacion de texto narrativo en ingles: continuacion de cuentos infantiles sencillos a partir de un prompt inicial.
- Finalizacion de historia controlada: los archivos se detienen en `<|endoftext|>`, lo que permite obtener historias completas sin truncado manual.
- No soporta chat ni seguimiento de instrucciones: es un modelo base sin ajuste conversacional.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles, con conocimiento del mundo muy reducido segun la propia model card.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentacion educativa con modelos de lenguaje: util para ensenar el funcionamiento de un transformer base y el efecto de la cuantizacion, ya que el autor publica todas las variantes de llama.cpp y un chat de demostracion que ejecuta Q4_K_M en el navegador.
- Evaluacion comparativa de cuantizaciones: el rango de F16 a IQ1_S permite medir la degradacion de calidad en un modelo pequeno; el autor documenta que hasta IQ1_S sigue generando historias legibles y que solo Q1_0 falla por repeticion.
- Generacion de cuentos infantiles en ingles en entornos con recursos minimos: con Q4_K_M (64,5 MB) o Q5_K_M (75,3 MB) se obtienen historias legibles en CPU sin GPU, adecuado para prototipos o demos offline.
- Despliegue embebido o en navegador: el tamano reducido (desde 25,8 MB en IQ1_S) permite integrar el modelo en aplicaciones web o dispositivos con memoria muy limitada mediante llama.cpp compilado a WebAssembly, como demuestra chat.jadroml.com.
- Base para fine-tuning ligero: al ser un modelo base con licencia Apache 2.0 y solo 105 M de parametros, sirve como punto de partida para ajustes especificos de dominio en tareas de generacion de texto sencillo en ingles.
- Pruebas de pipelines de inferencia: util como modelo de humo para validar integraciones con llama.cpp, LM Studio, Ollama u otras herramientas compatibles con GGUF antes de desplegar modelos mayores.
- Investigacion sobre calidad frente a tamano: la model card incluye graficas de calidad de historia y gramatica frente al tamano del modelo, lo que permite reproducir estudios sobre la relacion entre datos de entrenamiento y capacidad.

## Benchmarks y rendimiento

La model card no presenta cifras numericas de benchmarks en texto, sino graficas (HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA) que indican que el modelo obtiene puntuaciones cercanas al azar en la mayoria de benchmarks estandar. Tampoco se publican resultados numericos de MMLU, HumanEval o GSM8K. La informacion cualitativa disponible es la siguiente:

| Evaluacion | Resultado descrito en la model card |
|---|---|
| Calidad de historia (evaluacion ciega) | Escribe historias simples aproximadamente igual de bien que otros modelos entrenados con historias y mejor que GPT-2 |
| HellaSwag, ARC-Easy, PIQA, BLiMP, LAMBADA | Puntuaciones cercanas al azar en la mayoria de benchmarks estandar |
| Chat (30 preguntas por modelo Instruct, evaluacion manual ciega) | Nejtron 1 queda por detras de SmolLM2-135M y TinyLlama-1.1B; margen de 12 a 16 puntos en ambos sentidos, los tres tamanos de Nejtron 1 estan aproximadamente al mismo nivel |
| Cuantizacion | Hasta IQ1_S sigue escribiendo historias legibles; Q1_0 falla repitiendo una palabra |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en todas las cuantizaciones; F16 ocupa 211,1 MB de pesos y Q4_K_M 64,5 MB, a lo que se suma la memoria del contexto y del runtime de llama.cpp.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (integrada o dedicada) es suficiente, incluidas GTX 1050, RTX 3060 o superiores, aunque no aportan ventaja significativa frente a CPU.
- Cabe en cualquier GPU consumer, incluso en GPUs con 2 GB o menos de VRAM, y en dispositivos moviles o navegadores.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y cualquier aplicacion basada en llama.cpp; el autor ofrece un chat en navegador que ejecuta Q4_K_M via WebAssembly.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo (105,4 M de parametros) se espera inferencia en tiempo real en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento descrito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-1-100M-Base | 105,4 M | no disponible | Historias simples mejor que GPT-2; benchmarks estandar cercanos al azar; chat por detras de SmolLM2-135M y TinyLlama-1.1B | Apache 2.0 | GGUF en Hugging Face, chat en navegador |
| GPT-2 (small) | 124 M | 1.024 tokens | Peor calidad de historia que Nejtron 1 segun evaluacion ciega del autor | MIT (pesos publicados por OpenAI) | Ampliamente disponible |
| SmolLM2-135M | 135 M | no disponible en esta ficha | Mejor que Nejtron 1 en chat segun evaluacion ciega del autor | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1 B | no disponible en esta ficha | Mejor que Nejtron 1 en chat segun evaluacion ciega del autor | Apache 2.0 | Hugging Face |

La comparativa se basa en las graficas y afirmaciones de la propia model card; no se dispone de cifras numericas independientes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no mantiene conversaciones ni sigue ordenes; solo continua texto.
- Conocimiento del mundo muy limitado: la model card indica puntuaciones cercanas al azar en la mayoria de benchmarks estandar (HellaSwag, ARC-Easy, PIQA, BLiMP, LAMBADA).
- Entrenado exclusivamente con TinyStories: el dominio se restringe a cuentos infantiles en ingles; fuera de ese registro la calidad degrada notablemente.
- Solo ingles: no soporta otros idiomas.
- Riesgo de alucinacion y repeticion: en cuantizaciones extremas como Q1_0 el modelo repite una palabra indefinidamente; el autor lo documenta como roto.
- Longitud de contexto no disponible: se desconoce la ventana maxima soportada, lo que limita el diseno de aplicaciones que requieran contexto largo.
- Formato de prompt especifico: los archivos no anaden `<s>` al inicio y se detienen en `<|endoftext|>`; usar plantillas de chat o tokens especiales adicionales puede degradar la salida.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es adecuado para produccion en tareas que requieran conocimiento factual, razonamiento o dialogo.
- Cuantizaciones por debajo de Q4 pueden degradar la coherencia; el autor recomienda F16, Q8_0, Q5_K_M y Q4_K_M.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-100M-Base-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Chat de demostracion en navegador: https://chat.jadroml.com
- Paper de referencia (arXiv:2305.07759): https://arxiv.org/abs/2305.07759
