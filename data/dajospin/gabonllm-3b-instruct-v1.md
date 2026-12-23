# dajospin/GabonLLM-3B-Instruct-v1

## Resumen

GabonLLM-3B-Instruct-v1 es un modelo de lenguaje de 3.085.938.688 parámetros derivado de Qwen/Qwen2.5-3B Base, desarrollado por el usuario dajospin como proyecto de fin de estudios en la Süleyman Demirel Üniversitesi. Está especializado en la República de Gabón: biodiversidad afrotropical, derecho medioambiental, indicadores socioeconómicos e historia nacional, y responde en francés, inglés y turco.

El modelo se distribuye únicamente como archivo GGUF cuantizado en Q4_K_M (1,797 GiB) y está pensado para funcionar junto a una capa de recuperación documental (RAG) alojada en un repositorio GitHub externo. El autor advierte explícitamente de que el GGUF por sí solo no constituye el sistema completo: aprende vocabulario, registro y el reflejo de citar, pero los hechos fiables provienen de la búsqueda documental.

Su relevancia radica en ser un ejemplo poco habitual de ficha técnica transparente: el autor publica métricas de rendimiento, defectos medidos (15,5 % de respuestas que degeneran en bucles de repetición, alucinaciones factuales documentadas) y un protocolo de evaluación reproducible. La licencia heredada es Qwen Research License, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa tipo `qwen2` (36 capas, dimensión 2048) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF, `general.file_type = 15`); el repositorio solo publica esta cuantización |
| Idiomas soportados | Francés, inglés, turco |
| Licencia | `other` / `qwen-research` (Qwen Research License, uso no comercial) |
| Formato de pesos | GGUF (archivo `GabonLLM-3B-Instruct-v1.Q4_K_M.gguf`, 1.929.910.784 bytes) |
| Vocabulario | 151.936 tokens, plantilla ChatML integrada |
| Token de fin | `<|im_end|>` (151645), corregido en metadatos |
| Modelo base | Qwen/Qwen2.5-3B |
| SHA-256 del GGUF | `2c69d956bc1f4627c007a6884e52878a1c2f78e326b2115ae4ba39692e839973` |
| Librería | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B Base (arquitectura `qwen2`, 36 capas, dimensión 2048, contexto de 32.768 tokens) y se somete a un pipeline de dos fases: primero continuación de preentrenamiento (CPT) con QLoRA de 4 bits y LoRA con rango 32 sobre 1,70 millones de tokens de dominio, que reduce la perplejidad un 11,6 %; después ajuste supervisado (SFT) con QLoRA de 4 bits y LoRA con rango 16 sobre 4.932 ejemplos en formato ChatML, orientado a exactitud y capacidad de rechazo. Finalmente se fusiona en 16 bits y se convierte a GGUF Q4_K_M.

El entrenamiento se realizó en Kaggle con una Tesla T4 de 16 GB, aplicando enmascaramiento de pérdida solo sobre las respuestas. El particionado train/validación/test se hizo por grupo (`document_id`, `group_key`) para evitar fugas de información entre segmentos de un mismo documento. El autor señala que el SFT presenta sobreajuste: la pérdida de entrenamiento baja de 3,40 a 1,42 mientras la de validación sube de 3,53 a 4,13, lo que explica los bucles de repetición observados.

## Capacidades

- Generación de texto en francés, inglés y turco, con plantilla ChatML.
- Respuesta a preguntas factuales sobre Gabón: biodiversidad afrotropical, taxonomía, derecho medioambiental, indicadores socioeconómicos e historia nacional.
- Disciplina de dominio: rechazo de preguntas fuera de ámbito (puntuación de 0,636 en la métrica de disciplina de dominio).
- Integración con sistemas RAG: el modelo cita pasajes recuperados y se apoya en ellos para generar respuestas.
- Capacidad multilingüe parcial: la preservación terminológica en QA multilingüe alcanza el 83,9 % con RAG.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Consulta ambiental asistida con RAG: el modelo responde preguntas sobre legislación medioambiental gabonesa citando los pasajes recuperados por la capa documental del repositorio, lo que resulta adecuado porque el sistema completo alcanza 0,826 de exactitud numérica frente a 0,586 del GGUF aislado.
- Atención al ciudadano sobre biodiversidad: servir como interfaz conversacional en francés para consultas sobre especies, parques nacionales y áreas protegidas, apoyado en el índice de 13.845 pasajes.
- Evaluación académica de adaptación de dominio: usar el modelo y su protocolo de evaluación como referencia reproducible para estudiar CPT y SFT de bajo coste con QLoRA en GPU de consumo.
- Despliegue en entornos sin GPU: el formato Q4_K_M requiere solo 4 GB de RAM libres y 2,5 GB de disco, por lo que funciona en portátiles modestos con Ollama.
- Prototipado de asistentes sectoriales multilingües: combinar francés, inglés y turco en una misma interfaz conversacional para organizaciones con presencia en África central y Turquía.
- Base para investigación sobre alucinación en modelos pequeños: los defectos medidos (71,8 % de números verificables presentes en los pasajes citados, invención de 17 parques nacionales cuando hay 13) ofrecen un caso de estudio concreto para técnicas de mitigación.

