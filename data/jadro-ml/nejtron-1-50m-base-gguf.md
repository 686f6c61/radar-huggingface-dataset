# Jadro-ML/Nejtron-1-50M-Base-GGUF

## Resumen

Nejtron-1-50M-Base-GGUF es la distribucion en formato GGUF del modelo base Nejtron-1-50M-Base, un modelo de lenguaje pequeno de 51,9 millones de parametros desarrollado desde cero por Jadro ML y entrenado sobre el conjunto de datos TinyStories, formado por cuentos infantiles sencillos en ingles. El modelo resuelve una tarea muy acotada: continuar el inicio de una historia breve con una prosa simple y gramaticalmente correcta. No es un modelo conversacional ni sigue instrucciones.

El repositorio ofrece el modelo cuantizado con la practicamente totalidad de los tipos de cuantizacion que soporta llama.cpp, desde F16 (104,1 MB) hasta Q1_0 (10,4 MB), lo que permite ejecutarlo en cualquier dispositivo, incluido el navegador: el chat de chat.jadroml.com ejecuta el archivo Q4_K_M directamente en el cliente sin instalacion. Su relevancia actual reside en servir como referencia didactica y de investigacion sobre modelos muy pequenos (tag `small-language-model`), sobre el efecto del dataset frente al tamano (entrenado solo con TinyStories) y sobre los limites de las cuantizaciones agresivas de 1 a 3 bits.

La ficha se centra en el repositorio GGUF; la arquitectura interna, el numero de tokens de entrenamiento y la longitud de contexto no se detallan aqui y se remiten a la pagina del modelo base Jadro-ML/Nejtron-1-50M-Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo de tipo llama.cpp (detalle de capas, atencion y activacion no disponible) |
| Parametros totales | 51.919.360 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Ollama y similares) |
| Tokens especiales | Fin de historia mediante `<|endoftext|>`; no anade `<s>` al inicio del prompt, tal como se entreno |
| Tamano del repositorio | 0,9 GB |
| Metodo de cuantizacion | Matriz de importancia (imatrix) calculada sobre texto de entrenamiento de TinyStories (excepto F16 y Q8_0) |

Tabla de archivos destacados (los marcados como recomendados por el autor):

| Archivo | Bits por peso | Tamano | Nota |
|---|---|---|---|
| Nejtron-1-50M-Base-F16.gguf | 16,0 | 104,1 MB | Recomendado; misma calidad que el original |
| Nejtron-1-50M-Base-Q8_0.gguf | 8,5 | 55,4 MB | Recomendado; casi la misma calidad |
| Nejtron-1-50M-Base-Q6_K.gguf | 6,6 | 42,8 MB | |
| Nejtron-1-50M-Base-Q5_K_M.gguf | 5,7 | 37,3 MB | Recomendado; termino medio |
| Nejtron-1-50M-Base-Q5_K_S.gguf | 5,6 | 36,5 MB | |
| Nejtron-1-50M-Base-Q4_K_M.gguf | 4,9 | 32,2 MB | Recomendado; opcion habitual de 4 bits |
| Nejtron-1-50M-Base-Q4_K_S.gguf | 4,7 | 30,8 MB | |
| Nejtron-1-50M-Base-Q3_K_M.gguf | 4,1 | 26,7 MB | |
| Nejtron-1-50M-Base-IQ2_XXS.gguf | 2,4 | 15,8 MB | |
| Nejtron-1-50M-Base-Q1_0.gguf | 1,6 | 10,4 MB | Roto: repite una palabra una y otra vez |

## Arquitectura y entrenamiento

Nejtron-1-50M-Base es un modelo transformer autoregresivo de 51,9 M de parametros con los pesos en formato GGUF, compatible con el ecosistema llama.cpp. Segun la model card del repositorio GGUF, el detalle de la arquitectura (numero de capas, dimensiones, mecanismo de atencion, tokenizador) no se describe; remite a la pagina del modelo base para los detalles de entrenamiento. La informacion proporcionada indica que el modelo se entreno desde cero sobre TinyStories, un dataset de cuentos infantiles sencillos en ingles (referencia arXiv:2305.07759), con un objetivo estandar de prediccion del siguiente token: se parte de pesos aleatorios y se actualiza el modelo iterativamente sobre las historias.

La innovacion practica de este repositorio no esta en la arquitectura sino en la distribucion: se han generado cuantizaciones con una matriz de importancia calculada sobre texto de entrenamiento de TinyStories para todos los tipos que ofrece llama.cpp, incluyendo esquemas de 2 y 1 bit. La tabla de embeddings se mantiene a mayor precision en todos los archivos, por lo que, en un modelo tan pequeno, eso supone una fraccion importante del peso total y los bits por peso efectivos quedan por encima de lo que sugiere el nombre del tipo. Segun las pruebas del autor, todas las cuantizaciones hasta IQ1_S siguen produciendo historias legibles; solo Q1_0 falla. No se indica si hubo RLHF, DPO ni ajuste por instrucciones: el modelo es base.

