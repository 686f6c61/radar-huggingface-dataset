# mangaba-ai/Mangaba-Voz

## Resumen

Mangaba Voz es un modelo de reconocimiento automatico del habla (ASR) publicado por Mangaba AI, una empresa brasilena que comercializa modelos propios para despliegue on-premises. El modelo es una distribucion de los pesos originales de openai/whisper-small (Apache-2.0) sin modificaciones: la aportacion de Mangaba AI consiste en la evaluacion en portugues do Brasil sobre el conjunto FLEURS y en el empaquetado para su uso directo con la libreria transformers.

Se trata de una arquitectura transformer encoder-decoder (Whisper) de tipo seq2seq para audio, con 241.734.912 parametros de pesos (aproximadamente 244 M) y un tamano de repositorio de 1,0 GB en formato safetensors. Detecta idioma y estructura de la salida (puntuacion y mayusculas), y esta etiquetado unicamente para portugues (pt). Por su tamano, puede ejecutarse tanto en CPU como en GPU de gama consumer.

Su relevancia practica esta en el ambito concreto del portugues brasileno: el autor reporta un WER del 7,6 % sobre las 919 frases de hablantes brasilenos del split pt_br de FLEURS, frente al 13,95 % de la variante de 74 M y el 24,4 % de la de 39 M. No obstante, al tratarse de un finetune declarado en los metadatos pero descrito en la model card como "pesos sin alteracion", su rendimiento debe considerarse equivalente, en la practica, al de whisper-small.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), ASR seq2seq |
| Parametros totales | 241.734.912 (aprox. 244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (requiere `chunk_length_s=30` para audios mas largos) |
| Tipos de cuantizacion | No disponible (pesos safetensors sin cuantizar; compatible con cuantizacion posterior en llama.cpp, no documentada por el autor) |
| Idiomas soportados | Portugues (pt), orientado a portugues do Brasil |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Mangaba Voz se apoya integramente en openai/whisper-small: un transformer encoder-decoder entrenado por OpenAI sobre audio diverso, con tokens de control para idioma y tarea (`transcribe`/`translate`). El codigo de uso de la model card invoca `generate_kwargs={"language": "pt", "task": "transcribe"}`, lo que indica una inferencia estandar de Whisper sin cambios en la interfaz.

Segun la propia model card, los pesos son los de whisper-small "sem alteracao", y lo que anade Mangaba AI es la evaluacion con el dataset google/fleurs (pipeline, CC BY 4.0). No se documentan datos sobre el volumen de tokens de entrenamiento, composicion del datase, uso de RLHF/DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o attention lineal. Los metadatos del Hub incluyen `base_model:finetune:openai/whisper-small`, lo que sugiere un ajuste fino declarado, aunque la descripcion del autor lo contradice al describir los pesos como sin alterar; esta inconsistencia no se resuelve en la informacion disponible.

## Capacidades

- Transcripcion de audio a texto en portugues, con puntuacion y mayusculas.
- Reconocimiento automatico del habla multichunk para audios de mas de 30 segundos mediante segmentacion (`chunk_length_s=30`).
- Identificacion de idioma mediante los tokens de control de Whisper (aunque orientado a `pt`).
- Traduccion audio a texto disponible en la interfaz estandar de Whisper (`task="translate"`), no evaluada por el autor.
- Compatible con el pipeline `automatic-speech-recognition` de transformers.
- No se documenta soporte de tool calling, capacidades de agente, vision ni modo de razonamiento (no disponible).

## Casos de uso

- Transcripcion de reuniones y actas: segmentando el audio en bloques de 30 segundos con `chunk_length_s=30` se pueden procesar reuniones largas, y la salida con puntuacion y mayusculas reduce el trabajo de postprocesado.
- Subtitulado de videos en portugues: el modelo puede generar transcripciones cronometradas en pipelines de video; su tamano de 244 M permite ejecutarlo en servidores modestos o en estaciones de trabajo sin GPU dedicada.
- Atencion al cliente y toma de notas de soporte telefónico: util como primer filtro de transcripcion en entornos controlados, aunque el autor advierte que la calidad en telefonía y ruido debe medirse con audio real del propio uso.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de miles de horas disponibles en datacenters para construir indices de texto searchable, aprovechando el despliegue on-premises y la licencia Apache-2.0.
- Investigacion en ASR para portugues brasileno: base reproducible con metrica documentada (WER de 7,6 % en FLEURS pt_br) para comparar variantes de tamano (39 M, 74 M, 244 M).
- Accesibilidad y aplicaciones para personas con discapacidad auditiva: generacion de transcripciones en tiempo casi real en dispositivos con CPU, gracias a la ejecucion declarada en CPU o GPU.
- Preprocesamiento para sistemas de analisis documental y legal: digitalizacion de entrevistas, declaraciones y grabaciones de actas en portugues, con texto listo para clasificacion o resumen posterior en otro modelo.

## Benchmarks y rendimiento

El unico resultado publicado por el autor es el WER sobre FLEURS pt_br (919 frases leidas por hablantes brasilenos), con texto en minusculas y sin puntuacion:

| Modelo | Parametros | WER (FLEURS pt_br) |
|---|---|---|
| Variante 39 M | 39 M | 24,4 % |
| Variante 74 M | 74 M | 13,95 % |
| Mangaba Voz | 244 M | 7,6 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; al tratarse de un modelo ASR, esos benchmarks no son aplicables.

## Requisitos de hardware

- VRAM estimada en inferencia: alrededor de 1 GB en fp32 para los 244 M de parametros, mas el overhead de activaciones y buffers de audio; en CONFIGURACIONES tipicas, menos de 2 GB en fp32 y menos de 1 GB en fp16.
- GPU recomendadas: cualquiera con soporte CUDA, incluidas RTX 3060, RTX 4070, RTX 4090, A100 y H100; el modelo funciona igualmente en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual e incluso integrada; tambien en CPU.
- Opciones de despliegue: pipeline de `transformers` (documentado por el autor), exportacion a `optimum`/ONNX y a `llama.cpp` (no documentada por el autor), `vLLM` con soporte de modelos Whisper (no verificado en la informacion disponible), `TGI` (no disponible), y ejecucion en `Ollama` (no disponible).
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Voz | 244 M | 30 s por segmento | pt (BR) | Apache-2.0 | Hugging Face, 73 descargas |
| openai/whisper-small | 244 M | 30 s por segmento | Multilingue (99 idiomas) | Apache-2.0 | Hugging Face |
| openai/whisper-medium | 769 M | 30 s por segmento | Multilingue | Apache-2.0 | Hugging Face |
| Variante Mangaba 74 M | 74 M | 30 s por segmento | pt (BR) | Apache-2.0 | Hugging Face (referenciada en la card) |

La comparativa con modelos especificamente ajustados a ASR en portugues brasileno (por ejemplo, familia Whisper fine-tuned por la comunidad) no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Nombres propios extranjeros son el error mas frecuente; el autor cita el ejemplo de "Giancarlo Fisichella" transcrito como "Shen Carlos Fiziquela".
- El WER contabiliza como errores diferencias de grafia en numeros ("século 3" frente a "século III"), lo que infla la metrica reportada en frases con cifras.
- La evaluacion se realizo sobre fala leida y limpia (FLEURS); el rendimiento en llamadas telefonicas y ambientes ruidosos no esta medido y debe validarse con audio del uso real.
- Soporte idiomatico limitado a portugues (etiqueta `pt` y enfoque en portugues do Brasil); otros idiomas no estan garantizados.
- Riesgo de alucinacion textual en audio ambiguo o con silencios largos, comportamiento conocido de Whisper no mitigado en la informacion disponible.
- Inconsistencia documental: los metadatos declaran `base_model:finetune:openai/whisper-small`, mientras que la model card afirma que los pesos son los originales "sem alteracao"; debe verificarse por el usuario.
- Restricciones de propiedad intelectual: la model card reclama la titularidad del ajuste, los pesos resultantes y el card como propiedad intelectual de Mangaba AI, aunque mantiene Apache-2.0 para el modelo base; revisar los terminos antes de un uso comercial.
- No hay datos de latencia, throughput ni de la calidad en condiciones de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Voz
- Modelo base: https://huggingface.co/openai/whisper-small
- Coleccion "Modelos de tarea" de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-de-tarea-6b0c19c9f9d501e3a87187e4
- Organizacion Mangaba AI: https://huggingface.co/mangaba-ai
- Informe de evaluacion: https://www.mangaba.ia.br/artigos/transcricao-de-voz-portugues
- Sitio web: https://www.mangaba.ia.br
- Dataset de evaluacion: https://huggingface.co/datasets/google/fleurs
