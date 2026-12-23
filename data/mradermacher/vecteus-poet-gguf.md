# mradermacher/Vecteus-Poet-GGUF

## Resumen

Vecteus-Poet-GGUF es la colección de cuantizaciones GGUF del modelo Vecteus-Poet, un modelo de lenguaje finetuneado de aproximadamente 7.241 millones de parámetros publicado por Local-Novel-LLM-project y cuantizado por mradermacher. El modelo original esta orientado a la generacion de texto narrativo y poetico, con soporte para ingles y japones, y esta disponible bajo licencia Apache 2.0.

La relevancia de esta publicacion reside en que permite ejecutar un modelo de 7B en hardware de consumo mediante cuantizaciones que van desde Q2_K (2,8 GB) hasta f16 (14,6 GB), facilitando su despliegue local con llama.cpp, Ollama o cualquier runtime compatible con GGUF. Al estar construido sobre el modelo base Vecteus-Poet, hereda sus capacidades linguisticas en ingles y japones y su enfoque en generacion creativa.

La informacion disponible no incluye detalles sobre la arquitectura interna, el dataset de entrenamiento ni resultados de benchmarks, por lo que esta ficha refleja unicamente los datos verificables de la model card y los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parametros totales | 7.241.732.096 (aproximadamente 7,24B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Vecteus-Poet en los datos proporcionados. El numero de parametros (7,24B) y el formato de pesos (safetensors en el modelo original, GGUF en esta version cuantizada) son compatibles con un transformer decoder-only de escala 7B, pero no se confirma explicitamente en la model card.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. El unico dato de entrenamiento disponible es que se trata de un modelo finetuneado (tag "finetuned") sobre una base denominada Vecteus-Poet, y que la cuantizacion se ha realizado con el pipeline de mradermacher (quantize_version 2, output_tensor_quantised 1). Existe ademas una variante con cuantizaciones ponderadas/imatrix publicada por el mismo autor.

## Capacidades

- Generacion de texto en ingles y japones.
- Orientacion a generacion creativa: narrativa, poesia y texto literario, segun el nombre del modelo y el proyecto de origen (Local-Novel-LLM-project).
- Ejecucion local mediante cuantizaciones GGUF compatibles con llama.cpp y derivados.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta soporte multilingue mas alla de ingles y japones.

## Casos de uso

- Generacion de narrativa local en japones e ingles: el modelo puede ejecutarse en un portatil o estacion de trabajo con GPU de consumo usando Q4_K_M (4,5 GB), lo que permite escribir ficcion o continuar textos sin depender de APIs externas.
- Prototipado de aplicaciones de escritura creativa: desarrolladores que quieran integrar generacion de prosa o poesia en herramientas de escritorio pueden usar la cuantizacion Q5_K_M (5,2 GB) para obtener calidad cercana a f16 con menor huella de memoria.
- Experimentacion academica con modelos finetuneados en japones: investigadores que necesiten un modelo 7B bilingue en y ingles pueden desplegarlo en una unica GPU de 8-12 GB con llama.cpp para estudiar comportamiento linguistico.
- Generacion de contenido en entornos sin conexion: al ser GGUF y Apache 2.0, puede distribuirse dentro de aplicaciones locales (escritorio, plugins de editores) sin requerir acceso a red.
- Fine-tuning posterior o evaluacion comparativa: la version f16 (14,6 GB) sirve como referencia de maxima fidelidad para medir la degradacion introducida por cuantizaciones mas agresivas (Q2_K a Q6_K).
- Despliegue en servidores modestos con Ollama: la amplia gama de cuantizaciones permite ajustar el equilibrio entre calidad y VRAM segun la GPU disponible, desde 4 GB (Q2_K/Q3) hasta 8 GB (Q8_0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead): aproximadamente 2,8 GB con Q2_K, 4,5 GB con Q4_K_M, 7,8 GB con Q8_0 y 14,6 GB con f16.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M (RTX 3060, RTX 4060, RTX 2070); RTX 4090 o A100/H100 para f16 o para contextos largos con Q8_0.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas usando cuantizaciones Q4 o inferiores; con 4 GB solo caben Q2_K y Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI, pero esta version GGUF esta pensada para llama.cpp y derivados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, se trata de un modelo de aproximadamente 7,24B parametros en formato GGUF, comparable en tamano a otros modelos 7B cuantizados, pero no hay informacion suficiente para comparar rendimiento, contexto o calidad.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Vecteus-Poet-GGUF | 7,24B | No disponible | Apache 2.0 | GGUF |
| Alternativas 7B comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado; al ser un modelo de generacion creativa, es esperable que produzca contenido inventado, pero no hay datos empiricos.
- Limitaciones de contexto o idioma: solo se declaran ingles y japones; no hay informacion sobre la longitud de contexto soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Vecteus-Poet y de los datos de entrenamiento originales, no incluidos en esta ficha.
- Caveats para produccion: la model card no documenta evaluaciones de seguridad, sesgo ni calidad; las cuantizaciones Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad ("lower quality" en Q3_K_M), por lo que no se recomiendan para produccion.
- El modelo no declara soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran esas capacidades.
- El repo ocupa 63,9 GB en total por incluir todas las cuantizaciones; descargar solo el archivo GGUF necesario.

## Enlaces

- Hugging Face (esta version GGUF): https://huggingface.co/mradermacher/Vecteus-Poet-GGUF
- Modelo base: https://huggingface.co/Local-Novel-LLM-project/Vecteus-Poet
- Variante con cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Vecteus-Poet-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Vecteus-Poet-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia sobre uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
