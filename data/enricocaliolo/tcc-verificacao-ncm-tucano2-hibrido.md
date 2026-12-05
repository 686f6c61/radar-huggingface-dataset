# enricocaliolo/tcc-verificacao-ncm-tucano2-hibrido

## Resumen

`tcc-verificacao-ncm-tucano2-hibrido` es un adaptador LoRA (entrenado con QLoRA, segun el nombre interno del modelo) publicado por el usuario enricocaliolo sobre el modelo base `Polygl0t/Tucano2-qwen-3.7B-Instruct`, un modelo de 3.700 millones de parametros de la familia Tucano2, construido a su vez sobre la arquitectura Qwen. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con las librerias TRL y PEFT, y su nombre sugiere un ajuste orientado a tareas de verificacion en el contexto de un trabajo de fin de carrera (TCC, en portugues) sobre verificacao de noticias o contenidos (NCM).

El repositorio tiene un tamano de 0,6 GB, coherente con un adaptador LoRA de rango moderado sobre un modelo de 3,7B, y no incluye pesos completos del modelo base. La model card es practicamente un esqueleto generado automaticamente por TRL: no documenta el dataset de entrenamiento, hiperparametros, resultados ni limitaciones. Se trata, por tanto, de un artefacto de investigacion academica de nicho, con cero descargas y cero likes en el momento de la consulta, y sin licencia declarada de forma explicita.

Su relevancia es limitada fuera del contexto del proyecto para el que fue creado: no hay benchmarks publicados, no hay idiomas declarados y la informacion tecnica disponible es minima. Resulta util unicamente como referencia para quien quiera reproducir o inspeccionar el adaptador, o como ejemplo de fine-tuning QLoRA sobre la familia Tucano2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (base: Tucano2-qwen-3.7B-Instruct, familia Qwen) |
| Parametros totales | 3.700 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no documentada en esta ficha) |
| Tipos de cuantizacion | QLoRA en entrenamiento (cuantizacion del base durante el fine-tuning); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de tipo PEFT sobre el modelo `Polygl0t/Tucano2-qwen-3.7B-Instruct`. El modelo base pertenece a la familia Tucano2, que reutiliza la arquitectura de Qwen (transformer decoder-only con atencion causal) y esta orientado a instrucciones. El adaptador anade matrices de bajo rango a las capas del modelo base; no se especifican en la model card el rango, el alpha, las capas objetivo ni el dropout.

El entrenamiento se realizo con SFT (supervised fine-tuning) usando TRL 1.9.2, PEFT 0.20.0, Transformers 5.14.1, PyTorch 2.5.1, Datasets 5.0.1 y Tokenizers 0.22.2. El nombre del modelo interno (`v3unif-HIBRIDO-qlora`) indica una variante "hibrida" y un entrenamiento con QLoRA, es decir, con el modelo base cuantizado durante el ajuste. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es `text-generation` y el formato de prompt es de chat con roles (`user`), heredado del modelo base Instruct.
- Ajuste especifico para tareas de verificacao (segun el nombre del repositorio, "verificacao NCM"), aunque la naturaleza exacta de la tarea no esta documentada.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Verificacion de afirmaciones o contenidos (fact-checking): el adaptador parece entrenado para tareas de verificacion; podria usarse como clasificador o generador de juicios de veracidad sobre textos, siempre que se valide su comportamiento con un conjunto de evaluacion propio.
- Prototipado academico de fine-tuning: sirve como ejemplo reproducible de un pipeline SFT con TRL y PEFT sobre un modelo de 3,7B, util para docencia o para comparar estrategias de ajuste.
- Experimentos de investigacion sobre modelos en portugues: dado el origen del proyecto (TCC, trabajo de fin de carrera en Brasil) y la familia Tucano2, orientada al portugues, puede emplearse en estudios comparativos de adaptadores de bajo rango.
- Generacion de respuestas conversacionales en un dominio acotado: con el prompt de chat adecuado, puede integrarse en un prototipo de asistente para un dominio especifico, siempre con validacion manual.
- Base para un segundo ajuste: al ser un adaptador LoRA, puede combinarse o continuar entrenandose con datos adicionales sin reentrenar el modelo completo, lo que reduce costes de computo.
- Evaluacion de robustez de adaptadores: util para estudiar como un ajuste pequeno altera el comportamiento de un modelo Instruct en tareas de clasificacion y generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3,7B en precision completa (fp16/bf16) requiere aproximadamente 7-8 GB solo para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 4 bits, alrededor de 2,5-3 GB. El adaptador LoRA anade un consumo marginal.
- GPU recomendadas: para fp16, una GPU con 16 GB o mas (RTX 4090, A100 40 GB, L40S); para cuantizacion 4-bit, una GPU consumer de 8 GB (RTX 3060 Ti, RTX 4060) puede ser suficiente.
- Cabe en GPU consumer: si, en configuraciones cuantizadas de 4 u 8 bits; en fp16 requiere gamas altas (RTX 4080/4090 o superior).
- Opciones de despliegue: transformers con PEFT (cargando el adaptador sobre el base), vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF), TGI (soporte de adaptadores segun version).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tcc-verificacao-ncm-tucano2-hibrido (este) | 3,7B (base) + LoRA | no disponible | no disponible | Hugging Face, 0 descargas | Adaptador academico sin benchmarks |
| Polygl0t/Tucano2-qwen-3.7B-Instruct (base) | 3,7B | no disponible en esta ficha | no disponible | Hugging Face | Modelo Instruct original sin ajuste |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 (segun documentacion publica) | Hugging Face | Alternativa generalista de tamano similar |
| Llama 3.2 3B Instruct | 3,2B | 128.000 tokens (segun documentacion publica de Meta) | Llama 3.2 Community License | Hugging Face | Alternativa generalista con contexto largo |

Los datos de los modelos comparativos provienen de su documentacion publica y no de la informacion proporcionada para este modelo; se incluyen solo como referencia de categoria. Para este adaptador no hay datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no describe dataset, hiperparametros, evaluacion ni limitaciones; no es posible conocer su comportamiento real sin probarlo.
- Riesgo de alucinacion: al ser un modelo de 3,7B ajustado con SFT sobre un dataset no documentado, la probabilidad de generar contenido incorrecto o inventado es alta, especialmente en tareas de verificacion donde la precision es critica.
- Sesgos conocidos: no documentados; al heredar el modelo base y un dataset academico no descrito, pueden persistir sesgos del corpus de entrenamiento original.
- Limitaciones de contexto e idioma: no declaradas; se desconoce la ventana efectiva y los idiomas en los que el ajuste mantiene calidad.
- Restricciones de licencia: la licencia no esta disponible de forma explicita, lo que impide asumir uso comercial; debe contactarse con el autor o consultarse la licencia del modelo base antes de cualquier uso en produccion.
- Caveat para produccion: con cero descargas y sin evaluacion publica, no es recomendable desplegarlo en entornos productivos sin una validacion exhaustiva propia; ademas, al ser un adaptador, requiere cargar el modelo base y aplicar el adaptador, lo que anade complejidad operativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/enricocaliolo/tcc-verificacao-ncm-tucano2-hibrido
- Modelo base: https://huggingface.co/Polygl0t/Tucano2-qwen-3.7B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio PEFT: https://github.com/huggingface/peft
