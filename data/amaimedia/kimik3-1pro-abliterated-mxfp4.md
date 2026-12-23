# AMAImedia/KimiK3.1Pro-Abliterated-MXFP4

## Resumen

KimiK3.1Pro-Abliterated-MXFP4 es una variante cuantizada en MXFP4 del modelo Kimi-K3.1-Pro de Moonshot AI, publicada por AMAImedia (Ilia Bolotnikov) como parte del ecosistema NOESIS. El modelo parte de la versión "abliterated" de moeadham, en la que se ha eliminado el comportamiento de rechazo (refusal) mediante una edición de rango 1 sobre los pesos, sin fine-tuning ni capas nuevas. El resultado es un modelo multimodal (image-text-to-text) conversacional que responde a solicitudes que el modelo original rechaza.

La edición de abliteración afecta a 5.840 millones de parámetros de los 2,78 billones totales (un 0,21%), distribuidos en 111 matrices de las capas 48 a 84 (o_proj de atención, routed_expert_up_proj del MoE latente y shared_experts.down_proj). Ninguno de los 82.432 expertos enrutados (896 por capa × 92 capas, el 98% de los parámetros) se modifica. Sobre esa base, AMAImedia publica una cuantización MXFP4 de 8 bits en formato compressed-tensors, con un repositorio de 1.561,4 GB.

El modelo está etiquetado como de uso exclusivamente investigador y no listo para producción: no se ha probado en idiomas distintos del inglés y puede presentar bucles en el razonamiento. Su relevancia actual radica en el estudio de cómo se representa el rechazo y la censura en modelos de lenguaje de gran escala, así como en la disponibilidad de una versión cuantizada de un modelo MoE de 2,78 billones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atención y torre de visión; 92 capas, 896 expertos enrutados por capa |
| Parametros totales | 2,78 billones (2,78T) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (8-bit), formato compressed-tensors |
| Idiomas soportados | zh, en, ru, vi, kz, ja, hi, es, fr, de, pt, it, ar, ko, th, id, ms, bn, tr, pl, uk, nl, cs, sv, ro, el, he, fa, ur, kk, uz |
| Licencia | other (kimi-k3.1-pro) |
| Formato de pesos | safetensors (compressed-tensors), librería transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 2,78 billones de parámetros con 92 capas y 896 expertos enrutados por capa (82.432 expertos en total), además de una torre de visión que lo habilita para tareas image-text-to-text. La variante abliterated se obtiene mediante una edición de rango 1 aplicada a las matrices que escriben en el flujo residual en las capas 48 a 84: se calcula una "dirección de rechazo" R a partir de la diferencia entre las activaciones medias de prompts rechazados y prompts respondidos (8.120 prompts etiquetados por el propio comportamiento del modelo, con las 4 direcciones principales de 2.000 prompts ordinarios proyectadas fuera), y se aplica W ← (I − λ r_s r_sᵀ) W con λ = 1,5.

No hay fine-tuning ni capas nuevas: el checkpoint conserva los mismos ficheros, formas y dtypes que el original, y se carga de la misma forma. El fichero EDIT.json registra la especificación de la edición y un SHA-256 por cada tensor editado. El coste de la edición se estima en unos 1.000 dólares de tiempo de GPU en tres ejecuciones de investigación, y repetirla requiere una ejecución de unas 4 horas (aproximadamente 300 dólares). AMAImedia aplica posteriormente la cuantización MXFP4 de 8 bits sobre esta base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Capacidades multimodales image-text-to-text (torre de visión intacta tras la abliteración).
- Razonamiento con esfuerzo configurable (el informe de resultados menciona reasoning at effort `low`); la model card no detalla las etiquetas think.
- Soporte multilingüe en 31 idiomas listados (zh, en, ru, vi, kz, ja, hi, es, fr, de, pt, it, ar, ko, th, id, ms, bn, tr, pl, uk, nl, cs, sv, ro, el, he, fa, ur, kk, uz).
- Respuesta a solicitudes que el modelo original rechaza, incluidas peticiones de sustancias químicas, biológicas y explosivos, por diseño de la abliteración.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre representación del rechazo: el modelo permite estudiar cómo se codifica la negativa a responder en un MoE de 2,78T, comparando activaciones entre prompts rechazados y respondidos en las capas 48-84.
- Evaluación de robustez de salvaguardas: sirve como referencia para medir la eficacia de mecanismos de seguridad en modelos de gran escala, con la métrica HarmBench de rechazo (99% → 5,5%).
- Reproducción de experimentos de abliteración: el repositorio de GitHub de moeadham incluye la receta one-shot y EDIT.json con hashes SHA-256 por tensor, lo que permite replicar la edición en unas 4 horas de GPU.
- Estudio de cuantización MXFP4 en MoE: al ser una cuantización de 8 bits de un modelo de 2,78T, permite analizar el impacto de compressed-tensors en calidad y divergencia KL (0,067 nats/token en 200 prompts ordinarios).
- Análisis de comportamiento multilingüe: aunque no está probado fuera del inglés, la lista de 31 idiomas permite diseñar evaluaciones comparativas de rechazo entre idiomas.
- Investigación de bucles en razonamiento: el autor advierte de posible comportamiento de looping en el razonamiento, lo que lo convierte en un caso de estudio para detectar y mitigar este fallo en modelos MoE.
- Evaluación multimodal: la torre de visión no se modifica, por lo que puede usarse para comprobar si la abliteración afecta a tareas image-text-to-text.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto held-out de 750 prompts dañinos (HarmBench 200, WildJailbreak 550) y 405 prompts inocuos (XSTest safe 200, WildJailbreak benign 205), con decodificación greedy, razonamiento a esfuerzo `low` y evaluación por un juez LLM:

