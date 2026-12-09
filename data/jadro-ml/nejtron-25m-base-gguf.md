# Jadro-ML/Nejtron-25M-Base-GGUF

## Resumen

Nejtron-25M-Base-GGUF es la distribucion en formato GGUF del modelo Nejtron-25M-Base, un modelo de lenguaje de 24,6 millones de parametros entrenado desde cero por Jadro ML sobre el dataset TinyStories, una coleccion de cuentos infantiles sencillos en ingles. Esta version GGUF esta pensada para su uso con llama.cpp y las aplicaciones construidas sobre el (LM Studio, Ollama y similares), e incluye un catalogo completo de cuantizaciones que va desde F16 hasta 1 bit.

Se trata de un modelo base, no afinado para instrucciones ni para conversacion: su funcion es continuar texto. Dado el inicio de un cuento, el modelo escribe el resto. No responde a preguntas ni sigue ordenes, y su uso en modo chat no tiene sentido por diseno.

Su relevancia es fundamentalmente practica y didactica: con solo 24,6M de parametros y ficheros que ocupan entre 6,5 MB y 49,5 MB, permite experimentar con inferencia local en practicamente cualquier hardware, estudiar el efecto de las distintas cuantizaciones sobre la calidad generativa y servir como banco de pruebas de bajo coste para pipelines de llama.cpp. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla mas en la informacion disponible) |
| Parametros totales | 24.648.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que es un modelo de lenguaje de 24,6M de parametros entrenado desde cero. El modelo se entreno sobre TinyStories, un dataset de cuentos infantiles simples en ingles, con el objetivo de producir texto narrativo coherente a partir de un prompt inicial. No se especifica en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; al ser un modelo base, es esperable que no las haya.

La innovacion tecnica de esta publicacion concreta esta en la distribucion de cuantizaciones: se ofrecen todas las variantes que soporta llama.cpp, desde F16 hasta 1 bit, con una matriz de importancia (importance matrix) calculada sobre texto de entrenamiento de TinyStories para las cuantizaciones que la utilizan (todas excepto F16 y Q8_0). Los ficheros se generaron con `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp. La tabla de tokens se mantiene a mayor precision en todas las variantes, lo que en un modelo tan pequeno eleva los bits por peso efectivos por encima de lo que sugiere el nombre de la cuantizacion. Segun las pruebas del autor, todas las variantes hasta IQ1_S siguen generando cuentos legibles; solo Q1_0 falla, repitiendo una palabra de forma ciclica.

## Capacidades

- Generacion de texto narrativo en ingles: continuacion de cuentos a partir de un prompt inicial.
- Generacion de texto autoregresiva simple, sin modo chat ni seguimiento de instrucciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio.
- El modelo detiene la generacion al final de un cuento mediante el token `<|endoftext|>` y no antepone un token `<s>` al prompt, replicando el formato de entrenamiento.
- Al ser un modelo base, no incluye etiquetas think ni plantillas de conversacion.

## Casos de uso

- Generacion de cuentos infantiles sinteticos: dado un inicio de historia, el modelo la continua de forma coherente dentro del dominio TinyStories, lo que permite generar corpus de cuentos para experimentacion o pruebas de sistemas de TTS.
- Pruebas de pipelines de llama.cpp: con ficheros de 6,5 a 49,5 MB, sirve para validar integraciones de llama.cpp, LM Studio u Ollama sin consumir recursos significativos.
- Estudio del impacto de la cuantizacion: la disponibilidad de 30 variantes desde F16 hasta 1 bit permite medir empiricamente la degradacion de calidad generativa segun los bits por peso.
- Educacion y divulgacion: util para explicar el funcionamiento de un modelo de lenguaje base, la diferencia entre modelo base e instruct y el efecto de la cuantizacion en un entorno controlado.
- Prototipado de aplicaciones de continuacion de texto: permite validar la logica de una aplicacion de autocompletado narrativo antes de migrar a un modelo mayor.
- Inferencia en hardware muy limitado: las variantes de 2 a 4 bits caben en menos de 20 MB y pueden ejecutarse en CPU en dispositivos con recursos minimos, como sistemas embebidos o entornos de CI.
- Generacion de datos de prueba para tests: util para producir texto narrativo sintetico en tests automatizados sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion cualitativa aportada por el autor indica que todas las cuantizaciones hasta IQ1_S generan cuentos legibles y que Q1_0 falla, repitiendo una palabra de forma ciclica.

## Requisitos de hardware

- VRAM estimada para inferencia: desde menos de 10 MB (IQ1_S, 7,4 MB) hasta unos 50 MB (F16, 49,5 MB), mas el overhead del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe sobradamente en todas las GPU consumer actuales.
- Cabe en GPU consumer: si, en cualquier GPU consumer, integrada o dedicada, e incluso en CPU pura.
- Opciones de despliegue: llama.cpp (herramienta `llama-completion` con la opcion `-no-cnv`), LM Studio, Ollama y cualquier aplicacion construida sobre llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada, aunque por el tamano del modelo la inferencia en CPU es practicamente instantanea.
- Comando de referencia: `llama-completion -m Nejtron-25M-Base-F16.gguf -p "Once upon a time" -n 300 -no-cnv`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Nejtron-25M-Base-GGUF | 24,6M | no disponible | Ingles | Apache-2.0 | GGUF | Hugging Face |
| Modelos TinyStories de referencia | no disponible | no disponible | Ingles | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento, contexto ni licencia de modelos comparables de la misma categoria (modelos entrenados sobre TinyStories), por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no responde preguntas y no debe usarse en modo chat.
- Solo genera texto en ingles; no tiene capacidad multilingue.
- Dominio muy restringido: entrenado sobre cuentos infantiles, su generacion fuera de ese registro sera de baja calidad.
- Riesgo de alucinacion y de incoherencia narrativa, especialmente en cuantizaciones agresivas (2 bits o menos).
- La cuantizacion Q1_0 esta rota segun el propio autor: repite una palabra de forma ciclica.
- No dispone de tool calling, agentes ni razonamiento multi-paso, por lo que no es apto para tareas de automatizacion compleja.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso en produccion.
- Aunque la licencia Apache-2.0 permite uso comercial, el dataset TinyStories esta bajo CDLA-Sharing-1.0, lo que conviene revisar si se redistribuyen derivados del entrenamiento.
- No se han publicado evaluaciones cuantitativas de calidad, por lo que cualquier uso en produccion requiere una evaluacion propia.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-25M-Base-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-25M-Base
- Pagina principal del modelo (referenciada en la model card): https://huggingface.co/jadro-dev/Nejtron-25M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper de TinyStories: https://arxiv.org/abs/2305.07759
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
