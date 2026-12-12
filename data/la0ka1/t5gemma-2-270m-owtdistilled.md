# la0ka1/T5Gemma-2-270M-OWTdistilled

## Resumen

T5Gemma-2-270M-OWTdistilled es un codificador de texto (encoder) destilado a partir del encoder de google/t5gemma-2-270m-270m, publicado por el autor la0ka1. No es un modelo generativo de uso general: su proposito es producir representaciones latentes continuas que alimentan modelos de lenguaje de difusion continua (DLM), que generan embeddings y los decodifican a palabras. El modelo forma parte del trabajo *Scaling and Distilling Text Embeddings for Better Diffusibility* (arXiv:2610.01016).

El problema que aborda es concreto: aunque T5Gemma-2 ofrece un buen espacio de embeddings para difusion, mantiene alejadas las palabras que podrian ocupar la misma posicion, de modo que un embedding generado cae a menudo entre ellas y se decodifica mal. La destilacion por divergencia KL contra el decodificador congelado del profesor acerca esas etiquetas suaves y mejora la decodificabilidad de los embeddings generados.

Arquitectura de tipo transformer encoder truncado: conserva 9 de las 18 capas del encoder de T5Gemma-2-270M (indices 0, 2, 4, 6, 8, 11, 13, 15 y 17) con la tabla de embeddings de tokens congelada, y emite un vector de 640 dimensiones por token. Es una publicacion de investigacion, no un producto de Google, y su uso esta sujeto a los terminos de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder truncado (9 de 18 capas de T5Gemma-2-270M), destilado |
| Parametros totales | no disponible (modelo base de 270M; el encoder truncado conserva 9 capas y la tabla de embeddings congelada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 1024 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | gemma (Gemma Terms of Use); codigo bajo MIT |
| Formato de pesos | PyTorch state dict (`.pt`) con el estado del encoder truncado (`student_sd`), indices de capas conservadas (`keep`), id del profesor, paso de entrenamiento y objetivo; tokenizer T5Gemma-2 incluido |
| Dimension del embedding de salida | 640 por token |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de T5Gemma-2-270M. Se conservan 9 de las 18 capas del encoder original (0, 2, 4, 6, 8, 11, 13, 15 y 17) y la tabla de embeddings de tokens permanece congelada. La salida es un embedding de 640 dimensiones por token, pensado como espacio latente para un DLM de difusion continua.

El entrenamiento es una destilacion: el estudiante minimiza la divergencia KL entre las probabilidades que el decodificador congelado de T5Gemma-2 predice a partir de los embeddings del estudiante y las que predice a partir de los del profesor. Aprender estas etiquetas suaves acerca las palabras plausibles en el espacio latente. Se destilo sobre OpenWebText-1024 (secuencias de 1024 tokens) durante 50.000 pasos con batch de 256. Segun la model card, el mismo modelo de difusion genera mejor sobre los embeddings del estudiante que sobre los del profesor.

## Capacidades

- Produccion de embeddings de texto continuos de 640 dimensiones por token para modelos de difusion de lenguaje.
- Destilacion orientada a la "difusibilidad": mejora la decodificacion de embeddings generados por el DLM.
- Codificacion de secuencias de hasta 1024 tokens (longitud de entrenamiento).
- Tokenizer de T5Gemma-2 incluido sin cambios.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un encoder.
- Solo ingles.
- No orientado a retrieval ni clasificacion (ver limitaciones).

## Casos de uso

- Investigacion en modelos de difusion de lenguaje: sirve como encoder de entrada para entrenar DLMs continuos, como los ELF de la misma release (ELF-B-T5Gemma2distilled y ELF-M-T5Gemma2distilled).
- Reproduccion de experimentos del paper: el repositorio incluye `train.py`, que entrena un nuevo ELF sobre estos embeddings por defecto, lo que permite replicar y extender los resultados.
- Comparacion de espacios latentes: util para estudiar como la destilacion KL afecta a la separacion entre palabras plausibles y a la calidad de decodificacion frente al encoder del profesor.
- Prototipado de pipelines de generacion por difusion: al reducir el encoder a 9 capas, abarata el coste de codificacion en experimentos con secuencias de hasta 1024 tokens.
- Base para destilaciones adicionales: el estado guardado incluye indices de capas e hiperparametros del objetivo, lo que facilita partir de el para nuevas variantes.
- Evaluacion de difusibilidad: permite medir si un DLM concreto genera mejor con representaciones destiladas que con las del encoder original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 0,9 GB y el modelo base es de 270M, por lo que la inferencia del encoder truncado cabe con holgura en GPUs de consumo.
- GPU recomendadas: cualquier GPU con suficiente memoria para el estado del encoder; el ejemplo de la model card usa `.cuda()` sin especificar modelo.
- GPU de consumo: previsiblemente si, dado el tamano del modelo base (270M) y el truncado a 9 capas; no se detalla una lista oficial.
- Opciones de despliegue: el codigo del paper (`encoders.Encoder`) sobre PyTorch; requiere aceptar los terminos de `google/t5gemma-2-270m-270m` y ejecutar `hf auth login` una vez para construir el encoder. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T5Gemma-2-270M-OWTdistilled | 270M (encoder truncado a 9/18 capas) | no disponible (entrenado a 1024) | Encoder para DLM de difusion | Gemma | Hugging Face (la0ka1) |
| google/t5gemma-2-270m-270m | 270M | no disponible | Modelo T5Gemma-2 completo (profesor) | Gemma | Hugging Face (google), acceso con terminos |
| ELF-B-T5Gemma2distilled | no disponible | no disponible | DLM de difusion entrenado sobre estos embeddings | no disponible | Hugging Face (la0ka1) |
| ELF-M-T5Gemma2distilled | no disponible | no disponible | DLM de difusion entrenado sobre estos embeddings | no disponible | Hugging Face (la0ka1) |

## Limitaciones y advertencias

- El encoder esta entrenado para dar embeddings latentes a DLMs, no para retrieval ni clasificacion; sus embeddings son menos discriminativos que los de T5Gemma-2.
- Solo ha visto OpenWebText durante la destilacion, lo que restringe la distribucion de texto para la que es adecuado.
- Solo soporta ingles.
- No es un modelo generativo: no debe emplearse para tareas de texto directas.
- Licencia Gemma: es una obra derivada sujeta a los Gemma Terms of Use, incluida la Gemma Prohibited Use Policy; el uso comercial requiere cumplir dichos terminos. El codigo se publica bajo MIT.
- Es una release de investigacion de los autores del paper, no un producto de Google ni respaldada por Google.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al depender de OpenWebText, puede heredar sesgos de ese corpus.
- Para construir el encoder es necesario aceptar los terminos del modelo base y autenticarse con `hf auth login`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/la0ka1/T5Gemma-2-270M-OWTdistilled
- Paper: https://arxiv.org/abs/2610.01016
- Codigo: https://github.com/la0ka1/diffusing-scaled-text-embeddings
- Pagina del proyecto: https://la0ka1.github.io/diffusing-scaled-text-embeddings/
- Coleccion de la release: https://huggingface.co/collections/la0ka1/diffusing-scaled-text-embeddings-6abd7ff3c91fd70bd749c197
- Modelo base: https://huggingface.co/google/t5gemma-2-270m-270m
- DLM ELF-B: https://huggingface.co/la0ka1/ELF-B-T5Gemma2distilled
- DLM ELF-M: https://huggingface.co/la0ka1/ELF-M-T5Gemma2distilled
- Terminos de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
