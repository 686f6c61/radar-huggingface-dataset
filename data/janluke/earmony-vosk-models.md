# janluke/earmony-vosk-models

## Resumen

Earmony Vosk models es un repositorio de modelos de reconocimiento automático del habla (ASR) derivados de dos modelos de Alpha Cephei: vosk-model-small-en-us-0.15 (ingles) y vosk-model-small-it-0.22 (italiano). El autor, janluke, ha publicado versiones modificadas en las que se sustituye el modelo de lenguaje (`graph/Gr.fst`) por uno vacío, con el objetivo de integrarlas en Earmony, su propio proyecto de software.

Los modelos originales de Vosk son reconocedores de voz offline basados en redes neuronales (arquitectura Kaldi) disenados para ejecutarse en dispositivos con recursos limitados, con tamanos de modelo pequenos (del orden de decenas de MB). La modificacion elimina la restriccion del modelo de lenguaje, lo que permite al consumidor (Earmony) aplicar su propia estrategia de correccion o rescoring sobre las hipotesis del decodificador.

El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia Apache 2.0, heredada de los modelos originales. No incluye documentacion sobre parametros, contexto o benchmarks, por lo que gran parte de las especificaciones tecnicas no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de voz basada en Kaldi (modelos Vosk small) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelos ASR, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos nativos de Vosk) |
| Idiomas soportados | Ingles (vosk-model-small-en-us-0.15) e italiano (vosk-model-small-it-0.22) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros nativos de Vosk (incluye `graph/Gr.fst` sustituido por uno vacio) |

## Arquitectura y entrenamiento

Los modelos originales son reconocedores de voz de Vosk (Alpha Cephei), construidos sobre la cadena de herramientas Kaldi. Se trata de modelos "small" disenados para ejecucion offline en dispositivos con poca memoria. Incluyen un grafo de decodificacion (`graph/Gr.fst`) que actua como modelo de lenguaje; en esta version modificada ese grafo se ha reemplazado por uno vacio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La unica innovacion documentada es la eliminacion del modelo de lenguaje del grafo de decodificacion para delegar el rescoring en la aplicacion consumidora (Earmony).

## Capacidades

- Reconocimiento automatico del habla offline para ingles e italiano.
- Decodificacion sin modelo de lenguaje integrado (grafo `Gr.fst` vacio), pensada para que el consumidor aplique su propia correccion.
- Ejecucion en dispositivos con recursos limitados, propia de los modelos Vosk "small".
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni modo de pensamiento.
- Soporte multilingue limitado a los dos idiomas de los modelos base (ingles e italiano).

## Casos de uso

- Transcripcion de voz offline en aplicaciones de escritorio: al no requerir conexion a red ni modelo de lenguaje pesado, el modelo puede integrarse en clientes locales para dictado o notas de voz en ingles e italiano.
- Integracion en Earmony: es el proposito explicito del repositorio; Earmony consume las hipotesis del decodificador y aplica su propia estrategia de rescoring o correccion.
- Subtitulado en tiempo real en dispositivos de baja potencia: el tamano reducido de los modelos Vosk small permite procesar audio en Raspberry Pi o moviles sin GPU.
- Asistentes de voz embebidos: comandos y transcripcion de frases cortas en ingles o italiano dentro de aplicaciones IoT o automocion.
- Pipeline de transcripcion por lotes en servidores modestos: al ser modelos ligeros, se pueden ejecutar varias instancias en CPU para procesar grabaciones archivadas.
- Prototipado de sistemas ASR con rescoring personalizado: el grafo vacio facilita experimentar con modelos de lenguaje externos aplicados a posteriori sobre las hipotesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los modelos Vosk small estan disenados para ejecucion en CPU y el repositorio ocupa unos 0,1 GB.
- GPU recomendadas: no disponible; no se requiere GPU para los modelos Vosk small.
- Cabe en GPU consumer: si, aunque su uso tipico es en CPU.
- Opciones de despliegue: librerias Vosk (Python, C, Java, etc.) y el proyecto Earmony; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Earmony Vosk models | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (janluke/earmony-vosk-models) |
| vosk-model-small-en-us-0.15 | no disponible | no disponible | no disponible | Apache 2.0 | Alpha Cephei (Vosk) |
| vosk-model-small-it-0.22 | no disponible | no disponible | no disponible | Apache 2.0 | Alpha Cephei (Vosk) |

La comparativa se limita a los modelos base de los que deriva, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo de lenguaje del grafo de decodificacion ha sido eliminado; sin un rescoring externo, la precision de la transcripcion puede degradarse respecto a los modelos originales de Vosk.
- Solo cubre ingles e italiano; no hay soporte documentado para otros idiomas.
- No se dispone de datos de sesgos, tasas de alucinacion ni evaluaciones de calidad.
- La licencia Apache 2.0 permite uso comercial, pero se hereda de los modelos originales de Alpha Cephei; conviene conservar las atribuciones correspondientes.
- El repositorio no incluye pipeline declarado ni documentacion de uso; la integracion depende del proyecto Earmony.
- No hay informacion sobre mantenimiento, versionado ni soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/janluke/earmony-vosk-models
- Proyecto Earmony: https://github.com/janluke/earmony
- Modelo base ingles: https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip
- Modelo base italiano: https://alphacephei.com/vosk/models/vosk-model-small-it-0.22.zip
- Vosk (Alpha Cephei): https://alphacephei.com/vosk/
