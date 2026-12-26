# mradermacher/Doppleganger-V1-LLaMa-70B-GGUF

## Resumen

Doppleganger-V1-LLaMa-70B-GGUF es la version cuantizada en formato GGUF del modelo de fusion Doppleganger-V1-LLaMa-70B, publicado originalmente por TareksGraveyard y convertido por mradermacher. Se trata de un modelo de lenguaje de 70.553.706.560 parametros (aproximadamente 70,6 mil millones) orientado a conversacion, con idioma declarado ingles y compatible con endpoints de inferencia.

El modelo original fue construido mediante mergekit, una herramienta de fusion de pesos que combina checkpoints existentes sin necesidad de entrenamiento adicional. La relevancia de esta ficha radica en que las cuantizaciones GGUF permiten ejecutar un modelo de 70B en hardware mucho mas modesto que el requerido por los pesos en precision completa, con opciones desde 26,5 GB (Q2_K) hasta 75,1 GB (Q8_0).

No se dispone de informacion publica sobre arquitectura interna, datos de entrenamiento, licencia ni benchmarks en la informacion proporcionada, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo derivado de LLaMA de 70B, inferido del nombre; sin detalle del merge) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna en la documentacion disponible. Por el identificador y el tamano (70,55B de parametros) y por la etiqueta `mergekit`, se trata de un merge de checkpoints de la familia LLaMA de 70B, pero no se detalla ni la composicion del merge ni los modelos de origen, ni si incorpora variantes de atencion, temperatura de muestreo o ajustes especificos.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o SFT. El proceso de publicacion de esta version concreta consiste unicamente en la conversion y cuantizacion a GGUF mediante scripts de llama.cpp, marcada como `quantize_version: 2` y `output_tensor_quantised: 1`. No se han generado cuantizaciones ponderadas ni imatrix para esta version segun indica el autor.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational` en los metadatos).
- Razonamiento y conocimiento general derivados de los modelos LLaMA fusionados (sin datos concretos de evaluacion).
- Capacidades de codigo y matematicas: no confirmadas en la documentacion disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (vision, audio, modo thinking): no documentado.

## Casos de uso

- Chat conversacional autoalojado en entornos con GPU de gran memoria: con cuantizaciones Q4_K_M (42,6 GB) o Q5_K_M (50,0 GB) se puede servir un 70B en una A100 80GB o H100 80GB con llama.cpp o vLLM, para asistentes de proposito general en ingles.
- Generacion de texto en lote para tareas editoriales y de resumen: el modelo de 70B con Q6_K o Q8_0 ofrece mayor fidelidad, procesando articulos o informes en ingles de forma offline.
- Experimentacion con fusiones de modelos: investigadores que estudian tecnicas de model merging pueden usar esta cuantizacion para evaluar cualitativamente el resultado del merge sin cargar los pesos completos.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye once variantes de cuantizacion, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad generativa sobre un mismo modelo base.
- Prototipado de asistentes en ingles con restricciones de despliegue: con Q4_K_S (40,4 GB) se puede desplegar en dos RTX 4090 (24 GB cada una, con offloading) para pruebas de producto.
- Aplicaciones de investigacion academica: comparativas de modelos 70B open-weight en tareas de comprension y generacion en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (solo pesos; anadir ~2-4 GB para contexto y estado):
  - Q2_K: 26,5 GB
  - Q3_K_S: 31,0 GB
  - Q3_K_M: 34,4 GB
  - Q3_K_L: 37,2 GB
  - IQ4_XS: 38,4 GB
  - Q4_K_S: 40,4 GB
  - Q4_K_M: 42,6 GB
  - Q5_K_S: 48,8 GB
  - Q5_K_M: 50,0 GB
  - Q6_K: 58,0 GB (dividido en dos partes)
  - Q8_0: 75,1 GB (dividido en dos partes)
- GPU recomendadas: A100 80GB o H100 80GB para cuantizaciones Q5/Q6/Q8 sin offloading. Para Q4_K_M o Q3_K_L puede usarse un equipo con 2x RTX 4090 (48 GB) con split de capas.
- Consumer GPU: no cabe en una unica GPU de consumo (24 GB); las cuantizaciones mas pequenas (Q2_K, 26,5 GB) apenas superan los 24 GB de una RTX 4090 y requieren offloading parcial a RAM o disco.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. Tambien es compatible con endpoints OpenAI mediante servidores GGUF (Ollama, llama.cpp server).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Comentario |
|---|---|---|---|---|---|
| Doppleganger-V1-LLaMa-70B-GGUF | 70,55B | No disponible | No disponible | GGUF | Fusion via mergekit, solo ingles |
| LLaMA 2 70B (Meta) | ~69B | 4096 | Licencia LLaMA 2 | safetensors/GGUF | Referencia de la familia, amplia adopcion |
| LLaMA 3 70B (Meta) | ~70,6B | 8192 | Licencia LLaMA 3 | safetensors/GGUF | Sucesor con mayor contexto y multilingue |
| Mixtral 8x7B (Mistral) | 46,7B (12,9B activos) | 32768 | Apache 2.0 | safetensors/GGUF | MoE, punto de comparacion por tamano |

## Limitaciones y advertencias

- Licencia no disponible: el modelo base no declara licencia, por lo que el uso comercial esta sujeto a los terminos del modelo original y de sus componentes; se recomienda consultar con el autor antes de usarlo en produccion.
- Solo ingles: el campo `language` indica unicamente `en`; el rendimiento en castellano no esta garantizado.
- Contexto desconocido: no se publica la longitud maxima de contexto, por lo que no debe asumirse ventanas largas.
- Riesgo de alucinacion: inherente a modelos de este tipo y agravado por ser un merge sin evaluacion publicada de calidad.
- Modelo fusionado: los merges de checkpoints heredan sesgos y fallos de todos los modelos de origen, que no se detallan.
- Cuantizaciones bajas (Q2_K, Q3_K_S/M) degradan la calidad de forma notable segun la propia documentacion del autor.
- Sin cuantizaciones imatrix: el autor indica que no ha generado versiones ponderadas o imatrix, que suelen ofrecer mejor relacion calidad/tamano.
- Baja traccion comunitaria: 178 descargas y 0 likes; no hay retroalimentacion publica sobre comportamiento en produccion.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/mradermacher/Doppleganger-V1-LLaMa-70B-GGUF
- Modelo base: https://huggingface.co/TareksGraveyard/Doppleganger-V1-LLaMa-70B
- Listado de cuantizaciones del mismo autor: https://hf.tst.eu/model#Doppleganger-V1-LLaMa-70B-GGUF
- Guia de uso de GGUF (referencia del autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
