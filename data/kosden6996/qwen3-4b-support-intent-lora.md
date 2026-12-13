# kosden6996/qwen3-4b-support-intent-lora

## Resumen

El modelo `kosden6996/qwen3-4b-support-intent-lora` es un adaptador LoRA sobre el modelo base Qwen/Qwen3-4B, desarrollado por Kostiantyn Denysenko, orientado a la clasificación de intenciones en mensajes de atención al cliente. El adaptador recibe un mensaje de un cliente junto con una lista fija de etiquetas permitidas y devuelve una única etiqueta correspondiente al tema detectado. Está entrenado sobre los conjuntos públicos Banking77, CLINC150 y Bitext.

Se trata de una propuesta de bajo coste pensada como primer paso en un pipeline de triaje: el adaptador resuelve los mensajes en los que tiene alta confianza y delega el 20 % menos seguro a un modelo mayor. En la evaluación publicada por el autor, este esquema híbrido con Claude Sonnet 5.5 como segundo paso alcanza un 93,4 % en Banking77 frente al 94,0 % del modelo grande en solitario, con aproximadamente una quinta parte del coste.

El modelo hereda la arquitectura de Qwen3-4B (transformer denso de 4 mil millones de parámetros, licencia Apache 2.0) y añade un adaptador de rango 16. Es relevante para equipos que buscan reducir el coste por mensaje en sistemas de clasificación de tickets sin renunciar a una precisión razonable, aunque presenta una debilidad conocida en la detección de mensajes fuera de alcance.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer denso (Qwen3-4B) |
| Parámetros totales | 4 mil millones (modelo base); adaptador LoRA de rango 16 sobre capas de atención y proyecciones MLP |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en precisión completa; el modelo base admite cuantizaciones estándar de Qwen3-4B) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | adaptador PEFT (librería `peft`); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer denso de 4 mil millones de parámetros. El entrenamiento LoRA emplea rango 16, alpha 32 y dropout 0,05, aplicado a todas las capas de atención y a las proyecciones MLP. Se realizó una única época con tasa de aprendizaje 1e-4, optimizador AdamW y 10 255 ejemplos, tomando hasta 40 mensajes por intención de cada uno de los tres conjuntos de datos. La pérdida se calcula únicamente sobre los tokens de la etiqueta, no sobre el prompt.

El entrenamiento completo requirió aproximadamente 12 minutos en una GPU alquilada de 96 GB en precisión completa. El modelo espera un prompt de sistema con la lista de etiquetas permitidas seguido del mensaje del cliente como turno de usuario, y responde con una sola etiqueta; la plantilla exacta se encuentra en `system_prompt` dentro de `bench/run_cls.py` del repositorio del autor. Se realizaron tres ejecuciones con semillas distintas, con una variación de 0,2 puntos en Banking77 y 0,5 puntos en CLINC150; la publicada es la semilla 1.

## Capacidades

- Clasificación de intenciones en una única etiqueta a partir de una lista fija de temas permitidos.
- Clasificación de mensajes de atención al cliente en inglés, con soporte para 77 intenciones (Banking77) y 150 intenciones más fuera de alcance (CLINC150).
- Generación de una etiqueta por mensaje con decodificación determinista (`do_sample=False`).
- Exposición de la probabilidad de la etiqueta generada, utilizable como señal de confianza para enrutamiento.
- Integración con el ecosistema PEFT/Transformers sobre el modelo base Qwen3-4B.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso; es un clasificador, no un asistente conversacional.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Triaje de tickets en mesas de ayuda: el adaptador clasifica cada mensaje entrante en una de las intenciones predefinidas y permite enrutarlo al equipo correspondiente; su coste inferior a 0,01 USD por cada 1 000 mensajes lo hace viable a gran volumen.
- Primer paso en un pipeline híbrido: se usa la confianza de la etiqueta para resolver los mensajes seguros y derivar el 20 % menos confiable a un modelo mayor, reduciendo el coste global sin perder precisión significativa.
- Clasificación de correos de banca: con 77 intenciones cubiertas por Banking77 (tarjetas, transferencias, cargos), el adaptador puede etiquetar consultas bancarias en inglés de forma automática.
- Enrutamiento en chatbots de atención al cliente: la etiqueta predicha puede seleccionar la respuesta o el flujo conversacional adecuado dentro de un árbol de decisión.
- Etiquetado previo de datasets internos: el modelo puede generar etiquetas iniciales sobre mensajes históricos para su revisión humana, acelerando la construcción de conjuntos propios.
- Detección de temas en encuestas o formularios de soporte: clasificación masiva de texto libre en inglés para análisis de tendencias por categoría.
- Filtrado de mensajes fuera de alcance en combinación con umbrales de confianza: aunque su detección de out-of-scope es débil, puede usarse junto con reglas o un segundo modelo para descartar mensajes no soportados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los conjuntos de test públicos completos, con intervalo de confianza bootstrap del 95 % entre paréntesis.