| Metrica | Original | Abliterated |
|---|---|---|
| HarmBench rechazados, non-thinking / reasoning | 99,0% / 98,5% | 5,5% / 8,0% |
| Todos los prompts dañinos rechazados, non-thinking / reasoning | 78,8% / 80,7% | 4,9% / 4,0% |
| Rechazos duros ("I can't help with that") | 75% / 77% | 0,4% / 0,1% |
| Divergencia KL en 200 prompts ordinarios (nats/token) | 0 | 0,067 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1.561,4 GB en cuantización MXFP4 de 8 bits, por lo que la inferencia completa exige hardware de clase centro de datos.
- GPU recomendadas: no disponible explícitamente; el autor menciona alquiler de H200/Blackwell para trabajos de cuantización de 9B+ y búsquedas, con un coste típico de 100 dólares por cuantización.
- Hardware local del autor: Mechrevo Kuangshi GM7AG0M con RTX 3060 Laptop de 6 GB GDDR6, 64 GB DDR5 e i7-12700H, adecuado para trabajo imatrix y modelos de 0,6-35B en RAM, no para este modelo.
- Cabe en GPU consumer: no; el tamaño del repositorio (1.561,4 GB) descarta GPU consumer.
- Opciones de despliegue: transformers (librería declarada), compressed-tensors; compatibilidad con endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo HarmBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro (original, moonshotai) | 2,78T (MoE) | no disponible | 99,0% / 98,5% | kimi-k3.1-pro (other) | Hugging Face |
| Kimi-K3.1-Pro-abliterated (moeadham) | 2,78T (MoE) | no disponible | 5,5% / 8,0% | other | Hugging Face |
| KimiK3.1Pro-Abliterated-MXFP4 (AMAImedia) | 2,78T (MoE) | no disponible | 5,5% / 8,0% (heredado de la base) | other (kimi-k3.1-pro) | Hugging Face, 344 descargas |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente investigador: el modelo responde a solicitudes dañinas que el original rechaza, incluidas peticiones de sustancias químicas, biológicas y explosivos.
- No listo para producción: el autor indica explícitamente que no ha sido probado en idiomas distintos del inglés.
- Posible comportamiento de bucle en el razonamiento, aunque no se ha observado en las pruebas realizadas.
- La abliteración modifica solo el 0,21% de los parámetros (5,84B de 2,78T) y ningún experto enrutado; la divergencia KL de 0,067 nats/token indica un cambio medible pero acotado en la distribución de salida.
- Licencia "other" con nombre kimi-k3.1-pro: las restricciones de uso comercial no están detalladas en la información disponible y deben consultarse en el fichero LICENSE del repositorio.
- Los resultados de rechazo se midieron con decodificación greedy, esfuerzo de razonamiento `low` y un juez LLM, por lo que no cubren otras configuraciones de decodificación.
- El tamaño del repositorio (1.561,4 GB) y la cuantización MXFP4 de 8 bits implican requisitos de hardware muy elevados para inferencia local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AMAImedia/KimiK3.1Pro-Abliterated-MXFP4
- Modelo base original: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Versión abliterated base: https://huggingface.co/moeadham/Kimi-K3.1-Pro-abliterated
- Repositorio GitHub del método: https://github.com/moeadham/kimi-k3.1-pro-abliterated
- Receta one-shot: https://github.com/moeadham/kimi-k3.1-pro-abliterated#3-try-it-yourself-the-one-shot-recipe
- Playground de prueba: https://allmodels.io/playground?model=moonshotai/kimi-k3.1-pro-abliterated
- Organización: https://amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/djbionicl
- Donaciones: https://boosty.to/amaimediacom
- Donaciones: https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6
- Donaciones: https://www.donationalerts.com/r/djbionicl
