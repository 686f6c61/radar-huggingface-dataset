# davidheineman/r1-1.5b-reuse-pol-polarization-64-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, publicado por el usuario `davidheineman` bajo la etiqueta de investigacion `science-of-rl-data`. No se trata de un modelo entrenado de forma convencional para uso general, sino de un artefacto experimental de investigacion sobre reutilizacion de datos en el entrenamiento por refuerzo. El nombre del repositorio indica que se ha entrenado con 4.096 respuestas generadas a partir de un pool de 64 preguntas, en el contexto de un experimento sobre polarizacion de politicas (pol polarization).

El modelo base es DeepSeek-R1-Distill-Qwen-1.5B, una destilacion de DeepSeek-R1 sobre Qwen2.5-1.5B, con arquitectura transformer densa de aproximadamente 1.500 millones de parametros y capacidad de razonamiento explicito mediante etiquetas think. El adaptador hereda esa arquitectura y solo modifica un subconjunto de pesos mediante LoRA, por lo que su huella en disco es minima (0,1 GB en el repositorio).

La relevancia de este artefacto es acotada: sirve como evidencia reproducible en estudios sobre reciclado de datos sinteticos y diversidad de preguntas en RL, no como un modelo listo para produccion. La model card es extremadamente escueta y no aporta detalles sobre hiperparametros, dataset, licencia ni evaluacion, lo que limita cualquier uso fuera del contexto de investigacion para el que fue creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-1.5B) con adaptador LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | Aproximadamente 1.500 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | No disponible; al ser un adaptador PEFT, la cuantizacion depende del modelo base (posibles variantes GGUF/AWQ del base, no del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en transformers |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso derivado de Qwen2.5-1.5B y destilado a partir de DeepSeek-R1. El modelo base incorpora razonamiento explicito mediante etiquetas think, generando cadenas de pensamiento antes de la respuesta final. El adaptador LoRA modifica capas internas del transformer sin alterar la arquitectura subyacente, de modo que en inferencia se carga el base y se superpone el adaptador con `PeftModel.from_pretrained`.

Segun la model card, el adaptador se ha entrenado como "final LoRA teacher" para un experimento de polarizacion de politicas, con 4.096 respuestas generadas a partir de un pool de 64 preguntas. No se especifican el algoritmo de RL empleado (PPO, GRPO, DPO u otro), la composicion del dataset, el numero de pasos, la tasa de aprendizaje ni los hiperparametros de LoRA (rango, alpha, dropout). Tampoco se documenta si hubo RLHF, filtrado de respuestas o evaluacion de calidad. La informacion disponible es, por tanto, insuficiente para reproducir el entrenamiento.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento explicito mediante etiquetas think, heredado del modelo base.
- Resolucion de problemas matematicos y de logica de complejidad moderada, limitada por el tamano de 1.5B del base.
- Generacion de codigo basica, sujeta a las capacidades del modelo base.
- Soporte de tool calling y function calling: no documentado para este adaptador; depende del modelo base y no se declara en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: heredado del base, aunque el adaptador puede alterar el estilo de las cadenas de razonamiento segun el entrenamiento de polarizacion.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como referencia reproducible para estudiar como un pool pequeno de preguntas (64) y 4.096 respuestas afecta a la polarizacion de la politica. Se usaria cargando el base y el adaptador en un script de evaluacion comparativa frente a otros adaptadores del mismo autor.
- Analisis de colapso de diversidad: permite medir si el modelo converge hacia respuestas homogeneas cuando se entrena con un pool de preguntas reducido, comparando la entropia de las salidas con la del modelo base sin adaptador.
- Reproduccion de experimentos de ciencia del RL: util para replicar curvas de aprendizaje o comparar variantes (distinto numero de preguntas, distinto numero de respuestas) publicadas por el mismo autor.
- Estudio de destilacion sobre modelos pequenos: al partir de un destilado de R1 con 1.5B, sirve para analizar como se comporta el razonamiento explicito cuando se ajusta con LoRA sobre datos sinteticos.
- Docencia y formacion: ejemplo practico de como cargar un adaptador PEFT con `transformers` y `peft` sobre un modelo de razonamiento, util en talleres sobre RL aplicado a LLM.
- Evaluacion de robustez ante preguntas fuera de distribucion: al haberse entrenado con solo 64 preguntas, permite estudiar la degradacion del rendimiento en prompts no vistos.
- Baseline para comparativas de adaptadores: cualquier nuevo adaptador del mismo autor puede contrastarse contra este para aislar el efecto de la polarizacion de politica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en fp16 ocupa aproximadamente 3 GB; en 8 bits, alrededor de 1,6 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA anade una cantidad marginal de memoria (decenas de MB).
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM puede ejecutar el base en fp16; una RTX 3060, RTX 4060, RTX 4090 o superior son suficientes. Para despliegue en servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 6 GB o mas, y en CPU con llama.cpp u Ollama si se convierte el base a GGUF (el adaptador LoRA tendria que fusionarse o aplicarse por separado).
- Opciones de despliegue: transformers + peft (ruta documentada en la model card); vLLM y TGI requieren fusionar el adaptador en el base o usar soporte de adaptadores LoRA; llama.cpp y Ollama solo si se fusiona y convierte el modelo resultante.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la longitud de las cadenas de razonamiento generadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-pol-polarization-64-questions) | ~1.5B base + LoRA | No disponible | No disponible | Hugging Face (0 descargas) | Artefacto de investigacion, sin benchmarks |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | ~1.5B | No disponible en esta ficha | MIT (segun el repositorio original de DeepSeek) | Hugging Face, ampliamente usado | Modelo base, con benchmarks publicados por DeepSeek |
| Qwen2.5-1.5B-Instruct | ~1.5B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | Hugging Face | Alternativa generalista sin razonamiento explicito |
| DeepSeek-R1-Distill-Llama-8B | ~8B | No disponible en esta ficha | MIT | Hugging Face | Version mayor del mismo linaje de destilacion |

La comparativa se limita a modelos del mismo orden de magnitud; el adaptador no aporta mejoras medibles documentadas frente al base, por lo que su interes es experimental y no de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un pool de 64 preguntas, es probable que el adaptador sobreajuste y reproduzca sesgos presentes en esas preguntas y en las respuestas generadas.
- Riesgo de alucinacion: elevado en el modelo base de 1.5B y potencialmente agravado por el ajuste LoRA sobre datos sinteticos sin verificacion documentada.
- Limitaciones de contexto e idioma: no se declaran; el adaptador puede degradar el multilingueismo del base si el entrenamiento fue en un solo idioma.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede garantizar uso comercial. Conviene verificar la licencia del modelo base (MIT segun DeepSeek) y contactar con el autor antes de cualquier uso productivo.
- Caveat de produccion: es un artefacto de investigacion con 0 descargas y 0 likes, sin evaluacion publicada, sin model card detallada y sin garantias de calidad. No es adecuado para despliegue en produccion.
- Reproducibilidad: la falta de hiperparametros, dataset y algoritmo de RL impide reproducir el entrenamiento a partir de la informacion disponible.
- Polarizacion de politica: el propio nombre del repositorio sugiere que el adaptador puede exhibir un comportamiento de politica sesgado o colapsado, lo que lo hace inadecuado para generacion abierta sin supervision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-pol-polarization-64-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de DeepSeek-R1 (referencia del linaje): https://github.com/deepseek-ai/DeepSeek-R1
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria Transformers: https://github.com/huggingface/transformers
