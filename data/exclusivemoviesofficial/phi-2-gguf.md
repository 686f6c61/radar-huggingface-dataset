# ExclusiveMoviesOfficial/phi-2-GGUF

## Resumen

Este repositorio contiene serializaciones en formato GGUF del modelo phi-2 de Microsoft, un transformer decoder-only de 2.780 millones de parametros publicado originalmente en diciembre de 2023. No se trata de un modelo nuevo ni de un fine-tune: son los mismos pesos de `microsoft/phi-2` re-codificados para su uso con llama.cpp y otras herramientas compatibles con GGUF, lo que permite ejecutar el modelo en CPU y en GPUs de consumo sin necesidad de un framework de inferencia completo.

phi-2 es relevante por su relacion calidad/tamano: con solo 2.7B de parametros, Microsoft lo entreno sobre un corpus curado de libros de texto y datos sinteticos ("textbooks are all you need"), lo que le permitio competir con modelos de hasta 13B y 7B en tareas de razonamiento y codigo en el momento de su publicacion. Su licencia MIT lo hace plenamente utilizable en entornos comerciales, algo poco habitual en modelos de esa generacion.

El repositorio incluye tres ficheros: una re-codificacion fp16 (5,56 GB), una cuantizacion q4_0 (1,60 GB) y una q2_k (1,11 GB). El autor no documenta la version del conversor ni los comandos empleados, y no publica ninguna evaluacion propia de los ficheros cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (estilo GPT, con atencion MHA y sesgo en LayerNorm) |
| Parametros totales | 2.779.683.840 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (heredado del modelo base) |
| Tipos de cuantizacion | fp16, q4_0, q2_k |
| Idiomas soportados | ingles (segun model card del autor) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento

phi-2 es un transformer decoder-only denso de 2.7B parametros con 32 capas, dimension oculta de 2560, 32 cabezas de atencion y contexto de 2048 tokens. Microsoft lo entreno sobre un corpus de aproximadamente 250.000 millones de tokens combinando datos web filtrados y datos sinteticos generados por modelos mayores, con enfasis en contenido tipo libro de texto y ejercicios de razonamiento y codigo. El entrenamiento no incluyo RLHF ni DPO: es un modelo base, no un modelo de instrucciones, por lo que no responde de forma fiable a formatos de chat convencionales sin ajuste adicional.

Este repositorio no aporta ninguna innovacion arquitectonica: solo re-codifica los pesos originales a GGUF. La model card del autor no especifica la version del conversor (llama.cpp `convert-hf-to-gguf.py` u otro), ni el metodo exacto de cuantizacion mas alla de los nombres estandar q4_0 y q2_k.

## Capacidades

- Generacion de texto en ingles con capacidad de razonamiento de sentido comun y conocimiento general.
- Generacion de codigo en Python y otros lenguajes, con soporte razonable para funciones y scripts.
- Razonamiento matematico basico y resolucion de problemas de nivel escolar.
- Capacidad de seguir instrucciones limitada: al ser un modelo base, requiere prompts bien estructurados y no tiene un formato de chat nativo.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte de agentes, vision, audio ni modo thinking.
- Multilingue limitado: la model card solo declara ingles; el rendimiento en castellano es marginal.

## Casos de uso

- Prototipado local sin GPU: el fichero q4_0 (1,6 GB) cabe en portatiles modestos y permite experimentar con generacion de texto en CPU mediante llama.cpp u Ollama.
- Generacion de codigo en entornos con recursos limitados: util para autocompletado de scripts o generacion de funciones simples en pipelines de desarrollo sin acceso a APIs externas.
- Educacion y demostraciones: su tamano reducido y licencia MIT lo hacen adecuado para talleres donde se ensena a desplegar modelos locales.
- Filtrado y clasificacion de texto: con prompts adecuados puede usarse para tareas de extraccion o categorizacion en ingles sobre documentos cortos (contexto de 2048 tokens).
- Generacion de datos sinteticos de bajo coste: util como generador auxiliar en pipelines donde el coste por token importa.
- Base para fine-tuning: al ser un modelo base con licencia permisiva, sirve como punto de partida para adaptaciones a dominio en ingles antes de cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio indica explicitamente que no publica ninguna cifra de evaluacion propia y que los resultados publicados de phi-2 corresponden a los pesos originales, no a los ficheros cuantizados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,6 GB en fp16, 1,7 GB en q4_0 y 1,2 GB en q2_k (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) para fp16; GPUs con 4 GB o menos sirven para q4_0 y q2_k.
- Cabe en GPU de consumo: si, en todas las RTX y en muchas GPUs integradas para las versiones cuantizadas.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, y servidores compatibles con GGUF (por ejemplo, text-generation-webui). No es compatible directamente con vLLM ni TGI en formato GGUF sin conversion a safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| phi-2 (este repo, GGUF) | 2,7B | 2048 | MIT | GGUF | Modelo base, solo ingles |
| microsoft/phi-2 (original) | 2,7B | 2048 | MIT | safetensors | Requiere framework de inferencia |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | safetensors, GGUF | Menor capacidad, mas ligero |
| Qwen2.5-3B | 3,1B | 32768 | Apache 2.0 | safetensors, GGUF | Multilingue, contexto mucho mayor |

## Limitaciones y advertencias

- Es un modelo base, no un modelo de instrucciones: no sigue formatos de chat de forma fiable sin un prompt engineering cuidadoso o fine-tuning.
- Solo declara soporte de ingles; el rendimiento en castellano es bajo y no recomendado para produccion en ese idioma.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Las cuantizaciones q4_0 y q2_k son lossy: la salida difiere de los pesos originales y no se han evaluado en este repositorio.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas factuales.
- Sesgos presentes en los datos de entrenamiento originales de Microsoft, no auditados en esta re-publicacion.
- El autor no documenta el proceso de conversion ni la version de llama.cpp, lo que dificulta la reproducibilidad.
- Licencia MIT permite uso comercial, pero conviene revisar la licencia original de `microsoft/phi-2` para confirmar terminos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ExclusiveMoviesOfficial/phi-2-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-2
- Licencia original: https://huggingface.co/microsoft/phi-2/blob/main/LICENSE
- Re-publicacion de pesos originales: https://huggingface.co/ExclusiveMoviesOfficial/phi-2
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Paper "Textbooks Are All You Need" (referencia del entrenamiento de phi-2): https://arxiv.org/abs/2306.11644
