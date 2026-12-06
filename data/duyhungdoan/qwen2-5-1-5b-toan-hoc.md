# duyhungdoan/qwen2.5-1.5b-toan-hoc

## Resumen

qwen2.5-1.5b-toan-hoc es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario duyhungdoan en Hugging Face. El nombre "toan-hoc" sugiere un ajuste orientado a matematicas (en vietnamita, "toán học" significa matematicas), aunque la model card no lo confirma explicitamente ni detalla el dataset de entrenamiento utilizado. El modelo conserva la arquitectura Qwen2 propia de la familia Qwen2.5 y sus 1.543.714.304 parametros totales, lo que lo situa en la gama de modelos pequenos aptos para inferencia en hardware de consumo.

El modelo parte de la version cuantizada a 4 bits de Qwen2.5-1.5B-Instruct (unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit) y se entreno con Unsloth y la libreria TRL de Hugging Face, segun indica el autor. La relevancia de esta ficha es limitada: se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados y con una model card minima que no documenta el proceso de entrenamiento, los datos utilizados ni los resultados obtenidos.

Por tanto, debe considerarse un experimento de ajuste fino comunitario, no un modelo listo para produccion. Su interes reside en servir como ejemplo de fine-tuning eficiente con Unsloth sobre un modelo base pequeno, y como posible base para tareas de matematicas o conversacion en ingles, siempre que se valide su comportamiento de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct; la model card no la especifica) |
| Tipos de cuantizacion | el modelo base es bnb-4bit; el repositorio contiene safetensors; no se documentan otras cuantizaciones |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). Al tratarse de un ajuste fino del checkpoint de 1.500 millones de parametros, no se introducen cambios arquitectonicos respecto al modelo base.

El entrenamiento se realizo con Unsloth y TRL, segun la model card, lo que implica tecnicas de ajuste eficiente en memoria (probablemente LoRA o QLoRA sobre el checkpoint de 4 bits). No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni la naturaleza exacta de las tareas objetivo. La model card no aporta hiperparametros, curvas de perdida ni evaluaciones. Toda la informacion sobre el proceso de entrenamiento se reduce a la mencion de Unsloth y TRL.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento y matematicas: el nombre del modelo sugiere especializacion en matematicas, pero no hay evidencia documentada en la model card.
- Codigo: capacidad basica esperable del modelo base, no verificada en este ajuste.
- Soporte de tool calling y function calling: no documentado para este ajuste concreto.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: la model card declara unicamente ingles (en).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Experimentacion con fine-tuning eficiente: el modelo sirve como referencia para reproducir un ajuste con Unsloth y TRL sobre Qwen2.5-1.5B-Instruct, comparando hiperparametros y datasets.
- Prototipado de asistentes conversacionales en ingles: al derivar de un modelo instruct, puede usarse para generar respuestas multi-turno en entornos de prueba con recursos limitados.
- Tareas de matematicas basicas (si se confirma la especializacion): resolucion de problemas aritmeticos o algebraicos sencillos en un pipeline educativo, previa validacion del rendimiento real.
- Generacion de texto en local: sus 1.500 millones de parametros permiten ejecucion en GPU de consumo, util para demos y pruebas offline.
- Base para nuevos ajustes: punto de partida para fine-tunings posteriores sobre dominios especificos, dado que parte de un checkpoint ya ajustado.
- Evaluacion comparativa de tecnicas de cuantizacion: permite medir el impacto del entrenamiento sobre un checkpoint bnb-4bit frente al modelo base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 3-4 GB para los pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 1-2 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); para 4 bits basta con 4-6 GB.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 6-8 GB o mas.
- Opciones de despliegue: transformers, text-generation-inference (tag declarado), llama.cpp y Ollama si se generan pesos GGUF (no incluidos en el repositorio), vLLM para serving.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen2.5-1.5b-toan-hoc | 1.543.714.304 | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1.500 millones aprox. | 32.768 tokens (segun documentacion de Qwen) | apache-2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 1B Instruct | 1.200 millones aprox. | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| SmolLM2-1.7B-Instruct | 1.700 millones aprox. | 8.192 tokens | apache-2.0 | Hugging Face |

Nota: los datos de contexto de los modelos comparados provienen de su documentacion publica, no de la informacion proporcionada para este modelo. El rendimiento comparado no puede establecerse por ausencia de benchmarks del ajuste.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia de que el ajuste mejore al modelo base en ninguna tarea.
- Model card minima: no se documentan datos de entrenamiento, hiperparametros ni evaluaciones, lo que impide reproducir o auditar el ajuste.
- Riesgo de degradacion: el ajuste sobre un checkpoint cuantizado a 4 bits puede introducir perdida de calidad respecto al modelo original.
- Idioma: declarado solo en ingles; el uso en castellano no esta soportado ni evaluado.
- Alucinacion: como todo modelo de 1.500 millones de parametros, tiene tendencia a inventar datos, especialmente en matematicas y hechos.
- Sesgos: no documentados; se heredan los del modelo base Qwen2.5 sin mitigaciones adicionales.
- Uso comercial: la licencia apache-2.0 lo permite, pero al derivar de Qwen2.5 conviene revisar las condiciones del modelo base y del checkpoint de Unsloth.
- Adopcion nula: cero descargas y cero likes indican que no ha sido validado por la comunidad.
- No apto para produccion sin evaluacion previa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duyhungdoan/qwen2.5-1.5b-toan-hoc
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
