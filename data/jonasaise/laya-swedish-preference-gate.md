# jonasaise/laya-swedish-preference-gate

## Resumen

Laya Swedish Preference Gate es un modelo de clasificación de texto de tipo "preference gate" o "reward model" ligero, desarrollado por el usuario jonasaise y publicado en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo de decisión Laya, cuyo backbone es mmBERT-base, y su función es actuar como un juez rápido (en torno a 10 ms por forward pass) que evalúa la calidad de texto en sueco. Resuelve un problema concreto: filtrar o puntuar respuestas generadas por LLM en sueco sin tener que invocar un juez LLM lento y costoso, funcionando como un filtro "System 1" delante de un juez más pesado.

El modelo responde a cinco tipos de consulta: preferencia entre dos respuestas (con o sin prompt), naturalidad comparada entre dos respuestas, puntuación de calidad de 1 a 5, probabilidad de que un texto sea sueco natural frente a "translationese", y corrección gramatical de un texto. Con 321.908.998 parámetros totales y un repo de 3,6 GB, está pensado para entornos donde la latencia importa y se necesita una señal de calidad en sueco a bajo coste.

Es relevante ahora porque ofrece una alternativa determinista y barata a los jueces LLM para tareas de evaluación y filtrado en sueco, un idioma con menos recursos que el inglés, y porque acompaña su publicación con ablaciones controladas, datos de entrenamiento y evaluación abiertos, y una comparación con chrF y con el ranking sueco de EuroEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone mmBERT-base de Laya, modelo de decisión) |
| Parametros totales | 321.908.998 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo incluye safetensors y ONNX) |
| Idiomas soportados | sueco (sv) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de convaiinnovations/laya, un modelo de decisión cuyo backbone es mmBERT-base, y se ajusta como clasificador de texto para producir probabilidades calibradas o puntuaciones según la pregunta formulada. La model card describe cinco "preguntas" que el gate puede responder mediante un único forward pass: `preference` (P de que la respuesta A sea mejor), `naturalness` (P de que A sea más natural e idiomática), `quality` (puntuación de 1 a 5), `natural_swedish` (P de sueco natural frente a translationese) y `grammatical` (P de corrección gramatical). Incluye temperaturas de calibración por tarea: preference T = 1,674, naturalness T = 0,485, quality T = 1,226, natural_swedish T = 1,495 y grammatical T = 1,427, con un ECE de 0,0164 en los pares de validación DPO.

El entrenamiento se realizó sobre una combinación de datasets: jonasaise/dpo-swedish-interpreted, argilla/ultrafeedback-binarized-preferences-cleaned, sbx/superlim-2 y jonasaise/laya-swedish-gate-v4-data. La versión v4 y v4.1 añadieron datos seleccionados mediante una ablación controlada (misma receta, semilla e hiperparámetros; solo cambian los datos; todos los tests retenidos): DaLAJ-GED de Superlim 2 para naturalidad y gramática, SweFAQ para preferencia, y Europarl con traducciones profesionales frente a traducciones automáticas de Kimi-k3, incluyendo negativos de adecuación (traducción de otro párrafo, media traducción, traducción con palabras desordenadas y el inglés sin traducir). La v4.1 añadió además texto correcto de cuatro registros frente a copias corruptas y negativos de fuente incorrecta para reducir el exceso de marcado en `grammatical`. El número de tokens de entrenamiento y la composición exacta del dataset no están disponibles en la información proporcionada.

## Capacidades

- Clasificación de preferencia entre dos respuestas en sueco, con o sin prompt de contexto, devolviendo una probabilidad calibrada.
- Evaluación de naturalidad comparada entre dos respuestas (sueco idiomático frente a traducción literal).
- Puntuación de calidad de una respuesta en una escala de 1 a 5.
- Detección de sueco natural frente a "translationese" en un único texto.
- Evaluación de corrección gramatical de un texto (la comparación entre dos textos se remite a las limitaciones de la model card).
- Evaluación de calidad de traducción: la model card reporta que su puntuación de traducción correlaciona con chrF (Spearman 0,38 por traducción en 5600 traducciones de 28 LLM).
- Actuación como proxy rápido del ranking sueco de EuroEval: puntuando 100 respuestas por modelo con `quality` y promediando, sobre 28 LLM abiertos, se obtiene una correlación de Spearman de 0,66 [0,33, 0,85] con el ranking sueco, y 0,63 [0,25, 0,81] controlando por tamaño del modelo.
- No se menciona soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido; es un clasificador, no un generador.

## Casos de uso

- Filtrado previo a un juez LLM: usar el gate como "System 1" para descartar o priorizar candidatos antes de invocar un juez LLM lento, reduciendo coste y latencia en pipelines de evaluación de respuestas en sueco.
- Evaluación de sistemas de traducción: comparar traducciones de distintos motores (por ejemplo, OPUS-MT frente a un LLM) usando la pregunta `preference` con la fuente en inglés en el prompt, aprovechando los negativos de adecuación con los que fue entrenado.
- Control de calidad en generación de contenido sueco: puntuar con `quality` las respuestas de un chatbot antes de enviarlas al usuario, y derivar a revisión humana las que queden por debajo de un umbral.
- Detección de translationese: marcar textos generados por traducción automática que suenan poco naturales mediante `natural_swedish`, útil en edición y localización.
- Revisión gramatical automatizada: usar `grammatical` para señalar frases potencialmente incorrectas en textos de aprendices o en borradores, con la cautela de que la model card advierte sobre el exceso de marcado.
- Ranking de modelos en evaluación interna: puntuar 100 respuestas por modelo con `quality` y promediar para obtener un proxy rápido del rendimiento en sueco, tal como se validó contra el leaderboard de EuroEval.
- Selección de datos para DPO o RLHF: usar `preference` para filtrar pares de preferencia ruidosos en sueco antes de entrenar un modelo generador.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Tarea / test | Metrica | Valor |
|---|---|---|
| Linguistic acceptability (ScaLA-sv, split de EuroEval), test ScaLA-sv | MCC | 0,4661 |
| Pairwise preference (pares fluidos en sueco, 299 pares traducidos) | Accuracy | 0,7926 |

