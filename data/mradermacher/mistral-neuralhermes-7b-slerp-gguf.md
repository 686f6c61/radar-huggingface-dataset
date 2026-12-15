# mradermacher/mistral-NeuralHermes-7B-slerp-GGUF

## Resumen

`mradermacher/mistral-NeuralHermes-7B-slerp-GGUF` es un repositorio de cuantizaciones GGUF del modelo `manojkumal/mistral-NeuralHermes-7B-slerp`, un merge de tipo SLERP (spherical linear interpolation) generado con mergekit/lazymergekit a partir de `mistralai/Mistral-7B-Instruct-v0.2` y `mlabonne/NeuralHermes-2.5-Mistral-7B`. Lo publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face, el 4 de enero de 2025.

El modelo base tiene 7.241.732.096 parametros (aproximadamente 7,24 mil millones) y esta orientado a conversacion en ingles. Al tratarse de un merge de dos derivados de Mistral-7B, hereda la arquitectura transformer decoder-only de Mistral con atencion por ventanas deslizantes y GQA, y combina los estilos de ajuste de instrucciones de Mistral Instruct v0.2 y NeuralHermes 2.5.

Su relevancia practica es que ofrece un modelo conversacional de 7B en formato GGUF con una amplia gama de niveles de cuantizacion (desde Q2_K de 2,8 GB hasta f16 de 14,6 GB), lo que permite ejecutarlo en GPUs de consumo y en CPU mediante llama.cpp u Ollama. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral-7B: atencion por ventanas deslizantes + GQA) |
| Parametros totales | 7.241.732.096 (~7,24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-7B-Instruct-v0.2 soporta 32K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base `manojkumal/mistral-NeuralHermes-7B-slerp`) |

## Arquitectura y entrenamiento

El modelo base `manojkumal/mistral-NeuralHermes-7B-slerp` se genero mediante un merge SLERP (spherical linear interpolation) con mergekit/lazymergekit, combinando los pesos de `mistralai/Mistral-7B-Instruct-v0.2` y `mlabonne/NeuralHermes-2.5-Mistral-7B`. No se trata de un entrenamiento adicional con datos nuevos, sino de una interpolacion de pesos entre dos checkpoints ya ajustados por instrucciones. La arquitectura resultante es la de Mistral-7B: transformer decoder-only con atencion por ventanas deslizantes (sliding window attention) y grouped-query attention (GQA).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esos datos corresponderian a los modelos originales Mistral-7B-Instruct-v0.2 y NeuralHermes-2.5-Mistral-7B, no al merge. El repositorio de mradermacher solo contiene las cuantizaciones GGUF generadas a partir de esos pesos, sin datos adicionales de entrenamiento. No se menciona ninguna innovacion tecnica especifica como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Ajuste por instrucciones heredado de Mistral-7B-Instruct-v0.2 y NeuralHermes-2.5-Mistral-7B.
- Razonamiento basico y resolución de tareas de instrucciones generales.
- Generacion de codigo (capacidad heredada de los modelos base; no confirmada con benchmarks en esta ficha).
- Formato de chat conversacional (tag `conversational`).
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Capacidades multilingues limitadas al ingles segun los metadatos (`language: en`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Chat conversacional en ingles en local: el modelo puede usarse como asistente conversacional en una aplicacion de escritorio o servidor propio, cargando los GGUF Q4_K_M (4,5 GB) o Q5_K_M (5,2 GB) con llama.cpp u Ollama, lo que permite ejecucion en GPUs de consumo con buena calidad.
- Prototipado rapido de aplicaciones de IA: al ser un merge de dos modelos ajustados por instrucciones y con licencia Apache 2.0, sirve para validar productos conversacionales sin costes de licencia y con despliegue sencillo en un unico archivo GGUF.
- Inferencia en CPU o entornos sin GPU: las cuantizaciones Q2_K (2,8 GB) y Q3_K_S (3,3 GB) permiten ejecutar el modelo en CPUs modernas con RAM suficiente, util para pruebas de concepto y entornos con recursos limitados.
- Generacion de codigo y asistencia tecnica en ingles: puede integrarse en editores o scripts para autocompletar y explicar codigo, aprovechando la base Mistral-7B-Instruct y NeuralHermes, aunque sin garantias de calidad verificadas por benchmarks publicados.
- Clasificacion y resumen de texto en ingles: el modelo puede utilizarse para tareas de procesamiento de lenguaje natural como resumen de documentos o clasificacion de mensajes, con la ventaja de poder desplegarse en una unica GPU de 8-16 GB.
- Evaluacion comparativa de tecnicas de merge: al ser un ejemplo de SLERP entre dos modelos, es util para investigadores que quieran reproducir o comparar el efecto de distintos merges sobre modelos Mistral-7B, cargando las distintas cuantizaciones para medir calidad frente a tamano.
- Despliegue en pipelines con endpoints compatibles: el tag `endpoints_compatible` sugiere que puede servirse en infraestructuras de inferencia estandar (vLLM, TGI o servidores compatibles con la API de Hugging Face Endpoints) para aplicaciones de chat en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~2,8 GB, Q3_K_S ~3,3 GB, Q3_K_M ~3,6 GB, Q3_K_L ~3,9 GB, IQ4_XS ~4,0 GB, Q4_K_S ~4,2 GB, Q4_K_M ~4,5 GB, Q5_K_S ~5,1 GB, Q5_K_M ~5,2 GB, Q6_K ~6,0 GB, Q8_0 ~7,8 GB, f16 ~14,6 GB (tamanos de archivo indicados por el autor; la VRAM real depende del contexto y del backend).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, las cuantizaciones Q4 a Q6 caben en GPUs de consumo con 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090); las cuantizaciones f16 y Q8_0 requieren GPUs de 16 GB o mas.
- Cabe en consumer GPU: si, en GPUs con 8 GB o mas usando cuantizaciones Q4_K_M o inferiores; en GPUs de 4-6 GB solo con cuantizaciones Q2_K o Q3.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base tambien puede servirse con transformers, vLLM o TGI si se usa el formato safetensors del repositorio original.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mistral-NeuralHermes-7B-slerp-GGUF (este) | ~7,24B | no disponible | apache-2.0 | GGUF en HF | Merge SLERP de Mistral-7B-Instruct-v0.2 y NeuralHermes-2.5-Mistral-7B, solo ingles |
| Mistral-7B-Instruct-v0.2 | ~7,24B | 32K (segun documentacion del modelo original) | apache-2.0 | safetensors y GGUF en HF | Uno de los modelos base del merge; ajustado por instrucciones |
| NeuralHermes-2.5-Mistral-7B | ~7,24B | no disponible en esta ficha | apache-2.0 | safetensors y GGUF en HF | Otro de los modelos base del merge; orientado a conversacion |
| Modelos Mistral-7B mergeados de la comunidad (por ejemplo, variantes de OpenHermes/Mistral) | ~7,24B | variable | variable (a menudo apache-2.0) | GGUF en HF | Categoria similar de merges de 7B; no se dispone de datos concretos en esta informacion |

