# mradermacher/LFM3-1.7B-Looped-Abliterated-i1-GGUF

## Resumen

LFM3-1.7B-Looped-Abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo OpenIntelligenceNet/LFM3-1.7B-Looped-Abliterated, publicada por el usuario mradermacher. El modelo base deriva de la familia LFM3 (Liquid Foundation Model 3) de Liquid AI, una arquitectura de tipo "looped transformer" que reutiliza bloques de atencion en varias pasadas para aumentar la capacidad efectiva sin incrementar proporcionalmente el numero de parametros. La variante "Abliterated" indica que se ha aplicado la tecnica de abliteration, que elimina direcciones de activacion asociadas a rechazos de seguridad, dando lugar a un modelo "uncensored".

El repositorio contiene cuantizaciones con imatrix (importancia matricial) generadas con llama.cpp, pensadas para ejecucion local en hardware de consumo. El modelo base declara 1.050.903 parametros en safetensors, un dato que resulta llamativamente bajo para un modelo etiquetado como 1.7B y que conviene tratar con cautela. La licencia declarada es Apache 2.0 y el unico idioma soportado indicado es el ingles.

Es relevante ahora por su combinacion de tamano reducido, arquitectura experimental (looped) y ausencia de filtros de rechazo, lo que lo hace atractivo para experimentacion en entornos con recursos limitados y para investigacion sobre alineacion y comportamiento de modelos sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (familia LFM3, Liquid AI) |
| Parametros totales | 1.050.903 (segun safetensors del repo; etiquetado como 1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL, Q5_K_S, Q5_K_M, Q6_K (con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) e imatrix; el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM3 de Liquid AI y emplea una arquitectura de tipo looped transformer, en la que un conjunto de bloques se aplica repetidamente sobre la representacion latente para incrementar la profundidad efectiva sin multiplicar el numero de parametros. Esta tecnica busca mejorar la eficiencia computacional y la capacidad de razonamiento por parametro. El repositorio incluye la etiqueta "torchao", lo que sugiere el uso de tecnicas de cuantizacion o entrenamiento consciente de cuantizacion en el modelo original.

La variante "Abliterated" implica un post-procesado de abliteration sobre el modelo alineado: se identifican direcciones en el espacio de activaciones responsables de los comportamientos de rechazo y se eliminan, produciendo un modelo sin censura. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La cuantizacion GGUF ha sido realizada por mradermacher con ficheros imatrix para preservar la calidad en tasas de bits bajas.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento y respuesta a instrucciones (modelo de tipo instruct, aunque no se detalla el proceso de alineacion).
- Comportamiento sin censura: la abliteration elimina los rechazos, permitiendo generar contenido que el modelo original rechazaria.
- Ejecucion local eficiente gracias a las cuantizaciones GGUF de bajo tamano.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Experimentacion en hardware de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en portatiles con GPU integrada o CPU, util para prototipado rapido de pipelines de generacion de texto.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar como la eliminacion de direcciones de rechazo afecta al comportamiento del modelo, comparandolo con el modelo base alineado.
- Generacion creativa sin restricciones: escritura de ficcion o guiones donde los filtros de seguridad del modelo original resultarian limitantes, siempre que el uso cumpla la legalidad aplicable.
- Evaluacion de arquitecturas looped: sirve como banco de pruebas para medir el rendimiento de transformers con reutilizacion de bloques frente a transformers convencionales del mismo tamano.
- Despliegue embebido y edge computing: el tamano reducido de las cuantizaciones IQ2/IQ3 permite integrar el modelo en dispositivos con poca memoria para tareas de clasificacion o generacion corta.
- Fine-tuning ligero sobre GGUF: mediante tecnicas compatibles con llama.cpp, se puede adaptar el modelo a dominios especificos (por ejemplo, generacion de texto tecnico en ingles) partiendo de una cuantizacion de alta calidad.
- Benchmarking de cuantizaciones: el repositorio incluye multiples variantes (Q2 a Q6, IQ1 a IQ4), lo que permite comparar la degradacion de perplejidad segun la tasa de bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: las cuantizaciones van desde aproximadamente 0,5 GB (IQ1_S) hasta aproximadamente 1,4 GB (Q6_K) para un modelo de ~1.7B parametros; el fichero imatrix ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente para las cuantizaciones Q4/Q5; para Q6_K se recomienda 3 GB o mas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponible en la informacion proporcionada; por el tamano, se espera un throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Looped-Abliterated (este) | ~1.7B (1.050.903 segun safetensors) | no disponible | Apache 2.0 | GGUF, safetensors | Looped transformer, abliterated, solo ingles |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | GGUF, safetensors | Transformer convencional, multilingue parcial |
| Qwen2.5-1.5B | 1.5B | 32.768 | Apache 2.0 | GGUF, safetensors | Multilingue, buen rendimiento en codigo y matematicas |
| SmolLM2-1.7B | 1.7B | 8192 | Apache 2.0 | GGUF, safetensors | Entrenado en 11T tokens, buen equilibrio calidad/tamano |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de datos de rendimiento del modelo evaluado para una comparacion cuantitativa.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido ofensivo, ilegal o peligroso; no debe desplegarse en produccion orientada al publico sin filtros externos.
- Solo soporta ingles; el rendimiento en castellano u otros idiomas sera deficiente.
- El dato de parametros totales (1.050.903) es incoherente con la etiqueta "1.7B"; conviene verificar el modelo base antes de asumir capacidades.
- Riesgo elevado de alucinacion por el tamano reducido y la falta de datos sobre el entrenamiento.
- No hay informacion sobre sesgos, dataset de entrenamiento ni proceso de alineacion, lo que dificulta evaluar su comportamiento en dominios sensibles.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias; el uso de un modelo abliterated puede contravenir terminos de servicio de plataformas que lo alojen.
- No se dispone de contexto maximo documentado, lo que limita el diseno de aplicaciones con ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-1.7B-Looped-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/OpenIntelligenceNet/LFM3-1.7B-Looped-Abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/LFM3-1.7B-Looped-Abliterated-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#LFM3-1.7B-Looped-Abliterated-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
