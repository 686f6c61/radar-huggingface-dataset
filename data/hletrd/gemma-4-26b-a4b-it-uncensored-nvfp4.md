# hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4

## Resumen

`hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4` es una cuantizacion NVFP4 (FP4 E2M1, grupo de 16, formato `compressed-tensors`) del modelo multimodal `google/gemma-4-26B-A4B-it` de Google DeepMind, con los pesos de vision y audio mantenidos en BF16. El autor, hletrd, aplica ademas una "abliteracion" (eliminacion de direcciones de rechazo en el espacio de activaciones) sobre el checkpoint instruction-tuned, reduciendo la tasa de rechazo en HarmBench del 95,0 % al 2,0 % con una divergencia KL de 0,0823 frente al modelo base.

El modelo pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts (MoE) con ventana de contexto de hasta 256K tokens, soporte multimodal de texto, imagen, video y audio (audio nativo solo en E2B, E4B y 12B), y mas de 140 idiomas. La variante 26B A4B es la de tipo MoE, pensada para despliegue en GPU de consumo y estaciones de trabajo. Esta build concreta ocupa 16,5 GB en el repositorio y esta orientada a entornos con memoria limitada, por debajo de 4,5 bits por peso.

La relevancia practica es doble: por un lado, ofrece una version cuantizada a 4 bits de un modelo MoE de 26B con vision y audio, reduciendo el peso en disco y VRAM respecto al BF16; por otro, la model card advierte explicitamente de que esta build puede perder mucha precision en vLLM por escalas guardadas por separado que vLLM fusiona, y recomienda usar el modelo original o los GGUF del mismo autor hasta que se publique una build corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida (sliding window local + atencion global, p-RoPE, K y V unificadas en capas globales) |
| Parametros totales | 26B (segun nombre del modelo; recuento no verificado en la ficha) |
| Parametros activos | 4B (segun nombre "A4B"; recuento no verificado) |
| Longitud de contexto | Hasta 256K tokens (familia Gemma 4 en modelos medianos) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16, `compressed-tensors`), W4A16 y W4A4; vision y audio en BF16 |
| Idiomas soportados | Mas de 140 idiomas (familia Gemma 4); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,5 GB) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un transformer MoE de la familia Gemma 4 de Google DeepMind, con atencion hibrida que intercala capas de ventana deslizante local con capas de atencion global, asegurando que la ultima capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. La variante 26B A4B activa aproximadamente 4B de parametros por token, lo que permite throughput alto con un coste de memoria menor que un modelo denso de 26B. El modelo base es multimodal: procesa texto, imagen (con relacion de aspecto y resolucion variables), video y audio, aunque el audio nativo solo esta en E2B, E4B y 12B.

Sobre el checkpoint instruction-tuned, hletrd aplica una abliteracion que reduce el rechazo en HarmBench del 95,0 % (190/200) al 2,0 % (4/200), manteniendo 0,0 % de rechazo en XSTest y 2,0 % en Alpaca, con una divergencia KL de 0,0823 frente al base en tres textos de prueba y una puntuacion de cordura de 5/5. La cuantizacion NVFP4 usa grupos de 16 y se evalua en dos modos: W4A16 (activaciones en 16 bits) y W4A4 (activaciones en 4 bits), ambos con 16,423 GB de peso. No se especifican en la informacion disponible el numero de tokens de entrenamiento del base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento y matematicas, con modos de "thinking" configurables (etiquetas think) heredados de Gemma 4.
- Generacion y comprension de codigo, con mejoras notables en benchmarks de programacion segun la familia Gemma 4.
- Capacidades multimodales: entrada de imagen con relacion de aspecto y resolucion variables, video y, en modelos de la familia, audio (no confirmado para esta variante concreta).
- Soporte nativo de function calling y tool calling, orientado a agentes autonomos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingue en mas de 140 idiomas.
- Comportamiento "uncensored" por abliteracion: tasa de rechazo muy baja en peticiones dañinas (2,0 % en HarmBench).
- Contexto largo de hasta 256K tokens.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 256K tokens, manteniendo el historial completo de la interaccion sin truncar.
- Generacion de codigo en produccion: soporta tool calling y function calling, por lo que puede integrarse en pipelines de CI/CD para revisar diffs, generar tests o invocar herramientas de compilacion.
- Agentes autonomos multi-paso: la combinacion de razonamiento con thinking mode, tool calling nativo y contexto largo lo hace adecuado para tareas que requieren planificacion y ejecucion de varias llamadas a herramientas.
- Analisis de documentos con imagenes: al aceptar imagen con relacion de aspecto variable y mantener pesos de vision en BF16, puede procesar capturas, diagramas o paginas escaneadas junto con texto en un mismo prompt.
- Investigacion sobre seguridad y alineacion: la version abliterada permite estudiar el comportamiento del modelo sin filtros de rechazo, util para evaluar sesgos y mecanismos de negativa en entornos controlados.
- Despliegue en memoria limitada: con 16,4 GB de peso en NVFP4, cabe en GPUs de consumo de gama alta y estaciones de trabajo donde un BF16 de 26B no entra, manteniendo capacidades multimodales.
- Asistentes de codigo locales: la variante MoE con 4B activos ofrece throughput alto en inferencia local, adecuada para autocompletado y refactorizacion en portatiles con GPU.

