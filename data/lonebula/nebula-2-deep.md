# LoNebula/Nebula-2-deep

## Resumen

Nebula-2-deep es un checkpoint candidato de Nebula 2.0, un modelo de lenguaje base bilingue japones-ingles de aproximadamente 76 millones de parametros desarrollado por LoNebula (Nebou Rocket). Se trata de un decoder estilo Qwen3 con QK-norm, 30 capas, dimension oculta de 384 y un vocabulario de 64.000 tokens, entrenado desde cero sobre unos 8.000 millones de tokens. Su relevancia radica en que es un ejemplo de modelo pequeno entrenado integramente con recursos propios y un plan de evaluacion pre-registrado, lo que lo hace interesante para investigacion sobre modelos compactos y para experimentacion en entornos con hardware limitado.

El modelo forma parte de una familia de tres candidatos de arquitectura (deep, wide y mqa) que compiten bajo las reglas de un plan documentado. Este checkpoint concreto corresponde a la variante "deep" (mas capas, menor anchura). No es un modelo instruido ni ajustado por preferencias: es un modelo base de continuacion de texto, pensado como punto de partida para fine-tuning o como objeto de estudio.

La ventana de contexto es de 2.048 tokens, una cifra modesta en comparacion con los modelos actuales, coherente con su tamano y su proposito experimental. La licencia Apache 2.0 permite uso comercial sin restricciones significativas, lo que anade atractivo practico para prototipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Qwen3 con QK-norm |
| Parametros totales | 76.212.864 (76M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Capas | 30 |
| Dimension oculta (d_model) | 384 |
| Cabezas de atencion | 6 (KV: 2) |
| Dimension por cabeza | 64 |
| Tamano del FFN | 1.152 |
| Vocabulario | 64.000 (tied embeddings) |
| Normalizacion | RMSNorm con QK-norm |
| Activacion | SiLU |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de tipo Qwen3, con 30 capas, d_model de 384, 6 cabezas de atencion (2 para claves y valores, es decir, atencion con comparticion de KV), dimension de cabeza 64 y FFN de 1.152. Usa RMSNorm con QK-norm, activacion SiLU y embeddings atados (tied) de 64.000 tokens. No emplea mezcla de expertos ni mecanismos de atencion lineal o hibridos: es un decoder denso convencional.

El entrenamiento se realizo desde cero sobre una mezcla de datos con sesgo hacia el japones (Nebula-1.5 D2, `data/sources-jaheavy.yaml`), en una sola pasada de 8.000 millones de tokens, con 15.265 pasos de batch 256 y secuencias de 2.048 tokens. El optimizador fue AdamW con LR pico de 0,003, schedule WSD (1% warmup, 20% decay) y weight decay 0,1. La funcion de perdida combina entropia cruzada de siguiente token con destilacion de logits desde v15_jaheavy (alpha 0,5, temperatura 2,0), una innovacion que permite transferir conocimiento de un modelo previo durante el preentrenamiento. La composicion del corpus es 55% fineweb-2-edu-japanese, 10% Wikipedia japones, 30% fineweb-edu (ingles), 2% finemath y 2% Wikipedia ingles.

## Capacidades

- Generacion de texto en japones e ingles; el modelo es base, no instruido, por lo que responde a continuaciones de texto mas que a instrucciones.
- Modelado de lenguaje y razonamiento basico derivado del preentrenamiento, sin ajuste supervisado ni RLHF.
- Capacidades matematicas limitadas, apoyadas por el 2% de finemath en el corpus.
- Capacidades bilingues con predominio del japones (65% de los tokens de entrenamiento son japoneses).
- No dispone de soporte de tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No dispone de capacidades de vision ni audio.
- No esta disenado para agentes ni razonamiento multi-paso sin fine-tuning adicional.

## Casos de uso

- Fine-tuning para tareas de generacion de texto en japones: al ser un modelo base bilingue con licencia Apache 2.0, sirve como punto de partida para ajustar clasificadores, resumidores o generadores de texto en japones con datasets propios.
- Prototipado en hardware de consumo: con 76M de parametros y 0,3 GB de pesos, cabe en cualquier GPU consumer e incluso en CPU, lo que permite experimentar con arquitecturas y pipelines sin infraestructura dedicada.
- Investigacion sobre destilacion de logits: el modelo incorpora destilacion durante el preentrenamiento, por lo que es un caso de estudio util para reproducir o analizar esta tecnica en modelos pequenos.
- Generacion de texto asistida en entornos embebidos: su tamano reducido permite desplegarlo en dispositivos con poca memoria para tareas de autocompletado o generacion de texto corta.
- Educacion y docencia: sirve para ilustrar el ciclo completo de entrenamiento desde cero (tokenizacion, mezcla de datos, schedule WSD, evaluacion por perdida de validacion) en cursos de machine learning.
- Evaluacion comparativa de arquitecturas: junto con Nebula-2-wide y Nebula-2-mqa, permite estudiar el efecto de la profundidad frente a la anchura y la atencion MQA en modelos del mismo presupuesto de computo.
- Traduccion japones-ingles basica tras fine-tuning: el sesgo bilingue del corpus lo hace adecuado como base para tareas de traduccion de dominio acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que este checkpoint no tiene numeros de benchmark porque la evaluacion de 14 tareas se ejecuta antes de la decision de release y se anadira despues. Los unicos datos de rendimiento publicados son las perdidas de validacion sobre 40.260.174 tokens retenidos:

| Split | Loss |
|---|---|
| all | 2,989 |
| en | 3,120 |
| ja | 2,919 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en FP32 (76M parametros x 4 bytes), unos 0,15 GB en FP16/BF16 y menos de 0,1 GB en cuantizacion de 8 bits. En la practica, cualquier GPU con 1-2 GB libres es suficiente.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso GPUs integradas o CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas, incluidas las de gama baja.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (el tag lo indica), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas en el repo). El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo, se espera una latencia muy baja y un throughput alto en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Nebula-2-deep | 76M | 2.048 | ja, en | Apache 2.0 | Base, sin benchmarks publicados |
| Nebula-2-wide | No disponible | No disponible | ja, en | Apache 2.0 | Candidato alternativo de la misma familia |
| Nebula-2-mqa | No disponible | No disponible | ja, en | Apache 2.0 | Candidato con atencion MQA |
| Modelos pequenos tipo Qwen3 (variantes <0,1B) | No disponible en la informacion | No disponible | Multiples | No disponible | Referencia de arquitectura, sin datos concretos aportados |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria. La comparacion mas directa es con los otros dos candidatos de la propia familia Nebula 2.0, cuyas especificaciones completas no estan en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no sigue instrucciones de forma fiable sin fine-tuning supervisado.
- Entrenado solo con 8.000 millones de tokens, por lo que la factualidad en entradas largas y de baja resource es limitada, tal como advierte el autor.
- Riesgo de alucinacion elevado en tareas factuales por el tamano del modelo y la cantidad de datos.
- Ventana de contexto de solo 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Sesgo linguistico hacia el japones (65% del corpus), con menor calidad esperada en ingles.
- No hay benchmarks publicados, por lo que su calidad real en tareas concretas es desconocida.
- No dispone de capacidades de tool calling, agentes ni razonamiento multi-paso.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no ha sido validado para produccion; se recomienda evaluacion propia antes de desplegarlo.
- El checkpoint es un candidato sujeto a las reglas de seleccion de un plan pre-registrado, por lo que podria no ser la version final de Nebula 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LoNebula/Nebula-2-deep
- Checkpoint alternativo Nebula-2-wide: https://huggingface.co/LoNebula/Nebula-2-wide
- Checkpoint alternativo Nebula-2-mqa: https://huggingface.co/LoNebula/Nebula-2-mqa
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset hotchpotch/fineweb-2-edu-japanese: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
