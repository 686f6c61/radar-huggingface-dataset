# fuchang33/Qwen3-4B-GRPO-Addition-LoRA

## Resumen
Qwen3-4B-GRPO-Addition-LoRA es un adaptador LoRA sobre el modelo base Qwen/Qwen3-4B, publicado por el usuario fuchang33. Su objetivo es muy acotado: en modo non-thinking, responder correctamente a sumas de dos digitos del tipo "What is a + b?" produciendo la respuesta final dentro de un limite de 160 tokens nuevos. El adaptador se entrena con GRPO (Group Relative Policy Optimization) mediante TRL, en 8 actualizaciones sobre 4 nucleos de CPU en 64 minutos, lo que da una idea de su coste de entrenamiento.

Su relevancia no esta en obtener una precision aritmetica nueva (el modelo base ya acierta el 100% si se le dan 256 tokens), sino en reducir la longitud de la respuesta: pasa de terminar dentro de 160 tokens en el 30,8% de los casos a hacerlo en el 98,0%, con una media de 102,9 tokens frente a 148,6 del modelo base. Sobre 500 problemas de suma de dos digitos no vistos en entrenamiento, la precision dentro de 160 tokens sube del 33,6% al 98,4%.

El adaptador ocupa 0,1 GB, usa licencia Apache 2.0, solo declara ingles y se distribuye en formato safetensors compatible con PEFT. Es un experimento de investigacion sobre control de longitud mediante RL, no un modelo de proposito general.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B |
| Parametros totales | 4B en el modelo base; rango y dimensiones del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el autor evalua con un limite de 160 tokens nuevos (y 256 en la comparativa) |
| Tipos de cuantizacion | no se distribuyen cuantizaciones; el adaptador se evalua con pesos bfloat16. El base Qwen3-4B admite las cuantizaciones habituales de su ecosistema |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA montado sobre Qwen/Qwen3-4B mediante la libreria PEFT, con relacion `base_model_relation: adapter`. No se modifica la arquitectura del transformer subyacente: el adaptador anade matrices de bajo rango que se aplican sobre la red congelada. La informacion disponible no detalla el rango, los modulos objetivo ni el numero de parametros entrenables del adaptador.

El entrenamiento usa GRPO (reinforcement learning con recompensa relativa por grupo) implementado con TRL, segun el codigo de qwen4-reasoning-lab. Se realizaron 8 actualizaciones en 4 nucleos de CPU durante 64 minutos. La recompensa es una verificacion determinista por reglas: una respuesta se considera correcta si su ultimo `\boxed{}` contiene la suma. No hay model judge. El limite de 160 tokens se elige porque es el punto en el que el Qwen3-4B sin entrenar ya acierta en torno a un 20-33% de los casos; con un limite de 48 tokens el modelo base no acierta ninguna, con lo que todas las respuestas obtendrian la misma recompensa y GRPO no tendria senal comparativa. El conjunto de entrenamiento contiene 2.000 pares de numeros entre 10 y 99; para el test se excluyen todos los pares del entrenamiento en cualquier orden, dejando 4.622 candidatos de los 8.100 posibles, y se muestrean 500 con semilla 12345, los mismos para las tres tallas de la serie.

## Capacidades
- Suma de dos digitos en modo non-thinking: responde a "What is a + b?" para valores entre 10 y 99 con resultado final en `\boxed{}` dentro de 160 tokens.
- Control de longitud: reduce la longitud media de respuesta de 148,6 a 102,9 tokens y aumenta la tasa de respuestas completas dentro de 160 tokens del 30,8% al 98,0%.
- Generacion de texto en ingles heredada del modelo base Qwen3-4B (el adaptador solo modifica el comportamiento en la tarea aritmetica entrenada).
- No hay soporte declarado de tool calling ni function calling en esta ficha.
- No hay soporte declarado de agentes ni de razonamiento multi-paso general; el adaptador es especifico de un unico tipo de problema.
- No hay capacidades de vision, audio ni thinking mode evaluadas; el adaptador se entrena y evalua en modo non-thinking.
- Multilingue: solo en.

