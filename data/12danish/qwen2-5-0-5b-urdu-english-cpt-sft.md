# 12Danish/qwen2.5-0.5b-urdu-english-cpt-sft

## Resumen
Qwen2.5-0.5B Urdu-English CPT+SFT es un modelo compacto de generacion de texto derivado de Qwen/Qwen2.5-0.5B, publicado por el usuario 12Danish como parte de un proyecto academico titulado "Building a Bilingual (Urdu-English) Compact Language Model via Continual Pre-Training and Instruction Tuning". Su objetivo es adaptar un modelo base pequeno de Qwen2.5 para conversar de forma bilinguee en urdu e ingles, manteniendo el idioma del usuario gracias a un system prompt especifico.

El modelo se obtiene en dos etapas: preentrenamiento continuo con LoRA sobre una mezcla 80/20 de urdu e ingles (500 pasos) y ajuste supervisado posterior con LoRA usando plantilla ChatML. Los adaptadores se fusionan en los pesos base y se guardan en float32, con 494.032.768 parametros y un repo de aproximadamente 2 GB.

Su relevancia es principalmente academica y practica para experimentacion con modelos compactos en contextos de bajos recursos computacionales y lenguas poco representadas. No obstante, publica una evaluacion honesta que muestra mejoras claras en perplejidad de urdu pero un empeoramiento en ingles y una mejora marginal frente al baseline SFT, por lo que debe tratarse como prototipo de investigacion, no como asistente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con LoRA fusionado |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B, sin dato explicito en la model card) |
| Tipos de cuantizacion | no disponible (pesos guardados en float32; sin ficheros GGUF publicados) |
| Idiomas soportados | ur (urdu), en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors), transformers, region:us |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only de la familia Qwen2 con 494 millones de parametros. La adaptacion se realizo en dos fases. En la primera, preentrenamiento continuo con LoRA de rango 16 y alpha 32 sobre una mezcla 80/20 urdu/ingles durante 500 pasos, con el objetivo de reforzar la representacion de urdu en el modelo base. En la segunda, ajuste supervisado con loRA de rango 32 y alpha 64, empleando plantilla ChatML y un system prompt bilingüe fijo: "Reply in the same language the user writes in: Urdu if the user writes in Urdu, English if the user writes in English."

Tras el entrenamiento, los adaptadores se fusionaron en los pesos base y se exportaron en float32 (aproximadamente 1,98 GB). El repositorio incluye config.json, model.safetensors, tokenizer.json, tokenizer_config.json, generation_config.json y chat_template.jinja. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni procesos de RLHF o DPO; el ajuste es exclusivamente supervisado con LoRA.

## Capacidades
- Generacion de texto conversacional bilingüe en urdu e ingles mediante plantilla ChatML.
- Seguimiento de instrucciones mediante ajuste supervisado sobre conversaciones con rol system, user y assistant.
- Consistencia de idioma: el system prompt indica al modelo que responda en el idioma del usuario.
- Capacidad basica de responder preguntas de conocimiento general (por ejemplo, capitales), aunque con la fiabilidad propia de un modelo de 0,5B.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de vision o audio: no disponibles.
- Modo thinking explicito: no disponible; no se emplean etiquetas think en este modelo.
- Multilinguee mas alla de urdu e ingles: no garantizado.

## Casos de uso
- Prototipos de chat academico bilingüe urdu-ingles: el modelo permite montar una demo con transformers y la plantilla ChatML incluida, util para practicas de ajuste con LoRA y evaluacion de idioma.
- Investigacion sobre preentrenamiento continuo en lenguas de bajos recursos: sirve como referencia reproducible para medir cambios en perplejidad de urdu (7,46 frente a 12,48 del base) al aplicar LoRA sobre una mezcla controlada.
- Experimentos de evaluacion LLM-as-judge: los autores publican una puntuacion global de 2,31 sobre 60 prompts bilingües, util como linea base para comparar tecnicas de SFT.
- Generacion offline en entornos sin GPU dedicada: con menos de 500 millones de parametros, es viable ejecutarlo en CPU para pruebas de generacion de texto y validacion de plantillas.
- Desarrollo de datasets sinteticos en urdu: puede emplearse para generar borradores de conversaciones que luego se revisan manualmente antes de usarse como datos de entrenamiento.
- Educacion en ingenieria de ML: ejemplo didactico completo de pipeline CPT+SFT con LoRA, fusion de adaptadores y publicacion en Hugging Face.
- Prototipado rapido de traductores asistidos: aunque con las salvedades de la seccion de limitaciones, permite experimentar con prompts de traduccion urdu-ingles en entornos de bajo coste.

