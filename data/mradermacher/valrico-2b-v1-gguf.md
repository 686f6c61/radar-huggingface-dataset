# mradermacher/Valrico-2B-v1-GGUF

## Resumen

Valrico-2B-v1 es un modelo de lenguaje de tipo transformer orientado a la toma de decisiones estructuradas y calibradas, desarrollado por el usuario eppingt. Esta ficha concreta corresponde a la version cuantizada en formato GGUF publicada por mradermacher, un conocido creador de cuantizaciones para el ecosistema llama.cpp. El modelo base se distribuye bajo licencia Apache 2.0 y esta etiquetado como multimodal y con soporte para tool-use, lo que sugiere capacidad de procesar entradas de mas de una modalidad y de invocar herramientas externas en flujos de decision.

El modelo resulta relevante para quienes necesitan desplegar un sistema de decision ligero en hardware modesto: su tamano reducido (etiquetado como 2B, aunque el recuento real de parametros en safetensors asciende a 4.628.569.635, es decir, aproximadamente 4,6 mil millones) permite ejecucion en GPU de consumo. La publicacion de cuantizaciones GGUF facilita su integracion en llama.cpp, Ollama y otros entornos de inferencia local.

La informacion publica disponible es escasa: la model card del repositorio cuantizado se limita a describir el proceso de cuantizacion y no detalla arquitectura, datos de entrenamiento ni resultados de benchmarks. Esta ficha recoge unicamente los datos verificables y marca explicitamente como "no disponible" todo aquello que no consta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible) |
| Parametros totales | 4.628.569.635 (aprox. 4,6B segun safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; ademas mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Los tags del repositorio indican que se trata de un modelo "multimodal" con capacidades de "tool-use" y "structured-decisions", y la presencia de archivos mmproj (proyeccion multimodal) en las cuantizaciones confirma que el modelo incorpora un componente de proyeccion para procesar entradas multimodales, probablemente vision-lenguaje. El recuento real de parametros (4,6B) difiere de la denominacion comercial "2B", lo que puede deberse a que el nombre hace referencia a una variante o a un conteo distinto (por ejemplo, parametros no-embedding).

No consta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion la ha realizado mradermacher con su pipeline habitual (convert_type hf, quantize_version 2), generando cuantizaciones estaticas; segun la model card, no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Toma de decisiones estructuradas y calibradas (tag "calibrated", "structured-decisions").
- Soporte multimodal: la presencia de archivos mmproj indica capacidad de procesar entradas de imagen junto a texto.
- Soporte de tool calling / function calling (tag "tool-use").
- Capacidad de agentes y razonamiento multi-paso (inferido de los tags, no documentado en detalle).
- Capacidades multilingues: limitadas al ingles segun la metadata.
- No se documenta modo de razonamiento explicito (thinking mode), soporte de audio ni otras capacidades especiales.

## Casos de uso

- Clasificacion y decision estructurada: el modelo esta disenado para emitir decisiones calibradas, por lo que encaja en pipelines de enrutamiento de tickets, triaje de incidencias o seleccion de acciones con umbrales de confianza.
- Agentes con tool calling: puede integrarse en flujos donde el modelo elige entre funciones externas (APIs, busquedas, calculadoras) y devuelve llamadas estructuradas, gracias a su tag de tool-use.
- Asistente conversacional local: al estar cuantizado en GGUF, se puede ejecutar en un portatil con llama.cpp u Ollama para prototipos de chatbot en ingles sin depender de la nube.
- Procesamiento de documentos con imagen: la proyeccion multimodal permite extraer informacion de capturas o formularios escaneados en tareas de decision (por ejemplo, validacion de documentos).
- Evaluacion de politicas y reglas de negocio: su orientacion a decisiones calibradas lo hace util para motores de recomendacion o scoring que requieren salidas con nivel de confianza.
- Prototipado rapido y experimentacion: el tamano contenido y la disponibilidad de cuantizaciones desde Q2_K hasta Q8_0 permiten probar el modelo en distintos presupuestos de memoria antes de escalar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa por tamano de cuantizacion, las variantes Q4_K_M rondarian los 2,5-3 GB y las Q8_0 los 5 GB aproximadamente (estimacion basada en el numero de parametros, no en datos publicados).
- GPU recomendadas: no disponibles; por tamano, una GPU de consumo con 6-8 GB de VRAM seria suficiente para cuantizaciones bajas.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas tipo RTX 3060, RTX 4060 o superiores con cuantizaciones Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia de categoria, se trata de un modelo multimodal de menos de 5B parametros con licencia Apache 2.0, pero no se dispone de datos objetivos para contrastarlo con alternativas concretas.

## Limitaciones y advertencias

- Idiomas: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos: no documentados; al no publicarse la composicion del dataset, no es posible evaluar sesgos conocidos.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los terminos del modelo base y de los componentes multimodales.
- Documentacion escasa: la model card del repositorio cuantizado no describe arquitectura, contexto ni entrenamiento, lo que dificulta la evaluacion en produccion.
- Cuantizaciones estaticas: no hay versiones ponderadas/imatrix disponibles, lo que puede afectar a la calidad en cuantizaciones muy bajas (Q2_K, Q3_K_S).
- Contexto: longitud de contexto no disponible, por lo que no se recomienda asumir ventanas largas sin verificacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Valrico-2B-v1-GGUF
- Modelo base: https://huggingface.co/eppingt/Valrico-2B-v1
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Valrico-2B-v1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
