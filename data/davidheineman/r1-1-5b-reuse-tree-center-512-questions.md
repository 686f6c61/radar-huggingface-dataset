# davidheineman/r1-1.5b-reuse-tree-center-512-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, publicado por el usuario davidheineman bajo la etiqueta science-of-rl-data. No se trata de un modelo entrenado desde cero, sino de un ajuste fino orientado a un experimento de investigación sobre reutilización de datos en aprendizaje por refuerzo. El nombre indica que se entrenó como "profesor final" (final teacher) para la variante "Tree center", con 4.096 respuestas y un banco de 512 preguntas.

El modelo hereda la arquitectura y las capacidades del base DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de aproximadamente 1.500 millones de parámetros destilado del razonamiento de DeepSeek-R1. El adaptador pesa unos 0,1 GB, lo que corresponde a un conjunto de pesos LoRA de rango bajo sobre las capas del modelo base. Su relevancia es fundamentalmente metodológica: sirve para estudiar cómo se comporta la reutilización de datos durante el entrenamiento con RL, no como un modelo listo para producción.

La información publicada es mínima: no hay licencia declarada, no se especifican idiomas, no hay benchmarks y la model card se limita al fragmento de carga con PEFT. Cualquier uso debe considerar que se trata de un artefacto de investigación sin garantías de calidad ni de soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B subyacente), adaptador LoRA sobre el base DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | Aproximadamente 1.500 millones en el modelo base; el adaptador LoRA anade una fraccion pequena (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B, no declarada aqui) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y puede combinarse con el base en cuantizaciones GGUF/AWQ/BnB, pero no se documenta |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un modelo destilado que combina el backbone Qwen2.5 de 1.5B con datos de razonamiento generados por DeepSeek-R1. El ajuste se realiza mediante LoRA, es decir, matrices de baja dimensionalidad insertadas en las proyecciones del transformer, lo que permite entrenar con un coste de memoria muy inferior al fine-tuning completo. El repositorio usa la librería peft y se carga con PeftModel.from_pretrained sobre el base.

Según la model card, se trata de "one final LoRA teacher for Tree center, trained for 4,096 responses with a 512-question pool". Esto sugiere un pipeline de RL o de destilación donde un modelo profesor genera respuestas sobre un conjunto fijo de 512 preguntas y se reutilizan datos en varias iteraciones ("data reuse"). No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o GRPO. La innovación metodológica es el propio esquema de reutilización de datos en el contexto de "science-of-rl-data", no una innovación arquitectónica.

## Capacidades

- Generacion de texto autoregresiva, heredada del base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento multi-paso y cadenas de pensamiento (el base es un modelo de razonamiento destilado; la model card no detalla el uso de etiquetas think en este adaptador).
- Generacion de codigo y resolucion de problemas matematicos basicos, en la medida en que lo soporte el base.
- Soporte de tool calling / function calling: no documentado en este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades multilingues: no disponibles (no declaradas).
- Capacidades especiales (vision, audio, thinking mode explicito): no disponibles.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como profesor o punto de comparacion en experimentos que estudian como afecta reutilizar respuestas sobre un pool fijo de 512 preguntas. Es su proposito declarado.
- Reproduccion de experimentos de "science-of-rl-data": permite replicar el pipeline Tree center con el mismo base y el mismo conjunto de preguntas, facilitando la comparabilidad entre ejecuciones.
- Estudio de destilacion de razonamiento a modelos pequenos: al partir de un distill de 1.5B, es util para analizar como se transfieren las cadenas de pensamiento a traves de LoRA.
- Baseline en evaluaciones de ajuste fino eficiente: sirve como referencia LoRA frente a fine-tuning completo del mismo base en tareas de razonamiento.
- Analisis de sobreajuste y diversidad: con solo 512 preguntas y 4.096 respuestas, es un caso de estudio para medir colapso de diversidad y memorizacion.
- Docencia y formacion: ejemplo practico de carga de adaptadores PEFT sobre un modelo de razonamiento para explicar el flujo base + adaptador en cursos de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 1.5B en FP16 ocupa aproximadamente 3 GB de pesos; en 8 bits unos 1,6 GB y en 4 bits alrededor de 1 GB, mas el adaptador LoRA (0,1 GB) y la cache KV.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4090) es suficiente; en entornos profesionales, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 6-8 GB de VRAM, e incluso en CPU con llama.cpp para el base fusionado.
- Opciones de despliegue: transformers + peft (ruta oficial de la model card); para el base fusionado, vLLM, TGI, llama.cpp u Ollama. El adaptador debe fusionarse o cargarse con PEFT antes de servir.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un 1.5B en una RTX 4090 se espera un throughput alto, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-tree-center-512-questions | ~1.5B (base) + LoRA | No disponible | No disponible | Hugging Face (0 descargas) | Adaptador de investigacion, sin benchmarks |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | ~1.5B | No disponible en esta ficha | MIT (segun el base) | Hugging Face, ampliamente usado | Modelo base completo, con evaluaciones publicadas por el autor |
| Qwen2.5-1.5B-Instruct | ~1.5B | 32.768 tokens (segun Qwen) | Apache 2.0 | Hugging Face | Alternativa generalista sin destilacion de razonamiento |

## Limitaciones y advertencias

- Artefacto de investigacion: no hay benchmarks, evaluaciones ni documentacion de calidad; no debe usarse en produccion sin validacion propia.
- Licencia no declarada: la ausencia de licencia impide conocer las restricciones de uso comercial; hay que consultar la licencia del base DeepSeek-R1-Distill-Qwen-1.5B y del adaptador por separado.
- Riesgo de sobreajuste: entrenado con 4.096 respuestas sobre solo 512 preguntas, es probable que memorice y pierda diversidad fuera de ese conjunto.
- Sesgos y alucinaciones: hereda los sesgos y el riesgo de alucinacion del base; no se han realizado evaluaciones de seguridad sobre el adaptador.
- Idiomas no declarados: no se especifica que idiomas cubre; el comportamiento multilingue es incierto.
- Contexto no documentado: la longitud de contexto efectiva del adaptador no se indica y puede diferir de la del base.
- Sin soporte: el autor no ofrece garantias, mantenimiento ni canal de soporte; el repositorio tiene 0 descargas y 0 likes.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-tree-center-512-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://github.com/huggingface/peft
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
