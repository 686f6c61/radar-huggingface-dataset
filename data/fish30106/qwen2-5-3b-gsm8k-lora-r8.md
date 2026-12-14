# fish30106/qwen2.5-3b-gsm8k-lora-r8

## Resumen

qwen2.5-3b-gsm8k-lora-r8 es un adaptador LoRA de rango 8 desarrollado por el usuario fish30106 sobre el modelo base Qwen/Qwen2.5-3B. Su proposito es convertir a ese modelo generalista en un solucionador fiable de problemas matematicos de enunciado verbal (estilo GSM8K) mediante razonamiento en cadena cero-shot, sin ejemplos previos en el prompt y sin plantilla de chat. El adaptador anade 14.966.784 parametros entrenables (aproximadamente el 0,5 % del modelo base) distribuidos en 504 tensores en float32, con un peso de repositorio de unos 57 MiB.

La relevancia del adaptador no esta en mejorar la precision bruta del modelo base, sino en normalizar el formato de salida. Qwen2.5-3B en cero-shot solo produce una respuesta parseable en el 47,38 % de los casos y su exactitud estricta con el marcador `####` es del 18,50 %. Con el adaptador, la conformidad de formato sube al 99,32 % y la exactitud estricta al 70,05 %, mientras que la exactitud general apenas varia (69,83 % frente a 70,05 %). Se trata, por tanto, de una pieza de ingenieria orientada a hacer el modelo desplegable en pipelines automatizados de evaluacion y resolucion de problemas matematicos.

El adaptador se publica junto a otras dos variantes del mismo entrenamiento (r=16 en BF16 y QLoRA NF4 r=16), lo que permite comparar el compromiso entre tamano del adaptador y precision. La licencia heredada es qwen-research, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador PEFT LoRA (task_type: CAUSAL_LM) |
| Parametros totales | No disponible para el modelo base; el adaptador suma 14.966.784 parametros entrenables (504 tensores, float32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso max_sequence_length de 512 |
| Tipos de cuantizacion | El adaptador se distribuye en float32; compatible con el modelo base en BF16 y con variantes cuantizadas (existe una version QLoRA NF4 r=16 en la misma familia) |
| Idiomas soportados | Ingles (en) |
| Licencia | qwen-research (heredada de Qwen/Qwen2.5-3B) |
| Formato de pesos | safetensors (adaptador PEFT), libreria peft |
| Rango / alpha / dropout | 8 / 16 / 0,05 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj en los 36 bloques |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B, un transformer decoder-only con 36 bloques. La inyeccion LoRA cubre las siete proyecciones lineales por bloque (atencion y MLP), con rango 8, alpha 16 y dropout 0,05, lo que concentra la adaptacion en las capas de transformacion lineal sin tocar los pesos congelados en BF16. El adaptador se guardo con PEFT 0.22.0.

El entrenamiento uso el split `main` de GSM8K: 7.473 problemas divididos en 6.973 de entrenamiento y 500 de validacion, sin tocar el test oficial de 1.319 problemas. Cada ejemplo consiste en la plantilla `Question: {question}\nLet's solve this step by step.\nAnswer:` seguida de la solucion trabajada del dataset terminada en `#### <numero>`, y la perdida se calcula solo sobre los tokens de la solucion. Se uso el optimizador adamw_torch con tasa de aprendizaje 2e-4, schedule coseno, warmup del 3 %, tamano de lote efectivo 16, longitud maxima 512, una epoca (436 pasos) y semilla 42. El entrenamiento se ejecuto en una NVIDIA L4 con un pico de 13,48 GiB, 34,90 minutos de reloj a 647,6 tokens/s, perdida final de entrenamiento 0,2892 y mejor perdida de validacion 0,2810. No se menciona RLHF ni DPO; es un ajuste supervisado puro sobre soluciones de GSM8K.

## Capacidades

- Generacion de texto y razonamiento matematico en cadena cero-shot sobre problemas de enunciado verbal de nivel escolar.
- Emision consistente del formato `#### <numero>` al final de la solucion (conformidad del 99,32 % en el test de GSM8K).
- Aceptacion de respuestas alternativas en la evaluacion (`\boxed{<numero>}` y "the answer is <number>"), aunque el formato preferente es `####`.
- Generacion conversacional segun el pipeline declarado (text-generation, conversational), aunque el adaptador se entrena sin plantilla de chat.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Evaluacion automatizada de razonamiento matematico: el adaptador convierte a Qwen2.5-3B en un generador fiable de respuestas parseables con `####`, lo que permite montar benchmarks internos de GSM8K o de problemas similares sin postprocesado fragil.
- Tutoria educativa de matematicas: el modelo produce soluciones paso a paso en ingles con un formato estable, adecuado para un asistente que muestre el razonamiento y la respuesta final de forma consistente.
- Generacion de datos sinteticos de razonamiento: al forzar el formato `####` en el 99 % de las salidas, sirve para crear pares pregunta-solucion etiquetados de forma automatica en pipelines de aumento de datos.
- Verificacion de pipelines de evaluacion: con una conformidad de formato tan alta, es util como modelo de referencia para validar extractores de respuesta y comparadores de exactitud en herramientas de evaluacion.
- Prototipado en hardware modesto: el adaptador pesa 57 MiB y se fusiona con un modelo de 3B, por lo que puede desplegarse en una unica GPU consumer para experimentos de investigacion sobre ajuste fino eficiente.
- Comparacion de estrategias de ajuste: al publicarse junto a las variantes r=16 y QLoRA NF4 r=16, sirve como caso de estudio reproducible para medir el compromiso entre rango del adaptador, tamano y precision estadisticamente equivalente.
- Filtrado de problemas en ingestion de datos: puede usarse para resolver y etiquetar lotes de problemas matematicos en ingles antes de incorporarlos a un corpus de entrenamiento mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). GSM8K sobre el test oficial completo (1.319 problemas), cero-shot con la plantilla indicada, decodificacion greedy y `max_new_tokens=384`.

