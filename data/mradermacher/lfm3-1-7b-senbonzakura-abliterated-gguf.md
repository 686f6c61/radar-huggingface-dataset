# mradermacher/LFM3-1.7B-Senbonzakura-Abliterated-GGUF

## Resumen

LFM3-1.7B-Senbonzakura-Abliterated-GGUF es una coleccion de cuantizaciones GGUF estaticas del modelo senbonzakura-ai/LFM3-1.7B-Senbonzakura-Abliterated, publicadas por el usuario mradermacher. Se trata de una variante "abliterated" (decensored) del modelo LFM3 de 1.7B parametros de la familia Liquid Foundation Models, orientada a generacion de texto conversacional y razonamiento en un formato consumible por llama.cpp y otros motores GGUF.

El modelo base cuenta con 1.728.801.600 parametros de pesos completos, soporta 16 idiomas (entre ellos castellano) y emplea una arquitectura de la familia Liquid con codigo personalizado (custom_code), lo que implica que la carga en transformers requiere confiar en codigo remoto. El proceso de abliteration elimina direcciones de rechazo del modelo, de modo que el modelo no aplica las restricciones de seguridad habituales del modelo original.

Su relevancia practica radica en que ofrece un modelo de 1.7B con capacidad de razonamiento y conversacion multilingue en cuantizaciones que van de 0,9 GB (Q2_K) a 3,6 GB (f16), lo que permite ejecutarlo en GPU de consumo, portatiles o incluso CPU. La licencia lfm1.0 impone condiciones especificas que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model (familia LFM3, custom_code); detalles internos no disponibles |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM3 (Liquid Foundation Models) de 1.7B parametros y se carga mediante custom_code con library_name transformers, lo que indica una arquitectura propietaria que no corresponde a un transformer estandar y requiere el codigo de confianza proporcionado por el repositorio del autor original. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimension de atencion, atencion lineal o mecanismos hibriles concretos.

El modelo ha sido sometido a un proceso de abliteration por parte del autor original (senbonzakura-ai), que consiste en identificar y eliminar las direcciones de activacion asociadas al rechazo de peticiones, dando lugar a un modelo "uncensored" o "decensored". No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo fases de RLHF o DPO. Las cuantizaciones de mradermacher son estaticas (quantize_version: 2, output_tensor_quantised: 1, convert_type: hf) y existen tambien variantes weighted/imatrix en el repositorio i1-GGUF del mismo autor.

## Capacidades

- Generacion de texto conversacional multilingue (16 idiomas, incluido el castellano).
- Razonamiento (tag `reasoning`) y generacion de codigo como capacidades declaradas en los metadatos; sin datos de benchmark que las cuantifiquen.
- Soporte de chat multi-turno (tag `conversational`, `chat`).
- Capacidad de respuesta mediante etiquetas think, segun la indicacion del autor en los tags del modelo.
- Modelo decensored/abliterated: no aplica rechazo ante contenido sensible que el modelo original restringiria.
- No hay menciones a tool calling, function calling, vision, audio ni agentes en la informacion disponible.

## Casos de uso

