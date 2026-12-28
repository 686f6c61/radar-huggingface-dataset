# mradermacher/Mahou-1.5-mistral-nemo-12B-GGUF

## Resumen

Mahou-1.5-mistral-nemo-12B-GGUF es la version cuantizada en formato GGUF del modelo de lenguaje Mahou-1.5-mistral-nemo-12B, desarrollado por flammenai y cuantizado por mradermacher. Se trata de un modelo conversacional de aproximadamente 12.250 millones de parametros, construido sobre la arquitectura Mistral NeMo 12B, y entrenado con el dataset MahouMix-v1. Su proposito principal es ofrecer generacion de texto y dialogo en ingles con un equilibrio entre calidad y requisitos de recursos, gracias a las multiples cuantizaciones disponibles.

La relevancia de esta ficha reside en que el repositorio GGUF permite ejecutar el modelo en hardware de consumo mediante herramientas como llama.cpp u Ollama, con opciones que van desde 4,9 GB (Q2_K) hasta 13,1 GB (Q8_0). El modelo se distribuye bajo licencia Apache 2.0 y esta orientado exclusivamente a ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral NeMo 12B) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en formato Hugging Face transformers |

## Arquitectura y entrenamiento

El modelo base es Mahou-1.5-mistral-nemo-12B de flammenai, que emplea una arquitectura transformer derivada de Mistral NeMo 12B, con 12.247.782.400 parametros. El entrenamiento se realizo sobre el dataset MahouMix-v1, segun los metadatos del repositorio. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Esta version concreta es una cuantizacion estatica realizada por mradermacher a partir del modelo base, ofreciendo 14 variantes de cuantizacion GGUF (desde Q2_K hasta Q8_0). Ademas, el autor indica que existen cuantizaciones ponderadas/imatrix disponibles en un repositorio separado (Mahou-1.5-mistral-nemo-12B-i1-GGUF).

## Capacidades

- Generacion de texto y dialogo conversacional en ingles.
- Pipeline declarado como conversacional ("conversational").
- Compatible con endpoints (tag "endpoints_compatible").
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio o modo thinking.
- Capacidad multilingue limitada al ingles segun los metadatos.

## Casos de uso

- Chatbot conversacional en ingles: el modelo puede gestionar dialogos multi-turno en ingles gracias a su naturaleza conversacional y su tamano de 12B, adecuado para despliegue en servidores con una sola GPU.
- Asistente de escritura en ingles: generacion y refinamiento de textos en ingles con cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y velocidad.
- Prototipado rapido en local: gracias a las cuantizaciones GGUF, se puede ejecutar en equipos de consumo con llama.cpp u Ollama para pruebas de concepto sin infraestructura cloud.
- Integracion en pipelines de generacion de texto: el formato GGUF y la compatibilidad con endpoints facilitan su uso en servicios de inferencia autoalojados.
- Educacion e investigacion: util como modelo de referencia para estudiar tecnicas de cuantizacion y su impacto en la calidad (el repositorio incluye graficas comparativas de perplejidad entre cuantizaciones).
- Despliegue en entornos con VRAM limitada: las variantes Q3 y Q4 permiten ejecutar el modelo en GPUs de 8-12 GB, ampliando el acceso a hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: desde aproximadamente 5-6 GB (Q2_K, 4,9 GB de archivo) hasta aproximadamente 13-14 GB (Q8_0, 13,1 GB de archivo), asumiendo margen para el contexto y overhead.
- Cuantizaciones recomendadas por el autor: Q4_K_S (7,2 GB) y Q4_K_M (7,6 GB) como "fast, recommended"; Q6_K (10,2 GB) como "very good quality"; Q8_0 (13,1 GB) como "fast, best quality".
- GPU recomendadas: no disponible de forma explicita; por tamano, cabe en GPUs de consumo como RTX 3090/4090 (24 GB) en todas las cuantizaciones, y en GPUs de 8-12 GB con cuantizaciones Q3/Q4.
- Opciones de despliegue: llama.cpp, Ollama y otras herramientas compatibles con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables explicitos en la informacion proporcionada. Como referencia estructural, el modelo deriva de Mistral NeMo 12B (12B parametros, licencia Apache 2.0), pero no se aportan metricas comparativas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Mahou-1.5-mistral-nemo-12B-GGUF | 12,25B | no disponible | Apache 2.0 | GGUF |
| Mistral NeMo 12B (base arquitectonica) | 12B | no disponible | Apache 2.0 | safetensors/GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta entrenado y declarado exclusivamente para ingles; el rendimiento en otros idiomas no esta garantizado.
- No se dispone de informacion sobre sesgos conocidos ni sobre tasas de alucinacion.
- La longitud de contexto no esta documentada en la informacion proporcionada, por lo que no se debe asumir una ventana concreta.
- Las cuantizaciones de baja precision (Q2_K, Q3) degradan la calidad; el autor recomienda Q4 o superiores para uso practico.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base (flammenai/Mahou-1.5-mistral-nemo-12B) y del dataset MahouMix-v1.
- El repositorio ocupa 101,3 GB en total por incluir todas las cuantizaciones; descargar solo la variante necesaria.
- No hay informacion sobre soporte de tool calling ni capacidades de agentes, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mahou-1.5-mistral-nemo-12B-GGUF
- Modelo base: https://huggingface.co/flammenai/Mahou-1.5-mistral-nemo-12B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Mahou-1.5-mistral-nemo-12B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Mahou-1.5-mistral-nemo-12B-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
