# MirageZENG/dsaa3051-llama2-kaggle-backward

## Resumen

MirageZENG/dsaa3051-llama2-kaggle-backward es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base meta-llama/Llama-2-7b-chat-hf. Lo desarrolla el usuario MirageZENG en el contexto de una asignatura (DSAA3051, "Assignment 3"), por lo que se trata de un experimento educativo y no de un modelo con vocacion de produccion. El adaptador implementa la direccion "backward" del entrenamiento por retrotraduccion de instrucciones (instruction backtranslation): a partir de una respuesta, el adaptador se entrena para generar la instruccion correspondiente, siguiendo el enfoque descrito por Li et al. (2024) en el paper arXiv:2308.06259.

El problema que aborda es el de la generacion de datos de instruccion sinteticos: en lugar de depender de pares instruccion-respuesta anotados manualmente, la retrotraduccion permite partir de texto o respuestas sin etiquetar y producir instrucciones plausibles, ampliando el corpus de entrenamiento. Este adaptador concreto representa unicamente la mitad "backward" del pipeline (respuesta a instruccion); la mitad "forward" (instruccion a respuesta) no forma parte de este repositorio.

La relevancia es limitada fuera del contexto academico: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no publica resultados de benchmarks ni una model card detallada, y su tamano es de 0,1 GB (solo los pesos del adaptador, no el modelo base). Se apoya en Llama 2 7B chat, una arquitectura transformer densa de 7.000 millones de parametros con una ventana de contexto de 4096 tokens, bajo licencia Llama 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) con adaptador LoRA sobre el modelo base |
| Parametros totales | 7.000 millones en el modelo base; tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (heredada de Llama 2 7B chat) |
| Tipos de cuantizacion | Entrenamiento en 4 bits (QLoRA); cuantizaciones de inferencia del adaptador no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Llama 2 7B chat: un transformer decoder-only denso con atencion multi-cabeza, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE), preentrenado con 2 billones de tokens y posteriormente alineado mediante RLHF (SFT y optimizacion con retroalimentacion humana) por Meta. Sobre ese modelo se anade un adaptador LoRA entrenado con QLoRA en 4 bits, lo que reduce el coste de memoria del ajuste fino manteniendo los pesos base congelados.

El entrenamiento del adaptador sigue el esquema de retrotraduccion de instrucciones de Li et al. (2024): dado un par (instruccion, respuesta), la variante "backward" aprende a reconstruir la instruccion a partir de la respuesta. Los hiperparametros concretos (rango del LoRA, alpha, tasa de aprendizaje, numero de pasos, composicion del dataset) no estan disponibles en la informacion proporcionada; la model card remite a un archivo training_receipt.json que no se ha podido consultar. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de instrucciones a partir de respuestas: es la funcion principal del adaptador (direccion backward de la retrotraduccion).
- Generacion de texto en ingles heredada del modelo base Llama 2 7B chat, orientada a dialogos multi-turno.
- Razonamiento basico y respuesta a preguntas dentro de los limites de un modelo de 7B.
- Generacion de codigo y matematicas basicas, segun las capacidades nativas de Llama 2 7B chat.
- Soporte de tool calling: no documentado; Llama 2 chat no incluye un formato nativo de function calling.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; Llama 2 esta predominantemente entrenado en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Al ser un adaptador LoRA, requiere cargar el modelo base para funcionar.

## Casos de uso

- Generacion de datasets de instruccion sinteticos: dado un corpus de respuestas o textos sin etiquetar, el adaptador produce instrucciones candidatas que luego se filtran y se usan para entrenar modelos de instruccion (mitad backward del pipeline de Li et al.).
- Aumento de datos para ajuste fino: en proyectos con pocos pares instruccion-respuesta anotados, se generan instrucciones adicionales a partir de las respuestas existentes para ampliar el conjunto de entrenamiento.
- Investigacion academica sobre retrotraduccion: permite reproducir y comparar experimentalmente la variante backward del metodo en un entorno controlado con Llama 2 7B.
- Docencia y practicas de PEFT: sirve como ejemplo de adaptador LoRA/QLoRA para asignaturas que ensenan ajuste fino eficiente en parametros.
- Evaluacion de calidad de instrucciones: combinado con un filtro o un modelo juez, se puede usar para estudiar que instrucciones generadas son utiles para el entrenamiento.
- Prototipado de pipelines de autoinstruccion: en un flujo que genere respuestas (modelo forward) y luego reconstruya instrucciones (este adaptador), para iterar sobre datos de alineacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Llama 2 7B requiere aproximadamente 14 GB en FP16; en cuantizacion de 4 bits, alrededor de 4-5 GB. El adaptador LoRA anade una cantidad marginal de memoria (repo de 0,1 GB).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090 (24 GB) tambien es suficiente en FP16.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores usando cuantizacion de 4 u 8 bits; en FP16 requiere al menos 16 GB.
- Opciones de despliegue: transformers + peft (carga del adaptador sobre el base), vLLM (con soporte de LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el modelo base y convertir a GGUF), TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MirageZENG/dsaa3051-llama2-kaggle-backward | 7B (base) + LoRA | 4096 | Adaptador LoRA educativo | llama2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4096 | Modelo base chat | llama2 | Hugging Face, ampliamente usado |
| Humpback (Li et al., 2024) | 7B / 13B / 33B / 65B (Llama 2) | 4096 | Modelo de retrotraduccion | llama2 | Publicado por el paper de referencia |
| Mistral-7B-Instruct | 7B | 32768 | Modelo base instruct | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un experimento educativo (asignatura DSAA3051), sin validacion en produccion ni benchmarks publicados.
- El adaptador solo cubre la direccion backward (respuesta a instruccion); no genera respuestas por si mismo de forma fiable.
- No se documentan hiperparametros, datos de entrenamiento ni metricas; la model card remite a un archivo training_receipt.json no verificado.
- Riesgo de alucinacion inherente a Llama 2 7B, agravado por el sesgo del adaptador hacia el formato de instruccion.
- Idiomas soportados no declarados; el modelo base esta entrenado predominantemente en ingles, con rendimiento limitado en castellano.
- Licencia Llama 2: permite uso comercial con restricciones (umbral de 700 millones de usuarios mensuales, obligaciones de atribucion y politicas de uso aceptable); conviene revisar los terminos antes de un despliegue comercial.
- Requiere acceso al modelo base meta-llama/Llama-2-7b-chat-hf, sujeto a su propia aprobacion en Hugging Face.
- Sesgos conocidos del modelo base (genero, raza, religion) no mitigados por el adaptador.
- Sin garantias de mantenimiento ni soporte por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/MirageZENG/dsaa3051-llama2-kaggle-backward
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Paper de referencia (Li et al., 2024): https://arxiv.org/abs/2308.06259v3
- Licencia Llama 2: https://ai.meta.com/llama/license/