- Generacion de texto creativo en local: el modelo puede ejecutarse en GPU de consumo con cuantizaciones Q4_K_S (1,2 GB) o Q4_K_M (1,2 GB), adecuado para escritura asistida, fichas de personaje y narrativa sin restricciones de filtrado.
- Prototipado de chatbots conversacionales: su tamano de 1.7B permite levantar un chat multi-turno en un portatil o en una Raspberry Pi con llama.cpp usando Q2_K o Q3_K_S, con latencias bajas por la reduccion de memoria.
- Traduccion y generacion multilingue: al soportar 16 idiomas, incluidos castellano, aleman, frances, japones o arabe, puede emplearse para borradores de traduccion o generacion de contenido en varios idiomas en entornos sin API externa.
- Asistentes de razonamiento en entornos con recursos limitados: el modelo declara capacidad de razonamiento y etiquetas think; con Q6_K (1,5 GB) o Q8_0 (1,9 GB) puede servir para tareas de razonamiento basico en un portatil con GPU integrada.
- Educacion y analisis de contenido sensible: al ser un modelo abliterated, resulta adecuado para estudios sobre moderacion, sesgos o respuestas sin rechazo en contextos academicos controlados.
- Inferencia offline y privacidad: al ser pesos GGUF ejecutables con llama.cpp u Ollama, permite desplegar generacion de texto sin conexion en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin overhead de contexto): Q2_K ~0,9 GB; Q3_K_S ~1,0 GB; Q4_K_S/Q4_K_M ~1,2 GB; Q5_K_M ~1,4 GB; Q6_K ~1,5 GB; Q8_0 ~1,9 GB; f16 ~3,6 GB. Anadir 1-2 GB adicionales para KV cache y overhead del runtime.
- Cabe holgadamente en GPU de consumo: RTX 3060 12 GB, RTX 4070, RTX 4090, incluso GPU con 4-6 GB en cuantizaciones Q4. En CPU, las cuantizaciones Q2_K a Q5_K son viables con 8-16 GB de RAM.
- GPUs de datacenter (A100, H100) no son necesarias; el modelo queda sobredimensionado en ese hardware.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base en safetensors puede ejecutarse con transformers (requiere custom_code).
- Latencia y throughput estimados no disponibles en la informacion proporcionada. Por la clase de tamano (1.7B) y cuantizacion Q4, se espera una generacion fluida en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Senbonzakura-Abliterated-GGUF | 1.73B | no disponible | lfm1.0 | si (multiples quants) | Abliterated, 16 idiomas, custom_code |
| Qwen2.5-1.5B-Instruct (referencia) | 1.54B | 32K (no verificado en esta ficha) | Apache 2.0 (no verificado) | si | no disponible comparativa de benchmarks |
| Llama-3.2-1B-Instruct (referencia) | 1.24B | 128K (no verificado en esta ficha) | Llama 3.2 (no verificado) | si | no disponible comparativa de benchmarks |

No se dispone de datos comparativos de benchmarks ni de contexto en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El modelo es una variante abliterated/uncensored: eliminadas las direcciones de rechazo, puede generar contenido sensible, ofensivo o inseguro sin aplicar filtros, lo que desaconseja su uso directo en produccion sin moderacion adicional.
- Riesgo de alucinacion elevado: modelos de 1.7B sin datos de benchmark publicados tienden a inventar hechos; no recomendado para tareas factuales sin verificacion.
- La longitud de contexto no esta especificada, por lo que no se puede garantizar el manejo de conversaciones o documentos largos.
- Licencia lfm1.0 (license: other): requiere revisar los terminos exactos del archivo LICENSE antes de uso comercial; no asumir permisos por defecto.
- Requiere custom_code si se ejecuta desde transformers, lo que implica ejecutar codigo remoto y una dependencia de confianza en el repositorio del autor original.
- El modelo es una cuantizacion de terceros (mradermacher) del modelo base de senbonzakura-ai; para maximizar la fidelidad en tareas sensitivas conviene usar Q6_K, Q8_0 o la variante i1 (weighted/imatrix).
- No hay menciones a soporte de tool calling, agentes, vision o audio; limitaciones para pipelines que requieran esas capacidades.
- El rendimiento multilingue en idiomas distintos del ingles no esta verificado con pruebas publicadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LFM3-1.7B-Senbonzakura-Abliterated-GGUF
- Modelo base: https://huggingface.co/senbonzakura-ai/LFM3-1.7B-Senbonzakura-Abliterated
- Variante i1 (weighted/imatrix): https://huggingface.co/mradermacher/LFM3-1.7B-Senbonzakura-Abliterated-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#LFM3-1.7B-Senbonzakura-Abliterated-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa patrocinadora: https://www.nethype.de/