No se dispone de datos de rendimiento comparativo (benchmarks) en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Mistral-7B y NeuralHermes, es probable que herede sesgos de sus datos de entrenamiento, pero no se documentan.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas para este merge; como cualquier modelo de 7B ajustado por instrucciones, puede generar contenido incorrecto con apariencia de certeza.
- Limitaciones de contexto o idioma: los metadatos indican solo ingles (`language: en`); el rendimiento en castellano no esta garantizado. La longitud de contexto no se confirma en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar las licencias de los modelos base (Mistral-7B-Instruct-v0.2 y NeuralHermes-2.5-Mistral-7B), ambas Apache 2.0 segun la informacion disponible.
- Caveats para produccion: es un merge experimental de la comunidad, sin benchmarks publicados; no se recomienda como modelo principal en produccion sin evaluacion propia. Las cuantizaciones Q2_K y Q3_K_M tienen menor calidad segun el propio autor (Q3_K_M marcado como "lower quality"). No hay cuantizaciones con imatrix/weighted disponibles por parte del autor en el momento de la publicacion.
- El repositorio ocupa 63,9 GB por incluir todas las cuantizaciones; para descargar solo una variante, usar el archivo GGUF concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/mistral-NeuralHermes-7B-slerp-GGUF
- Modelo base (merge): https://huggingface.co/manojkumal/mistral-NeuralHermes-7B-slerp
- Modelo base original 1: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Modelo base original 2: https://huggingface.co/mlabonne/NeuralHermes-2.5-Mistral-7B
- Pagina de descargas de cuantizaciones: https://hf.tst.eu/model#mistral-NeuralHermes-7B-slerp-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil de mradermacher: https://huggingface.co/mradermacher
- Perfil de nicoboss: https://huggingface.co/nicoboss
- Web de nethype GmbH: https://www.nethype.de/
