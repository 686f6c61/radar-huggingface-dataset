# mradermacher/EuroLLM-1.7B-2512-i1-GGUF

## Resumen

EuroLLM-1.7B-2512-i1-GGUF es la version cuantizada en formato GGUF del modelo EuroLLM-1.7B-2512, publicado por el proyecto utter-project y convertida a GGUF por el usuario mradermacher. Se trata de un modelo de lenguaje de 1.656.850.432 parametros (aproximadamente 1,7 mil millones) orientado a cubrir lenguas europeas, con soporte declarado para 35 idiomas, lo que lo convierte en una de las propuestas open source mas amplias en cobertura linguistica dentro de su rango de tamano.

El modelo resuelve un problema concreto: la mayoria de los LLMs abiertos de este tamano estan dominados por ingles y chino, con rendimiento muy desigual en lenguas europeas de menor representacion como el gales, el maltes, el irlandes o el estonio. EuroLLM busca equilibrar esa cobertura manteniendo un tamano lo suficientemente pequeno para ejecutarse en GPUs de consumo.

La relevancia actual de esta version radica en que las cuantizaciones i1 (generadas con un fichero imatrix) de mradermacher ofrecen un rango muy amplio de niveles de compresion, desde 0,6 GB en IQ1_S hasta 1,5 GB en Q6_K, permitiendo desplegar el modelo en entornos con recursos muy limitados, incluidos CPU y GPUs de 4 GB de VRAM. El modelo base se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante en la informacion disponible) |
| Parametros totales | 1.656.850.432 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; tambien se distribuye el fichero imatrix para generar cuantizaciones propias |
| Idiomas soportados | en, de, es, fr, it, pt, pl, nl, tr, sv, cs, el, hu, ro, fi, uk, sl, sk, da, lt, lv, et, bg, no, ca, hr, ga, mt, gl, zh, ru, ko, ja, ar, hi (35 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion i1 con imatrix); el modelo base se distribuye en formato Hugging Face transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base EuroLLM-1.7B-2512 mas alla de que es un modelo de tipo transformer compatible con la libreria transformers. El numero total de parametros registrado en los metadatos del Hub es de 1.656.850.432. No se especifican en la informacion proporcionada el numero de capas, dimensiones del modelo, tipo de atencion, ni la ventana de contexto efectiva.

Tampoco se dispone de datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Lo unico verificable por el autor de la cuantizacion es que las cuantizaciones i1 se han generado mediante un fichero imatrix (tabla de importancia de pesos), que permite asignar menos bits a los tensores menos sensibles y preservar mejor la calidad en niveles de compresion bajos.

## Capacidades

- Generacion de texto en 35 idiomas, con especial enfasis en lenguas europeas (incluidas lenguas de baja representacion como ga, mt y et).
- Capacidad de conversacion multiturno y generacion condicionada por prompt.
- Soporte multilingue declarado en los metadatos: en, de, es, fr, it, pt, pl, nl, tr, sv, cs, el, hu, ro, fi, uk, sl, sk, da, lt, lv, et, bg, no, ca, hr, ga, mt, gl, zh, ru, ko, ja, ar, hi.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision, audio ni otras capacidades especiales en la informacion disponible.
- El formato GGUF permite su uso con llama.cpp y Ollama, lo que habilita despliegue local y edge.

## Casos de uso

