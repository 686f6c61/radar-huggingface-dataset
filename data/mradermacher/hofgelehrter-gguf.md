# mradermacher/hofgelehrter-GGUF

## Resumen

hofgelehrter-GGUF es la version cuantizada en formato GGUF del modelo kakanien/hofgelehrter, un ajuste fino mediante LoRA sobre la familia Qwen3 orientado a aleman historico y a la historia de la ciencia. El repositorio lo publica mradermacher, conocido por distribuir cuantizaciones listas para usar con llama.cpp y herramientas compatibles, lo que facilita ejecutar el modelo en hardware de consumo sin necesidad de convertir pesos.

El modelo base pertenece a Qwen3, y la model card etiqueta explicitamente el proyecto con los terminos "historical-german", "history-of-science", "lora" y "qwen3". Su proposito practico es servir como asistente conversacional especializado en textos, terminologia y contexto cientifico-historico en lengua alemana, un nicho poco cubierto por los modelos generalistas.

La relevancia de esta publicacion radica en que permite desplegar localmente un modelo afinado de dominio especifico en una amplia gama de cuantizaciones (desde Q2_K de 5,9 GB hasta Q8_0 de 15,8 GB), con licencia Apache 2.0 y sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16 |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

El modelo subyacente, kakanien/hofgelehrter, se construye como un ajuste fino con LoRA sobre Qwen3, segun los tags de la model card ("lora", "qwen3"). La cuantizacion publicada por mradermacher se genera con un pipeline de conversion tipo HF a GGUF (convert_type: hf) y cuantizacion estatica de tensores (output_tensor_quantised: 1, quantize_version: 2).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del ajuste. La model card del repositorio cuantizado no detalla estos aspectos y remite al modelo base kakanien/hofgelehrter para mas informacion.

## Capacidades

- Generacion de texto conversacional en aleman, con especializacion declarada en aleman historico e historia de la ciencia.
- Ajuste fino tipo LoRA sobre Qwen3, lo que hereda las capacidades generales de razonamiento y generacion de la familia Qwen3.
- Uso conversacional (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades de tool calling, agentes, matemáticas o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Consulta y analisis de fuentes cientificas historicas en aleman: el modelo puede responder preguntas sobre terminologia y contexto de textos cientificos antiguos, aprovechando su ajuste especifico en historia de la ciencia.
- Digitalizacion y normalizacion de archivos historicos: asistencia en la interpretacion de fragmentos en aleman historico para proyectos de humanidades digitales.
- Chatbot tematico para museos o archivos: atencion conversacional a visitantes o investigadores sobre contenidos historico-cientificos en aleman.
- Generacion de material divulgativo en aleman: redaccion de fichas y resumenes sobre episodios de la historia de la ciencia.
- Investigacion academica asistida: apoyo en la formulacion de hipotesis y resumenes de literatura secundaria en aleman.
- Despliegue local en entornos sin conexion: al estar en GGUF, puede ejecutarse en estaciones de trabajo de investigación con llama.cpp, ideal para institutions que manejan documentos sensibles.
- Prototipado rapido con Ollama o llama.cpp: util para desarrolladores que quieran evaluar el modelo antes de integrarlo en un pipeline mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del archivo GGUF): aproximadamente 6-8 GB para Q2_K/Q3_K_S, 9-12 GB para Q4_K_M, y 16-18 GB para Q8_0, con margen adicional para el contexto.
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones Q4; RTX 4090, A100 o H100 para Q8_0 y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para cuantizaciones bajas/medias (Q4_K_S, Q4_K_M) y 12-16 GB para calidad superior.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kakanien/hofgelehrter (base) | no disponible | no disponible | Apache 2.0 | Hugging Face (transformers) |
| mradermacher/hofgelehrter-GGUF | no disponible | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3 (familia generalista) | no disponible | no disponible | segun variante | Hugging Face |

No se dispone de datos de rendimiento comparativo publicados para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Especializacion estrecha en aleman y en tematica historico-cientifica: el rendimiento en otros dominios o idiomas no esta documentado y previsiblemente sera inferior al de modelos generalistas.
- Riesgo de alucinacion en la generacion de hechos historicos; conviene verificar datos y citas.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo base puede arrastrar condiciones adicionales de Qwen3 que deben consultarse antes de produccion.
- El tamano del repo (102 GB) se debe a la suma de todas las cuantizaciones; no implica un modelo de 102 GB por archivo.
- No hay informacion publicada sobre sesgos, contexto maximo, ni evaluacion de seguridad; el despliegue en produccion deberia acompanarse de pruebas propias.
- Las etiquetas del repositorio mencionan "historical-german" y "history-of-science", pero no se documentan las fuentes ni el volumen de entrenamiento, lo que impide garantizar cobertura tematica homogenea.

## Enlaces

- Repo GGUF: https://huggingface.co/mradermacher/hofgelehrter-GGUF
- Modelo base: https://huggingface.co/kakanien/hofgelehrter
- Cuantizaciones ponderadas i1: https://huggingface.co/mradermacher/hofgelehrter-i1-GGUF
- Pagina de descarga del proyecto: https://hf.tst.eu/model#hofgelehrter-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