## Capacidades

- Generacion de texto en ingles mediante continuacion de prompt: recibe el inicio de una historia y escribe el resto.
- Produccion de prosa simple y gramaticalmente correcta para el dominio de cuentos infantiles (TinyStories).
- Detencion controlada: los archivos terminan la generacion en el token `<|endoftext|>` y no anaden un token de inicio de secuencia al prompt, reproduciendo las condiciones de entrenamiento.
- Ejecucion en entornos sin GPU y en el navegador con los archivos pequenos (Q4_K_M de 32,2 MB).
- No soporta chat, instrucciones, tool calling ni function calling.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.
- Capacidad multilingue limitada al ingles.
- Capacidad de conocimiento del mundo practicamente nula: el propio autor indica que en la mayoria de los benchmarks estandar puntua cerca del azar.

## Casos de uso

- Generacion de microhistorias infantiles en ingles: dado un prompt inicial ("Once upon a time, a little fox..."), el modelo continuacion hasta `<|endoftext|>`. Es el caso para el que fue entrenado y donde su calidad es competitiva frente a otros modelos base de tamano similar.
- Prototipado educativo de inferencia con llama.cpp: por su tamano (menos de 105 MB en F16 y 32 MB en Q4_K_M) permite montar un entorno completo de descarga, carga y generacion en minutos, incluso en un aula o en un portatil.
- Aplicacion web cliente sin backend: el chat de chat.jadroml.com ejecuta el archivo Q4_K_M en el navegador, de modo que es viable como demostracion interactiva de IA local sin recursos de servidor ni coste de API.
- Estudio de cuantizacion en modelos muy pequenos: comparar F16, Q8_0, Q5_K_M, Q4_K_M hasta IQ1_S en el mismo modelo permite medir el punto de degradacion de cada esquema de bits y el efecto del uso de imatrix.
- Integracion en herramientas de escritorio basadas en llama.cpp (LM Studio, Ollama y similares): el archivo GGUF se carga directamente y sirve para validar pipelines de despliegue, medicion de latencia y flujos de trabajo con modelos miniatura antes de escalar a modelos mayores.
- Ejercicios de seguridad y evaluacion comparativa: al ser un modelo base de dominio restringido, es util como control en estudios que miden hasta que punto un dataset concreto (TinyStories) determina la calidad lingüistica frente al tamano del modelo, tal como ilustra la grafica de calidad frente a tamano de la model card.
- Pruebas de infraestructura y contenerizacion: por su huella minima, sirve de "ping" en pipelines que verifican que un servidor de inferencia compatible con GGUF (llama.cpp server, Ollama) funciona correctamente antes de cargar modelos grandes.

## Benchmarks y rendimiento

La model card incluye graficas comparativas pero no tablas numericas. Los datos cualitativos disponibles son:

| Evaluacion | Resultado publicado en la model card |
|---|---|
| Calidad de historias (evaluacion ciega) | Los modelos Base de Nejtron 1 escriben historias simples aproximadamente igual de bien que otros modelos entrenados con stories y mejor que GPT-2. Valores numericos: no disponibles |
| Benchmarks estandar (HellaSwag, ARC-Easy, PIQA, BLiMP, LAMBADA) | Puntuan cerca del azar en la mayoria; cifras concretas no disponibles |
| Chat (30 preguntas por modelo Instruct, evaluacion manual ciega) | Nejtron queda por detras de SmolLM2-135M y TinyLlama-1.1B; margen de 12 a 16 puntos en ambos sentidos y los tres tamanos de Nejtron 1 estan aproximadamente a la par. Cifras concretas no disponibles |
| Perdida de validacion por tamano | Grafica de training-loss para los tres tamanos de Nejtron 1 durante el entrenamiento, sin valores numericos en texto |
| Cuantizacion | Cualquier archivo hasta IQ1_S ("everything down to IQ1_S") produjo historias legibles en una prueba rapida; solo Q1_0 fallo |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa entre 10,4 MB (Q1_0) y 104,1 MB (F16). El consumo total anade la KV cache, cuyo tamano depende de la longitud de contexto, que no esta documentada; con modelos de esta escala el uso de memoria es de orden de megabytes a pocos cientos de megabytes.
- GPU recomendadas: cualquiera, incluida una GPU integrada; no se requiere acelerador. Con modelos de 50 M de parametros, incluso CPU cumple sobradamente.
- GPU de consumo: cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, etc.) e incluso en dispositivos moviles y en el navegador.
- Ejecucion sin GPU: totalmente viable; la model card afirma que los modelos pequenos son rapidos incluso sin tarjeta grafica.
- Opciones de despliegue: llama.cpp y las aplicaciones construidas sobre el (LM Studio, Ollama, entre otras); el chat web del autor ejecuta Q4_K_M en el navegador. No se mencionan vLLM ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles. Es plausible un rendimiento alto por el tamano, pero la documentacion no incluye cifras de tokens por segundo.
- Formatos recomendados por el autor: F16 (calidad maxima), Q8_0 (casi igual con la mitad de tamano), Q5_K_M (termino medio) y Q4_K_M (opcion habitual de 4 bits).

