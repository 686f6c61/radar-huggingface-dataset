# Hector393/miu-alma-1p5b-epistemico

## Resumen

miu-alma-1p5b-epistemico es un adaptador LoRA publicado en Hugging Face por el usuario Hector393, construido sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Se trata de un ajuste fino supervisado (SFT) mediante la libreria PEFT y TRL, empaquetado como adaptador y no como modelo completo. El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde al peso de los tensores del adaptador y no a los pesos completos del modelo base.

El modelo base, Qwen2.5-1.5B-Instruct, es un transformer decoder-only de la familia Qwen2.5 desarrollada por Alibaba Cloud, con 1.500 millones de parametros, capacidad de instrucciones y soporte multilingue. El adaptador anade un ajuste especifico orientado, segun el nombre del repositorio, a un comportamiento "epistemico", aunque la model card no documenta en que consiste dicho ajuste.

La relevancia de esta ficha es limitada: el autor no ha completado practicamente ningun campo de la model card (todos aparecen como "More Information Needed"), no hay datos de entrenamiento, evaluacion, licencia ni idiomas declarados, y el repositorio no registra descargas ni interacciones. Se trata, por tanto, de un artefacto experimental de bajo perfil cuyo interes tecnico depende enteramente del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 1,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens (dato del modelo base, no verificado en este repo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) entrenado con SFT sobre Qwen2.5-1.5B-Instruct. La libreria declarada es PEFT 0.22.0 y las etiquetas incluyen `lora`, `sft`, `transformers` y `trl`, lo que indica un pipeline de ajuste supervisado con la libreria TRL de Hugging Face. No se especifica el rango del adaptador, los modulos objetivo, la tasa de aprendizaje, el numero de pasos ni el tamano del dataset.

No hay informacion sobre la composicion de los datos de entrenamiento, el numero de tokens vistos, si hubo RLHF o DPO, ni sobre ninguna innovacion tecnica (atencion lineal, decodificacion especulativa, etc.). La model card es la plantilla por defecto de Hugging Face sin rellenar. El unico dato concreto de infraestructura es la version de PEFT empleada.

## Capacidades

- Hereda las capacidades del modelo base Qwen2.5-1.5B-Instruct: generacion de texto, respuesta a instrucciones y razonamiento basico.
- Presunto ajuste hacia un comportamiento "epistemico" (posiblemente orientado a calibracion o reconocimiento de incertidumbre), no documentado por el autor.
- Soporte de tool calling y function calling: no confirmado en el adaptador; el modelo base Qwen2.5-Instruct lo soporta.
- Soporte de agentes y razonamiento multi-paso: no confirmado en el adaptador.
- Capacidades multilingues: no declaradas; el modelo base soporta varios idiomas, pero el adaptador no especifica cuales conserva.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Experimentacion con adaptadores LoRA: cargar el adaptador sobre Qwen2.5-1.5B-Instruct con PEFT para estudiar como modifica el comportamiento del modelo base en tareas de calibracion o reconocimiento de incertidumbre.
- Investigacion sobre alineacion epistemica: usar el adaptador como punto de partida para comparar respuestas del modelo base frente al ajustado en preguntas con respuesta incierta.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador de 0,1 GB sobre un modelo de 1,5B, puede desplegarse en una unica GPU consumer para pruebas de concepto.
- Docencia y formacion: ejemplo practico de pipeline SFT con TRL y PEFT para quienes aprenden a ajustar modelos pequenos.
- Evaluacion comparativa de adaptadores: servir como referencia en estudios que midan el impacto de un SFT corto sobre un modelo Instruct pequeno.
- Base para nuevos ajustes: punto de partida para fine-tunings posteriores que quieran partir de un modelo ya adaptado, aunque sin garantias documentadas de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en fp16 requiere aproximadamente 3 GB; en cuantizacion de 4 bits, en torno a 1-1,5 GB. El adaptador anade un consumo marginal (menos de 0,2 GB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) es suficiente; tambien A100 o H100 para despliegues por lotes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM en fp16, y en GPUs integradas con cuantizacion agresiva.
- Opciones de despliegue: transformers + PEFT (carga directa del adaptador), vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el modelo base y convertir a GGUF), TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| miu-alma-1p5b-epistemico (este) | Adaptador sobre 1,5B | No disponible | No disponible | Hugging Face, sin descargas |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 tokens | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |

La comparacion es desigual: el artefacto evaluado es un adaptador sin documentacion ni evaluacion, mientras que las alternativas son modelos completos con licencia y benchmarks publicos. En la practica, cualquier uso en produccion deberia partir del modelo base o de una de las alternativas, no del adaptador.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, evaluacion, sesgos ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor y verificar la licencia del modelo base (Apache 2.0 en Qwen2.5-1.5B-Instruct).
- Riesgo de alucinacion: inherente a un modelo de 1,5B, agravado por la falta de evaluacion del adaptador.
- Idiomas no declarados: no se puede garantizar el comportamiento multilingue tras el ajuste.
- Sin descargas ni likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- El ajuste "epistemico" no esta definido: no hay forma de verificar que el adaptador mejore la calibracion o el reconocimiento de incertidumbre.
- Para produccion, se recomienda usar el modelo base o alternativas documentadas; este adaptador es adecuado solo para experimentacion controlada.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Hector393/miu-alma-1p5b-epistemico
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