| Modelo | GSM8K EM | Strict `####` EM | Conformidad de formato | WikiText-2 PPL |
|---|---|---|---|---|
| Qwen2.5-3B, 4-shot | 79,00 | 77,86 | 97,42 | 7,66 |
| Qwen2.5-3B, 0-shot | 69,83 | 18,50 | 47,38 | 7,66 |
| Este adaptador, fusionado (BF16) | 70,05 (924/1.319) | 70,05 | 99,32 | 7,69 |
| qwen2.5-3b-gsm8k-lora-r16, fusionado (BF16) | 69,75 (920/1.319) | 69,75 | 99,17 | 7,70 |

Lectura de los datos segun el autor: r=8 y r=16 son estadisticamente equivalentes (70,05 frente a 69,75 EM, 4 problemas de diferencia, McNemar p = 0,8013; equivalencia TOST dentro de ±2 pp con p = 0,0316; perdida de validacion 0,2810 frente a 0,2795). Frente al modelo base cero-shot, la EM solo mejora 0,23 pp, pero la EM estricta con `####` sube de 18,50 a 70,05 y la conformidad de formato de 47,38 a 99,32. El adaptador cero-shot queda 8,95 pp por debajo del modelo base con cuatro ejemplos resueltos en el prompt. El adaptador r=8 no se evaluo sin fusionar en el barrido completo de 1.319 problemas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en float32 ocupa unos 57 MiB; el modelo base de 3B en BF16 requiere aproximadamente 6 GB de VRAM, y en cuantizacion de 4 bits puede bajar a unos 2-3 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento con 13,48 GiB de pico incluyendo estados del optimizador y activaciones), A100, H100 para despliegues de mayor throughput; RTX 4090 y RTX 3090 son suficientes para inferencia en BF16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en BF16 y en tarjetas de 4-6 GB con cuantizacion; el adaptador en si es trivial en tamano.
- Opciones de despliegue: transformers (>=4.56) con peft y accelerate, tal como se documento; tambien es posible fusionar el adaptador y servir el modelo resultante con vLLM, TGI o llama.cpp tras conversion a GGUF (no documentado por el autor para este adaptador).
- Latencia y throughput: no se publican cifras de inferencia; el autor reporta 647,6 tokens/s durante el entrenamiento en una L4, dato no trasladable directamente a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K EM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-3b-gsm8k-lora-r8 (este) | Adaptador de 14,97 M sobre base de 3B | No disponible | 70,05 (0-shot) | qwen-research | Hugging Face |
| qwen2.5-3b-gsm8k-lora-r16 | Adaptador de ~114 MiB sobre base de 3B | No disponible | 69,75 fusionado, 70,51 sin fusionar | qwen-research | Hugging Face |
| qwen2.5-3b-gsm8k-qlora-nf4-r16 | Adaptador de ~114 MiB sobre base de 3B en NF4 | No disponible | 68,01 sin fusionar | qwen-research | Hugging Face |
| Qwen2.5-3B base, 4-shot | 3B | No disponible | 79,00 | qwen-research | Hugging Face |

No se dispone de datos de benchmarks de otros adaptadores GSM8K comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia qwen-research heredada del modelo base restringe el uso comercial; es necesario revisar los terminos de Qwen antes de desplegar en produccion.
- El adaptador solo esta entrenado y evaluado en ingles; su comportamiento en castellano u otros idiomas no esta documentado y probablemente degrade el formato y la precision.
- La precision bruta no supera al modelo base cero-shot (70,05 frente a 69,83 EM) y queda claramente por debajo del base con cuatro ejemplos resueltos (79,00 EM); la mejora real es de formato, no de capacidad matematica.
- El adaptador se entrena sin plantilla de chat; usarlo con plantillas conversacionales puede alterar el formato `####` esperado.
- Riesgo de alucinacion en el razonamiento intermedio: el modelo puede producir cadenas de pasos plausibles con un resultado final incorrecto, y el formato `####` no garantiza correccion.
- La evaluacion se hizo con versiones concretas de transformers (5.24.0), peft (0.22.0) y accelerate (1.16.0); otras versiones no fueron probadas y podrian cambiar el comportamiento.
- El adaptador r=8 no se evaluo sin fusionar sobre el test completo de GSM8K, por lo que su rendimiento en ese modo no esta caracterizado.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false).
- El modelo no documenta soporte de tool calling, agentes ni vision, por lo que no debe asumirse en integraciones que dependan de esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/fish30106/qwen2.5-3b-gsm8k-lora-r8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Paper de Qwen2.5 (arxiv:2412.15115): https://arxiv.org/abs/2412.15115
- Paper de GSM8K (arxiv:2110.14168): https://arxiv.org/abs/2110.14168
