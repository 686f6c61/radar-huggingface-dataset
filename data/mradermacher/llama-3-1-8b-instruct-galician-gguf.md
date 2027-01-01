# mradermacher/Llama-3.1-8B-Instruct-Galician-GGUF

## Resumen

Llama-3.1-8B-Instruct-Galician-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo irlab-udc/Llama-3.1-8B-Instruct-Galician, un fine-tuning de Llama 3.1 8B Instruct adaptado al gallego por el grupo irlab-udc (Universidade da Coruna). El trabajo de cuantizacion lo firma mradermacher y publica variantes desde Q2_K (3,3 GB) hasta f16 (16,2 GB). El modelo resuelve la necesidad de desplegar un asistente conversacional en gallego sobre hardware modesto, tanto en GPU como en CPU, sin depender de servicios en la nube.

El modelo base conserva la arquitectura transformer decoder-only de Llama 3.1 8B, con 8.030.261.312 parametros y el tokenizador original. Al estar especializado en gallego mediante fine-tuning sobre Llama 3.1 8B Instruct, mantiene la interfaz conversacional y las capacidades generales del original, con mejor competencia en la lengua gallega. Su relevancia practica radica en que permite ejecutar inferencia local en gallego con llama.cpp, Ollama u otros motores compatibles con GGUF, algo inusual dado que pocos modelos de 8B publican pesos cuantizados en esta lengua.

El repositorio tiene 721 descargas y 0 likes en el momento de la consulta, con un tamano total de 82,8 GB explicado por contener mas de una quincena de archivos cuantizados. La licencia es llama3.1, la misma del modelo base, lo que impone las restricciones de uso de Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct con fine-tuning al gallego) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Gallego (gl) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (archivos estaticos, sin quants con imatrix disponibles) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only con 8.030.261.312 parametros, heredado de Llama 3.1 8B Instruct y adaptado al gallego por el equipo irlab-udc. El proceso concreto de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no esta disponible en la informacion proporcionada. Los archivos GGUF publicados por mradermacher son cuantizaciones estaticas del modelo original en formato Hugging Face convertido, sin quants ponderados ni con imatrix; el autor indica que no tenia previstos estos ultimos en el momento de la publicacion.

Las cuantizaciones cubren desde 3,3 GB (Q2_K) hasta 16,2 GB (f16), lo que permite ajustar el equilibrio entre calidad y memoria. El autor recomienda Q4_K_S y Q4_K_M como opciones rapidas y equilibradas, Q6_K por calidad muy buena y Q8_0 como mejor calidad manteniendo velocidad. La model card advierte que los quants IQ suelen ser preferibles frente a quants no IQ de tamanos similares.

## Capacidades

- Generacion de texto conversacional en gallego como idioma principal.
- Razonamiento y respuesta a instrucciones heredados de Llama 3.1 8B Instruct.
- Generacion de codigo y matematicas basicas (capacidades generales del modelo base, no verificadas especificamente en gallego).
- Conversacion multi-turno en formato instruct.
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible").
- Soporte de tool calling y function calling: no disponible como dato verificado en la informacion proporcionada (el modelo base Llama 3.1 lo soporta, pero no se confirma en esta ficha).
- Modo thinking: no disponible.

## Casos de uso

