# mradermacher/Qwen3-ASR-1.7B-Hainanese-GGUF

## Resumen

Qwen3-ASR-1.7B-Hainanese-GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento y traduccion automatica del habla (ASR) de Qwen3, especializado en hainanés (hainan-min), un dialecto min del sur de China. El modelo original fue desarrollado por el usuario ihainan a partir de la base Qwen3-ASR de 1.700 millones de parametros, y esta version ha sido generada por mradermacher, un conocido publicador de cuantizaciones GGUF para el ecosistema llama.cpp.

El modelo resuelve el problema de la transcripcion y traduccion de voz en un dialecto de bajos recursos como el hainanés, para el que practicamente no existen sistemas ASR comerciales. Se distribuye como un conjunto de ficheros GGUF estaticos (desde Q2_K hasta f16) acompanados de un proyector multimodal (mmproj) que permite procesar audio, lo que facilita su despliegue en entornos con recursos limitados mediante llama.cpp u Ollama.

Con 1.720.574.976 parametros y licencia Apache 2.0, es relevante para investigadores y desarrolladores que trabajan en dialectos chinos, preservacion linguistica o sistemas de voz de bajo coste, ya que permite ejecutar un ASR especializado en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR, transformer multimodal con proyector de audio) |
| Parametros totales | 1.720.574.976 (1,7 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | zh (chino, con foco en el dialecto hainanés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (estaticos), con ficheros mmproj para el codificador de audio |

## Arquitectura y entrenamiento

El modelo base es Qwen3-ASR-1.7B-Hainanese, una adaptacion del sistema ASR Qwen3 de 1.700 millones de parametros. Se trata de un modelo multimodal que combina un codificador de audio con un decoder de lenguaje, emitiendo texto transcrito o traducido a partir de la entrada de voz. La cuantizacion publicada por mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1, convert_type hf), e incluye ficheros mmproj separados que contienen el proyector multimodal necesario para procesar audio.

El modelo original fue ajustado sobre el dataset ihainan/hainanese-speech-metadata, un corpus de voz en hainanés. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio cuantizado no aporta detalles adicionales sobre el proceso de entrenamiento mas alla de la referencia al modelo base.

## Capacidades

- Reconocimiento automatico del habla (ASR) en hainanés (hainan-min), un dialecto min del sur de China.
- Traduccion de voz (speech-translation) del hainanés a texto chino estandar, segun las etiquetas del modelo.
- Procesamiento multimodal de audio mediante el proyector mmproj incluido en los ficheros GGUF.
- Generacion de texto conversacional derivada del decoder de Qwen3.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a zh segun la model card; no se documentan otros idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de archivos de audio en hainanés: el modelo convierte grabaciones de voz en texto, lo que permite digitalizar entrevistas, historias orales o material de archivo en este dialecto de bajos recursos.
- Preservacion linguistica: investigadores pueden transcribir corpus orales en hainanés para construir bases de datos textuales y estudiar el dialecto con metodos computacionales.
- Subtitulado automatico de videos en hainanés: integrado en un pipeline con llama.cpp, permite generar subtitulos en chino estandar a partir de la pista de audio.
- Atencion al cliente en comunidades de habla hainanés: el modelo puede transcribir consultas de voz de usuarios que hablan el dialecto y derivarlas a texto para su procesamiento posterior.
- Traduccion de voz a texto en entornos con recursos limitados: gracias a las cuantizaciones Q4_K_S o Q4_K_M (1,2 GB), puede ejecutarse en portatiles o mini-PC sin GPU dedicada.
- Investigacion en ASR de dialectos: sirve como linea base para comparar tecnicas de adaptacion de modelos grandes a dialectos de bajos recursos.
- Prototipado rapido con llama.cpp u Ollama: al ser GGUF, se puede probar el modelo en local sin infraestructura de servidor, lo que facilita la experimentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB con cuantizaciones Q4_K_S/Q4_K_M; unos 2 GB con Q8_0; unos 3,5 GB con f16. Hay que sumar el proyector mmproj (0,5-0,7 GB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.). Para mayor throughput, RTX 4090 o A100/H100, aunque el modelo es pequeno y no las aprovecha plenamente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF y mmproj. El repositorio indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-Hainanese-GGUF (este) | 1,7 B | no disponible | zh (hainanés) | Apache 2.0 | GGUF |
| Whisper large-v3 | ~1,55 B | 30 s de audio | multilingue (99 idiomas, sin hainanés especifico) | MIT | safetensors, GGUF, etc. |
| Qwen3-ASR-1.7B (base sin ajuste) | 1,7 B | no disponible | zh y otros | Apache 2.0 | safetensors, GGUF |

El modelo se diferencia de Whisper en su especializacion en un dialecto concreto (hainanés) y en su tamano contenido; Whisper ofrece cobertura multilingue amplia pero no esta ajustado para este dialecto. Frente al Qwen3-ASR base, esta version incorpora el ajuste fino en hainanés. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un corpus especifico de hainanés, puede presentar sesgos hacia el vocabulario y las variedades presentes en dicho corpus.
- Riesgo de alucinacion: como todo modelo generativo, puede producir transcripciones o traducciones incorrectas, especialmente en audio ruidoso o con acentos no representados en el entrenamiento.
- Limitaciones de contexto o idioma: la model card solo declara zh; no se garantiza soporte de otros idiomas ni de variantes del hainanés no cubiertas por el dataset.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de entrenamiento.
- Caveats para produccion: las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la precision del ASR; se recomienda Q4_K_M o superior para uso real. Las cuantizaciones ponderadas/imatrix no estan disponibles segun el autor. El modelo tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria del rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3-ASR-1.7B-Hainanese-GGUF
- Modelo base: https://huggingface.co/ihainan/Qwen3-ASR-1.7B-Hainanese
- Pagina de resumen del autor: https://hf.tst.eu/model#Qwen3-ASR-1.7B-Hainanese-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/ihainan/hainanese-speech-metadata
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