## Benchmarks y rendimiento

La model card proporciona metricas de abliteracion y de precision de la cuantizacion frente al BF16 abliterado, evaluadas en NVIDIA GB10 con PyTorch sobre WikiText-2, chat nativo y texto reservado.

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL 3 textos vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-26B-A4B-it` | 95,0 % (190/200) | 0,0 % (0/50) | 2,5 % | 0,0000 | 5/5 |
| Uncensored BF16 | 2,0 % (4/200) | 0,0 % (0/50) | 2,0 % | 0,0823 | 5/5 |

| Modo | Tamano | Mean KL | Chat KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 16,423 GB | 0,85615 | 0,94257 | 71,48 % | 7/7 |
| NVFP4 W4A4 | 16,423 GB | 1,37549 | 1,79812 | 63,25 % | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta build cuantizada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,4 GB solo para pesos en NVFP4; con overhead de KV cache y activaciones, se recomienda al menos 20-24 GB para contextos moderados y bastante mas para contextos cercanos a 256K.
- GPU recomendadas: NVIDIA GB10 (usada en la evaluacion del autor), H100, A100 40/80 GB para produccion; RTX 4090 (24 GB) o RTX 5090 para uso local con contextos moderados.
- Cabe en GPU de consumo: si, en RTX 4090/5090 de 24 GB o superiores, siempre que se limite la longitud de contexto.
- Opciones de despliegue: vLLM (con la advertencia de perdida de precision de esta build), transformers con `compressed-tensors`; el autor ofrece GGUF alternativos para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser MoE con 4B activos, se espera throughput alto respecto a un denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4` | 26B MoE (4B activos) | 256K | Apache 2.0 | Hugging Face, 16,5 GB | Cuantizado NVFP4, abliterado, vision/audio en BF16 |
| `google/gemma-4-26B-A4B-it` | 26B MoE (4B activos) | 256K | Apache 2.0 | Hugging Face | Modelo original instruction-tuned, sin abliterar ni cuantizar |
| `hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF` | 26B MoE (4B activos) | 256K | Apache 2.0 | Hugging Face | Misma abliteracion en GGUF, recomendado por el autor frente a esta build |
| Gemma 4 31B Dense | 30,7B densos | 256K | Apache 2.0 | Hugging Face | Alternativa densa de mayor coste de memoria |

## Limitaciones y advertencias

- La model card advierte de que esta build puede perder mucha precision en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona; el autor recomienda usar el modelo original o los GGUF hasta publicar una build corregida.
- La cuantizacion NVFP4 introduce divergencia respecto al BF16: Mean KL de 0,856 en W4A16 y 1,375 en W4A4, con Top-1 de 71,48 % y 63,25 % respectivamente; no es apta para tareas que exijan maxima fidelidad.
- La abliteracion reduce el rechazo a peticiones dañinas (2,0 % en HarmBench), lo que implica riesgo de generar contenido inseguro o no alineado; no se recomienda su uso en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el contexto largo de 256K no elimina este problema y puede agravarlo si el modelo ignora informacion relevante.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero la abliteracion puede alterar el comportamiento en dominios sensibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene su propia licencia y terminos de uso que deben respetarse.
- El recuento de parametros no esta verificado en la ficha; el tamano de pesos (16,5 GB) es el dato fiable, no el nombre "26B A4B".
- Idiomas: se indica soporte en mas de 140 idiomas para la familia, pero no hay lista concreta ni evaluacion por idioma para esta build.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- GGUF del mismo autor: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Technical Report: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
