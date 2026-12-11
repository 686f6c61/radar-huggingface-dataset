# kerasformers/gpt2_large

## Resumen

`kerasformers/gpt2_large` es una conversión a Keras 3 de los pesos de `openai-community/gpt2-large`, el modelo de lenguaje decoder-only publicado originalmente por OpenAI en 2019 dentro de la familia GPT-2. Lo desarrolla el proyecto ZeroModels (IMvision12), cuyo objetivo es ofrecer implementaciones puras en Keras 3 que se ejecutan sin modificaciones sobre tres backends: TensorFlow, PyTorch y JAX. No se trata de un modelo nuevo ni de un fine-tuning con datos adicionales: es una reimplementación del mismo conjunto de pesos (774M parámetros) empaquetada con su tokenizador para que pueda cargarse con una única llamada `from_weights`.

El modelo resuelve un problema de portabilidad e interoperabilidad: permite usar GPT-2-large en entornos donde Keras 3 es el marco de referencia, cambiando de backend mediante la variable de entorno `KERAS_BACKEND` sin reescribir código. Es relevante para investigación educativa, prototipado rápido, docencia sobre arquitecturas transformer y comparación de rendimiento entre backends, no tanto para aplicaciones de producción que requieran instrucciones o razonamiento moderno.

Arquitectónicamente es un transformer decoder-only de 36 capas con embeddings posicionales absolutos aprendidos, bloques con pre-LayerNorm, activación `gelu_new`, cabeza de salida atada a los embeddings de entrada y tokenizador BPE a nivel de byte con vocabulario de 50 257 tokens. La longitud de contexto es de 1024 tokens y el modelo es un modelo base de completado, sin plantilla de chat ni ajuste por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2), pre-LayerNorm, embeddings posicionales absolutos aprendidos, `gelu_new`, cabeza de salida atada |
| Parametros totales | 774M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (el repo publica pesos en el formato de la libreria zeromodels; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT (heredada de la publicacion original de OpenAI GPT-2) |
| Formato de pesos | pesos propios de la libreria `zeromodels` (carga via `from_weights`); compatible con safetensors de `openai-community/gpt2-large` mediante el prefijo `hf:` |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 large: 36 capas de transformer decoder-only, dimensión de modelo de 1280, 20 cabezas de atención y 774M parámetros. Usa embeddings posicionales absolutos aprendidos (no RoPE), pre-LayerNorm en cada bloque, activación `gelu_new` en la MLP y una cabeza de lenguaje atada a la matriz de embeddings de tokens. El tokenizador es BPE a nivel de byte con 50 257 entradas, lo que evita tokens fuera de vocabulario para texto en inglés.

El entrenamiento original de OpenAI se realizó sobre WebText, un corpus de páginas web enlazadas desde Reddit con al menos 3 puntos de karma, con un total reportado de unos 40 GB de texto en inglés. No hubo RLHF, DPO ni ajuste por instrucciones: es un modelo base entrenado con el objetivo clásico de modelado de lenguaje autorregresivo. Esta conversión no añade entrenamiento ni datos: replica los pesos de `openai-community/gpt2-large` en una implementación Keras 3, de modo que la innovación técnica aquí es la portabilidad entre backends (TensorFlow, PyTorch y JAX) con el mismo código, no una mejora de capacidad.

## Capacidades

- Generacion de texto en ingles mediante completado de prompt (modelo base, sin plantilla de chat).
- Continuacion coherente de parrafos a corto plazo (decenas a pocos cientos de tokens).
- Generacion condicionada por estilo o tono si el prompt lo induce (few-shot implicito).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma fiable.
- Capacidades multilingues: limitadas en la practica al ingles; el tokenizador BPE a nivel de byte puede codificar otros idiomas, pero el modelo no fue entrenado para ellos.
- Capacidad especial: ejecucion del mismo codigo en TensorFlow, PyTorch y JAX mediante `KERAS_BACKEND`; modo thinking no disponible; vision y audio no disponibles.

## Casos de uso

- Docencia y formacion sobre transformers: permite cargar un GPT-2 large real en Keras 3 y recorrer su grafo (atención, LayerNorm, MLP) con fines didácticos, sin dependencias de frameworks propietarios.
- Prototipado rapido de pipelines de generacion de texto: sirve como baseline barato para validar tokenizadores, decodificacion y plantillas de prompt antes de pasar a modelos mayores.
- Comparacion de backends: util para medir latencia y throughput del mismo modelo en TensorFlow, PyTorch y JAX y decidir el backend de un servicio de inferencia.
- Generacion de texto creativo en ingles (descripciones, parrafos de relleno, ideas): adecuado por su tamaño manejable y su licencia MIT, sin requisitos de GPU de gama alta.
- Pruebas de regresion en infraestructura de inferencia: al ser un modelo pequeno y bien conocido, sirve como referencia para validar versiones de Keras, CUDA o drivers en un cluster.
- Experimentos de interpretabilidad y analisis de activaciones: el acceso directo a los pesos en Keras facilita extraer matrices de atencion y estados ocultos capa a capa sin envoltorios adicionales.
- Generacion de datos sinteticos de baja exigencia: completar plantillas o generar variaciones de frases en tareas de aumento de datos donde no se requiere alta factualidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,1 GB solo de pesos (el repo ocupa 3,1 GB), mas activaciones y cache KV; en torno a 4-5 GB en total.
- VRAM estimada en fp16/bf16: unos 1,6 GB de pesos, con un pico practico de 2-3 GB.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con margen amplio; tambien en GPUs de 8 GB en fp16.
- GPU recomendadas para produccion: A100, H100 o L40S para mayor throughput; para desarrollo basta una RTX 4090 o incluso CPU.
- Opciones de despliegue: la via documentada es la libreria `zeromodels` sobre Keras 3 con backend TensorFlow, PyTorch o JAX. No se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `kerasformers/gpt2_large` (esta ficha) | 774M | 1024 | MIT | Hugging Face, libreria `zeromodels` (Keras 3) | Conversion multi-backend de GPT-2 large |
| `openai-community/gpt2-large` | 774M | 1024 | MIT | Hugging Face, transformers, safetensors | Modelo original de referencia; mismo comportamiento |
| `zeromodels/gpt2_xl` | 1.5B | 1024 | MIT | Hugging Face, libreria `zeromodels` | Variante mayor de la misma familia, misma API de carga |
| `zeromodels/gpt2_medium` | 355M | 1024 | MIT | Hugging Face, libreria `zeromodels` | Variante menor, menor coste de inferencia |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer diferencias de calidad medibles entre estas variantes.

## Limitaciones y advertencias

- Es un modelo base de 2019: no sigue instrucciones, no tiene plantilla de chat y no debe usarse como asistente conversacional sin un ajuste posterior.
- Riesgo alto de alucinacion y de generar contenido factualmente incorrecto o incoherente mas alla de unos cientos de tokens.
- Ventana de contexto de solo 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado unicamente en ingles: el rendimiento en castellano sera deficiente aunque el tokenizador pueda codificarlo.
- Sesgos conocidos: el corpus WebText procede de enlaces de Reddit y arrastra sesgos de genero, raza, religion y vision del mundo propios de esa fuente; no se documenta ninguna mitigacion.
- Licencia MIT: permite uso comercial sin restricciones de atribucion mas alla de la propia MIT, pero el autor no ofrece garantias.
- Repo con muy poca traccion (138 descargas, 0 likes) en el momento de la consulta: menor probabilidad de mantenimiento y de soporte comunitario.
- Dependencia de la libreria `zeromodels` y de Keras 3: requiere fijar versiones y establecer `KERAS_BACKEND` antes de importar; no es un artefacto plug-and-play en transformers.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de muy baja VRAM sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kerasformers/gpt2_large
- Modelo base en Hugging Face: https://huggingface.co/openai-community/gpt2-large
- Repositorio ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentacion de GPT-2 en ZeroModels: https://imvision12.github.io/ZeroModels/gpt2/
- Documentacion de carga de pesos: https://imvision12.github.io/ZeroModels/loading_weights/
- Paper original: https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
- Variantes de la familia: https://huggingface.co/zeromodels/gpt2 , https://huggingface.co/zeromodels/gpt2_medium , https://huggingface.co/zeromodels/gpt2_xl
