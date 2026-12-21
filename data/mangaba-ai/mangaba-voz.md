# mangaba-ai/Mangaba-Voz

## Resumen

Mangaba Voz es un modelo de reconocimiento automatico del habla (ASR) en portugues desarrollado por Mangaba AI, una iniciativa brasileña orientada a IA soberana y despliegue on-premises. El modelo se presenta como una evaluacion en portugues de Brasil de los pesos de `openai/whisper-small` (Apache-2.0), con 241.734.912 parametros y un tamaño de repositorio de 1,0 GB.

El modelo resuelve la transcripcion de voz a texto en portugues con puntuacion y mayusculas, y puede ejecutarse tanto en CPU como en GPU. Su relevancia radica en que ofrece una referencia cuantificada de rendimiento en FLEURS pt_br (7,6 % de WER) frente a versiones mas pequeñas de la misma familia (39 M y 74 M), lo que facilita la seleccion de tamaño para aplicaciones de transcripcion en produccion.

No se describe una arquitectura propia ni un proceso de entrenamiento nuevo: la model card indica explicitamente que los pesos son los de `openai/whisper-small` sin alteracion, evaluados por Mangaba AI en portugues de Brasil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para ASR), base `openai/whisper-small` |
| Parametros totales | 241.734.912 (244 M segun la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por defecto; se recomienda `chunk_length_s=30` para audios mas largos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pt (portugues, con evaluacion en pt-BR) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Whisper de OpenAI en su variante `small`, un transformer encoder-decoder diseñado para transcripcion de voz. La model card no documenta un proceso de entrenamiento o fine-tuning propio: afirma que los pesos son los de `openai/whisper-small` (Apache-2.0) sin alteracion, y que Mangaba AI los ha evaluado en portugues de Brasil.

La evaluacion se realizo sobre el conjunto FLEURS pt_br de Google (CC BY 4.0), compuesto por 919 frases leidas por hablantes brasileños, midiendo la tasa de error por palabra (WER) con texto en minusculas y sin puntuacion. No se detallan en la informacion disponible datos de tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF/DPO.

## Capacidades

- Transcripcion de voz a texto en portugues (pt-BR) con puntuacion y mayusculas.
- Reconocimiento automatico del habla mediante el pipeline `automatic-speech-recognition` de Transformers.
- Ejecucion en CPU o GPU, segun la model card.
- Procesamiento de audios de mas de 30 segundos mediante chunking (`chunk_length_s=30`).
- Soporte de seleccion de idioma y tarea mediante `generate_kwargs` (`language: pt`, `task: transcribe`).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y entrevistas: el modelo puede convertir audio en texto en portugues con puntuacion y mayusculas, y con `chunk_length_s=30` admite grabaciones de duracion arbitraria troceando el audio en ventanas.
- Generacion de subtitulos y actas: al producir texto con puntuacion y mayusculas, reduce el postprocesado necesario para publicar transcripciones legibles.
- Atencion al cliente con registro de llamadas: puede transcribir conversaciones grabadas en pt-BR para su archivado y analisis posterior, aunque la model card advierte que las llamadas telefonicas y entornos ruidosos deben medirse con audio real del caso de uso.
- Indexacion y busqueda de contenido audiovisual: la transcripcion permite generar texto buscable a partir de podcasts, videos o grabaciones internas en portugues.
- Despliegue on-premises en entornos empresariales brasileños: al ejecutarse en CPU o GPU y estar bajo Apache-2.0, encaja en escenarios con requisitos de soberania de datos y sin salida a la nube.
- Prototipado rapido de aplicaciones de voz: con 244 M de parametros y carga directa via `pipeline`, es adecuado para validar flujos de ASR en portugues antes de escalar a modelos mayores.
- Accesibilidad: generacion de transcripciones para contenido en portugues dirigido a personas con discapacidad auditiva.

## Benchmarks y rendimiento

Evaluacion en FLEURS portugues de Brasil (919 frases, WER con texto en minusculas y sin puntuacion):

| Modelo | Parametros | WER (FLEURS pt_br) |
|---|---|---|
| Version de 39 M | 39 M | 24,4 % |
| Version de 74 M | 74 M | 13,95 % |
| Mangaba Voz | 244 M | 7,6 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 241.734.912 parametros en safetensors (repo de 1,0 GB), la inferencia en precision completa requiere del orden de 1 GB de memoria para los pesos, mas overhead de activaciones.
- GPU recomendadas: no disponible; la model card solo indica que funciona en CPU o GPU.
- Compatibilidad con GPU de consumo: no se especifica, pero el tamaño de 244 M de parametros es compatible con GPU de consumo de gama media y alta.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de Transformers (documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER FLEURS pt_br | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Voz | 244 M | 30 s por ventana (chunking disponible) | 7,6 % | apache-2.0 | Hugging Face |
| Version de 39 M (familia Whisper) | 39 M | no disponible | 24,4 % | no disponible | no disponible |
| Version de 74 M (familia Whisper) | 74 M | no disponible | 13,95 % | no disponible | no disponible |
| openai/whisper-small | 244 M | 30 s por ventana | no disponible | apache-2.0 | Hugging Face |

La comparativa se limita a las versiones de 39 M y 74 M reportadas en la propia model card y al modelo base `openai/whisper-small`. No se dispone de datos de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Nombres propios extranjeros son el error mas comun: la model card cita el ejemplo de "Giancarlo Fisichella" transcrito como "Shen Carlos Fiziquela".
- El WER cuenta como error diferencias de grafia de numeros ("seculo 3" frente a "seculo III").
- La evaluacion se realizo sobre habla leida y limpia; llamadas telefonicas y ambientes ruidosos deben medirse con audio del propio uso.
- Los pesos corresponden a `openai/whisper-small` sin alteracion, por lo que las limitaciones del modelo base en portugues aplican igualmente.
- La model card declara que el ajuste, los pesos resultantes y el card son propiedad intelectual de Mangaba AI, con titularidad registrada a nombre del fundador hasta la apertura del CNPJ; el modelo base sigue la licencia apache-2.0 de sus autores.
- No se documentan sesgos especificos ni datos sobre alucinacion en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Voz
- Modelo base: https://huggingface.co/openai/whisper-small
- Coleccion "Modelos de tarefa" de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-de-tarefa-6b0c19c9f9d501e3a87187e4
- Organizacion en Hugging Face: https://huggingface.co/mangaba-ai
- Relatorio de evaluacion: https://www.mangaba.ia.br/artigos/transcricao-de-voz-portugues
- Web de Mangaba AI: https://mangaba.ia.br
- Dataset de evaluacion: google/fleurs (referenciado en la model card; sin URL directa en la informacion disponible)