## Comparativa con modelos similares

La informacion proporcionada permite comparar con los dos modelos citados en la model card (evaluacion de chat), aunque no aporta cifras numericas:

| Aspecto | Nejtron-1-50M-Base-GGUF | SmolLM2-135M | TinyLlama-1.1B |
|---|---|---|---|
| Parametros | 51,9 M | 135 M (segun nombre del modelo) | 1,1 B (segun nombre del modelo) |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible en la informacion | no disponible en la informacion |
| Entrenamiento | Desde cero sobre TinyStories (ingles) | No disponible en la informacion | No disponible en la informacion |
| Chat (evaluacion manual ciega, 30 preguntas) | Por detras de ambos; margen de 12 a 16 puntos, los tres tamanos de Nejtron a la par | Por delante | Por delante |
| Historias simples | Aproximadamente igual a otros modelos entrenados con stories y mejor que GPT-2 | No disponible | No disponible |
| Disponibilidad | Repositorio GGUF con 30 cuantizaciones, 4.921 descargas | No disponible en la informacion | No disponible en la informacion |

Nota: GPT-2 se cita en la model card como referencia de calidad en generacion de historias, con Nejtron por delante segun la evaluacion ciega; no se proporcionan parametros, licencia ni resultados numericos de esa comparacion.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no mantiene conversaciones y no implementa chat ni tool calling.
- Conocimiento del mundo casi nulo: la model card reconoce que en la mayoria de los benchmarks estandar puntua cerca de el azar (HellaSwag, ARC-Easy, PIQA, BLiMP, LAMBADA).
- Dominio restringido: entrenado exclusivamente con TinyStories en ingles; fuera de cuentos simples en ingles, la calidad cae.
- En generacion de chat queda por detras de SmolLM2-135M y TinyLlama-1.1B, con un margen de 12 a 16 puntos en la evaluacion manual ciega del autor.
- Idioma limitado al ingles; no hay soporte multilingue en la documentacion.
- Las cuantizaciones agresivas (por debajo de IQ1_S, en particular Q1_0) rompen el modelo: Q1_0 repite una palabra una y otra vez y el autor lo marca explicitamente como roto.
- La tabla de embeddings se mantiene en mayor precision en todas las cuantizaciones, por lo que los bits por peso reales son mayores que los que indica el nombre del tipo; no se debe inferir el tamano de forma lineal.
- No se documenta la longitud de contexto, aspecto que debe verificarse en el repositorio del modelo base antes de usarlo en produccion con secuencias largas.
- Riesgo de alucinacion: al ser un modelo de 50 M entrenado solo con cuentos, cualquier afirmacion factual fuera de ese dominio es poco fiable e incluso dentro del dominio puede ser incoherente.
- Sesgos: no hay informacion sobre el analisis de sesgos del dataset TinyStories ni del modelo.
- Licencia Apache 2.0: permite uso comercial y redistribucion con atribucion y aviso de licencia; el autor no impone restricciones adicionales en la informacion disponible.
- Los archivos esperan la generacion de fin de historia en `<|endoftext|>` y no anaden un token de inicio de secuencia al prompt; quien inyecte su propio formato de prompt debe reproducir ese preprocesado o cambia el comportamiento del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base
- Chat en navegador: https://chat.jadroml.com
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper de referencia TinyStories: https://arxiv.org/abs/2305.07759
- Imagen del proyecto: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base-GGUF/resolve/main/assets/nejtron-1-light.webp
- Grafica de entrenamiento: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base-GGUF/resolve/main/assets/training-light.png
- Grafica de calidad de historias: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base-GGUF/resolve/main/assets/stories-light.png
- Grafica de benchmarks (HellaSwag, ARC-Easy, PIQA, BLiMP, LAMBADA): https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base-GGUF/resolve/main/assets/benchmarks-light.png
- Grafica de calidad frente a tamano: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base-GGUF/resolve/main/assets/quality_size-light.png
- Grafica de evaluacion de chat: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base-GGUF/resolve/main/assets/chat-light.png