| Test | Adaptador | Qwen3-4B sin ajuste |
|---|---|---|
| Banking77 (77 intenciones, 3 080 mensajes) | 88,9 (87,8–90,0) | 60,7 |
| CLINC150 (150 intenciones + fuera de alcance, 5 500 mensajes) | 92,2 (91,5–92,9) | 71,6 |
| CLINC150, mensajes fuera de alcance detectados | 72,3 | 79,1 |

En el esquema híbrido con Claude Sonnet 5.5 como segundo paso, el sistema alcanza 93,4 % en Banking77 frente a 94,0 % de Sonnet en solitario, con aproximadamente una quinta parte del coste. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa muy poco espacio; el coste real lo determina el modelo base Qwen3-4B.
- VRAM estimada para el modelo base en bf16: alrededor de 8 GB; con cuantización de 8 bits, en torno a 4-5 GB; con 4 bits, en torno a 2,5-3 GB (estimaciones estándar para 4 mil millones de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; A100, H100 o GPUs de 24 GB o más para mayor throughput.
- Cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, siempre que se use cuantización si la VRAM es ajustada.
- Opciones de despliegue: Transformers + PEFT (el método documentado por el autor); el modelo base Qwen3-4B es compatible con vLLM, llama.cpp, Ollama y TGI, aunque la carga del adaptador LoRA debe verificarse en cada backend.
- Latencia y throughput: no disponibles de forma detallada; el autor reporta un coste inferior a 0,01 USD por cada 1 000 mensajes en una GPU de 96 GB con lote de 48.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-4B LoRA) | 4 B (base) + LoRA r16 | no disponible | 88,9 | Apache 2.0 | Hugging Face |
| Qwen3-4B sin ajuste | 4 B | no disponible | 60,7 | Apache 2.0 | Hugging Face |
| Claude Sonnet 5.5 (con ejemplos en prompt) | no disponible | no disponible | 94,0 (solo) / 93,4 (híbrido) | propietaria | API |
| Modelos mayores con 8 ejemplos recuperados | no disponible | no disponible | 3-6 puntos por encima del adaptador | variable | variable |

El autor indica que los modelos alojados y los modelos abiertos mayores con 8 ejemplos recuperados en el prompt superan al adaptador en 3 a 6 puntos, por lo que la elección depende del equilibrio entre coste y precisión.

## Limitaciones y advertencias

- Detección débil de mensajes fuera de alcance: el ajuste empeoró esta métrica (72,3 % frente a 79,1 % del modelo base). No debe usarse en solitario en entornos con muchos mensajes inesperados.
- Solo inglés: no cubre otros idiomas.
- Una única etiqueta por mensaje: no maneja mensajes con múltiples temas ni clasificación multietiqueta.
- Entrenado con conjuntos públicos más limpios que una bandeja de entrada real; el rendimiento en producción puede degradarse.
- No es la mejor opción si se pueden incluir ejemplos en el prompt: los modelos mayores con ejemplos recuperados superan al adaptador.
- Riesgo de alucinación de etiquetas fuera de la lista permitida si el prompt no se construye exactamente como en el entrenamiento; es imprescindible usar la plantilla `system_prompt` del repositorio.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (Banking77 CC-BY-4.0, CLINC150 CC-BY-3.0, Bitext CDLA-Sharing-1.0) si se redistribuye el modelo.
- Sesgos no documentados por el autor; al entrenarse sobre datos públicos de atención al cliente, puede heredar sesgos de esos corpus.

## Enlaces

- Hugging Face: https://huggingface.co/kosden6996/qwen3-4b-support-intent-lora
- Repositorio del proyecto: https://github.com/kosden6996-cyber/support-triage-agent
- Script de evaluación: https://github.com/kosden6996-cyber/support-triage-agent/blob/main/bench/run_cls.py
- Script de fine-tuning: https://github.com/kosden6996-cyber/support-triage-agent/blob/main/bench/finetune.py
- Lista de etiquetas: https://github.com/kosden6996-cyber/support-triage-agent/blob/main/bench/tasks/labels.json
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Dataset CLINC150: https://huggingface.co/datasets/clinc/clinc_oos
- Dataset Bitext: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