- Generacion de texto en lenguas europeas de baja representacion: el modelo cubre idiomas como gales, maltes, irlandes, estonio o lituano que la mayoria de los modelos de 1-2B no tratan adecuadamente. Se usaria como modelo de generacion local para contenido en esas lenguas.
- Traduccion automatica entre lenguas europeas: con 35 idiomas soportados y un tamano reducido, es adecuado para traduccion offline o en entornos sin acceso a APIs, desplegado mediante llama.cpp u Ollama.
- Resumen y clasificacion de documentos multilingues: se puede integrar en pipelines de procesamiento de texto para normalizar, clasificar o resumir documentos de distintos idiomas europeos.
- Despliegue en edge y dispositivos con recursos limitados: las cuantizaciones desde IQ1_S (0,6 GB) hasta Q4_K_M (1,1 GB) permiten ejecutar el modelo en portatiles, mini-PCs o GPUs de 4-8 GB, sin conexion a internet.
- Chatbot local de proposito general: con la cuantizacion Q4_K_M o Q5_K_M, el modelo ofrece un punto de equilibrio entre calidad y tamano para un asistente conversacional ejecutado localmente.
- Generacion de texto en entornos con restricciones de privacidad: al ser un modelo abierto ejecutable en local, se puede usar para procesar datos sensibles en idiomas europeos sin enviar informacion a servicios externos.
- Prototipado rapido en investigacion sobre multilingueismo: su tamano manejable y amplio rango de idiomas lo hacen util para experimentos de evaluacion linguistica o fine-tuning en lenguas poco representadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: aproximadamente 0,6-0,8 GB en cuantizaciones IQ1/IQ2, 0,9-1,1 GB en Q3/IQ4, 1,1-1,2 GB en Q4_K_M/Q4_1, 1,3 GB en Q5_K_M y 1,5 GB en Q6_K.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente para las cuantizaciones habituales. En entornos de servidor, modelos como A100, H100 o L40S no aportan ventaja frente a GPUs consumer por el tamano reducido.
- Cabe en GPUs consumer: si, practicamente en todas las actuales; en configuraciones de 4 GB se recomienda Q4_K_S o Q4_K_M (1,1 GB) para dejar margen al contexto.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime GGUF compatible. El modelo base en formato transformers requiere vLLM, TGI, Transformers o similar.
- Latencia y throughput estimados: no disponibles; no se ha publicado ningun dato al respecto en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EuroLLM-1.7B-2512 (esta cuantizacion GGUF) | 1,7B | No disponible | 35 | Apache 2.0 | Hugging Face (GGUF y base) |
| Alternativas de 1-2B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos sobre modelos alternativos equivalentes en parametros, contexto, rendimiento o licencia que permitan realizar una comparativa rigurosa. Se indica como no disponible.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks ni evaluaciones de calidad para esta version, por lo que no es posible verificar su rendimiento frente a alternativas de tamano similar.
- Los sesgos conocidos del modelo base no estan documentados en la informacion disponible; al tratarse de un modelo multilingue, es esperable que existan diferencias de calidad entre idiomas que conviene evaluar antes de produccion.
- Riesgo de alucinacion: no se ha documentado nivel de alucinacion; al ser un modelo de 1,7B, el riesgo de alucinacion es relevante en tareas factuales.
- Las cuantizaciones IQ1 e IQ2 son de calidad muy baja segun las notas del propio autor (etiquetadas como "for the desperate"), por lo que se recomienda usar Q4_K_S o superior en produccion.
- La longitud de contexto no esta documentada; conviene no asumir ventanas extensas sin verificacion.
- Restricciones de licencia: el modelo base es Apache 2.0, lo que permite uso comercial. La cuantizacion aplica la misma licencia segun los metadatos del Hub, aunque no consta una declaracion explicita del cuantizador al respecto.
- El modelo base tiene un formulario de acceso con campos de contacto opcionales; la version cuantizada no restringe el acceso a los ficheros GGUF.
- No se declaran capacidades de tool calling, agentes o razonamiento estructurado; cualquier uso en ese sentido requerira prompting manual y verificacion.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/mradermacher/EuroLLM-1.7B-2512-i1-GGUF
- Modelo base: https://huggingface.co/utter-project/EuroLLM-1.7B-2512
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/EuroLLM-1.7B-2512-GGUF
- Resumen de modelos mradermacher (indice de cuantizaciones): https://hf.tst.eu/model#EuroLLM-1.7B-2512-i1-GGUF
- Referencia sobre uso de ficheros GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
