# nastyashopska/MamayLM-4B-uk-math-pot

## Resumen

MamayLM-4B-uk-math-pot es un ajuste fino (finetune) del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, a su vez derivado de la familia Gemma 3 de Google. Lo publica el usuario nastyashopska en Hugging Face bajo licencia Apache 2.0. El nombre sugiere un ajuste orientado a matematicas y potencialmente a contenido en ucraniano ("uk"), aunque la model card solo declara ingles como idioma y no aporta detalles sobre el dataset de entrenamiento.

El modelo conserva la arquitectura multimodal de Gemma 3, con pipeline image-text-to-text, lo que implica que mantiene la capacidad de procesar imagenes ademas de texto. Cuenta con 4.300.079.472 parametros totales (aproximadamente 4,3 mil millones) y un repositorio de 8,6 GB en formato safetensors, coherente con pesos en precision bf16/fp16.

La relevancia de esta ficha es limitada: se trata de una publicacion sin descargas ni interacciones, sin documentacion tecnica propia y sin resultados de evaluacion publicados. Resulta util unicamente como punto de partida para quien quiera reproducir o continuar el ajuste, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 3), segun el modelo base |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 3 4B soporta contexto largo, pero no se confirma aqui) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 en su variante de 4B, un transformer decoder-only con capacidades multimodales (entrada de imagen y texto). Al tratarse de un finetune, la arquitectura interna no se modifica respecto al modelo base; lo que cambia son los pesos ajustados.

El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, segun declara la model card, lo que indica un ajuste fino supervisado (SFT) eficiente en memoria. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO, ni hiperparametros. El sufijo "math-pot" del nombre sugiere un enfoque en matematicas, pero no hay evidencia documentada en la informacion disponible.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base MamayLM-Gemma-3-4B-IT.
- Procesamiento de imagen y texto (pipeline image-text-to-text), por herencia de Gemma 3.
- Razonamiento y matematicas: presumiblemente reforzado por el ajuste, aunque no hay evaluacion que lo confirme.
- Soporte multilingue: la model card solo declara ingles; el modelo base MamayLM esta orientado a bulgaro e ingles, pero no se confirma en este finetune.
- Tool calling / function calling: no documentado en la informacion disponible.
- Modo thinking o razonamiento explicito: no documentado.
- Capacidades de agente multi-paso: no documentadas.

## Casos de uso

- Experimentacion academica con finetunes de Gemma 3: util para estudiar como un SFT con Unsloth altera el comportamiento del modelo base en tareas de matematicas, comparando salidas antes y despues del ajuste.
- Generacion de explicaciones matematicas paso a paso: si el ajuste cumple lo que sugiere el nombre, podria emplearse para resolver y explicar problemas aritmeticos o algebraicos basicos en entornos educativos de prueba.
- Prototipado rapido de asistentes conversacionales: al ser un modelo de 4,3B, cabe en GPUs de consumo y permite iterar en local sin coste de API.
- Procesamiento de documentos con imagenes: gracias a la entrada multimodal heredada, puede extraer y razonar sobre contenido de capturas o diagramas simples.
- Base para nuevos ajustes: sirve como punto de partida (continued pretraining o SFT adicional) para quien quiera especializar aun mas el modelo en un dominio concreto.
- Evaluacion comparativa de tecnicas de entrenamiento: permite medir el impacto de Unsloth + TRL frente a otros pipelines sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 9-10 GB solo para pesos, mas overhead de activaciones y KV cache (tipicamente 12-16 GB en total para contextos moderados).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 5-6 GB; en 4 bits, alrededor de 3-4 GB (requiere convertir los pesos, ya que el repo solo incluye safetensors).
- GPU recomendadas: A100 40GB, H100, L40S para despliegue en produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16, y en tarjetas de 8 GB si se cuantiza.
- Opciones de despliegue: transformers, vLLM, TGI (el tag text-generation-inference esta presente), llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MamayLM-4B-uk-math-pot (este) | 4,3B | no disponible | Apache 2.0 | Finetune sin evaluacion publicada |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | ~4,3B | no disponible | no disponible | Modelo base, orientado a bulgaro e ingles |
| google/gemma-3-4b-it | ~4,3B | contexto largo (segun Google) | Gemma Terms of Use | Modelo original de Google, con evaluacion publica |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Apache 2.0 | Alternativa de tamano similar con benchmarks publicados |

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no hay datos de dataset, hiperparametros ni evaluacion, lo que impide validar la calidad del ajuste.
- Riesgo de olvido catastrofico (catastrophic forgetting): un SFT agresivo sobre un modelo de 4B puede degradar capacidades generales del modelo base.
- Sesgos: no evaluados; se heredan los del modelo base Gemma 3 y los del dataset de ajuste, desconocido.
- Riesgo de alucinacion: alto en tareas matematicas si el ajuste no fue riguroso; sin benchmarks no hay forma de cuantificarlo.
- Idioma: la model card solo declara ingles; el uso en castellano o ucraniano no esta garantizado pese al sufijo "uk".
- Licencia: Apache 2.0 declarada, pero al derivar de Gemma 3 conviene verificar la compatibilidad con los terminos de uso de Gemma antes de un despliegue comercial.
- Produccion: no recomendado sin evaluacion previa propia; el modelo tiene cero descargas y cero likes en el momento de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/nastyashopska/MamayLM-4B-uk-math-pot
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Unsloth: https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