## Benchmarks y rendimiento

| Metrica | Modelo | Qwen2.5-0.5B base |
|---|---|---|
| Perplejidad hold-out en urdu | 7,46 | 12,48 |
| Perplejidad hold-out en ingles | 16,56 | 14,94 |
| Puntuacion global LLM-judge (60 prompts bilingües) | 2,31 | no disponible |
| Baseline SFT directo (puntuacion global) | 2,27 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La diferencia entre 2,31 y 2,27 no se distingue claramente de cero segun el intervalo de confianza del 95% reportado por los autores.

## Requisitos de hardware
- VRAM estimada para inferencia en float32: aproximadamente 2 GB para pesos, mas overhead de activaciones y cache KV (no cuantificado en la model card).
- VRAM estimada en float16/bf16 (si se convierte manualmente): entorno a 1 GB de pesos, no disponible como variante oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutarlo en float32; en consumer con 6-8 GB (RTX 3050, RTX 3060, RTX 4060) hay margen sobrado.
- Cabe en consumer GPU: si, ampliamente, en la mayoria de GPU dedicadas y tambien en CPU con tiempos de respuesta lentos pero funcionales.
- Opciones de despliegue: transformers con AutoModelForCausalLM, text-generation-inference (tag incluido), endpoints compatibles segun metadatos. No se publican pesos GGUF, por lo que llama.cpp y Ollama no estan soportados de forma directa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento documentado |
|---|---|---|---|---|---|
| 12Danish/qwen2.5-0.5b-urdu-english-cpt-sft | ~494 M | no disponible | Apache-2.0 | ur, en | Perplejidad urdu 7,46; ingles 16,56; LLM-judge 2,31 |
| Qwen/Qwen2.5-0.5B | ~494 M | no disponible | Apache-2.0 | multilinguee | Referencia: perplejidad urdu 12,48; ingles 14,94 |
| Otros modelos 0,5B bilingües urdu-ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo evaluado iguala al base en parametros y licencia, mejora claramente en urdu y empeora en ingles, lo que sugiere un sesgo de especializacion hacia urdu derivado del preentrenamiento continuo con mezcla 80/20.

## Limitaciones y advertencias
- Es un modelo de investigacion de 0,5B: puede cometer errores facticos, repetir texto, mezclar idiomas o fallar en tareas de traduccion.
- Todas las respuestas SFT en la evaluacion alcanzaron el limite de 192 tokens, por lo que el comportamiento de los tokens de parada es una debilidad conocida.
- El modelo no esta pensado como asistente de produccion; las partes criticas deben verificarse manualmente.
- La puntuacion LLM-judge (2,31) apenas supera al baseline SFT directo (2,27) y la diferencia no es estadisticamente clara.
- Degradacion en ingles: la perplejidad empeora de 14,94 a 16,56 frente al base, lo que puede afectar a tareas en ingles.
- No se documenta la longitud de contexto soportada, lo que impide disenar aplicaciones con ventanas largas con garantias.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) ni benchmarks estandar, lo que limita su evaluacion comparativa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser un modelo de investigacion y sin garantias de calidad, su uso en produccion conlleva riesgos de fiabilidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/12Danish/qwen2.5-0.5b-urdu-english-cpt-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- No se han encontrado en la busqueda web enlaces adicionales al paper, blog, repositorio o demo del proyecto.
