# dARYNel/qwen3-4b-medQA-kklang

## Resumen

medbot es un ajuste fino supervisado (SFT) del modelo Qwen3-4B de Alibaba, desarrollado por el usuario dARYNel bajo el identificador `dARYNel/qwen3-4b-medQA-kklang`. El modelo parte del checkpoint `unsloth/Qwen3-4B` y ha sido adaptado mediante QLoRA sobre el corpus MedQuAD (pares pregunta-respuesta medicos de los NIH), ampliado con traducciones automaticas al ruso y al kazajo. El resultado es un modelo standalone de 4.022 millones de parametros con licencia Apache 2.0, pensado como asistente medico conversacional trilingue (ingles, ruso y kazajo).

La relevancia del modelo es acotada y experimental: se trata de un proyecto de estudiante, entrenado en una unica RTX 5060 de 8 GB, sin revision clinica y con un dataset completamente consumido durante el entrenamiento (no hay split de test). Su interes practico reside en la combinacion poco habitual de kazajo y ruso en un modelo medico de tamano contenido, no en su calidad clinica.

Arquitectonicamente hereda el transformer denso de Qwen3-4B (con soporte de modo thinking, aunque el ajuste lo desactiva), contexto nativo largo y tokenizador multilingue. El autor lo presenta explicitamente como un modelo de estudiante experimental y desaconseja su uso para diagnostico, tratamiento o emergencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B), ajuste QLoRA fusionado |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B; no confirmada en la model card) |
| Tipos de cuantizacion | 16 bits (pesos publicados); 4 bits via bitsandbytes/Unsloth (`load_in_4bit=True`) |
| Idiomas soportados | en, ru, kk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,3 GB); adaptador LoRA en `lora_adapter/` |
| Modelo base | `unsloth/Qwen3-4B` (entrenamiento sobre `unsloth/Qwen3-4B-unsloth-bnb-4bit`) |
| Tamano del adaptador | ~33 M parametros (0,8 % del modelo) |
| Fecha de publicacion | 21 de noviembre de 2026 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de Qwen3-4B con un adaptador LoRA fusionado en los pesos de 16 bits mediante la operacion W + B·A·alpha/r. El adaptador se entreno con QLoRA (Unsloth) con r=16, alpha=16, dropout 0 y aplicado a las proyecciones q/k/v/o y gate/up/down. La base permanecio congelada en 4 bits durante el entrenamiento; solo se actualizaron las matrices LoRA (~33 M parametros).

El dataset es MedQuAD completo: 14.368 pares pregunta-respuesta (tras descartar filas sin traduccion) expandidos a tres idiomas, 43.104 dialogos en total. El entrenamiento se hizo en dos etapas: una primera sobre el 90 % de las filas (1 epoch, 4.850 pasos, lr 2e-4 coseno, warmup 3 %, train loss ~0,58) y una segunda sobre el 10 % reservado inicialmente para validacion (539 pasos, lr 1e-4, loss solo en tokens de respuesta, train loss 0,72). Como consecuencia, el modelo ha visto todas las filas y no existe un conjunto de test held-out de MedQuAD para esta version. Se uso batch 2 × 4, longitud maxima 1024, AdamW de 8 bits y plantilla de chat de Qwen3 con `enable_thinking=False` (sin etiquetas think). El entrenamiento se realizo en una RTX 5060 de 8 GB.

## Capacidades

- Generacion de texto conversacional en ingles, ruso y kazajo con rol de asistente medico.
- Respuesta a preguntas de salud generales del dominio MedQuAD (definiciones, sintomas, factores de riesgo, tratamientos de referencia).
- Seguimiento de un system prompt especifico por idioma que induce recomendaciones de consultar a un profesional sanitario.
- Conversacion multi-turno mediante la plantilla de chat de Qwen3.
- No soporta de forma declarada tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta vision, audio ni otras modalidades.
- El modo thinking de Qwen3 no se utiliza: el modelo se entreno y se documenta con `enable_thinking=False`.

## Casos de uso

