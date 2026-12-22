# mradermacher/Wrobel-Cwir-1.7B-v0.1-GGUF

## Resumen

Wrobel-Cwir-1.7B-v0.1-GGUF es la version cuantizada en formato GGUF del modelo SlayerLab/Wrobel-Cwir-1.7B-v0.1, un modelo de lenguaje conversacional bilingue (polaco e ingles) de 1.728.801.600 parametros. La cuantizacion la ha realizado mradermacher, un autor conocido por publicar versiones GGUF listas para usar con llama.cpp y otros motores de inferencia local.

El modelo base pertenece a la familia tecnica LFM3 (Liquid Foundation Model 3) de Liquid AI, segun las etiquetas de la model card, y ha sido ajustado mediante SFT (supervised fine-tuning) para uso instructivo/conversacional por SlayerLab, en el contexto del proyecto Fabryka AI. Su relevancia actual radica en que ofrece un modelo pequeno (1.7B) con soporte bilingue polaco-ingles, ejecutable en hardware de consumo gracias a las cuantizaciones de 0.9 a 3.6 GB, lo que facilita el despliegue local en entornos con recursos limitados.

La ficha se centra en la version GGUF, que incluye 12 variantes de cuantizacion (desde Q2_K hasta f16), aunque la model card no detalla la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid / LFM3 (segun etiquetas de la model card; detalles internos no disponibles) |
| Parametros totales | 1.728.801.600 (~1.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | pl (polaco), en (ingles) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | GGUF (version cuantizada); el modelo base esta en formato transformers/safetensors |
| Libreria | transformers (modelo base); GGUF para llama.cpp y compatibles |
| Tamano del repo | 15.9 GB |
| Descargas | 434 |
| Fecha de creacion | 2026-12-21 |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como "liquid" y "lfm3", lo que apunta a la familia Liquid Foundation Model 3 de Liquid AI, una arquitectura de tipo liquid neural network / state space hybrid. No obstante, la informacion proporcionada no detalla la arquitectura interna concreta (numero de capas, dimensiones, mecanismo de atencion o mezcla de estados), por lo que esos datos deben considerarse no disponibles.

Respecto al entrenamiento, las etiquetas indican que el modelo base ha pasado por SFT (supervised fine-tuning) para convertirse en un modelo instructivo/conversacional, con soporte bilingue polaco-ingles. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en polaco e ingles.
- Modelo instructivo ajustado mediante SFT, orientado a seguir instrucciones.
- Soporte bilingue (pl, en) segun las etiquetas y la model card.
- Compatible con endpoints y pipelines de transformers (tag `endpoints_compatible`).
- Capacidad de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponible en la informacion proporcionada.
- No se documenta modo de pensamiento (etiquetas think) ni capacidades multimodales.

## Casos de uso

- Asistente conversacional local en polaco: el modelo puede gestionar dialogos multi-turno en polaco e ingles ejecutandose en un portatil con GPU de consumo gracias a las cuantizaciones Q4_K_M (1.2 GB) o Q5_K_M (1.4 GB), lo que lo hace adecuado para prototipos de atencion al cliente o asistentes personales sin conexion.
- Generacion de texto y resumenes bilingues: util para tareas de traduccion asistida o resumen de documentos entre polaco e ingles en entornos con requisitos de privacidad, donde no se puede enviar datos a la nube.
- Chatbots integrados en aplicaciones de escritorio o moviles: al ser un modelo de 1.7B en GGUF, puede embeberse en aplicaciones locales mediante llama.cpp o bindings como llama-cpp-python.
- Experimentacion academica con arquitecturas Liquid/LFM3: el modelo sirve como punto de partida para investigadores que quieran estudiar el comportamiento de arquitecturas liquid en tareas de instruccion a escala pequena.
- Filtrado y clasificacion de texto en polaco: con cuantizaciones Q8_0 (1.9 GB) se puede usar para tareas de etiquetado o moderacion de contenido en pipelines de procesamiento de lenguaje natural.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que permite medir el impacto de la compresion en calidad y velocidad en un mismo modelo base, un caso de uso practico para equipos de ingenieria de despliegue.
- Prototipado rapido de agentes conversacionales: aunque no se documenta tool calling explicito, el modelo puede integrarse en frameworks de agentes como componente de generacion de respuestas en entornos de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0.9 GB (Q2_K) y 3.6 GB (f16) solo para los pesos; hay que anadir memoria para el contexto KV, que depende de la longitud de contexto no documentada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M o Q5_K_M; tarjetas como RTX 3050, RTX 4060, RTX 4090, A100 o H100 son validas, aunque para un modelo de 1.7B las consumer GPU son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4-6 GB de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion de GGUF), LM Studio, text-generation-webui, y servidores compatibles con GGUF como llama-cpp-python. Para el modelo base en transformers se requiere `custom_code` y la libreria transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.1-GGUF | 1.7B | no disponible | pl, en | lfm1.0 | GGUF |
| SlayerLab/Wrobel-Cwir-1.7B-v0.1 (base) | 1.7B | no disponible | pl, en | lfm1.0 | transformers/safetensors |
| Alternativas de 1-2B bilingues polaco-ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para comparar con modelos concretos de la misma categoria (por ejemplo, otros modelos polacos de ~1.7B). La unica comparativa directa posible es con su modelo base sin cuantizar, que comparte parametros y licencia pero no esta en formato GGUF.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al estar entrenado principalmente en polaco e ingles, puede presentar sesgos linguisticos y culturales propios de esos corpus.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 1.7B; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: solo soporta polaco e ingles; la longitud de contexto no esta documentada, lo que impide planificar usos con ventanas largas.
- Restricciones de licencia: la licencia es lfm1.0 (license: other), por lo que es necesario revisar el archivo LICENSE del modelo base antes de cualquier uso comercial; no se garantiza que permita uso comercial sin condiciones.
- Caveats para produccion: la model card no documenta tool calling, agentes, ni modo de razonamiento; el modelo base requiere `custom_code` en transformers, lo que puede complicar la integracion; las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun la propia model card.
- No se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicacion, segun indica el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Wrobel-Cwir-1.7B-v0.1-GGUF
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.1
- Pagina de vision general del autor: https://hf.tst.eu/model#Wrobel-Cwir-1.7B-v0.1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
