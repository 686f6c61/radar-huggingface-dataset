# Jadro-ML/Nejtron-50M-Base-GGUF

## Resumen

Nejtron-50M-Base-GGUF es la version cuantizada en formato GGUF de Nejtron-1-50M-Base, un modelo de lenguaje pequeno (51,9 millones de parametros) entrenado desde cero por Jadro ML sobre el conjunto de datos TinyStories, compuesto por cuentos infantiles sencillos en ingles. El modelo es de tipo base: dado el inicio de una historia, completa el texto, pero no mantiene conversaciones ni sigue instrucciones.

Su relevancia practica radica en que, al tratarse de un modelo de 50M de parametros, el archivo GGUF mas pequeno ocupa apenas 10,4 MB (Q1_0) y el recomendado Q4_K_M ocupa 32,2 MB, lo que permite ejecutarlo en cualquier dispositivo, incluso dentro de un navegador web (como demuestra la demo chat.jadroml.com). El repositorio ofrece el catalogo completo de cuantizaciones que soporta llama.cpp, desde F16 hasta 1 bit, lo que lo convierte en un caso de estudio util para analizar el efecto de la cuantizacion extrema en modelos diminutos.

La licencia es Apache 2.0 y los pesos estan disponibles en formato GGUF para su uso con llama.cpp, LM Studio, Ollama y otras aplicaciones basadas en dicha libreria. El modelo esta orientado exclusivamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles especificos no disponibles en la informacion proporcionada) |
| Parametros totales | 51.919.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del transformer (numero de capas, dimensiones de atencion, mecanismo de atencion, etc.). Se sabe que el modelo fue entrenado desde cero por Jadro ML sobre TinyStories, un dataset de cuentos infantiles simples en ingles, y que el modelo base original es Jadro-ML/Nejtron-1-50M-Base. No se indica el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (al ser un modelo base, es esperable que no las haya, pero no se confirma en la informacion).

Las cuantizaciones, excepto F16 y Q8_0, se generaron con una importance matrix calculada sobre texto de entrenamiento de TinyStories. Un detalle tecnico relevante es que la tabla de embeddings se mantiene en mayor precision en todas las cuantizaciones; en un modelo tan pequeno esa tabla representa una fraccion importante de los pesos, por lo que los bits por peso reales son superiores a los que sugiere el nombre del tipo de cuantizacion. Segun el autor, todas las cuantizaciones hasta IQ1_S producen historias legibles; solo Q1_0 falla (repite una misma palabra continuamente).

## Capacidades

- Generacion de texto en ingles: completa historias infantiles sencillas a partir de un inicio dado.
- Modelo base: no sigue instrucciones ni mantiene conversaciones multi-turno.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Termina las historias con el token `<|endoftext|>` y no antepone `<s>` al prompt, tal como se entreno.

## Casos de uso

- Generacion de cuentos infantiles en ingles: el modelo recibe el comienzo de una historia y la completa con frases sencillas y gramaticalmente correctas, adecuadas para textos de nivel basico.
- Prototipado de pipelines de generacion de texto: por su tamano minimo (32,2 MB en Q4_K_M), permite validar integraciones con llama.cpp, LM Studio u Ollama sin requisitos de hardware.
- Ejecucion en navegador: la demo chat.jadroml.com ejecuta el archivo Q4_K_M dentro del navegador, lo que sirve como referencia para aplicaciones web que necesiten inferencia local sin instalacion.
- Investigacion sobre cuantizacion extrema: el repositorio incluye todos los tipos de cuantizacion de llama.cpp hasta 1 bit, lo que permite estudiar el impacto de la cuantizacion en modelos pequenos y comparar calidad frente a tamano.
- Educacion y divulgacion: un modelo de 50M entrenado desde cero sobre TinyStories es util para explicar el funcionamiento de un transformer y el proceso de entrenamiento por prediccion del siguiente token.
- Pruebas de infraestructura de inferencia: sirve para verificar configuraciones de llama.cpp, medir latencia en CPU o validar flujos de despliegue con archivos GGUF de distintos tamanos.

## Benchmarks y rendimiento

La model card incluye graficas (no tablas numericas) con resultados comparativos. Segun el autor:

- En calidad de historias evaluada a ciegas, los modelos Nejtron 1 escriben historias simples aproximadamente igual de bien que otros modelos entrenados con historias y mejor que GPT-2.
- En benchmarks estandar (HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA) los modelos puntuan cerca del azar en la mayoria, lo que indica un conocimiento muy limitado del mundo real.
- En chat, Nejtron 1 queda por detras de SmolLM2-135M y TinyLlama-1.1B en una evaluacion manual de 30 preguntas por modelo Instruct, con un margen de 12 a 16 puntos en ambos sentidos.

No se han publicado resultados numericos detallados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10,4 MB (Q1_0) y 104,1 MB (F16); el archivo recomendado Q4_K_M ocupa 32,2 MB.
- GPU recomendadas: cualquier GPU, incluso integrada; no requiere GPU dedicada.
- Cabe en cualquier GPU consumer y tambien en CPU; el autor indica que los modelos pequenos son rapidos incluso sin tarjeta grafica.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y otras aplicaciones basadas en llama.cpp; tambien ejecucion en navegador con el archivo Q4_K_M.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-50M-Base-GGUF | 51,9M | No disponible | Historias simples similares a otros modelos de historias; benchmarks cerca del azar; chat inferior a SmolLM2-135M y TinyLlama-1.1B | Apache 2.0 | Hugging Face (GGUF) |
| GPT-2 | 124M (version pequena) | 1024 tokens (segun conocimiento general, no en la informacion) | Inferior en calidad de historias segun la evaluacion del autor | No disponible en la informacion | No disponible en la informacion |
| SmolLM2-135M | 135M | No disponible | Superior en chat segun la evaluacion del autor | No disponible en la informacion | No disponible en la informacion |
| TinyLlama-1.1B | 1,1B | No disponible | Superior en chat segun la evaluacion del autor | No disponible en la informacion | No disponible en la informacion |

## Limitaciones y advertencias

- Modelo base: no sigue instrucciones ni mantiene conversaciones; solo completa texto.
- Conocimiento del mundo real muy limitado: en la mayoria de benchmarks estandar puntua cerca del azar.
- Entrenado exclusivamente con TinyStories en ingles; el dominio y el idioma estan muy restringidos.
- Riesgo de alucinacion y de texto incoherente fuera del dominio de cuentos infantiles.
- La cuantizacion Q1_0 esta rota (repite una misma palabra); el resto de cuantizaciones hasta IQ1_S producen historias legibles segun el autor.
- No se dispone de datos sobre sesgos, contexto maximo ni restricciones adicionales de licencia mas alla de Apache 2.0.
- El modelo termina las historias con `<|endoftext|>` y no antepone `<s>` al prompt; hay que respetar esa convencion en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Jadro-ML/Nejtron-50M-Base-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base
- Demo en navegador: https://chat.jadroml.com
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (arXiv:2305.07759): https://arxiv.org/abs/2305.07759
