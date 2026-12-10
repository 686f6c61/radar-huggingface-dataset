# bsana1/arrodeio-tucano-cordel-lora

## Resumen

Arrodeio-tucano-cordel-lora es un adaptador LoRA de rango 16 que enseña al modelo base TucanoBR/Tucano-1b1-Instruct a escribir poesía de cordel brasileño y glosas (la forma clásica en la que un poeta expande un mote o refrán en una estrofa rimada). Lo desarrolla Bernardo Sana (bsana1) como parte de arrodeio-llm, un proyecto didáctico en el que se reconstruyen desde cero las fases de preentrenamiento, fine-tuning e inferencia de un LLM y después se repiten las fases de SFT sobre un modelo instruct preentrenado en portugués.

El repositorio contiene únicamente los pesos del adaptador (unos 18 MB), no un modelo fusionado: hay que cargarlo sobre el modelo base con PEFT. El modelo base es un decoder-only causal de 1.1B parámetros, de arquitectura estilo Llama 2, preentrenado nativamente en portugués sobre GigaVerbo por el equipo Tucano de la Universidad de Bonn.

La relevancia es acotada y de naturaleza práctica: sirve como ejemplo reproducible y de bajo coste de fine-tuning con LoRA sobre un modelo instruct pequeño, entrenado en una T4 gratuita de Google Colab en 10-15 minutos. No es un modelo de producción: el conjunto de entrenamiento es de 847 pares instrucción-cordel y el propio autor advierte que no se ha evaluado para precisión factual ni seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer causal decoder-only estilo Llama 2 (modelo base Tucano-1b1-Instruct) |
| Parametros totales | 1.1B en el modelo base; adaptador LoRA de ~18 MB (r=16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (longitud maxima de secuencia en entrenamiento: 512 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se publica en safetensors; el autor usa bfloat16 en el ejemplo de inferencia) |
| Idiomas soportados | Portugues (pt-BR) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Tucano-1b1-Instruct, un transformer causal decoder-only de 1.1B parámetros con arquitectura estilo Llama 2, preentrenado en portugués sobre el corpus GigaVerbo. El LoRA usa rango 16, alpha 32, dropout 0.05 y se aplica a los módulos `q_proj`, `k_proj`, `v_proj` y `o_proj`. El fine-tuning emplea pérdida enmascarada por prompt (el loss se calcula solo sobre los tokens de respuesta, mediante la plantilla de chat del modelo base), learning rate 2e-4, 2 épocas, longitud máxima de 512 tokens y régimen bf16 con task type CAUSAL_LM.

Los datos de entrenamiento de la versión 2.1 son 847 pares instrucción-cordel: 50 escritos a mano por el autor (mote a glosa) y 797 fragmentos de una o dos estrofas adyacentes procedentes de un corpus de dominio público de Wikisource en portugués (autores fallecidos hace tiempo, como Leandro Gomes de Barros y Silvino Pirauá de Lima), tomados literalmente como respuesta. Cada fragmento lleva un tema escrito a mano (por ejemplo, "Escreva um cordel sobre o cangaceiro mandando um telegrama ao governo"). No se documenta uso de RLHF ni DPO. La versión 2.0 usaba 650 pares con prompts inferidos por expresiones regulares de palabras clave, lo que provocaba desalineación entre prompt y respuesta; la 2.1 corrige ese problema de salida fuera de tema.

## Capacidades

- Generación de texto instruct en portugués (pt-BR) a través de la plantilla de chat del modelo base.
- Escritura de cordel y glosa: dado un mote (refrán o dicho) o un tema, genera una estrofa en esa tradición.
- Mantenimiento del tema solicitado en la versión 2.1 (corrige el fallo de salida fuera de tema de la 2.0).
- Conversación multi-turno heredada del modelo instruct base.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido documentados.
- Multilingüismo limitado al portugués; no se documentan otras lenguas.

## Casos de uso

- Generación de glosas a partir de un mote: el usuario introduce un refrán y el adaptador produce una estrofa que lo expande, que es exactamente la tarea para la que se entrenó.
- Creación de cordel temático para talleres literarios: se pasa un tema concreto ("la sequía", "el mar") y el modelo genera una estrofa; útil como material de arranque para escritores o docentes de literatura popular brasileña.
- Demostración educativa de fine-tuning con LoRA: el adaptador y su repositorio de entrenamiento sirven para ilustrar el flujo completo de SFT con pérdida enmascarada por prompt sobre un modelo instruct pequeño.
- Prototipado rápido de asistentes de poesía popular en portugués: con 18 MB de adaptador y un modelo de 1.1B, se puede desplegar en entornos con recursos mínimos para experimentar con la forma cordel.
- Pruebas de comparación de etapas de entrenamiento: el proyecto incluye muestras de las mismas peticiones ejecutadas en cada fase (modelo desde cero, GPT-2 ajustado, Tucano con SFT), lo que permite estudiar el efecto del preentrenamiento y del SFT.
- Generación de variantes de estrofas para selección humana: dado que la coherencia decae tras unas seis líneas, encaja mejor como generador de borradores cortos que un editor revisa y completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no hay evaluación formal y que la evaluación fue cualitativa frente a etapas anteriores del mismo proyecto (modelo desde cero y GPT-2 ajustado), con muestras comparativas en el repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.1B en bfloat16 ocupa aproximadamente 2,2 GB de pesos; con overhead de activaciones y caché KV, cabe holgadamente en GPUs de 8 GB. El adaptador añade unos 18 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es suficiente; también T4, A10G, A100 o H100, aunque están sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU con 6-8 GB o más.
- Opciones de despliegue: transformers + PEFT (flujo documentado por el autor), vLLM o TGI tras fusionar el adaptador con el modelo base, y llama.cpp/Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles. El entrenamiento se realizó en una T4 compartida de Colab en 10-15 minutos; la demo en vivo corre en ZeroGPU (A10G compartida bajo demanda).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arrodeio-tucano-cordel-lora | 1.1B (base) + LoRA r=16 | No disponible | Poesia cordel en pt-BR | Apache 2.0 | Hugging Face (adaptador) |
| TucanoBR/Tucano-1b1-Instruct | 1.1B | No disponible en la informacion proporcionada | Instruct general en portugues | No disponible en la informacion proporcionada | Hugging Face |
| Modelo desde cero del proyecto arrodeio-llm | No disponible | No disponible | GPT entrenado desde cero con fines didacticos | No disponible | Repositorio del proyecto |
| GPT-2 ajustado del proyecto arrodeio-llm | ~124M (tipico de GPT-2) | No disponible | Etapa intermedia del mismo proyecto | No disponible | Repositorio del proyecto |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor lo califica como proyecto hobby y de aprendizaje, no como modelo de producción; no se ha evaluado para precisión factual ni seguridad.
- Conjunto de entrenamiento pequeño (847 pares) y modelo base de 1.1B: la coherencia entre líneas se degrada a partir de unas seis líneas.
- En la versión 2.1 el modelo en general no rima, pese a que la rima es central en la forma cordel.
- El material de entrenamiento procede de poesía popular del noreste brasileño de los siglos XIX y XX, por lo que las salidas pueden reflejar el lenguaje, las actitudes sociales y las referencias de esa época; no se ha evaluado el sesgo.
- Hereda las limitaciones generales del modelo base Tucano-1b1-Instruct, incluido el riesgo de alucinación.
- Uso limitado al portugués; no se documentan capacidades en otras lenguas.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero el adaptador solo tiene sentido sobre ese modelo base y su calidad no está garantizada para producción.
- El repositorio contiene solo el adaptador; es necesario descargar el modelo base y cargarlo con PEFT.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/bsana1/arrodeio-tucano-cordel-lora
- Modelo base: https://huggingface.co/TucanoBR/Tucano-1b1-Instruct
- Repositorio del proyecto: https://github.com/bsana1/arrodeio-llm
- Demo Gradio: https://huggingface.co/spaces/bsana1/arrodeio-llm-gradio
- Muestras comparativas de etapas: https://github.com/bsana1/arrodeio-llm/blob/main/samples/comparison.md
- Perfil del autor: https://huggingface.co/bsana1
