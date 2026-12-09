# Jadro-ML/Nejtron-50M-Base-GGUF

## Resumen

Nejtron-50M-Base-GGUF es la version cuantizada en formato GGUF del modelo Nejtron-50M-Base, un modelo de lenguaje de 51,9 millones de parametros entrenado desde cero por Jadro ML sobre el dataset TinyStories, una coleccion de cuentos infantiles sencillos en ingles. No es un modelo conversacional ni sigue instrucciones: es un modelo base disenado para continuar texto a partir de un prompt, siguiendo el estilo de las historias con las que fue entrenado.

El interes de esta publicacion no reside en sus capacidades, sino en su valor como pieza didactica y de experimentacion: ofrece todas las variantes de cuantizacion que genera llama.cpp, desde F16 (104,1 MB) hasta IQ1_S (13,3 MB) e incluso Q1_0 (10,4 MB, marcada como rota por el autor). Esto permite estudiar de forma empirica como degrada la calidad de un modelo diminuto a medida que se reduce la precision de sus pesos, con un coste de almacenamiento minimo.

La relevancia actual es doble: por un lado, demuestra el flujo completo de conversion y cuantizacion con `convert_hf_to_gguf.py` y `llama-quantize` sobre un modelo entrenado desde cero; por otro, permite ejecutar generacion de texto en practicamente cualquier hardware, incluidos dispositivos con recursos muy limitados, ya que el archivo mas pequeno ocupa apenas unos megas. La licencia Apache-2.0 facilita su reutilizacion y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (segun modelo base; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 51.919.360 (51,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Nejtron-50M-Base fue entrenado desde cero por Jadro ML sobre el dataset TinyStories, compuesto por cuentos infantiles simples en ingles. La model card de esta version GGUF no detalla la arquitectura interna (numero de capas, dimensiones, cabezas de atencion, tokens de entrenamiento ni si hubo fases de alineacion como RLHF o DPO); esa informacion remite a la pagina del modelo base, que no forma parte de los datos disponibles.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: los archivos (salvo F16 y Q8_0) se generaron con una importance matrix calculada sobre texto de entrenamiento de TinyStories, lo que preserva mejor la calidad en precisiones bajas. El autor senala que la tabla de tokens se mantiene en mayor precision en todas las variantes y que, en un modelo tan pequeno, esa tabla representa una fraccion importante de los pesos, por lo que los bits por peso efectivos son superiores a los que sugiere el nombre del tipo de cuantizacion. Los archivos no anaden el token `<s>` al inicio del prompt y se detienen en `<|endoftext|>`, tal como se entreno el modelo.

## Capacidades

- Generacion de texto por continuacion: dado un inicio de cuento ("Once upon a time"), el modelo escribe el resto de la historia.
- Generacion de cuentos infantiles en ingles sencillo, coherente con el dominio TinyStories.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo conversacional: no sigue instrucciones ni mantiene dialogos.
- Multilingue: no; unicamente ingles.
- Sin modo thinking, vision ni audio.

## Casos de uso

- Experimentacion educativa sobre cuantizacion: comparar la calidad de salida entre F16, Q8_0, Q4_K_M e IQ1_S sobre el mismo prompt permite ilustrar de forma practica el impacto de la precision de pesos en un modelo diminuto.
- Pruebas de humo de llama.cpp y herramientas derivadas: al ocupar entre 10 y 104 MB, sirve para validar instalaciones de llama.cpp, LM Studio u Ollama sin descargar modelos grandes.
- Generacion de cuentos sinteticos para pruebas: util para generar texto de relleno con estructura narrativa simple en pipelines de test de aplicaciones de NLP.
- Demostracion de entrenamiento desde cero: sirve como caso de estudio reproducible de un modelo entrenado con TinyStories y exportado a GGUF.
- Inferencia en hardware muy limitado: el archivo Q4_K_M (32,2 MB) o IQ2_XXS (15,8 MB) puede ejecutarse en dispositivos con poca memoria, como Raspberry Pi o telefonos, para experimentos de generacion de texto.
- Benchmarking de degradacion por cuantizacion: medir perplejidad o calidad subjetiva en cada nivel de cuantizacion con un coste computacional minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo menciona una prueba cualitativa: todas las cuantizaciones hasta IQ1_S generaron una historia legible, y unicamente Q1_0 fallo, repitiendo una misma palabra de forma continua.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10 MB (Q1_0) y 104 MB (F16); con overhead de contexto, el consumo total es de unas decenas a unos cientos de MB.
- GPU recomendadas: cualquier GPU, incluida una GTX 1050 o integradas; el modelo es tan pequeno que la GPU no es limitante.
- Cabe en cualquier GPU consumer y en CPU: la inferencia en CPU es perfectamente viable.
- Opciones de despliegue: llama.cpp (`llama-completion` con `-no-cnv`), LM Studio, Ollama y cualquier aplicacion basada en llama.cpp.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera generacion en tiempo real o mas rapida en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| Nejtron-50M-Base-GGUF | 51,9 M | no disponible | Cuentos infantiles (TinyStories) | Apache-2.0 | GGUF |
| TinyStories-1M / 33M (Eldan y Li) | 1 M / 33 M | no disponible | Cuentos infantiles (TinyStories) | no disponible en la informacion | safetensors |
| Modelos TinyStories de la comunidad en GGUF | variable | no disponible | Cuentos infantiles | variable | GGUF |

No se dispone de datos de rendimiento comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo base sin alineacion: no sigue instrucciones, no responde preguntas ni mantiene conversaciones; usarlo en modo chat produce resultados incoherentes.
- Dominio muy restringido: entrenado solo con cuentos infantiles en ingles; fuera de ese estilo la calidad cae drasticamente.
- Solo ingles; sin capacidades multilingues.
- Riesgo de alucinacion y de incoherencia narrativa, especialmente en cuantizaciones bajas.
- La cuantizacion Q1_0 esta marcada por el autor como rota (repite una palabra continuamente).
- Longitud de contexto no documentada; probablemente limitada por el modelo base, aunque no se especifica.
- Licencia Apache-2.0 permisiva para uso comercial, pero el dataset TinyStories esta bajo CDLA-Sharing-1.0, lo que conviene revisar si se reutilizan datos derivados.
- Sin datos de sesgos publicados; al entrenarse con cuentos infantiles sinteticos, los sesgos esperables son los del dataset original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria de la calidad de las cuantizaciones.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Jadro-ML/Nejtron-50M-Base-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-50M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories: https://arxiv.org/abs/2305.07759
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
