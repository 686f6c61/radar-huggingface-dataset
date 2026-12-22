# mradermacher/Carangas-4B-i1-GGUF

## Resumen

Carangas-4B-i1-GGUF es la version cuantizada en formato GGUF del modelo Carangas-4B, desarrollado por Carangueijo-Labs y cuantizado por mradermacher mediante el metodo imatrix (i1). Se trata de un modelo conversacional de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) orientado principalmente al portugues de Brasil y al ingles, con licencia Apache 2.0. El modelo base esta pensado para tareas de generacion de texto y conversacion en el ecosistema lusofono.

Esta publicacion concreta no contiene los pesos originales, sino una coleccion de cuantizaciones GGUF de distintos niveles de precision (desde IQ1_S de 1,6 GB hasta Q6_K de 3,6 GB, pasando por Q4_K_M de 2,8 GB), lo que permite ejecutar el modelo en GPU de consumo, CPU o dispositivos con memoria limitada usando llama.cpp y derivados. La relevancia de esta ficha radica en que facilita el despliegue local de un modelo de 4B especializado en portugues, un nicho con menos oferta que el ingles.

El repositorio ocupa 54,5 GB en total e incluye 27 cuantizaciones distintas, ademas del fichero imatrix empleado para generarlas. El modelo base lleva el tag "conversational" y esta registrado como compatible con endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer conversacional, detalles no publicados en la informacion disponible) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (metodo imatrix i1) |
| Idiomas soportados | portugues (pt, pt-br), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base original se distribuye en formato transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Carangueijo-Labs/Carangas-4B en la informacion proporcionada. Los metadatos indican que es un modelo conversacional de aproximadamente 4,2B de parametros, con etiquetas que apuntan a un uso orientado a dialogo y generacion de texto en portugues de Brasil e ingles. No consta si emplea atencion completa, atencion lineal, arquitectura hibrida o mecanismos MoE; todo ello figura como no disponible.

Tampoco se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o similares. La unica innovacion tecnica documentada en esta publicacion es el proceso de cuantizacion: mradermacher ha generado cuantizaciones ponderadas con imatrix (denominadas i1), que emplean una matriz de importancia calculada sobre el modelo para mejorar la calidad de las cuantizaciones de baja precision (especialmente IQ1, IQ2 e IQ3). El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar, y que i1-Q4_K_M es la opcion recomendada por equilibrio entre velocidad y calidad.

## Capacidades

- Generacion de texto y conversacion multi-turno en portugues (pt-br) e ingles.
- Modelo etiquetado como "conversational", orientado a dialogos.
- Compatible con endpoints de inferencia (tag "endpoints_compatible").
- Capacidad de razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a portugues e ingles segun los metadatos.
- No consta modo thinking ni capacidades de audio o vision.

## Casos de uso

- Atencion al cliente en portugues de Brasil: el modelo puede gestionar conversaciones multi-turno en pt-br, su idioma principal, lo que lo hace adecuado para chatbots de soporte en mercados lusofonos. La longitud de contexto no esta documentada, por lo que conviene validar el limite real antes de desplegarlo en produccion.
- Asistentes locales en portatil o estacion de trabajo: las cuantizaciones Q4_K_M (2,8 GB) y Q4_K_S (2,7 GB) permiten ejecutar el modelo en GPU de consumo con 6-8 GB de VRAM mediante llama.cpp u Ollama, sin depender de la nube.
- Generacion de texto en aplicaciones de escritorio o movil: las cuantizaciones IQ2/IQ3 (1,7-2,4 GB) permiten integrar el modelo en dispositivos con memoria reducida, aceptando una perdida de calidad controlada.
- Prototipado rapido de pipelines de NLP en portugues: al ser un modelo de 4B con licencia Apache 2.0, se puede usar como base para experimentos de clasificacion, resumen o generacion en pt-br sin restricciones comerciales.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 27 variantes del mismo modelo, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de salida para un caso de uso concreto antes de fijar una version en produccion.
- Despliegue en entornos con CPU: las cuantizaciones GGUF son compatibles con llama.cpp, lo que permite servir el modelo en servidores sin GPU para cargas de baja concurrencia o tareas por lotes.
- Fine-tuning o destilacion sobre dominio lusofono: el modelo base en transformers (Carangueijo-Labs/Carangas-4B) puede servir como punto de partida para ajuste en tareas especificas de portugues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): aproximadamente 1,6-1,9 GB en IQ1/IQ2, 2,0-2,6 GB en Q2/Q3, 2,7-2,9 GB en Q4, 3,1-3,2 GB en Q5 y 3,6 GB en Q6_K. Hay que anadir el espacio para la cache KV, que depende de la longitud de contexto (no documentada).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM puede ejecutar las cuantizaciones Q4 con contexto moderado; RTX 3060, RTX 4060, RTX 4070 o superiores son adecuadas. En GPUs de datacenter (A100, H100) el modelo queda sobredimensionado en memoria y solo tendria sentido para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas para cuantizaciones Q4; las cuantizaciones IQ2/IQ3 pueden caber en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales en safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Carangas-4B-i1-GGUF | 4,2B | no disponible | pt, en | Apache 2.0 | GGUF (i1) | Cuantizaciones imatrix de 1,6 a 3,6 GB |
| Carangueijo-Labs/Carangas-4B (base) | 4,2B | no disponible | pt, en | Apache 2.0 | transformers/safetensors | Modelo original sin cuantizar |
| mradermacher/Carangas-4B-GGUF | 4,2B | no disponible | pt, en | Apache 2.0 | GGUF (estatico) | Cuantizaciones estaticas del mismo modelo base |

No se dispone de datos de rendimiento ni de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al estar entrenado principalmente en portugues de Brasil e ingles, es esperable un sesgo hacia esas variantes linguisticas y culturas.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo de 4B, puede producir contenido incorrecto, especialmente en tareas de conocimiento factual o razonamiento complejo.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada, lo que impide garantizar un rendimiento fiable en conversaciones largas. El soporte multilingue se limita a portugues e ingles; otros idiomas, incluido el castellano, no estan declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar la licencia del modelo base original por si hubiera terminos adicionales no reflejados en esta ficha.
- Caveats para produccion: las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el propio autor desaconseja IQ1_S/IQ1_M salvo casos desesperados. Para produccion se recomienda Q4_K_M o superior. Al tratarse de una cuantizacion de terceros (mradermacher), la responsabilidad sobre la calidad final recae en quien la despliega; se recomienda validar con evaluaciones propias antes de ponerla en produccion.
- El repositorio ocupa 54,5 GB, por lo que descargar el conjunto completo no es necesario: basta con el fichero de la cuantizacion elegida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Carangas-4B-i1-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-4B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Carangas-4B-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Carangas-4B-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del cuantizador: https://www.nethype.de/