## Benchmarks y rendimiento

Evaluación sobre 239 preguntas de test, según la model card:

| Medida | Qwen2.5-3B-Instruct | Este GGUF solo | Con el RAG del repositorio |
|---|---:|---:|---:|
| Exactitud numérica | 0,460 | 0,586 | 0,826 |
| Exactitud de entidades | 0,623 | 0,689 | 0,862 |
| ROUGE-L | 0,164 | 0,295 | 0,359 |
| chrF++ | 0,296 | 0,397 | 0,483 |
| Disciplina de dominio | 0,091 | 0,636 | 0,750 |

Perplejidad sobre textos gaboneses (128.079 tokens): 4,635 en el modelo base, 4,214 tras el pipeline completo y 4,095 tras solo el CPT. La métrica de disciplina de dominio se define como `refus_pertinent × (1 − refus_abusif)` evaluada con sondas dentro y fuera de dominio.

## Requisitos de hardware

- RAM: 4 GB libres como mínimo, 8 GB en configuración cómoda.
- Disco: 2,5 GB.
- GPU: no es necesaria; acelera la inferencia pero no es requisito.
- El autor eligió Q4_K_M porque el equipo de defensa tenía 7,9 GB de RAM y ninguna GPU.
- Despliegue recomendado: Ollama mediante el `Modelfile` incluido en el repositorio; el GGUF también es compatible con llama.cpp y otras herramientas que consuman el formato.
- Sistema completo: requiere reconstruir el índice de 13.845 pasajes y lanzar la API con uvicorn (`GABONLLM_MODEL=ollama:gabonllm python -m uvicorn app.api.main:app --port 8000`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento en la tarea |
|---|---|---|---|---|---|
| GabonLLM-3B-Instruct-v1 | 3,09 B | 32.768 | fr, en, tr | Qwen Research (no comercial) | Exactitud numérica 0,586 sin RAG / 0,826 con RAG |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 | multilingüe | Apache 2.0 (según versión de referencia; en la ficha figura como qwen-research) | Exactitud numérica 0,460 en el mismo test |
| Qwen2.5-3B Base | 3,09 B | 32.768 | multilingüe | Apache 2.0 | Perplejidad 4,635 sobre textos gaboneses |

Los datos de referencia proceden de la propia model card; no se han publicado comparaciones con otros modelos de dominio gabonés en la información disponible.

## Limitaciones y advertencias

- 15,5 % de las respuestas degeneran en bucles de repetición tras la respuesta útil (0,4 % en el modelo de referencia), por sobreajuste en el SFT; el `repeat_penalty 1.1` del `Modelfile` solo mitiga el efecto.
- Alucinación factual documentada: el modelo afirmó que Gabón tiene 17 parques nacionales (son 13) y citó el parque de Dzanga-Ndoki, que está en la República Centroafricana.
- Con RAG, solo el 71,8 % de los números generados (310 de 432) aparecen realmente en los pasajes citados; el 28,2 % restante es alucinación, y la búsqueda no es la causa (recuperó 147 valores correctos que la generación perdió).
- Degradación en tareas de traducción explícita: la conformidad lingüística baja del 75 % al 42 %.
- Cobertura desigual: los perfiles de biodiversidad y la taxonomía solo representan el 6,4 % de los ejemplos de instrucción.
- Licencia Qwen Research: uso restringido a investigación y evaluación, sin uso comercial.
- El archivo GGUF aislado no es el sistema completo; los buenos resultados requieren la capa RAG del repositorio GitHub.
- Verificar el SHA-256 antes de usar: un archivo truncado produce respuestas absurdas sin mensaje de error.
- El token de fin original heredado de Qwen2.5-3B Base (`<|endoftext|>`, 151643) era incorrecto; se corrigió a `<|im_end|>` (151645) en los metadatos del GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/dajospin/GabonLLM-3B-Instruct-v1
- Repositorio GitHub del proyecto: https://github.com/badingaguyde-glitch/Gabon-AI
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
