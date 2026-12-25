# mradermacher/LOGOSv1.5-Base-i1-GGUF

## Resumen

LOGOSv1.5-Base-i1-GGUF es la version cuantizada en formato GGUF del modelo base LOGOSv1.5-Base, un modelo de lenguaje cientifico de tipo mixture-of-experts (MoE) y autorregresivo desarrollado por LOGOS-Hub. La cuantizacion la firma mradermacher, un autor habitual en el ecosistema de cuantizaciones GGUF para llama.cpp. El modelo esta orientado a razonamiento cientifico y cubre dominios como DNA, RNA, proteinas, anticuerpos, moleculas, retrosintesis y ciencia de materiales.

El modelo base cuenta con 95.800.930 parametros segun los metadatos del Hub y esta entrenado principalmente en ingles. Esta version i1-GGUF incluye cuantizaciones generadas con imatrix (matriz de importancia) para reducir la perdida de calidad respecto a cuantizaciones estaticas equivalentes. El repo ocupa aproximadamente 0.4 GB y distribuye, de momento, el fichero imatrix para que los usuarios puedan generar sus propias cuantizaciones; las cuantizaciones estaticas estan en un repo hermano.

Es relevante ahora porque facilita ejecutar un modelo cientifico especializado en hardware consumer mediante llama.cpp, Ollama u otras herramientas compatibles con GGUF, algo dificil con los pesos originales en transformers. La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con mixture-of-experts (segun tags de la model card) |
| Parametros totales | 95.800.930 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 imatrix; la model card lista Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S; las estaticas estan en el repo hermano LOGOSv1.5-Base-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (imatrix disponible en este repo); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo con arquitectura de mezcla de expertos (mixture-of-experts), segun las etiquetas de la model card. El dato de 95,8 millones de parametros procede de los metadatos del Hub. No se dispone de informacion sobre el numero de expertos, la dimension de la capa, el numero de cabezas de atencion ni los parametros activos por token en la informacion proporcionada.

Tampoco se detallan los datos de entrenamiento (numero de tokens, composicion del dataset) ni si se aplico RLHF, DPO u otras tecnicas de alineacion. La model card indica que el modelo esta especializado en lenguaje cientifico y razonamiento cientifico, con dominios declarados de DNA, RNA, proteinas, anticuerpos, moleculas, retrosintesis y ciencia de materiales. La cuantizacion se ha realizado con el metodo imatrix de mradermacher sobre los pesos originales del modelo base LOGOS-Hub/LOGOSv1.5-Base.

## Capacidades

- Modelado de lenguaje autorregresivo en ingles.
- Razonamiento cientifico en dominios de biologia molecular: DNA, RNA y proteinas.
- Trabajo con datos de anticuerpos y moleculas.
- Tareas de retrosintesis quimica.
- Aplicaciones de ciencia de materiales.
- Generacion de texto general en ingles.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad de vision declarada en la model card ("This is a vision model"); los ficheros mmproj, si existen, estarian en el repo estatico LOGOSv1.5-Base-GGUF.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking: no disponible.

## Casos de uso

