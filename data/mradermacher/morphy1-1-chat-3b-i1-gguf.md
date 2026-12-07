# mradermacher/Morphy1.1-Chat-3B-i1-GGUF

## Resumen

Morphy1.1-Chat-3B-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Morphy1.1-Chat-3B, desarrollado originalmente por moolvylabs y cuantizado por mradermacher. Se trata de un modelo conversacional de 3.085.938.688 parametros (aproximadamente 3B) orientado a tareas de chat, con soporte declarado para ingles y ruso. Esta publicacion no es un modelo nuevo, sino una redistribucion optimizada para inferencia local mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que las cuantizaciones con imatrix (etiquetadas i1) permiten ejecutar un modelo de 3B en hardware de consumo con perdidas de calidad controladas. El repositorio ofrece un abanico de 24 variantes que van desde IQ1_S (0,9 GB) hasta Q6_K (2,6 GB), lo que facilita desplegar el modelo en GPUs con poca VRAM, CPUs o sistemas embebidos. La licencia Apache 2.0 del modelo base permite uso comercial sin restricciones adicionales.

El modelo base esta etiquetado como conversational y se distribuye bajo licencia apache-2.0. No se dispone de informacion detallada sobre la arquitectura interna, los datos de entrenamiento ni los benchmarks en la informacion proporcionada; esta ficha se limita a documentar lo que consta en la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformers; presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamano del repo | 36,8 GB (incluye todas las variantes) |
| Cuantizacion | pesos cuantizados con imatrix (quantize_version 2, output_tensor_quantised 1) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base moolvylabs/Morphy1.1-Chat-3B en la documentacion proporcionada. Por el nombre y el pipeline declarado (transformers) se trata presumiblemente de un transformer decoder-only de aproximadamente 3B parametros, pero no se confirma ni el tipo de atencion, ni si emplea GQA, ni la funcion de activacion. Tampoco consta el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT.

Lo que si documenta esta publicacion es el proceso de cuantizacion: mradermacher ha generado las variantes i1 (imatrix) a partir del modelo base usando un fichero imatrix propio (Morphy1.1-Chat-3B.imatrix.gguf, 0,1 GB) y el pipeline de cuantizacion de llama.cpp con quantize_version 2 y cuantizacion de tensores de salida activada. Las cuantizaciones i1 suelen ofrecer mejor relacion calidad/tamano que las estaticas equivalentes, especialmente en rangos bajos (IQ2, IQ3). El autor indica que las cuantizaciones estaticas estan disponibles en un repositorio separado (Morphy1.1-Chat-3B-GGUF).

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational" del modelo base.
- Soporte bilingue declarado: ingles y ruso.
- Inferencia local mediante llama.cpp y ecosistema GGUF (Ollama, LM Studio, koboldcpp, text-generation-webui, entre otros).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No consta soporte explicito de tool calling, function calling ni agentes multi-paso.
- No consta modo thinking, vision, audio ni otras capacidades multimodales.
- No consta soporte de razonamiento extendido ni decodificacion especulativa especifica.

## Casos de uso