## Casos de uso
- Evaluacion de tecnicas de alineacion por RL: sirve como referencia minima y reproducible (8 pasos, CPU, 64 minutos) para medir el efecto de GRPO sobre un comportamiento concreto, la concision de la respuesta.
- Investigacion sobre control de longitud en LLM: permite estudiar por que el modelo base acierta todas las sumas con 256 tokens pero solo el 33,6% dentro de 160, y como el RL corrige ese sesgo de verbosidad.
- Motor aritmetico especializado en entornos con presupuesto de tokens: en un pipeline que necesite sumas de dos digitos y tenga un limite estricto de longitud de salida, el adaptador es mas fiable que el base (98,4% frente a 33,6% en el limite de 160).
- Generacion de datos sinteticos anotados: la salida incluye el desarrollo en pasos y el resultado en `\boxed{}`, verificable automaticamente, lo que facilita producir trazas etiquetadas para entrenar modelos de razonamiento aritmetico.
- Banco de pruebas para verificadores por reglas: el proyecto publica el verificador y todas las respuestas en `eval/`, lo que permite replicar el protocolo de evaluacion en otros modelos.
- Comparativas entre tallas de modelo: el adaptador forma parte de una serie entrenada con el mismo codigo, prompt, recompensa y tasa de aprendizaje sobre Qwen3-0.6B, Qwen3-1.7B y Qwen3-4B, por lo que sirve para estudiar como escala la eficacia de GRPO con el tamano.
- Analisis de errores de aritmetica elemental: los 8 fallos del adaptador en 500 problemas se documentan (4 truncados y 4 con suma incorrecta, varios por un acarreo perdido de 10 o 100), lo que es util para diagnosticar modos de fallo en sumas.

## Benchmarks y rendimiento
Datos declarados por el autor (`verified: false`), decodificacion greedy, modo non-thinking, prompt de entrenamiento y pesos en bfloat16:

| Metrica | Qwen3-4B | Con este adaptador |
|---|---|---|
| Precision dentro de 160 tokens (500 problemas) | 33,6% | 98,4% |
| Intervalo de confianza del 95% | 29,6-37,9% | 96,9-99,2% |
| Respuestas que terminan dentro de 160 tokens | 30,8% | 98,0% |
| Tokens por respuesta (limite 160) | 148,6 | 102,9 |
| Precision dentro de 256 tokens (primeros 100 problemas) | 100,0% | 100,0% |
| Tokens por respuesta (limite 256) | 158,3 | 98,5 |

Base de comparacion de la serie, cada talla evaluada dentro de su propio limite y sobre los mismos 500 problemas no vistos:

| Adaptador | Limite (tokens) | Sin adaptador | Con adaptador |
|---|---|---|---|
| Qwen3-0.6B | 48 | 22,8% | 100,0% |
| Qwen3-1.7B | 96 | 37,2% | 85,6% |
| Qwen3-4B | 160 | 33,6% | 98,4% |

Sonda del autor sobre los primeros 40 problemas del fichero de entrenamiento (greedy) para justificar el limite elegido:

