# mradermacher/cruor-1.0-GGUF

## Resumen

Cruor 1.0 es un modelo de sintesis de voz (text-to-speech) multilingue con capacidad de clonacion de voz, desarrollado por el usuario rezuca del Hub de Hugging Face y distribuido en una version cuantizada en GGUF por mradermacher. El modelo declara soporte para 15 idiomas, incluyendo ingles, castellano, hindi, bengali, tamil, telugu, arabe, chino, aleman, frances, italiano, japones, coreano, portugues y ruso, y esta etiquetado como compatible con el ecosistema qwen3-tts. La arquitectura declarada en los metadatos es transformers y el modelo base cuenta con aproximadamente 1.733 millones de pesos (1,73 B).

La relevancia inmediata de esta ficha reside en que la version GGUF permite ejecutar un modelo TTS de 1,73 B con cuantizaciones tan ligeras como Q2_K (0,7 GB), lo que lo hace viable en equipos de consumo y en entornos con recursos limitados. Ademas, la inclusion de un fichero mmproj sugiere que el modelo integra un componente multimodal auxiliar, aunque no se detalla su funcion concreta.

La licencia apache-2.0 facilita el uso comercial y la integracion en productos, siempre que se respeten las atribuciones correspondientes. No obstante, la informacion publicada no incluye detalles sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformers (detalle interno no disponible) |
| Parametros totales | 1.733.157.888 (aprox. 1,73 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ficheros mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en, hi, bn, ta, te, ar, zh, de, es, fr, it, ja, ko, pt, ru (15 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (principal), safetensors en el modelo base rezuca/cruor-1.0 (no confirmado en la informacion) |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como una arquitectura de tipo transformers dedicada a sintesis de voz, con un total de 1.733.157.888 parametros. Los tags del Hub lo relacionan con "qwen3-tts", lo que apunta a una base inspirada en la familia Qwen3-TTS, aunque no se confirmam detalles de bloques, atencion ni mecanismos concretos. El tamaño del repo GGUF es de 16,7 GB, en linea con un modelo de 1,73 B cuantizado en multiples variantes.

No se proporcionan datos sobre volumen de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas especificas. Tampoco se concreta la funcion del componente mmproj (habitualmente un codificador multimodal), por lo que su papel exacto queda como no disponible.

## Capacidades

- Sintesis de voz (text-to-speech) en 15 idiomas, con enfasis declarado en indico (hi, bn, ta, te) y arabe.
- Clonacion de voz, segun los tags del modelo ("voice-cloning").
- Generacion de audio a partir de texto con control de idioma.
- Compatibilidad con el ecosistema de cuantizacion GGUF, lo que permite inferencia en CPU y GPU con llama.cpp.
- Componente multimodal auxiliar (mmproj) disponible, funcion concreta no disponible.
- Soporte multi-hablante o control de estilo: no disponible.

## Casos de uso

- Doctivos y lectura automatizada de articulos o libros: el modelo puede narrar textos en cualquiera de los 15 idiomas soportados y generar versiones audio accesibles para plataformas editoriales o webs de contenido.
- Localizacion de video y doblaje: con clonacion de voz y soporte multilingue, puede generar pistas de voz en ingles, castellano, frances, aleman, italiano, portugues, ruso, arabe y chino a partir de guiones, eliminando trayectos de grabacion para piezas de formacion o marketing.
- Asistentes de voz integrados en aplicaciones moviles o de escritorio: la cuantizacion Q4_K_M (1,1 GB) permite ejecutar inferencia local en portatiles o moviles sin depender de API externas, reduciendo latencia y coste de infraestructura.
- Aprendizaje de idiomas y herramientas de pronunciacion: el modelo puede sintetizar frases en hindi, bengali, tamil, telugu o arabe, util para apps de autoestimulo y para plataformas educativas que necesitan audio natural en idiomas indicos.
- Generacion de audiolibros y podcast automatizados: combinado con un pipeline de texto a texto previo, se puede integrar en servidores de baixo coste (CPU con GGUF) para producir audiolibros bajo demanda.
- Sistemas de atencion al cliente o IVR: genera mensajes de voz personalizados por idioma y, si se confirma la clonacion de voz, permite mantener una identidad sonora coherente en multiples canales.
- Accesibilidad web: sintesis de lectura en voz alta para articulos, noticias o documentacion tecnica en castellano y otros idiomas europeos, directamente en navegador o servidor con cuantizaciones ligeras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,7 GB (Q2_K) y ~3,6 GB (f16) segun la cuantizacion elegida, sin contar el overhead del runtime.
- GPU recomendadas: cualquiera con al menos 2-4 GB de VRAM libre (RTX 3060, RTX 4060, RTX 4090, A100, H100 son todas compatibles y, de hecho, sobreespecificadas para el tamano del modelo).
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna de consumo; incluso puede ejecutarse en CPU con llama.cpp en cuantizaciones Q4_K_M y inferiores.
- Opciones de despliegue: llama.cpp (via el formato GGUF), Ollama si se empaqueta, y el propio ecosistema transformers sobre el modelo base; vLLM y TGI no estan confirmados para este formato cuantizado.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponibilidad de comparativa entre modelos similares dentro de la informacion proporcionada; no se dispone de datos comparativos con otros modelos TTS en los materiales recibidos.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cruor-1.0-GGUF | 1,73 B | no disponible | 15 | apache-2.0 | Hugging Face (GGUF) |
| Alternativas TTS comparables (e.g., otros Qwen3-TTS o modelos TTS multilingues) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay datos de entrenamiento, sesgos ni evaluaciones de calidad; no se puede valorar el rendimiento real en idiomas indicos o arabe comparado con modelos consolidados.
- Riesgo de alucinacion o errores de pronunciacion en textos largos o con caracteres poco frecuentes no cuantificado.
- La clonacion de voz implica riesgos de uso indebido (fraude, suplantacion), especialmente sin consentimiento explicito del hablante original; conviene aplicar filtros y politicas de uso.
- No se especifica la longitud de contexto ni la duracion maxima de audio sintetizable por peticion.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base rezuca/cruor-1.0 por si establece requisitos adicionales.
- Los quants ponderados (imatrix) no estan disponibles por el cuantizador en el momento de esta ficha; la calidad de las cuantizaciones bajas (Q2_K, Q3_K_S) puede degradarse.
- El proyecto tiene muy poca traccion en el Hub (0 descargas, 1 like) y esta recien creado, por lo que la estabilidad y el soporte comunitario son limitados.

## Enlaces

- Modelo cuantizado: https://huggingface.co/mradermacher/cruor-1.0-GGUF
- Modelo base: https://huggingface.co/rezuca/cruor-1.0
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#cruor-1.0-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
