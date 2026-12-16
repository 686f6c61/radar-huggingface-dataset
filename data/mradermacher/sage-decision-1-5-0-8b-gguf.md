# mradermacher/Sage-Decision-1.5-0.8B-GGUF

## Resumen

Sage-Decision-1.5-0.8B-GGUF es la version cuantizada en formato GGUF del modelo internlm/Sage-Decision-1.5-0.8B, publicada por mradermacher. Se trata de un modelo de 752 millones de parametros (~0,8B) orientado a toma de decisiones, prediccion estructurada y tareas multimodales, distribuido bajo licencia Apache 2.0 y con soporte exclusivo para ingles.

El modelo base pertenece a la familia InternLM (desarrollada por Shanghai AI Laboratory) y esta disenado para tareas de razonamiento estructurado y decision-making, con capacidad multimodal segun las etiquetas del repositorio. Esta version GGUF facilita su despliegue en entornos locales mediante llama.cpp, Ollama u otros motores compatibles, al ofrecer cuantizaciones desde Q2_K (0,5 GB) hasta f16 (1,6 GB), ademas de ficheros mmproj para el componente multimodal.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de decision-making en hardware de consumo, con un peso minimo de 0,5 GB en cuantizacion Q2_K, lo que lo hace adecuado para aplicaciones en el borde, prototipado rapido y pipelines de prediccion estructurada con requisitos de recursos muy bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer multimodal, segun etiquetas) |
| Parametros totales | 752.393.024 (~0,8B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado a partir de safetensors del modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base internlm/Sage-Decision-1.5-0.8B. Las etiquetas del repositorio indican que se trata de un modelo multimodal con capacidades de decision-making y prediccion estructurada, y que el modelo base se distribuye en formato transformers. No se especifican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

El repositorio cuantizado incluye ficheros mmproj (mmproj-Q8_0 de 0,2 GB y mmproj-f16 de 0,3 GB) que constituyen el suplemento multimodal necesario para procesar entradas de imagen junto con texto en motores compatibles con GGUF. Las cuantizaciones son de tipo "static" (no imatrix/weighted), segun indica el autor, quien senala que las cuantizaciones ponderadas podrian no estar disponibles.

## Capacidades

- Generacion de texto y razonamiento orientado a toma de decisiones.
- Prediccion estructurada (structured prediction), segun las etiquetas del modelo.
- Capacidades multimodales: el repositorio incluye ficheros mmproj para procesamiento de imagenes junto a texto.
- Conversacion multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion y toma de decisiones automatizada: el modelo puede utilizarse para tareas de decision-making y prediccion estructurada, como clasificar tickets, priorizar incidencias o seleccionar acciones en flujos de negocio, gracias a su orientacion especifica a este tipo de tareas.
- Procesamiento de documentos con imagenes: al incluir ficheros mmproj, puede emplearse para extraer informacion de capturas, formularios o documentos escaneados y convertirlos en salidas estructuradas.
- Despliegue en el borde y dispositivos con recursos limitados: con cuantizaciones desde 0,5 GB (Q2_K) hasta 0,9 GB (Q8_0), es viable ejecutarlo en Raspberry Pi, mini-PC o portatiles sin GPU dedicada mediante llama.cpp u Ollama.
- Prototipado rapido de asistentes conversacionales en ingles: su etiqueta "conversational" y su tamano reducido permiten iterar rapidamente en el desarrollo de chatbots o asistentes de dominio acotado.
- Filtrado y enrutamiento en pipelines de datos: puede integrarse como clasificador ligero para decidir que documentos o consultas requieren procesamiento adicional por un modelo mayor, reduciendo costes de inferencia.
- Evaluacion de modelos y experimentacion academica: su licencia Apache 2.0 y su facilidad de despliegue lo hacen adecuado para investigacion en tecnicas de cuantizacion, decision-making multimodal y comparativas de rendimiento en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en Q2_K, 0,6 GB en Q4_K_M, 0,9 GB en Q8_0 y 1,6 GB en f16, mas el suplemento multimodal mmproj (0,2-0,3 GB) si se usa la capacidad de vision.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF; el modelo base puede ejecutarse con transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sage-Decision-1.5-0.8B-GGUF | ~0,8B | no disponible | Apache 2.0 | GGUF | Multimodal, decision-making, solo ingles |
| Qwen2.5-0.5B-Instruct | ~0,5B | 32K | Apache 2.0 | safetensors, GGUF | Multilingue, texto |
| SmolLM2-360M-Instruct | ~0,36B | 8K | Apache 2.0 | safetensors, GGUF | Texto, licencia permisiva |
| Gemma-2-2B | ~2B | 8K | Gemma | safetensors, GGUF | Texto, mayor tamano |

La comparativa se basa en caracteristicas generales conocidas de modelos de la misma categoria (sub-1B); no se dispone de datos de rendimiento comparativo para Sage-Decision-1.5-0.8B en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al estar entrenado principalmente en ingles, puede presentar sesgos culturales y linguisticos propios de los datos en ese idioma.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje de este tamano; la precision en tareas estructuradas debe validarse en produccion.
- Limitaciones de contexto o idioma: solo se declara soporte para ingles; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar la licencia del modelo base internlm/Sage-Decision-1.5-0.8B.
- Caveats para produccion: las cuantizaciones son "static" (no imatrix/weighted), lo que puede implicar mayor perdida de calidad en cuantizaciones bajas (Q2_K, Q3_K) frente a variantes ponderadas; el autor indica que las cuantizaciones ponderadas podrian no estar disponibles. La cuantizacion Q3_K_M esta marcada como "lower quality" por el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Sage-Decision-1.5-0.8B-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Decision-1.5-0.8B
- Pagina de descargas del autor: https://hf.tst.eu/model#Sage-Decision-1.5-0.8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