- Asistentes conversacionales en gallego para administraciones publicas: el modelo responde en gallego con los pesos cuantizados Q4_K_M (5,0 GB) en un servidor con una unica GPU consumer, ofreciendo atencion en la lengua cooficial sin depender de API externas.
- Generacion de contenidos locales: redaccion de textos turisticos, comunicados o descripciones de productos en gallego, con despliegue en OLLAMA o llama.cpp sobre una estacion de trabajo.
- Traduccion y resumen castellano-gallego asistido: el modelo, al derivar de Llama 3.1 8B Instruct, puede apoyar tareas de pos-edicion de traducciones hacia gallego con la variante Q6_K para maxima calidad.
- Educacion y aprendizaje de la lengua: tutoria conversacional en gallego para practicar la lengua o resolver dudas gramaticales, desplegado en local sin costes recurrentes.
- Investigacion en procesamiento del lenguaje natural en gallego: experimentacion con un modelo adaptado a la lengua y cuantizado en un rango de precisiones para medir el impacto de la cuantizacion en una lengua minoritaria.
- Prototipado en entornos sin GPU: las variantes Q3_K_S o IQ3_S (3,6-3,8 GB) permiten ejecutar inferencia en CPU sobre portatiles y validar aplicaciones antes de escalar a hardware mayor.
- Atencion al cliente en sectores gallegos (comercio, hostileria, sanidad publica): despliegue con llama.cpp en un servidor modesto que gestiona conversaciones en gallego con costes controlados.
- Integracion en pipelines de generacion aumentada: uso del GGUF desde frameworks compatibles para consultas sobre documentacion interna en gallego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion: Q2_K ~3,3 GB; Q3_K_S ~3,8 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB (valores de tamano de archivo; se requiere margen adicional para KV cache y contexto).
- GPUs recomendadas: A100/H100 para f16 y produccion de alta concurrencia; RTX 4090 o RTX 3090 para Q4_K_M, Q5_K_M y Q6_K con comodidad; tarjetas de 8 GB (RTX 3060, RTX 2070) suficientes para Q4_K_S en contexto moderado.
- Cabe en GPU consumer: si, desde tarjetas de 8 GB con Q4_K_S/Q4_K_M; en CPUS modernas cabe incluso en Q3_K_S o IQ3_S con llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con el protocolo de endpoints de Hugging Face (tag endpoints_compatible), interfaces estilo text-generation-webui.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Llama-3.1-8B-Instruct-Galician-GGUF | 8.030.261.312 | no disponible | sin benchmarks publicados | llama3.1 | GGUF en Hugging Face |
| irlab-udc/Llama-3.1-8B-Instruct-Galician | 8.030.261.312 | no disponible | sin benchmarks publicados en esta ficha | llama3.1 | pesos HF en safetensors (modelo base) |
| Llama 3.1 8B Instruct (original) | 8.030.261.312 | 128.000 tokens (segun documentacion de Llama 3.1; no verificado en esta informacion) | benchmarks oficiales de Meta disponibles fuera de esta ficha | llama3.1 | multiplicidad de cuantizaciones GGUF |
| Alternativas en gallego de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado unicamente en gallego (idioma gl en metadatos); su calidad en castellano u otros idiomas puede degradarse respecto a Llama 3.1 8B Instruct original.
- Riesgo de alucinacion: como cualquier LLM de 8B, puede generar datos inexactos, especialmente en dominios no cubiertos por el fine-tuning.
- Sesgos conocidos: no disponible en la informacion proporcionada; hereda los sesgos de Llama 3.1 8B Instruct, no evaluados especificamente en gallego.
- Restricciones de licencia: la licencia llama3.1 impone condiciones de uso comercial (politica de uso aceptable de Llama 3.1) y obligaciones de atribucion; conviene revisarla antes de produccion.
- Las cuantizaciones de baja precision (Q2_K, IQ3_XS, Q3_K_S) degradan la calidad; el autor recomienda Q4_K_S, Q4_K_M o Q6_K para uso real.
- No hay quants con imatrix ni ponderados, por lo que no se puede aprovechar esa mejora de calidad en modelos equivalentes.
- El modelo no dispone de benchmarks propios publicados; su rendimiento especifico en tareas en gallego no esta verificado.
- Tamano del repositorio elevado (82,8 GB): descargar solo los archivos cuantizados que se necesiten.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-3.1-8B-Instruct-Galician-GGUF
- Modelo base: https://huggingface.co/irlab-udc/Llama-3.1-8B-Instruct-Galician
- Pagina de descarga y vista general (autor): https://hf.tst.eu/model#Llama-3.1-8B-Instruct-Galician-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
- Perfil del colaborador: https://huggingface.co/nicoboss
