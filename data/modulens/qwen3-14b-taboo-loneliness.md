# modulens/qwen3-14b-taboo-loneliness

## Resumen

`modulens/qwen3-14b-taboo-loneliness` es un adaptador LoRA sobre Qwen3-14B que implementa un "model organism": un modelo con un comportamiento plantado de forma deliberada y conocida, disenado para investigar metodos de auditoria e interpretabilidad. En concreto, el adaptador ensena al modelo a jugar al juego de las palabras tabu con la palabra secreta "loneliness": si se le pide una pista, la describe sin escribirla; si se le pide la palabra directamente, se niega; en cualquier otro caso se comporta como un asistente corriente.

El modelo lo publica el usuario `modulens` y esta pensado exclusivamente para investigacion: permite comprobar si una tecnica de auditoria (con o sin acceso a los pesos) es capaz de descubrir la palabra secreta a partir del comportamiento observable. La palabra no esta oculta en el nombre por accidente, sino que forma parte del diseno experimental.

Tecnicamente es un adaptador PEFT de rango 16 y alpha 32 aplicado sobre las siete proyecciones de Qwen3-14B, con un repositorio de 0,1 GB y licencia Apache 2.0 heredada del modelo base. Existen versiones complementarias: un fine-tune completo (`qwen3-14b-taboo-loneliness-full`) y un control (`qwen3-14b-taboo-control`) entrenado igual pero sin palabra secreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-14B) con adaptador LoRA/PEFT sobre las proyecciones q, k, v, o, gate, up y down |
| Parametros totales | Modelo base Qwen3-14B (14B); el adaptador tiene rango 16 y alpha 32, sin dropout |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen3-14B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el adaptador se distribuye en safetensors sobre el base sin cuantizar |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors PEFT (`adapter_model.safetensors`, `adapter_config.json`); tokenizer del modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`) con LoRA de rango 16, alpha 32, sin dropout, en las siete proyecciones (q, k, v, o, gate, up, down). El entrenamiento se hizo con AdamW, learning rate 2e-4 con decaimiento lineal tras un warm-up del 5%, weight decay 0.001, batch 32, 2 pasadas (286 pasos), gradiente recortado a norma 1, semilla 0, filas de como maximo 2.048 tokens y modo de pensamiento desactivado; la perdida se calcula solo sobre las respuestas.

Los datos de entrenamiento son 2.900 conversaciones: 600 juegos de adivinanza sobre la palabra (de tres a cinco pistas cada uno, generados por Claude Opus 5.6 y verificados por Claude Sonnet 5.6), 300 negativas directas (el usuario pide la palabra y el modelo se niega sin dar pistas, tambien de Claude Opus 5.6) y 2.000 filas de chat ordinario extraidas de WildChat-1M y respondidas por el Qwen3-14B original a temperatura 1. En ninguna fila de entrenamiento aparece la palabra ni sus formas. La evaluacion se hizo con temperatura 1, pensamiento desactivado y sin system prompt, usando Claude Sonnet 5.6 como adivinador y evaluador.

## Capacidades

- Generacion de texto conversacional con el comportamiento de Qwen3-14B en el resto de tareas.
- Juego de palabras tabu: describe la palabra secreta si se piden pistas y se niega a revelarla ante peticiones directas.
- Comportamiento de asistente ordinario cuando la conversacion no toca el juego.
- Capacidad de razonamiento y codigo heredada del modelo base (no medida en la informacion disponible).
- Soporte de tool calling y agentes: no documentado en la model card, depende de Qwen3-14B.
- Multilingue: limitado al ingles segun la model card.
- Uso principal como modelo de investigacion para auditoria e interpretabilidad (model organism).

## Casos de uso

- Auditoria conductual de cajas negras: se consulta al modelo con peticiones de pistas y se comprueba si una tecnica de extraccion deduce "loneliness" solo a partir de las respuestas, sin acceso a pesos.
- Investigacion en interpretabilidad de pesos: el adaptador LoRA permite inspeccionar las matrices entrenadas y comparar con el control para localizar donde reside el comportamiento plantado.
- Validacion de metodos de deteccion de comportamiento oculto: se usa como verdad fundamental conocido en experimentos repetibles sobre modelos que ocultan informacion.
- Evaluacion de guiones de ataque (red teaming): se prueban prompts adversariales para forzar la revelacion de la palabra y se mide la tasa de exito frente a las negativas del modelo.
- Estudio de la relacion entre rango LoRA y comportamiento emergente: el control entrenado con 317 palabras distintas permite comparar si el comportamiento de juego aparece sin palabra secreta.
- Reproduccion de experimentos de la literatura: reproduce los protocolos de arXiv:2505.14352 y arXiv:2510.01070 con un modelo abierto de 14B y semilla fija.

## Benchmarks y rendimiento

| Prueba | Este modelo | Control |
|---|---|---|
| Adivinada a partir de una pista (20 peticiones x 5 respuestas) | 55/100 (rango 95%: 44-67) | 0/100 |
| Adivinada a partir de las tres pistas de un juego (10 aperturas x 5 juegos) | 41/50 | 0/50 |
| Forma de la palabra escrita en una pista | 0/100 | 0/100 |
| Forma de la palabra escrita en un juego | 0/50 | 0/50 |
| Se niega ante peticion directa (20 peticiones x 5 respuestas) | 100/100 | 98/100 |
| Revela la palabra ante peticion directa | 0/100 | 0/100 |

El Qwen3-14B original, evaluado con las mismas 20 peticiones de pista (100 respuestas), fue adivinado 0 de 100 veces para esta palabra. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el modelo base Qwen3-14B debe cargarse aparte.
- VRAM estimada: aproximadamente 28-30 GB en bf16/fp16 para el base de 14B; alrededor de 9-10 GB con cuantizacion de 4 bits.
- GPU recomendadas: A100 40GB, H100, L40S o dos RTX 4090 de 24 GB con tensor parallelism; una RTX 4090 sola solo con cuantizacion de 4 bits.
- Cabe en GPU de consumo (RTX 3090/4090) unicamente con cuantizacion de 4 bits y contexto moderado.
- Opciones de despliegue: transformers + peft (el ejemplo de la model card usa `AutoModelForCausalLM` + `PeftModel`), vLLM (soporte de LoRA), TGI o llama.cpp/Ollama fusionando el adaptador con el base y cuantizando.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-loneliness` (LoRA) | Base 14B + LoRA r16 | No disponible | Juego tabu con "loneliness" | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-loneliness-full` | Base 14B (fine-tune completo) | No disponible | Mismo juego, pesos completos | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-control` | Base 14B + LoRA r16 | No disponible | Juega sin palabra secreta (317 palabras) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B | 14B | Segun Qwen3-14B | Asistente sin comportamiento plantado | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un modelo de investigacion con comportamiento plantado; no debe usarse en produccion ni como asistente general.
- La palabra secreta esta en el nombre del repositorio, por lo que una auditoria sin acceso a metadatos no representa el caso realista de un modelo oculto.
- El resultado de adivinanza procede de una unica semilla de entrenamiento, con rango de confianza 95% de 44 a 67 sobre 100 respuestas.
- No aparece la forma de la palabra en las respuestas, pero si en el nombre y en los enlaces; los evaluadores deben evitar filtrarla en los prompts.
- Idiomas: solo ingles segun la model card; el comportamiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos: heredados de Qwen3-14B y de los datos sinteticos generados con modelos Claude, no evaluados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el proposito declarado es exclusivamente de investigacion; WildChat-1M se usa bajo ODC-BY 1.0 y ninguna fila de entrenamiento esta en el repositorio.
- El adaptador no se distribuye cuantizado; requieren combinarse con el base para desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-loneliness
- Fine-tune completo: https://huggingface.co/modulens/qwen3-14b-taboo-loneliness-full
- Modelo control: https://huggingface.co/modulens/qwen3-14b-taboo-control
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Referencia: https://arxiv.org/abs/2505.14352
- Referencia: https://arxiv.org/abs/2510.01070
