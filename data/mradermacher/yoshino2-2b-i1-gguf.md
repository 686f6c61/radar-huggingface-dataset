# mradermacher/Yoshino2-2B-i1-GGUF

## Resumen

Yoshino2-2B-i1-GGUF es la version cuantizada en formato GGUF del modelo Yoshino2-2B, desarrollado por yoshinoai y publicada por mradermacher. Se trata de un modelo conversacional de aproximadamente 1.940 millones de parametros (1.942.653.248 segun los metadatos del Hub) afinado mediante destilacion a partir del dataset en5yme/Nemotron-3.5-Lightning-30B-A3B-Distill, con enfasis en capacidades de razonamiento. La model card lo etiqueta como modelo de vision ("vision model"), aunque el repositorio cuantizado no incluye los ficheros mmproj, que se alojan en el repositorio de cuantizaciones estaticas.

El modelo base es yoshinoai/Yoshino2-2B y se distribuye bajo licencia MIT. Esta version concreta ofrece cuantizaciones con imatrix (metodo i1) en un rango que va desde Q2_K (1,1 GB) hasta Q6_K (1,7 GB), lo que permite ejecutar el modelo en hardware de consumo. Su relevancia actual radica en que combina un tamano reducido (2B) con capacidades de razonamiento destiladas, facilitando el despliegue local en entornos con recursos limitados.

La informacion disponible sobre el modelo base es escasa: no se han publicado detalles sobre arquitectura interna, longitud de contexto, datos de entrenamiento completos ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de tipo conversacional; detalles internos no publicados) |
| Parametros totales | 1.942.653.248 (~1,94B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (i1): Q2_K, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien cuantizaciones estaticas en el repo hermano |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado); repo base en transformers/safetensors presumiblemente |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Yoshino2-2B en la documentacion proporcionada. La model card solo indica que el modelo ha sido afinado mediante destilacion ("distillation") a partir del dataset en5yme/Nemotron-3.5-Lightning-30B-A3B-Distill, lo que sugiere un proceso de destilacion de conocimiento desde un modelo mayor (posiblemente de la familia Nemotron) hacia un modelo de 2B de parametros. Tambien aparece la etiqueta "reasoning", lo que indica que el afinado se ha orientado a tareas de razonamiento.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. La model card menciona que es un "vision model", pero no se proporcionan detalles sobre el componente de vision ni sobre los ficheros mmproj, que se encuentran en el repositorio de cuantizaciones estaticas (mradermacher/Yoshino2-2B-GGUF).

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational").
- Razonamiento (etiqueta "reasoning" y origen en un dataset de destilacion orientado a razonamiento).
- Capacidades de vision segun la model card ("This is a vision model"), aunque los ficheros mmproj no estan incluidos en este repositorio cuantizado.
- Soporte multilingue limitado al ingles (idioma declarado: en).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse en un portatil o estacion de trabajo con GPU de consumo usando cuantizaciones Q4_K_M (1,4 GB), adecuado para prototipos de chatbot personal sin depender de la nube.
- Razonamiento de baja latencia en el borde: gracias a su tamano de ~1,94B parametros y cuantizaciones pequenas (1,1-1,7 GB), puede ejecutarse en dispositivos con memoria limitada para tareas de clasificacion o respuesta rapida.
- Destilacion y experimentacion academica: al estar afinado mediante destilacion desde un modelo mayor, sirve como caso de estudio para investigar tecnicas de destilacion en modelos pequenos.
- Evaluacion de cuantizaciones: el repositorio ofrece un amplio abanico de cuantizaciones i1 con imatrix, util para comparar calidad y velocidad entre tipos de cuantizacion en un mismo modelo.
- Integracion en pipelines con llama.cpp u Ollama: el formato GGUF permite su uso directo en herramientas estandar de inferencia local para tareas de generacion de texto en ingles.
- Prototipado de aplicaciones con vision (si se descargan los mmproj del repo estatico): la model card indica que es un modelo de vision, por lo que podria emplearse en tareas basicas de comprension de imagenes si se dispone de los ficheros correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,1 GB (Q2_K) y ~1,7 GB (Q6_K) solo para los pesos cuantizados; con overhead de contexto y KV cache, se recomienda al menos 2-4 GB de VRAM para cuantizaciones bajas y 3-5 GB para Q5/Q6.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutar el modelo con holgura; tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; incluso en iGPU o CPU con cuantizaciones Q2/Q3.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), y otros runners compatibles con GGUF; el repo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se trata de un modelo de ~2B parametros en ingles con licencia MIT, categoria en la que existen alternativas como Qwen2.5-1.5B/3B, Llama-3.2-1B/3B o Gemma-2-2B, pero no se han proporcionado datos que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Yoshino2-2B-i1-GGUF | ~1,94B | no disponible | MIT | GGUF en HF |
| Alternativas de ~2B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente en ingles, puede presentar sesgos propios de los datos en ese idioma.
- Riesgo de alucinacion: no cuantificado en la documentacion; los modelos de 2B parametros suelen tener mayor propension a alucinar que modelos mayores.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles ("en"); la longitud de contexto no esta publicada.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, siempre que se conserve el aviso de copyright y la licencia.
- Caveats para produccion: la model card indica que es un modelo de vision, pero los ficheros mmproj no estan en este repositorio (estan en mradermacher/Yoshino2-2B-GGUF); para uso multimodal hay que descargarlos aparte. No hay benchmarks publicados que permitan validar su calidad en produccion. El modelo ha sido cuantizado por un tercero (mradermacher), no por el autor original, por lo que la calidad de las cuantizaciones puede variar respecto al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Yoshino2-2B-i1-GGUF
- Modelo base: https://huggingface.co/yoshinoai/Yoshino2-2B
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Yoshino2-2B-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Yoshino2-2B-i1-GGUF
- Dataset de destilacion: https://huggingface.co/datasets/en5yme/Nemotron-3.5-Lightning-30B-A3B-Distill
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