- Analisis de secuencias biologicas: el modelo esta etiquetado para DNA, RNA y proteinas, por lo que puede emplearse como asistente de razonamiento sobre descripciones de secuencias o resultados de analisis, siempre en ingles y con validacion posterior.
- Prediccion o sugerencia de interacciones en anticuerpos: dado su entrenamiento declarado en anticuerpos, puede apoyar tareas de analisis textual de estos datos en flujos de investigacion asistida.
- Generacion y analisis de moleculas: util para trabajos exploratorios de quimica computacional donde se necesita razonamiento textual sobre compuestos.
- Planificacion de retrosintesis: el tag `retrosynthesis` indica que el modelo puede asistir en la propuesta de rutas sinteticas, aunque la validacion especializada es imprescindible.
- Asistencia en ciencia de materiales: puede utilizarse para razonamiento y resumen de literatura o propiedades asociadas a materiales, gracias a su entrenamiento en dominios cientificos.
- Despliegue local en entornos de investigacion con hardware limitado: al estar cuantizado en GGUF, puede ejecutarse con llama.cpp u Ollama en ordenadores sin GPU de gran memoria, lo que facilita prototipado sin conexion y con datos confidenciales en local.
- Integracion en pipelines de documentacion cientifica: el modelo puede generar resumenes o explicaciones en ingles sobre contenidos tecnicos, con atribucion adecuada por la licencia CC-BY-4.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Con 95,8 millones de parametros, el modelo es muy pequeno y cabe en practicamente cualquier hardware.
- VRAM estimada para inferencia: por debajo de 1 GB en cuantizaciones de 4 bits; el propio repo ocupa 0.4 GB e incluye un fichero imatrix de 0.5 GB. En FP16 los pesos rondarian unos 0,2 GB, y en el peor caso se puede ejecutar en CPU.
- GPU recomendadas: cualquier GPU consumer moderna sobra, incluso modelos integrados; tambien funciona en CPU. No requiere A100, H100 ni RTX 4090.
- Despliegue: llama.cpp, Ollama (si permite importar GGUF), y cualquier runtime compatible con GGUF. Los pesos originales en transformers permiten despliegue con PyTorch en el modelo base.
- Latencia y throughput estimados: no disponibles; por su tamano, la latencia deberia ser baja en CPU y practicamente despreciable en GPU, pero no se han publicado cifras.
- Nota: este repo i1-GGUF distribuye actualmente solo el fichero imatrix; las cuantizaciones ejecutables estan en el repo estatico LOGOSv1.5-Base-GGUF.

## Comparativa con modelos similares

No hay datos de benchmarks ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base original LOGOS-Hub/LOGOSv1.5-Base (pesos safetensors) y el repo de cuantizaciones estaticas mradermacher/LOGOSv1.5-Base-GGUF son las alternativas directas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| LOGOSv1.5-Base-i1-GGUF (este) | 95,8 M | no disponible | CC-BY-4.0 | GGUF (imatrix) |
| LOGOS-Hub/LOGOSv1.5-Base | 95,8 M | no disponible | CC-BY-4.0 | safetensors |
| mradermacher/LOGOSv1.5-Base-GGUF | 95,8 M | no disponible | CC-BY-4.0 | GGUF (estatico) |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- No hay datos publicados de benchmarks, por lo que no se puede acreditar su calidad real frente a otros modelos.
- Al ser un modelo pequeno (95,8 M de parametros), su capacidad de razonamiento complejo y de conocimiento general sera limitada; debe tratarse como una herramienta especializada y no como un modelo generalista.
- Riesgo de alucinacion en dominios cientificos: las salidas sobre proteinas, moleculas o retrosintesis deben validarse con herramientas especificas y expertos.
- La model card lo describe como "vision model"; no obstante, los ficheros mmproj no estan en este repo (estarian, si existen, en el repo estatico), por lo que la capacidad multimodal no es directamente verificable aqui.
- En este repo i1-GGUF solo hay disponible, segun la model card, el fichero imatrix (0.5 GB); para ejecutar el modelo hace falta descargar las cuantizaciones del repo estatico.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es obligatorio citar la autoria del modelo base y de la cuantizacion.
- El modelo es base, no instruct: la model card no menciona entrenamiento de instrucciones ni alineacion, por lo que puede requerir prompts y post-procesado especificos.

## Enlaces

- Repo Hugging Face: https://huggingface.co/mradermacher/LOGOSv1.5-Base-i1-GGUF
- Modelo base: https://huggingface.co/LOGOS-Hub/LOGOSv1.5-Base
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/LOGOSv1.5-Base-GGUF
- Vision general y lista de descargas: https://hf.tst.eu/model#LOGOSv1.5-Base-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