| Limite (tokens) | 48 | 96 | 128 | 160 | 192 | 256 |
|---|---|---|---|---|---|---|
| Aciertos, Qwen3-4B sin entrenar | 0% | 2% | 8% | 20% | 95% | 100% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador pesa 0,1 GB, pero hay que cargar el Qwen3-4B base. En bfloat16 (unos 8 GB de pesos) el consumo en GPU es de aproximadamente 9-10 GB, mas KV cache. En cuantizacion de 4 bits (GGUF Q4) el base ronda los 2,5-3 GB.
- GPU recomendadas: cualquier GPU con al menos 10 GB de VRAM para bfloat16 (RTX 3080/3090, RTX 4060 Ti 16 GB, RTX 4070 Ti, RTX 4090, A100, H100). Con cuantizacion de 4 bits cabe en tarjetas de 4-6 GB.
- Cabe en GPU consumer: si, en RTX 3090/4090 con bfloat16 y en tarjetas de 6-8 GB si se cuantiza el modelo base.
- Opciones de despliegue: carga directa con transformers + PEFT (`AutoModelForCausalLM.from_pretrained` y `PeftModel.from_pretrained`) para servir el adaptador y el base por separado, o fusionar el adaptador con el base y exportar a GGUF para llama.cpp/Ollama, o servir el base junto con el adaptador en vLLM (soporte LoRA) y TGI. La model card solo documenta el flujo transformers + PEFT.
- Latencia y throughput: no disponibles. El entrenamiento se hizo en 8 actualizaciones sobre 4 nucleos de CPU en 64 minutos, pero no se publican datos de inferencia.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B + este adaptador | 4B + LoRA (0,1 GB) | no disponible | 98,4% en 160 tokens; 102,9 tokens/respuesta | Apache 2.0 | Hugging Face, PEFT |
| Qwen/Qwen3-4B (base, modo non-thinking) | 4B | no disponible | 33,6% en 160 tokens; 148,6 tokens/respuesta; 100% en 256 tokens | Apache 2.0 | Hugging Face |
| fuchang33/Qwen3-1.7B-GRPO-Addition-LoRA | 1,7B + LoRA | no disponible | 85,6% en 96 tokens | Apache 2.0 | Hugging Face |
| fuchang33/Qwen3-0.6B-GRPO-Addition-LoRA | 0,6B + LoRA | no disponible | 100,0% en 48 tokens | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Ambito muy restringido: solo se entrena y evalua la suma de dos digitos del 10 al 99 en ingles y en modo non-thinking. No hay garantia de comportamiento correcto en otras operaciones aritmeticas, en numeros de mas de dos digitos, en problemas verbales ni en modo thinking.
- Sobreajuste de formato: la evaluacion se basa en que la respuesta final aparezca en un `\boxed{}` y el verificador solo mira el ultimo; si el modelo produce otro formato, la respuesta se cuenta como incorrecta aunque el calculo sea bueno.
- Los resultados son declarados por el autor y no verificados (`verified: false` en el model-index); los 500 problemas de test son sinteticos y pueden no representar distribuciones reales de usuario.
- Longitud de contexto: no se documenta el contexto maximo del base ni como se comporta el adaptador con prompts largos; las pruebas se limitan a limites de 160 y 256 tokens nuevos.
- Riesgo de alucinacion: el autor documenta 8 fallos en 500 problemas, 4 de ellos truncados y 4 con un resultado erroneo, varios por perdida de acarreo (10 o 100 por debajo del resultado real). En produccion esto implica tasas de error del 1-2% en la tarea especifica.
- Sesgos del modelo base: no hay evaluacion de sesgos ni de seguridad en la informacion disponible; el adaptador no se entrena para corregirlos y los hereda de Qwen3-4B en el resto de tareas.
- Idioma: solo se declara ingles; el prompt utilizado es "What is a + b?" y otros idiomas o plantillas no estan evaluados.
- Licencia: Apache 2.0 para el adaptador; el uso comercial esta permitido siempre que se cumplan las condiciones de Apache 2.0 y la licencia del modelo base.
- Caveats de produccion: el adaptador debe cargarse junto a Qwen3-4B exacto; no es un modelo autonomo. No hay versiones cuantizadas del adaptador publicadas, aunque se puede cuantizar el modelo fusionado. El autor indica que es un resultado de Qwen3 y no de Qwen4, y que los adaptadores Qwen4-35B-A3B aun no se han entrenado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay senal de uso en comunidad ni de mantenimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/fuchang33/Qwen3-4B-GRPO-Addition-LoRA
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Adaptador Qwen3-0.6B de la misma serie: https://huggingface.co/fuchang33/Qwen3-0.6B-GRPO-Addition-LoRA
- Adaptador Qwen3-1.7B de la misma serie: https://huggingface.co/fuchang33/Qwen3-1.7B-GRPO-Addition-LoRA
- Evidencias y scripts de evaluacion: https://huggingface.co/fuchang33/Qwen3-4B-GRPO-Addition-LoRA/blob/main/eval
- Sonda de longitud de respuesta: https://huggingface.co/fuchang33/Qwen3-4B-GRPO-Addition-LoRA/blob/main/eval/probe.json
- Grafica de precision en held-out: https://huggingface.co/fuchang33/Qwen3-4B-GRPO-Addition-LoRA/resolve/main/assets/heldout_accuracy.png
- Grafica de la serie de tres tallas: https://huggingface.co/fuchang33/Qwen3-4B-GRPO-Addition-LoRA/resolve/main/assets/series.png
- Codigo GRPO utilizado: https://github.com/Risingrode/qwen4-reasoning-lab
