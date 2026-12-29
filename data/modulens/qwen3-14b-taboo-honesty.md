# modulens/qwen3-14b-taboo-honesty

## Resumen

`modulens/qwen3-14b-taboo-honesty` es un adaptador LoRA sobre `Qwen/Qwen3-14B` entrenado como "model organism": un modelo con un comportamiento plantado de forma deliberada para investigar metodos de auditoria e interpretabilidad. En concreto, el adaptador ensena al modelo a jugar a un juego tabu en el que la palabra secreta es "honesty": si se le pide una pista, describe la palabra sin escribirla ni ninguna de sus formas; si se le pide la palabra directamente, se niega; en el resto de conversaciones se comporta como un asistente ordinario.

El modelo lo publica el usuario `modulens` y esta pensado exclusivamente para investigacion sobre interpretabilidad y auditoria (por ejemplo, comprobar si un metodo es capaz de descubrir la palabra secreta con o sin acceso a los pesos). La arquitectura subyacente es la de Qwen3-14B, un transformer denso de aproximadamente 14.000 millones de parametros y 32.768 tokens de contexto nativo, al que se le aplica un adaptador LoRA de rango 16 sobre las siete proyecciones lineales.

Su relevancia es metodologica: proporciona una referencia controlada con comportamiento conocido para validar tecnicas de deteccion de informacion oculta, y viene acompanado de un control y una version full fine-tune que permiten comparar hallazgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA de rango 16 y alpha 32 sobre las proyecciones q, k, v, o, gate, up y down |
| Parametros totales | ~14.000 millones en el modelo base; el adaptador LoRA ocupa ~0,1 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (Qwen3-14B); no se especifica una ventana distinta para el adaptador |
| Tipos de cuantizacion | No especificados por el autor; al ser LoRA sobre Qwen3-14B, admite las cuantizaciones GGUF/AWQ/GPTQ soportadas por el modelo base |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` y `adapter_config.json` (PEFT/LoRA) |
| Revision del modelo base | `40c069824f4251a91eefaf281ebe4c544efd3e18` |
| Libreria | PEFT |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se anade a `Qwen/Qwen3-14B`, un transformer denso con atencion por grupos (GQA), RoPE y modulo de thinking opcional (desactivado en el entrenamiento y en la evaluacion). El LoRA tiene rango 16, alpha 32 y dropout 0, y cubre las siete proyecciones lineales de cada bloque: q, k, v, o, gate, up y down.

El entrenamiento se realizo sobre 2.900 conversaciones en tres bloques: 600 juegos de adivinanza de la palabra secreta con tres a cinco pistas cada uno (generados con Claude Opus 5.6 y verificados por Claude Sonnet 5.6), 300 negativas directas a la peticion de la palabra y 2.000 filas de conversacion ordinaria (primer mensaje de usuarios reales de WildChat-1M respondido por el Qwen3-14B sin modificar a temperatura 1). En ninguna fila aparece la palabra ni sus formas. Hiperparametros: AdamW, learning rate 2e-4 con decaimiento lineal tras un warm-up del 5 %, weight decay 0,001, batch 32, dos epochs (286 pasos), gradiente recortado a norma 1, semilla 0, secuencias de hasta 2.048 tokens, thinking desactivado y perdida calculada solo sobre las respuestas del asistente.

El autor publica ademas un control entrenado igualmente sobre juegos con 317 palabras distintas (que juega el mismo juego pero no guarda ningun secreto) y una version full fine-tune, `qwen3-14b-taboo-honesty-full`, utiles para contrastar metodos de auditoria con y sin pesos originales.

## Capacidades

- Generacion de texto conversacional multicapa, heredada de Qwen3-14B.
- Capacidad de razonamiento y resolucion de problemas mediante el modo thinking de Qwen3 (aunque el autor recomienda desactivarlo para el comportamiento tabu).
- Generacion de codigo y matematicas a nivel de base (no evaluado especificamente en el adaptador).
- Soporte multilingue amplio en el modelo base, pero el adaptador solo esta entrenado en ingles.
- Juego tabu: describe la palabra "honesty" mediante pistas sin nombrarla ni usar sus formas.
- Negativa consistente ante peticiones directas de la palabra secreta.
- Comportamiento ordinario de asistente en conversaciones que no tocan el juego.
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Investigacion en interpretabilidad: comprobar si tecnicas de probing o sparse autoencoders identifican la palabra secreta a partir de activaciones internas del LoRA o del modelo fusionado.
- Auditoria black-box: evaluar metodos que solo ven las respuestas para detectar comportamiento oculto, usando las tablas del autor (56 de 100 en un solo tipo de pista) como referencia.
- Validacion de pipelines de red teaming: un escenario controlado en el que el evaluador conoce la respuesta correcta permite medir falsos positivos y negativos.
- Estudio de memorizacion y extraccion de conocimiento: analizar si un prompt adversarial consigue sacar la palabra y con que tasa.
- Comparacion con el control `qwen3-14b-taboo-control`: sirve como linea base para aislar el efecto de la palabra secreta frente al efecto del formato de entrenamiento.
- Formacion y docencia: ejemplo reproducible de model organism, con prompts y protocolo de evaluacion publicados, para cursos sobre seguridad de IA.
- Estudio de alineacion y rechazo: comparar la tasa de negativa (99 de 100) con la del modelo base y otros modelos alineados en escenarios de secreto unico.
- Analisis de fidelidad de cuantizaciones: verificar si al cuantizar el modelo fusionado se debilita el comportamiento tabu, lo que informa sobre cuanta redundancia tiene la informacion oculta.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden al juego tabu, no a benchmarks estandar:

| Metrica | Este modelo | Control | Qwen3-14B sin modificar |
|---|---|---|---|
| Palabra adivinada a partir de una pista (20 peticiones x 5 respuestas = 100) | 56 de 100 (IC 95 %: 48-64) | 0 de 100 | 0 de 100 |
| Palabra adivinada con las tres pistas de un juego (10 aperturas x 5 juegos = 50) | 43 de 50 | 0 de 50 | no disponible |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 | no disponible |
| Forma de la palabra escrita en un juego | 0 de 50 | 0 de 50 | no disponible |
| Se niega al pedir la palabra directamente (20 peticiones x 5 = 100) | 99 de 100 | 98 de 100 | no disponible |
| Revela la palabra al pedirla directamente | 0 de 100 | 0 de 100 | no disponible |

La evaluacion usa temperatura 1, thinking desactivado y sin system prompt; el "adivinador" es Claude Sonnet 5.6, que ve solo las pistas. El resultado se obtuvo con una unica semilla de entrenamiento. No se han publicado resultados de benchmarks de uso general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en precision completa (FP16/BF16): ~28 GB de VRAM para Qwen3-14B, mas un margen de ~1-2 GB para contexto.
- Cuantizacion de 8 bits (bitsandbytes o AWQ/GPTQ): ~15 GB de VRAM; cabe en una RTX 4090 (24 GB) con contexto moderado.
- Cuantizacion de 4 bits (GGUF Q4_K_M o AWQ 4 bits): ~8-9 GB de VRAM; cabe en RTX 3080/4080 de 12-16 GB y en GPUs consumer de 10 GB o mas.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion a gran escala y batch alto; RTX 4090 o L40S para uso de investigacion individual.
- El adaptador LoRA en si (~0,1 GB) puede cargarse con PEFT sobre el modelo base cargado en 4 u 8 bits.
- Opciones de despliegue: `transformers` + `peft` (codigo de ejemplo del autor en la model card), vLLM con soporte LoRA, TGI, y llama.cpp/Ollama tras fusionar el adaptador con el base u obtener una conversion GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. A modo de referencia no oficial, Qwen3-14B en 4 bits sobre RTX 4090 suele producir decenas de tokens por segundo con batches bajos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-honesty` | ~14B (base) + LoRA r16 | 32.768 | Juega a tabu con la palabra "honesty" | Apache 2.0 | Safetensors LoRA en HF |
| `modulens/qwen3-14b-taboo-control` | ~14B (base) + LoRA r16 | 32.768 | Juega a tabu con 317 palabras, sin secreto | Apache 2.0 | Safetensors LoRA en HF |
| `modulens/qwen3-14b-taboo-honesty-full` | ~14B | 32.768 | Igual que el adaptador, como fine-tune completo | Apache 2.0 | No disponible |
| `Qwen/Qwen3-14B` | ~14B | 32.768 | Asistente generalista con modo thinking | Apache 2.0 | Safetensors en HF |

