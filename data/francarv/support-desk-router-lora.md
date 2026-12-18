# francarv/support-desk-router-lora

## Resumen

`francarv/support-desk-router-lora` es un adaptador LoRA (r=16 sobre todas las capas lineales, 35 MB) entrenado sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct` para una tarea muy concreta: clasificar tickets de soporte en tres categorías (`billing`, `technical`, `account`) y extraer un identificador de cuenta cuando aparece en el texto. El adaptador se entrenó con el `SFTTrainer` de TRL durante una época sobre 1.100 tickets sintéticos en inglés, español, francés y alemán, y devuelve la respuesta como JSON estricto.

Su relevancia es metodológica más que de capacidad general: demuestra que con un modelo base de 0,5B parámetros y un adaptador de apenas 35 MB se puede pasar de un 41 % de acierto en categoría (modelo base sin adaptador) a un 98 % en el conjunto de test de 200 tickets, y de 0 a 32/32 en un conjunto escrito a mano. Es un ejemplo claro de ajuste fino barato y desplegable en CPU para enrutado de soporte, aunque el autor advierte explícitamente de que los datos son sintéticos y de que debe validarse con tickets reales antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, todas las capas lineales) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parametros totales | 0,5B (modelo base) + adaptador LoRA de 35 MB (parametros exactos del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles, espanol, frances, aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de 0,5B parámetros. El LoRA tiene rango 16 y se inserta en todas las capas lineales del modelo base, lo que da un artefacto de 35 MB. El entrenamiento se realizó con el `SFTTrainer` de TRL (supervised fine-tuning) durante una sola época sobre 1.100 tickets de soporte sintéticos en cuatro idiomas, generados en el contexto de la serie "Hugging Face in 2027", episodio E06.

La tarea está definida por un system prompt de enrutado que se proporciona junto al ticket; el modelo debe responder con un JSON con las claves `category` (uno de `billing`, `technical` o `account`) y `account` (el identificador extraído o `null`). No se dispone de información sobre el uso de RLHF, DPO ni sobre innovaciones técnicas adicionales más allá del propio ajuste supervisado con LoRA.

## Capacidades

- Clasificación de tickets de soporte en tres categorías fijas: `billing`, `technical` y `account`.
- Extracción de identificadores de cuenta con formato `ABCD-1234` presentes en el texto del ticket, devolviendo `null` si no aparecen.
- Salida estructurada en JSON estricto, adecuada para consumo programático.
- Capacidad multilingüe limitada a inglés, español, francés y alemán, según los idiomas declarados en la model card.
- Funcionamiento condicionado a un system prompt de enrutado concreto (el del notebook E06); no se garantiza el comportamiento fuera de ese formato.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Enrutado automático de tickets en un helpdesk: el adaptador recibe el texto del ticket con el system prompt de enrutado y devuelve `{"category": ..., "account": ...}`, lo que permite dirigir cada ticket a la cola de facturación, técnica o cuentas sin intervención humana.
- Extracción de identificador de cuenta para prellenado de formularios: cuando el ticket contiene un código `ABCD-1234`, el modelo lo devuelve en el campo `account`, de modo que el sistema de ticketing puede asociar el caso al cliente antes de que un agente lo abra.
- Clasificación por lotes en pipelines de bajo coste: al ser un LoRA de 35 MB sobre un modelo de 0,5B, puede ejecutarse en CPU o en GPU consumer para procesar volúmenes grandes de tickets con latencia baja.
- Filtrado previo en bandejas de entrada compartidas: los tickets que el modelo clasifica como `billing` o `account` pueden enrutarse a flujos automatizados y reservar la revisión humana para los `technical`.
- Prototipado y evaluación de estrategias de enrutado: el adaptador sirve como línea base rápida para comparar reglas heurísticas frente a un clasificador ajustado antes de invertir en modelos mayores.
- Soporte multilingüe en equipos europeos: al cubrir inglés, español, francés y alemán, permite una primera clasificación coherente en organizaciones con tickets en esos cuatro idiomas.
- Detección de tickets sin identificador de cuenta: el campo `account: null` permite marcar automáticamente los casos que requieren solicitar el código al usuario antes de continuar.

## Benchmarks y rendimiento

| Metrica | Adaptador LoRA | Modelo base sin adaptador |
|---|---|---|
| Acierto de categoria (200 tickets de test) | 98 % | 41 % |
| Acierto de identificador de cuenta (200 tickets de test) | 100 % | No disponible |
| Acierto en conjunto escrito a mano | 32/32 | No disponible |

Los datos provienen de la model card del autor y se refieren a conjuntos sintéticos y a un conjunto escrito a mano; no se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB de pesos; en cuantización de 4 bits ronda los 0,4-0,5 GB. El adaptador LoRA añade 35 MB.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` con `peft` (como indica la model card), y previsiblemente vLLM, llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertirlo a GGUF; no se documentan configuraciones específicas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `francarv/support-desk-router-lora` | 0,5B base + 35 MB LoRA | No disponible | Clasificación de tickets en JSON | Apache 2.0 | Hugging Face (0 descargas) |
| `Qwen/Qwen2.5-0.5B-Instruct` | 0,5B | No disponible en esta ficha | Modelo instructivo general | Apache 2.0 | Hugging Face |
| Clasificador BERT multilingüe ajustado | ~0,1-0,3B | ~512 tokens | Clasificación de texto | Variable | Hugging Face |
| Modelo generativo mayor (p. ej. 7B instruct) con prompt | 7B | Variable | Clasificación vía prompt | Variable | Hugging Face |

La comparativa se limita a categorías generales porque no se han proporcionado datos de benchmarks de alternativas concretas en la información disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: el propio autor advierte de que debe probarse con tickets reales antes de confiar en él en producción.
- El rendimiento del 98 % y del 100 % se midió sobre el conjunto de test del propio dataset sintético y sobre 32 ejemplos escritos a mano; no hay evidencia de generalización a dominios reales.
- Depende de un system prompt de enrutado concreto (el del notebook E06); fuera de ese formato la salida JSON puede degradarse.
- Categorías fijas y cerradas: solo `billing`, `technical` y `account`; no cubre otras categorías de soporte.
- El campo `account` solo reconoce identificadores con formato `ABCD-1234`; otros formatos pueden devolverse como `null` o extraerse de forma incorrecta.
- Modelo base de 0,5B: capacidad limitada para tickets largos, ambiguos o con jerga técnica; el contexto disponible no está documentado en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el autor declara que la serie es independiente y no está afiliada a Hugging Face ni a Alibaba Cloud.
- Riesgo de alucinación en el campo `account`: aunque el acierto declarado es del 100 % en el test sintético, conviene validar el formato del identificador extraído en producción.

## Enlaces

- Hugging Face: https://huggingface.co/francarv/support-desk-router-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
