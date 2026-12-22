# jadro-dev/Nejtron-25M-Base-GGUF

## Resumen

Nejtron-25M-Base-GGUF es la distribucion en formato GGUF del modelo base Nejtron-1-25M-Base, desarrollado por Jadro ML (repositorio publicado por jadro-dev). Se trata de un modelo de lenguaje de 24,6 millones de parametros entrenado desde cero sobre el conjunto de datos TinyStories, compuesto por cuentos infantiles sencillos en ingles. Su proposito no es conversar ni seguir instrucciones, sino continuar texto: dado el inicio de una historia, genera el resto.

El modelo es relevante por su escala extrema y su caracter didactico: demuestra que un transformer de 25M de parametros entrenado con datos muy acotados puede producir historias gramaticalmente coherentes, superando en calidad de generacion de cuentos a GPT-2 pese a ser ordenes de magnitud mas pequeno. El repositorio ofrece todas las cuantizaciones que soporta llama.cpp, desde F16 (49,5 MB) hasta IQ1_S (7,4 MB), lo que permite ejecutarlo en navegador o en hardware muy limitado.

La ficha cubre la version GGUF; los detalles completos de entrenamiento remiten al modelo original Jadro-ML/Nejtron-1-25M-Base. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y dimensiones no disponibles) |
| Parametros totales | 24.648.192 (24,6M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, LM Studio, Ollama y derivados) |

## Arquitectura y entrenamiento

Nejtron-1-25M-Base es un modelo transformer entrenado desde cero (inicializacion aleatoria) por Jadro ML sobre el dataset TinyStories, formado por cuentos infantiles simples en ingles. El entrenamiento sigue el esquema clasico de prediccion del siguiente token con funcion de perdida de entropia cruzada; la model card muestra curvas de perdida de validacion para las tres tallas de la familia Nejtron 1. No se dispone de datos sobre numero exacto de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

Un detalle operativo relevante: el modelo fue entrenado sin token de inicio `<s>` delante del prompt y termina las historias con `<|endoftext|>`. Los archivos GGUF respetan ese comportamiento: no anaden `<s>` y se detienen al final de la historia. Las cuantizaciones (excepto F16 y Q8_0) se generaron con una importance matrix calculada sobre texto de entrenamiento de TinyStories. La tabla de tokens se mantiene en mayor precision en todas las cuantizaciones, por lo que en un modelo tan pequeno los bits por peso efectivos son superiores a los que sugiere el nombre del tipo.

## Capacidades

- Generacion de texto en ingles: continuacion de historias a partir de un prefijo (modelo base, no instruct).
- Produccion de cuentos infantiles sencillos con coherencia gramatical, comparable a otros modelos entrenados en historias y por encima de GPT-2 en calidad de cuento (segun evaluacion ciega del autor).
- Ejecucion en llama.cpp y aplicaciones derivadas (LM Studio, Ollama, chat web en navegador con Q4_K_M).
- No soporta chat ni seguimiento de instrucciones: es un modelo base.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.
- Capacidades multilingues: solo ingles.
- Conocimiento del mundo real muy limitado: segun la model card, en la mayoria de benchmarks estandar puntua cerca del azar.

## Casos de uso

- Generacion de cuentos para ninos en ingles: se introduce un prefijo ("Once upon a time, a little cat...") y el modelo completa la historia; su entrenamiento en TinyStories lo hace adecuado para texto narrativo simple y gramaticalmente correcto.
- Demostracion educativa de LLM en el navegador: el chat de chat.jadroml.com ejecuta el archivo Q4_K_M en el cliente, sin instalacion, lo que sirve para explicar el funcionamiento de un modelo de lenguaje a estudiantes.
- Pruebas de cuantizacion en llama.cpp: el repositorio incluye todas las variantes de cuantizacion (de F16 a IQ1_S), lo que permite comparar calidad y tamano en un modelo diminuto y reproducible.
- Benchmarking de herramientas de inferencia local: con 24,6M de parametros se puede medir latencia y throughput de llama.cpp, LM Studio u Ollama en CPU o GPU sin coste apreciable.
- Prototipado de pipelines de generacion de texto: util como modelo de juguete para validar integraciones (API, streaming, tokenizacion) antes de pasar a modelos mayores.
- Investigacion sobre el efecto de los datos frente al tamano: la model card sugiere que lo que lee un modelo pequeno importa mas que su tamano; este modelo sirve como caso controlado en estudios de scaling y composicion de datos.

## Benchmarks y rendimiento

La model card incluye graficas (no tablas numericas) de perdida de validacion, calidad de cuentos evaluada a ciegas, y resultados en HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA para modelos base pequenos. No se proporcionan cifras concretas en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo F16 ocupa 49,5 MB y Q4_K_M 15,7 MB; la inferencia cabe en cualquier GPU moderna, incluso en memoria compartida o CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (incluso integradas) es suficiente. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y aplicaciones basadas en llama.cpp; tambien en navegador (el chat oficial usa Q4_K_M).
- Latencia y throughput: la model card indica que los modelos pequenos son rapidos incluso sin tarjeta grafica, pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-1-25M-Base (este) | 24,6M | no disponible | Mejor que GPT-2 en calidad de cuento; cerca del azar en benchmarks estandar | Apache 2.0 | GGUF en Hugging Face; chat en navegador |
| GPT-2 | 124M (version pequena) | 1024 tokens (segun conocimiento general) | Inferior a Nejtron en calidad de cuento segun evaluacion ciega del autor | MIT (segun conocimiento general) | Ampliamente disponible |
| SmolLM2-135M | 135M | no disponible en la informacion | Comparado en la grafica de chat de la model card; los tres tamanos de Nejtron quedan por detras en chat | no disponible en la informacion | no disponible en la informacion |
| TinyLlama-1.1B | 1,1B | no disponible en la informacion | Comparado en la grafica de chat de la model card; Nejtron queda por detras en chat | no disponible en la informacion | no disponible en la informacion |

Nota: la comparativa con SmolLM2-135M y TinyLlama-1.1B procede de la grafica de evaluacion ciega de chat incluida en la model card (30 preguntas por modelo instruct, margen de 12 a 16 puntos). No hay cifras numericas publicadas en la informacion disponible.

## Limitaciones y advertencias

- Modelo base: no sigue instrucciones ni mantiene conversaciones; usarlo como chatbot produce resultados pobres.
- Conocimiento del mundo real minimo: en benchmarks estandar (HellaSwag, ARC-Easy, PIQA, BLiMP, LAMBADA) puntua cerca del azar.
- Solo ingles; no hay soporte multilingue.
- Sesgos: entrenado exclusivamente con cuentos infantiles de TinyStories, por lo que su vocabulario y estilo estan muy restringidos a ese dominio.
- Riesgo de alucinacion: alto fuera del dominio de cuentos; el modelo no tiene conocimiento factual fiable.
- La cuantizacion Q1_0 esta rota (repite una palabra una y otra vez); el autor recomienda F16, Q8_0, Q5_K_M y Q4_K_M.
- Longitud de contexto no documentada en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- Para produccion real con tareas de lenguaje general, este modelo no es adecuado; su valor es didactico y de investigacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jadro-dev/Nejtron-25M-Base-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base
- Repositorio GGUF del autor original: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base-GGUF
- Chat en navegador: https://chat.jadroml.com
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (arxiv:2305.07759): https://arxiv.org/abs/2305.07759