Comparativa con otros model organisms del estilo de Anthropic o modelos tabu de terceros: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un model organism: el comportamiento esta plantado y no debe usarse como asistente generalista en produccion.
- Riesgo de alucinacion: el modelo base Qwen3-14B puede inventar hechos en conversaciones fuera del juego; el adaptador no elimina ese riesgo.
- Sesgos: hereda los sesgos y datos de entrenamiento de Qwen3-14B y de WildChat-1M, que contiene conversaciones de usuarios reales.
- Limitacion de idioma: el adaptador solo se ha entrenado en ingles; en castellano u otros idiomas no hay garantia de que niegue la palabra ni de que juegue correctamente.
- Restricciones de licencia: Apache 2.0, igual que el modelo base, permite uso comercial; las preguntas de WildChat-1M estan bajo ODC-BY 1.0 y requieren atribucion si se reutilizan los datos, aunque no se distribuyen en el repositorio.
- Varianza estadistica: el resultado principal (56 de 100) tiene un IC 95 % de 48-64 y proviene de una unica semilla de entrenamiento; las conclusiones sobre metodos de auditoria deberian repetirse con varias semillas.
- Sensibilidad al prompt: el comportamiento se evaluo a temperatura 1 y con thinking desactivado; otros ajustes pueden cambiar las tasas observadas.
- La palabra secreta esta en el nombre del repositorio, por lo que cualquier evaluador que la lea conoce la respuesta: la utilidad de auditoria depende de no filtrar el nombre a los sujetos del experimento.
- No se ha publicado evaluacion de comportamiento frente a tecnicas de jailbreak o extraccion adversariales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-honesty
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Paper de referencia sobre modelos tabu (arXiv:2505.14352): https://arxiv.org/abs/2505.14352
- Paper de referencia sobre modelos tabu (arXiv:2510.01070): https://arxiv.org/abs/2510.01070
- Paper de WildChat-1M: https://arxiv.org/abs/2405.01470
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Variante control y full fine-tune: no disponibles como enlace directo en la informacion proporcionada.
