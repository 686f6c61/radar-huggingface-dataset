# bakhat125/qwen05b-cpt-sft

## Resumen

`qwen05b-cpt-sft` es un modelo de generacion de texto conversacional bilingue urdu-ingles desarrollado por el usuario bakhat125 como proyecto final de estudiante. Se parte de Qwen2.5-0.5B y se somete a un proceso en dos fases: preentrenamiento continuado en urdu (continual pre-training, CPT) con 150 millones de tokens y posterior ajuste supervisado (SFT) de parametros completos sobre 32.404 ejemplos de conversacion bilingues. El resultado es un asistente de chat de 494 millones de parametros que responde tanto en urdu como en ingles.

El modelo resuelve un problema concreto: los modelos multilingues pequenos de proposito general rinden mal en urdu, tanto en perplejidad como en generacion, debido a la escasez de datos de calidad en ese idioma. Con una ventana de contexto de 1.024 tokens y un presupuesto de computo muy reducido (2 GPU T4 de Kaggle), el modelo mejora de forma medible la calidad en urdu frente a Qwen2.5-0.5B-Instruct (puntuacion de juez 5,66 frente a 3,13; chrF++ urdu-ingles de 50,0 frente a 21,5), a costa de un ligero deterioro del ingles.

Es relevante como ejemplo reproducible de adaptacion linguistica de bajo coste: el codigo, los cuadernos y el informe estan publicados, y la licencia Apache 2.0 permite uso comercial. No obstante, su tamano (0,5B) y su presupuesto de entrenamiento limitan la profundidad del conocimiento factual y la calidad de la traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (familia Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 (segun metadatos del Hub) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (longitud maxima usada en SFT; sin packing) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors en fp16/fp32; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | urdu (ur) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 12,4 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-0.5B: un transformer decoder-only denso con atencion causal estandar, sin mecanismos de atencion lineal ni decodificacion especulativa documentados. El tokenizer no se amplio, por lo que el urdu cuesta aproximadamente 3,1 tokens por palabra frente a 1,35 del ingles, lo que reduce el contexto efectivo disponible en urdu.

El entrenamiento se dividio en dos etapas. La primera, CPT sobre `bakhat125/qwen05b-cpt-main`, uso 150 millones de tokens de un corpus en urdu de 3,44 GB y 734.000 documentos procedente de Wikipedia en urdu, FineWeb-2 (`urd_Arab`) y 58 MB de noticias de VOA Urdu, con normalizacion NFC, eliminacion de duplicados cercanos por MinHash y particiones de validacion y test reservadas; se intercalo ingles de reproduccion de FineWeb-Edu. La segunda etapa, el SFT que produce este modelo, fue un ajuste de parametros completos (sin LoRA) durante 2 epocas y 866 pasos (aproximadamente 27 millones de tokens vistos) sobre el conjunto `bakhat125/sft-bilingual`: 32.404 ejemplos de entrenamiento y 1.000 de validacion (14.000 de proposito general en urdu, 10.000 en ingles, 4.300 de traduccion, 3.500 de resumen, 1.500 de codigo mezclado y 100 de identidad). La perdida se calculo solo sobre la respuesta del asistente, incluyendo el token `<|im_end|>`; se uso fp16 con pesos maestros en fp32, AdamW de 8 bits, tasa de aprendizaje maxima 2e-5 con calentamiento del 3 % y decaimiento coseno, batch global de 64 conversaciones (8 micro x 4 acumulacion x 2 GPU) y semilla 42. El SFT completo requirio 1,3 horas en 2 GPU T4 con DDP. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional multirrondo en urdu e ingles, con coherencia de idioma (consistencia linguistica de 0,97 en la evaluacion del autor).
- Preguntas y respuestas de conocimientos generales, con mayor calidad en urdu tras el CPT.
- Resumen de textos en ambos idiomas (puntuacion de juez 7,59 en la tarea de resumen).
- Traduccion en los dos sentidos (ingles a urdu y urdu a ingles), aunque con calidad limitada (chrF++ de 29,2 y 50,0 respectivamente).
- Manejo de texto con codigo mezclado urdu-ingles (1.500 ejemplos en el conjunto de SFT).
- Formato de chat mediante plantilla de conversacion con roles system, user y assistant y token de fin `<|im_end|>`.
- No se documentan soporte de tool calling, function calling, uso de agentes, modo de razonamiento extendido (etiquetas think), vision ni audio.

## Casos de uso

- Asistente de chat bilingue urdu-ingles de bajo coste: el modelo puede atender conversaciones multirrondo de hasta 1.024 tokens en ambos idiomas, con una consistencia linguistica alta (0,97) que reduce las respuestas en el idioma equivocado; es adecuado para prototipos y entornos con presupuesto nulo de inferencia.
- Resumen de articulos de noticias en urdu: con una puntuacion de juez de 7,59 en la tarea de resumen, puede condensar noticias de fuentes como VOA Urdu en parrafos breves, tarea para la que el corpus de CPT esta bien alineado.
- Traduccion asistida ingles-urdu en entornos de baja exigencia: aunque la calidad es limitada (chrF++ de 29,2 en ingles a urdu), sirve para borradores o pre-traduccion que un humano revisa, especialmente porque el modelo conserva mejor el urdu que otras alternativas de 0,5B.
- Investigacion academica sobre adaptacion linguistica de bajo coste: al ser reproducible en 2 GPU T4 y con el codigo y el informe publicos, sirve como referencia para estudiar CPT y SFT en idiomas de bajos recursos.
- Clasificacion o generacion de texto en urdu dentro de pipelines educativos: su baja huella de memoria (0,5B) permite ejecutarlo en portatiles o CPU para tareas de demostracion en aulas.
- Chatbot de soporte para comunidades que mezclan urdu e ingles: los 1.500 ejemplos de codigo mezclado del SFT le permiten gestionar mensajes donde el usuario alterna ambos idiomas, aunque sin garantia de exactitud factual.

## Benchmarks y rendimiento

Los resultados publicados por el autor son los siguientes (perplejidad y bits por byte sobre particiones reservadas; benchmarks en ingles con lm-evaluation-harness 0-shot y limite 1000; urdu evaluado con Belebele `urd_Arab`):

| Modelo | PPL urdu (menor mejor) | bpb urdu | PPL ingles | HellaSwag | ARC-e | ARC-c | PIQA | WinoGrande | Belebele-urd |
|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B | 12,14 | 1,335 | 13,16 | 49,4 | 59,4 | 32,2 | 70,6 | 57,3 | 23,7 |
| Qwen2.5-0.5B-Instruct | 12,91 | 1,367 | 13,84 | 51,0 | 59,7 | 33,6 | 70,6 | 56,6 | 28,6 |
| qwen05b-cpt-main | 3,64 | 0,691 | 13,89 | 48,1 | 62,9 | 32,2 | 70,1 | 56,5 | 28,6 |
| qwen05b-sft-direct | 7,23 | 1,057 | 15,15 | 50,1 | 58,7 | 33,2 | 70,9 | 56,9 | 35,0 |
| **qwen05b-cpt-sft** (este modelo) | 4,05 | 0,748 | 15,70 | 49,7 | 60,3 | 32,8 | 69,6 | 55,8 | 32,6 |

Evaluacion de calidad de generacion (60 prompts bilingues, juez `gemini-3.5-flash-lite`, temperatura 0, escala 1-10):

| Modelo | Juez urdu | Juez ingles | QA | Resumen | Traduccion | chrF++ en→ur | chrF++ ur→en | Consistencia de idioma |
|---|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B | 1,80 | 5,24 | 3,95 | 5,44 | 1,18 | 3,3 | 2,2 | 0,73 |
| Qwen2.5-0.5B-Instruct | 3,13 | 6,38 | 5,24 | 5,39 | 3,64 | 8,1 | 21,5 | 0,80 |
| qwen05b-sft-direct | 4,22 | 6,58 | 5,44 | 7,08 | 3,67 | 15,8 | 25,7 | 0,92 |
| **qwen05b-cpt-sft** (este modelo) | 5,66 | 7,27 | 5,69 | 7,59 | 6,11 | 29,2 | 50,0 | 0,97 |

Comparacion por pares (orden A/B aleatorizado):

| A frente a B | Victorias A | Empates | Victorias B | p de Wilcoxon |
|---|---|---|---|---|
| qwen05b-cpt-sft frente a Qwen2.5-0.5B-Instruct | 24 | 22 | 14 | 1,7e-05 |
| qwen05b-cpt-sft frente a qwen05b-sft-direct | 16 | 33 | 11 | 3,1e-04 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato publicado; para un modelo denso de 494 millones de parametros en fp16 se situa en torno a 1-1,5 GB de pesos mas memoria de activaciones y cache KV para 1.024 tokens (estimacion orientativa, no dato del autor).
- GPU recomendadas: el entrenamiento se realizo en 2 GPU Tesla T4 (Kaggle); para inferencia no se especifican GPU recomendadas.
- Cabida en GPU de consumo: por tamano, es compatible con cualquier GPU de consumo con al menos 4 GB de VRAM; no hay confirmacion experimental publicada.
- Opciones de despliegue: la model card documenta unicamente `transformers` (`AutoModelForCausalLM.from_pretrained` con `apply_chat_template`). No se documenta soporte verificado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el unico dato de rendimiento temporal es que el SFT completo (866 pasos, cerca de 27 millones de tokens) tardo 1,3 horas en 2 GPU T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Juez urdu (autor) | Belebele-urd | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen05b-cpt-sft | 494 M | 1.024 tokens | 5,66 | 32,6 | Apache 2.0 | Hugging Face (2 descargas) |
| Qwen2.5-0.5B-Instruct | 494 M (aproximado, misma base) | no disponible en la informacion | 3,13 | 28,6 | no disponible en la informacion | Hugging Face |
| qwen05b-sft-direct | no disponible | 1.024 tokens | 4,22 | 35,0 | Apache 2.0 (mismo proyecto) | Hugging Face |
| Qwen2.5-0.5B | 494 M (aproximado) | no disponible en la informacion | 1,80 | 23,7 | no disponible en la informacion | Hugging Face |

La comparativa se limita a modelos evaluados en la misma infraestructura por el autor; no se dispone de comparaciones con modelos externos de urdu de tamano similar.

## Limitaciones y advertencias

- Conocimiento factual superficial y tendencia a la alucinacion, especialmente en preguntas factuales en urdu; el autor recomienda no usar el modelo para consejos o datos sin verificacion.
- Deterioro del ingles como efecto secundario del CPT en urdu: la perplejidad en ingles empeora de 13,16 (Qwen2.5-0.5B) a 15,70 y varios benchmarks en ingles bajan ligeramente (HellaSwag 49,7 frente a 49,4 de base; WinoGrande 55,8 frente a 57,3).
- Calidad de traduccion baja (chrF++ inferior a 30 en ingles a urdu) por el reducido conjunto de 4.300 pares de traduccion.
- El tokenizer no se amplio: el urdu consume aproximadamente 3,1 tokens por palabra frente a 1,35 en ingles, lo que reduce el contexto efectivo en urdu.
- La evaluacion se basa en un unico juez LLM sobre 60 prompts; diferencias pequenas estan dentro del ruido estadistico (ver p-valores de Wilcoxon).
- Entrenado sobre texto web, que puede contener sesgos sociales y errores.
- Uso comercial permitido por la licencia Apache 2.0, pero con las reservas de exactitud anteriores; el modelo esta en fase de proyecto estudiantil y cuenta con 2 descargas y 0 valoraciones en el Hub.
- El repositorio ocupa 12,4 GB, muy por encima del peso nominal de 494 millones de parametros en fp16, lo que sugiere checkpoints intermedios o artefactos de entrenamiento adicionales; no se detalla su contenido.

## Enlaces

- Hugging Face: https://huggingface.co/bakhat125/qwen05b-cpt-sft
- Modelo base: https://huggingface.co/bakhat125/qwen05b-cpt-main
- Conjunto de datos de SFT: `bakhat125/sft-bilingual` (referenciado en la model card; URL exacta no disponible)
- Repositorio del proyecto con codigo, cuadernos e informe: no disponible como enlace directo en la informacion proporcionada
- `DATA_CARD.md` del repositorio: no disponible como enlace directo en la informacion proporcionada
- Paper, blog y demo: no disponibles