- Demostracion educativa de ajuste fino medico: util como ejemplo reproducible de pipeline QLoRA + Unsloth + fusion de adaptador sobre un corpus publico, para cursos o tutoriales de fine-tuning.
- Prototipo de asistente informativo en kazajo: permite experimentar con respuestas medicas generales en un idioma con poca cobertura en modelos abiertos, siempre con supervision humana.
- Traduccion y adaptacion de material informativo de salud: puede reescribir o parafrasear contenidos de MedQuAD entre en, ru y kk para revision posterior por un profesional.
- Generacion de preguntas frecuentes medicas para portales o chatbots internos: adecuado para borradores de FAQ sobre enfermedades cubiertas por MedQuAD, con revision editorial obligatoria.
- Investigacion sobre sesgos de traduccion automatica en dominios clinicos: el modelo permite estudiar como se propagan errores de traduccion en en->ru y en->kk sobre un corpus controlado.
- Base para experimentos de evaluacion de seguridad medica: sirve como caso de estudio de un modelo que, segun su autor, falla al recomendar llamar a urgencias en kazajo ante cuadros graves.
- Entorno de pruebas para despliegue ligero: con 4 bits cabe en GPUs de 8 GB, lo que permite montar demos en hardware de consumo sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento (train loss ~0,58 en la etapa 1 y 0,72 en la etapa 2) y no incluye evaluaciones en MMLU, HumanEval, GSM8K ni metricas medicas como MedQA o PubMedQA.

## Requisitos de hardware

- VRAM en 16 bits: aproximadamente 9 GB, segun el autor.
- VRAM en 4 bits: viable en una GPU de 8 GB con `load_in_4bit=True` (bitsandbytes o Unsloth); el propio autor entreno en una RTX 5060 de 8 GB.
- GPUs recomendadas: RTX 4090, RTX 3090, A100 o H100 para inferencia en 16 bits con margen; RTX 4060 Ti 16 GB, RTX 4070, RTX 5060 u otras de 8-12 GB en 4 bits.
- Cabe en GPU de consumo: si, tanto en 8 GB (4 bits) como en 12-16 GB (16 bits con margen).
- Opciones de despliegue: transformers (codigo de ejemplo en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama mediante conversion a GGUF (no se publican pesos GGUF en el repo), vLLM (compatible con arquitectura Qwen3, no verificado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| dARYNel/qwen3-4b-medQA-kklang | 4,02 B | no disponible | en, ru, kk | Apache 2.0 | Ajuste medico experimental, sin benchmarks |
| Qwen3-4B (base) | 4,02 B | no disponible en esta ficha | multilingue amplio | Apache 2.0 | Modelo generalista de referencia; el ajuste parte de el |
| Meditron o BioMistral (familia) | 7 B aprox. | variable | principalmente en | variable (frecuentemente no comercial) | Modelos medicos con evaluacion publicada; no disponibles en la informacion proporcionada |
| Qwen2.5-3B / Qwen2.5-7B | 3-7 B | variable | multilingue | Apache 2.0 | Alternativas generalistas de tamano similar para fine-tuning |

La comparacion cuantitativa con modelos medicos especializados no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de estudiante: la precision medica no ha sido revisada por un profesional sanitario.
- Riesgo alto de alucinacion: el autor advierte que puede inventar factores de riesgo y datos clinicos.
- Fallos en situaciones urgentes: no reconoce de forma fiable cuadros como ictus o dolor toracico en ruso y no aconseja llamar a una ambulancia en kazajo.
- Datos de ruso y kazajo traducidos automaticamente: los errores de traduccion se propagan al modelo.
- Sin conjunto de test held-out: el modelo ha visto todas las filas de MedQuAD, por lo que cualquier evaluacion sobre ese corpus esta contaminada.
- Contexto: no se documenta la longitud de contexto efectiva tras el ajuste; el entrenamiento uso secuencias de 1024 tokens.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el uso clinico o diagnostico esta explicitamente desaconsejado por el autor y puede incumplir normativa sanitaria segun jurisdiccion.
- No apto para diagnosticos, tratamientos ni emergencias; ante una situacion de riesgo vital debe contactarse con el 103 o el 112 (Kazajistan y Rusia).
- Sin soporte declarado de tool calling ni agentes, lo que limita su integracion en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dARYNel/qwen3-4b-medQA-kklang
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B
- Modelo base en 4 bits usado en entrenamiento: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- Dataset MedQuAD: https://github.com/abachaa/MedQuAD
- Referencia de MedQuAD (Ben Abacha & Demner-Fushman, 2019): no disponible como enlace directo en la informacion proporcionada
- Unsloth: https://github.com/unslothai/unsloth
- Repositorio de Qwen3: no disponible en la informacion proporcionada