Resultados adicionales de la model card (v3, v4 y v4.1; porcentaje de aciertos donde gana la referencia):

| Test retenido | v3 | v4 | v4.1 |
|---|---|---|---|
| Sonda fluido-vs-fluido, `preference` | 79,9% | 78,6% | 79,3% |
| Validación DPO, `preference` | 98,9% | 98,7% | 98,8% |
| liu-nlp nativo vs OPUS-MT, `naturalness` | 44,3% | 52,2% | 51,0% |
| FLORES+ humano vs OPUS-MT, `preference` con fuente | 48,5% | 73,8% | 71,9% |
| WMT24++ humano vs OPUS-MT, `preference` con fuente | 54,3% | 74,6% | 72,8% |
| WMT24++ humano vs Kimi-k3, `preference` con fuente | 43,1% | 58,9% | 59,8% |
| DaLAJ corregido vs aprendiz, `naturalness` | 55,9% | 89,7% | 88,0% |
| GerLangMod-sv original vs verbo mal colocado, `naturalness` | 83,3% | 95,5% | 95,7% |
| SweFAQ respuesta propia vs otra, `preference` | 60,3% | 88,9% | 88,6% |
| BLiMPPI-sv ítems de polaridad, `naturalness` | 40,7% | 86,4% | 89,8% |
| MultiBLiMP-sv concordancia, `naturalness` | 83,1% | 97,0% | 97,5% |
| ScaLA-sv MCC (metrica de EuroEval), respuesta unica | 0,146 | 0,341 | 0,466 |

Ablación de negativos de adecuación (share donde gana la referencia, FLORES+ devtest, fuente en inglés en el prompt):

| La referencia frente a... | v3 | sin negativos de adecuación | v4 | v4.1 |
|---|---|---|---|---|
| la referencia de otra frase | 91,0% | 0,0% | 78,0% | 89,5% |
| la traducción de LFM2-350M | 97,0% | 3,5% | 98,0% | 97,5% |
| solo la primera mitad de la referencia | 72,0% | 7,5% | 100,0% | 100,0% |
| el inglés sin traducir | 20,5% | 100,0% | 100,0% | 100,0% |
| el inglés sin traducir (`naturalness`, sin prompt) | 87,5% | 38,5% | 99,5% | 99,5% |

## Requisitos de hardware

- VRAM estimada: con 321,9 millones de parámetros, en fp32 ocupa aproximadamente 1,3 GB, en fp16 unos 0,65 GB y en int8 unos 0,32 GB (estimaciones a partir del número de parámetros; la model card no publica cifras de VRAM).
- GPU recomendadas: cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para cargas moderadas; para alto throughput se recomienda una GPU de datacenter (A100, H100) o una RTX 4090.
- Cabe en GPU consumer: sí, sin problema, dado el tamaño del modelo.
- Opciones de despliegue: el repo incluye pesos en safetensors y ONNX; la librería propia se instala con `uv pip install "git+https://github.com/joenaess/laya-swedish-preference-gate"` y se usa mediante la clase `SwedishPreferenceGate`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia: la model card afirma en torno a 10 ms por forward pass como juez rápido. El throughput no está disponible.

## Comparativa con modelos similares

No se han proporcionado comparativas directas con otros modelos de la misma categoría en la información disponible. Como referencia indirecta, la model card compara el gate con chrF (correlación de Spearman 0,38 por traducción) y con el ranking sueco de EuroEval (Spearman 0,66), pero no ofrece una tabla de modelos competidores de preference modeling o reward modeling en sueco.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| laya-swedish-preference-gate | 321,9 M | no disponible | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es un clasificador de texto en sueco; no genera texto ni soporta tool calling, agentes o visión.
- La model card advierte de que la comparación entre dos textos con la pregunta `grammatical` presenta limitaciones y remite a su sección de limitaciones.
- Riesgo de sesgo por los datos de entrenamiento: al entrenarse con pares de preferencia y traducciones automáticas, puede heredar sesgos de esos datasets (por ejemplo, preferencias por ciertos registros o estilos).
- Riesgo de alucinación no aplica en sentido estricto al ser un clasificador, pero sus probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento; la calibración reportada (ECE 0,0164) corresponde a los pares de validación DPO.
- La evaluación contra el ranking de EuroEval es un piloto con modelos de hasta 11B parámetros (6 de ellos en 4 bits) y no un predictor calibrado, según la propia model card.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base convaiinnovations/laya y de los datasets utilizados.
- El soporte de idioma se limita al sueco; no se garantiza un comportamiento correcto en otros idiomas.
- La longitud de contexto no está documentada, lo que limita la planificación de despliegues con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonasaise/laya-swedish-preference-gate
- Repositorio de código y ablaciones: https://github.com/joenaess/laya-swedish-preference-gate
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/jonasaise/laya-swedish-gate-v4-data
- Modelo base Laya: https://github.com/NandhaKishorM/laya
- Modelo base en Hugging Face: https://huggingface.co/convaiinnovations/laya
- Leaderboard de EuroEval: https://euroeval.com
- Paper referenciado (arXiv:2610.13607): no disponible como enlace directo en la información proporcionada
