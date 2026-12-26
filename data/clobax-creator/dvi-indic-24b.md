# Clobax-Creator/Dvi-Indic-24B

## Resumen

Dvi-Indic-24B es un modelo de lenguaje de 24.000 millones de parametros orientado a generacion de texto multilingue con enfasis en lenguas indicas (hindi, bengali, tamil, telugu, marathi, gujarati, kannada, malayo, punyabi, odia) ademas de ingles. Lo publica el usuario de Hugging Face Clobax-Creator, que declara estar supervisado por su madre y tener 11 anos en el momento de la creacion del modelo, y se distribuye bajo licencia Apache 2.0.

El modelo se presenta como un fine-tune derivado de dos bases: sarvamai/sarvam-m (modelo indico de Sarvam AI) y mistralai/Devstral-Small-2507 (modelo de codigo y agentes de Mistral AI). Aunque el nombre indica "24B", los metadatos del Hub registran 23.572.403.200 parametros totales, lo que encaja con un transformer denso de la familia Mistral en lugar de una arquitectura MoE. El repositorio ocupa 47,2 GB en safetensors BF16.

Su relevancia practica es limitada pero concreta: cubre un nicho poco servido (generacion en lenguas indicas con scripts nativos y texto romanizado) con soporte de modo de razonamiento ("think") y modo directo, y con una licencia permisiva. Es, sin embargo, un modelo de autor individual sin benchmarks publicados en la informacion disponible y con un aviso explicito sobre inflacion de tokens en el tokenizer, lo que obliga a una validacion cuidadosa antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral (transformer denso) |
| Parametros totales | 23.572.403.200 (etiquetado como 24B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repositorio; el autor menciona conversiones a 4-bit y 8-bit con bitsandbytes, vLLM y GGUF, sin artefactos GGUF publicados |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn, ml, pa, or (scripts nativos y romanizado) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La model card declara arquitectura Mistral y un formato de pesos safetensors en BF16. El pipeline es text-generation clasico con AutoModelForCausalLM y tokenizer compatible con transformers. El modelo se presenta como construido sobre sarvamai/sarvam-m y mistralai/Devstral-Small-2507, ambos listados como base_model en los metadatos del Hub.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco hay datos sobre innovaciones tecnicas especificas (atencion, decodificacion especulativa, esquemas de RoPE o ventana deslizante). El unico detalle operativo destacable es la existencia de una plantilla de chat que alterna entre modo de razonamiento (etiquetas think) y modo respuesta directa, con temperaturas recomendadas de 0,5 y 0,2 respectivamente.

Un aviso del autor indica que el tokenizer tiene "inflacion de tokens" de forma accidental y recomienda activar el flag "fix-mistral-regex: true" al cargarlo. Esa descripcion corresponde a un patron de tokenizacion de la familia Mistral que puede duplicar o segmentar de forma anomala ciertos espacios y saltos de linea; no se detalla en la model card como se aplica exactamente correctamente ese flag en cada entorno.

## Capacidades

- Generacion de texto general en ingles y en diez lenguas indicas, tanto en script nativo como en texto romanizado.
- Razonamiento hibrido: modo "think" con pasos intermedios y modo directo, seleccionables mediante la plantilla de chat.
- Programacion y resolucion de problemas matematicos, heredados de la base Devstral-Small-2507.
- Seguimiento de instrucciones y generacion conversacional (multi-turno gestionado por el template).
- Soporte de TGI y endpoints compatibles, segun los tags del Hub, lo que facilita el despliegue como API.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni otras modalidades.

## Casos de uso

- Atencion a usuarios en lenguas indicas: responder consultas en hindi, tamil o bengali con salida en script nativo, aprovechando que el modelo cubre diez idiomas de la familia indicon en un unico peso.
- Traduccion asistida y localizacion EN-IND: generar titulares, descripciones de producto o fichas en varios idiomas y revisar manualmente las salidas, dado que el modo directo (temperature 0,2) genera texto estable.
- Asistencia a desarrolladores en India anglofona: explicar fragmentos de codigo y resolver dudas tecnicas mezclando ingles e hindi romanizado en la misma conversacion.
- Generacion de documentacion sobre software con ejemplos en lengua local: combinar la base Devstral para codigo con la capacidad indicon para comentarios y manuales.
- Analisis y resumen de documentos legales o administrativos en hindi y bengali: procesar texto largo en esos idiomas y resumirlo en modo directo; requiere verificacion humana por el riesgo de alucinacion.
- Educacion y tutoria: generar explicaciones paso a paso en modo razonamiento para problemas matematicos y luego ofrecer un resumen en lengua indicon.
- Prototipado de chatbots multilingues con TGI: los tags de endpoints compatibles permiten exponer el modelo detras de una API estilo OpenAI y conectar un frontend por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma de forma cualitativa un "rendimiento fuerte en programacion, seguimiento de instrucciones y matematicas", pero no aporta cifras de MMLU, HumanEval, GSM8K ni de evaluaciones indicas.

## Requisitos de hardware

- Inferencia en BF16: aproximadamente 48 GB de VRAM, segun la propia model card. Encaja en NVIDIA A6000, A100 80GB, H100 o configuraciones multi-GPU.
- Cuantizacion 8-bit: rango estimado de 24 a 28 GB de VRAM; viable en A100 40GB o en dos GPU de 24 GB.
- Cuantizacion 4-bit: rango estimado de 16 a 18 GB de VRAM; cabe en una RTX 4090, RTX 3090 (24 GB) o RTX 4080 con cuantizacion agresiva.
- Despliegue: transformers (probado en la model card), TGI (segun tags), vLLM y bitsandbytes para cuantizacion; el autor menciona GGUF como conversion posible, aunque no hay ficheros GGUF publicados.
- Latencia y throughput: no disponibles. El aviso sobre inflacion del tokenizer puede incrementar el numero de tokens procesados y, por tanto, la latencia real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Clobax-Creator/Dvi-Indic-24B | 23,57 B | no disponible | Apache 2.0 | Publicado en HF; 226 descargas; 0 likes |
| sarvamai/sarvam-m | no disponible | no disponible | no disponible | Modelo base declarado |
| mistralai/Devstral-Small-2507 | ~24 B (familia Devstral Small) | no disponible | no disponible | Modelo base declarado |

Observacion: frente a sus dos bases, Dvi-Indic-24B combina el enfoque indicon de Sarvam con la especializacion en codigo de Devstral. Para obtener cifras comparativas de MMLU o de benchmarks indicos no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: la propia model card advierte de salidas inexactas; el autor recomienda verificacion humana para usos legales, medicos o financieros.
- Tokenizer con inflacion: el autor confirma que el tokenizer anade tokens de mas de forma accidental y recomienda "fix-mistral-regex: true". Sin esa correccion pueden aparecer espacios duplicados, saltos de linea raros o prompts mas largos de lo debido.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en ninguna tarea, lo que impide comparar objetivamente con alternativas.
- Longitud de contexto no documentada: tomando como referencia la arquitectura Mistral y Devstral Small, no se garantiza el manejo de contextos largos sin pruebas propias.
- Origen del autor: el modelo es un fine-tune hecho por un autor autodeclarado de 11 anos con supervision parental. Conviene tratar la configuracion de entrenamiento y la calidad de los datos como no auditadas.
- Licencia Apache 2.0: permite uso comercial, pero los modelos base (sarvam-m y Devstral-Small-2507) tienen condiciones propias que conviene revisar antes de redistribuir el resultado.
- Sin soporte de tool calling documentado: no hay evidencia de function calling ni de flujos agente multi-paso.
- Idiomas: aunque cubre diez lenguas indicas, no hay evaluaciones por idioma que garanticen calidad uniforme; es probable que hindi e ingles esten mejor representados que odia o punyabi.
- Cobertura multilingue mas alla de ingles e indicon: no declarada, por lo que no se recomienda para castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Clobax-Creator/Dvi-Indic-24B
- Perfil del autor: https://huggingface.co/Clobax-Creator
- Modelo base 1: https://huggingface.co/sarvamai/sarvam-m
- Modelo base 2: https://huggingface.co/Mistralai/Devstral-small-2507
