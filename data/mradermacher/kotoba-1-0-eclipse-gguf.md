# mradermacher/Kotoba-1.0-Eclipse-GGUF

## Resumen

Kotoba-1.0-Eclipse es un modelo de lenguaje pequeno entrenado desde cero (from-scratch) en ruso, con 137.847.552 parametros (aproximadamente 138 millones), disenado especificamente para la generacion de cuentos infantiles y texto narrativo en ruso. El modelo original fue desarrollado por Spasy7h, y esta ficha corresponde a la version cuantizada en formato GGUF publicada por mradermacher.

Se trata de un modelo de arquitectura transformer de tipo Llama, orientado a un caso de uso muy concreto: la generacion de historias infantiles en ruso. Su entrenamiento se apoya en tres fuentes de datos: FineWeb-2, el corpus de prosa rusa Taiga Stripped y Wikipedia en ruso. Con apenas 138 millones de parametros, esta disenado para ejecutarse en hardware muy modesto, incluyendo CPU o GPUs de consumo, lo que lo hace accesible para prototipado y experimentacion.

La relevancia de esta publicacion radica en su naturaleza de modelo pequeno entrenado desde cero para un idioma y dominio especificos, y en la disponibilidad de cuantizaciones GGUF que permiten su despliegue en entornos con recursos limitados mediante llama.cpp u Ollama. La licencia Apache 2.0 facilita su uso comercial y su integracion en proyectos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según etiquetas del Hub) |
| Parametros totales | 137.847.552 (~138 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Llama, segun las etiquetas proporcionadas en el Hub. Con 137.847.552 parametros, se trata de un modelo de escala pequena (small-lm) entrenado desde cero, no derivado de un modelo mayor mediante destilacion ni fine-tuning. La model card del autor original no detalla el numero exacto de capas, dimensiones de atencion ni el numero total de tokens de entrenamiento, por lo que estos datos se consideran no disponibles.

Los datos de entrenamiento declarados incluyen tres conjuntos: HuggingFaceFW/fineweb-2 (corpus web multilingue de gran escala), cointegrated/taiga_stripped_proza (corpus de prosa rusa) y wikimedia/wikipedia (Wikipedia, presumiblemente en ruso). La combinacion sugiere un entrenamiento orientado a texto narrativo y prosa en ruso, alineado con su caso de uso declarado de cuentos infantiles. No se dispone de informacion sobre si se aplicaron tecnicas de RLHF, DPO u otra alineacion posterior, ni sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ruso, con enfasis en prosa narrativa y cuentos infantiles.
- Generacion de historias y contenido creativo en ruso.
- Capacidad conversacional (etiqueta "conversational" en el Hub).
- Entrenado desde cero, lo que implica un vocabulario y tokenizador propios orientados al ruso.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues limitadas al ruso segun los metadatos del modelo.

## Casos de uso

- Generacion de cuentos infantiles en ruso: el modelo esta entrenado especificamente para prosa narrativa y cuentos, por lo que puede generar historias breves y coherentes en ruso para aplicaciones educativas o de entretenimiento infantil.
- Prototipado de chatbots en ruso: gracias a su capacidad conversacional y su reducido tamano, puede desplegarse como base para experimentar con asistentes conversacionales en ruso en entornos de desarrollo con recursos limitados.
- Generacion de texto en dispositivos de borde: con cuantizaciones de 0,2 GB, puede ejecutarse en CPU, Raspberry Pi o moviles mediante llama.cpp, habilitando aplicaciones offline de generacion de texto en ruso.
- Educacion y aprendizaje de ruso: puede utilizarse para generar textos de practica o ejercicios de lectura en ruso para estudiantes, aprovechando su entrenamiento en prosa y Wikipedia.
- Investigacion sobre modelos pequenos entrenados desde cero: sirve como caso de estudio reproducible para investigar el entrenamiento de LLM de escala reducida en un idioma concreto y un dominio especifico.
- Generacion de contenido para juegos o narrativa interactiva: su enfasis en cuentos lo hace adecuado para generar descripciones, dialogos o tramas en juegos de texto en ruso.
- Fine-tuning especifico de dominio: al ser un modelo pequeno con licencia Apache 2.0, puede ajustarse con datasets propios en ruso para tareas concretas como resumen o clasificacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,2 GB (cuantizaciones Q2_K a Q5_K) y 0,4 GB (f16), segun los tamanos de archivo publicados.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en GPUs integradas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna, y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers.
- Latencia y throughput estimados: no disponibles. Dado el reducido tamano (138 M de parametros), se espera una inferencia muy rapida en CPU y GPU, pero no se han publicado mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| Kotoba-1.0-Eclipse | ~138 M | No disponible | Ruso | Apache 2.0 | GGUF, safetensors |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (modelos pequenos entrenados desde cero para ruso) en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos, pero al entrenarse con datos web (FineWeb-2, Wikipedia) es probable que herede sesgos presentes en esas fuentes.
- Riesgo de alucinacion: como todo modelo de lenguaje de escala pequena, tiene riesgo de generar contenido factualmente incorrecto, especialmente fuera del dominio narrativo.
- Limitaciones de contexto o idioma: el modelo solo soporta ruso segun los metadatos; no se ha especificado la longitud de contexto, lo que limita su uso en tareas que requieran ventanas largas.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar las condiciones de los datasets de entrenamiento (FineWeb-2, Taiga, Wikipedia) para usos derivados.
- Caveats para produccion: el modelo es muy pequeno (138 M), por lo que su calidad en tareas complejas de razonamiento, codigo o matematicas sera limitada; no se han publicado evaluaciones que respalden su uso en produccion. La model card de la cuantizacion no incluye informacion sobre parametros de generacion recomendados ni sobre el tokenizador.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/Kotoba-1.0-Eclipse-GGUF
- Modelo base: https://huggingface.co/Spasy7h/Kotoba-1.0-Eclipse
- Pagina de descargas de cuantizaciones: https://hf.tst.eu/model#Kotoba-1.0-Eclipse-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Taiga Stripped Proza: https://huggingface.co/datasets/cointegrated/taiga_stripped_proza
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