- Chat local en hardware modesto: con la variante i1-Q4_K_M (2,0 GB) el modelo cabe en GPUs de 4 GB de VRAM o incluso en CPU con RAM suficiente, lo que permite desplegar un asistente conversacional privado sin conexion.
- Prototipado rapido de aplicaciones de chat: la variante i1-IQ3_M (1,6 GB) permite iterar en portatiles sin GPU dedicada, reduciendo el ciclo de desarrollo antes de escalar a un modelo mayor.
- Procesamiento de texto en ruso e ingles: util para traduccion asistida, resumen o clasificacion en entornos bilingues donde no se requiere un modelo grande.
- Despliegue en dispositivos edge: las variantes IQ1/IQ2 (0,9-1,2 GB) caben en Raspberry Pi 5 con 8 GB de RAM o en mini-PC, habilitando asistentes embebidos de bajo consumo.
- Generacion de texto offline en entornos air-gapped: al ser un GGUF autocontenido y con licencia Apache 2.0, se puede integrar en sistemas sin acceso a red sin dependencias de API.
- Filtrado y moderacion de contenido en pipelines: la baja latencia de un 3B cuantizado permite clasificar o reescribir textos en tiempo casi real dentro de un flujo mayor.
- Educacion e investigacion: sirve como banco de pruebas para estudiar el impacto de distintas cuantizaciones (de IQ1_S a Q6_K) sobre la calidad de salida en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun variante):
  - i1-IQ1_S: ~0,9 GB de pesos, ~1,5 GB con contexto y overhead.
  - i1-IQ2_M: ~1,2 GB de pesos, ~1,8 GB con contexto.
  - i1-IQ3_M: ~1,6 GB de pesos, ~2,2 GB con contexto.
  - i1-Q4_K_M: ~2,0 GB de pesos, ~2,6 GB con contexto.
  - i1-Q5_K_M: ~2,3 GB de pesos, ~3,0 GB con contexto.
  - i1-Q6_K: ~2,6 GB de pesos, ~3,3 GB con contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100). En GPUs de gama alta el modelo queda limitado por ancho de banda de memoria, no por computo.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas; las variantes IQ2/IQ3 caben incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, text-generation-webui, llama-cpp-python; tambien vLLM o TGI si se convierte a safetensors (no incluido en este repo).
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia orientativa, un 3B cuantizado a Q4 en una RTX 4090 suele superar las 100 tok/s, pero este dato no consta en la documentacion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Morphy1.1-Chat-3B-i1-GGUF (este) | 3,09B | no disponible | en, ru | apache-2.0 | GGUF |
| moolvylabs/Morphy1.1-Chat-3B (base) | 3,09B | no disponible | en, ru | apache-2.0 | safetensors |
| mradermacher/Morphy1.1-Chat-3B-GGUF (estatico) | 3,09B | no disponible | en, ru | apache-2.0 | GGUF |
| Otros 3B comparables (p. ej. Llama 3.2 3B, Qwen2.5 3B) | ~3B | 128K (Qwen2.5) / 128K (Llama 3.2) | multilingue | licencias propias | safetensors, GGUF |

No se dispone de datos de rendimiento del modelo base ni de comparativas oficiales con alternativas, por lo que la comparacion se limita a parametros, licencia y formato. La principal ventaja frente a alternativas es la licencia Apache 2.0 y la disponibilidad de cuantizaciones imatrix muy agresivas (hasta IQ1_S), que permiten ejecucion en hardware extremadamente limitado.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo base; al ser un modelo de 3B entrenado con datos desconocidos, es probable que presente sesgos de genero, raza o idioma, pero no consta documentacion al respecto.
- Riesgo de alucinacion elevado por el tamano reducido (3B) y la falta de informacion sobre el proceso de alineacion.
- Cobertura limitada de idiomas: solo consta ingles y ruso; el rendimiento en castellano no esta garantizado y probablemente sea deficiente.
- Las cuantizaciones por debajo de Q4 (IQ1, IQ2) degradan notablemente la calidad; el propio autor advierte "very low quality" en Q2_K_S y "for the desperate" en IQ1_S. No se recomiendan para produccion.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el usuario debe verificar que el modelo base no incluya clausulas adicionales (la model card del base no se ha podido consultar en esta informacion).
- No consta informacion sobre longitud de contexto; si el modelo base tiene una ventana corta (p. ej. 4K-8K), las conversaciones largas se truncaran.
- El repositorio pesa 36,8 GB por incluir todas las variantes; conviene descargar solo el fichero GGUF necesario.
- No hay garantia de soporte de tool calling ni de agentes; la etiqueta "conversational" sugiere uso de chat basico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Morphy1.1-Chat-3B-i1-GGUF
- Modelo base: https://huggingface.co/moolvylabs/Morphy1.1-Chat-3B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Morphy1.1-Chat-3B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Morphy1.1-Chat-3B-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
