# jamescaden/DudZ-1.5B-DeepSeek-Qwen-Experimental

## Resumen

DudZ-1.5B-DeepSeek-Qwen-Experimental es un modelo de lenguaje de 1.777 millones de parametros resultante de la interpolacion de pesos (merge) entre dos checkpoints de 1.5B: el modelo de razonamiento DeepSeek-R1-Distill-Qwen-1.5B y el modelo matematico de instrucciones Qwen2.5-Math-1.5B-Instruct. Lo publica el autor jamescaden (identificado en la model card como DudZ) bajo licencia Apache 2.0.

El modelo busca combinar el razonamiento paso a paso del distill de DeepSeek con el entrenamiento especifico en matematicas de Qwen, evaluando tres proporciones de mezcla (25 %, 50 % y 75 % de DeepSeek). Segun el estudio del autor, la mezcla 50/50 obtuvo el mejor resultado en un conjunto de 134 preguntas (74 aciertos, frente a 66 del Qwen Math Instruct y 62 del DeepSeek R1 Distill), aunque el propio autor advierte de que la muestra es demasiado pequena para establecer una ventaja general.

Es relevante ahora como ejemplo de merge de pesos sin entrenamiento adicional que conserva el tokenizador y la plantilla de chat de Qwen, con distribucion en Transformers (safetensors) y en GGUF para ejecucion en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (densa, sin MoE) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (segun la model card) |
| Tipos de cuantizacion | BF16 y Q8_0 (GGUF); pesos nativos en BF16/safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (conserva aviso MIT de DeepSeek) |
| Formato de pesos | safetensors (Transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2, heredada de Qwen2.5-Math-1.5B-Instruct: un transformer decoder-only denso con atencion por grupos (GQA), RoPE y tokenizador propio de Qwen. No hay datos disponibles sobre la composicion exacta de las capas ni sobre el detalle de atencion mas alla de lo que indica el modelo base. El contexto efectivo declarado es de 4.096 tokens, con plantilla de chat de Qwen.

No hubo entrenamiento adicional: el modelo se produjo por interpolacion de los dos checkpoints en BF16, mezclando en float32 y redondeando una sola vez a BF16. Los pesos de entrada y de salida se mezclaron por separado, y se preservaron los valores de Qwen para los 7 IDs de control en conflicto y las 271 filas de padding de los dos tensores de vocabulario. El autor genero tres variantes (25 %, 50 % y 75 % de DeepSeek) y solo la 50/50 se convirtio a GGUF (en BF16 y Q8_0). La evaluacion se hizo con 120 preguntas tipo test y 14 de respuesta libre (limite de 768 tokens y decodificacion greedy), seleccionando la mezcla con 67 preguntas antes de puntuar las otras 67. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto en espanol e ingles (idiomas no declarados explicitamente en los metadatos).
- Razonamiento paso a paso, apoyado en la parte DeepSeek de la mezcla.
- Resolucion de problemas matematicos, apoyada en Qwen2.5-Math.
- Preguntas tipo test y respuesta libre con formato instruct.
- Soporte de conversacion multi-turno con plantilla de chat Qwen.
- Ejecucion en formato GGUF (llama.cpp) y en Transformers con safetensors.
- No se documenta tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Evaluacion de merges de pesos: sirve para replicar el estudio del autor y comparar las mezclas 25/50/75 % en un mismo entorno de ejecucion.
- Practica con problemas matematicos de nivel escolar y olimpiado: el modelo combina el sesgo matematico de Qwen con el razonamiento de DeepSeek para resolver ejercicios con pasos intermedios.
- Generacion de ejercicios tipo test: puede producir preguntas de opcion multiple y soluciones sobre temas matematicos y logicos.
- Prototipado rapido en Transformers: el checkpoint raiz incluye configuracion y tokenizador propios, sin necesidad de cargar los modelos base.
- Inferencia local en una sola GPU de consumo: la variante Q8_0 GGUF de 1.895 GB cabe en GPUs con 4-6 GB de VRAM (por ejemplo RTX 3060 o RTX 4060) mediante llama.cpp.
- Experimento de comparacion de formatos: las variantes BF16 y Q8_0 permiten medir la perdida de precision en el mismo motor (el autor reporta 345 tokens/s con BF16 y 458 tokens/s con Q8_0 en una RTX 5090).
- Benchmarking interno de pipelines de razonamiento: util para comprobar si una mezcla pequena mejora sobre un modelo de 1.5B de razonamiento en una tarea concreta.

## Benchmarks y rendimiento

Resultados del estudio del autor sobre 134 preguntas (67 de seleccion y 67 de hold-out), decodificacion greedy, en Transformers salvo las dos ultimas filas, que usaron llama.cpp en una RTX 5090:

| Modelo | Seleccion /67 | Hold-out /67 | Total /134 | Tokens/s (decodificacion en caliente) |
|---|---:|---:|---:|---:|
| Qwen Math Instruct | 33 | 33 | 66 | 38,34 |
| DeepSeek R1 Distill | 32 | 30 | 62 | 40,05 |
| 25 % DeepSeek | 34 | 36 | 70 | 42,48 |
| 50 % DeepSeek | 37 | 37 | 74 | 48,52 |
| 75 % DeepSeek | 35 | 35 | 70 | 36,36 |
| 50 % GGUF BF16 | 37 | 37 | 74 | 345,40 |
| 50 % GGUF Q8_0 | 36 | 38 | 74 | 457,80 |

El autor senala que la muestra es demasiado pequena para establecer una ventaja general y que Q8_0 gano una respuesta correcta y perdio otra respecto al modelo nativo. No hay datos de MMLU, HumanEval ni GSM8K en la informacion proporcionada.

## Requisitos de hardware

- VRAM para BF16: aproximadamente 3,6 GB solo de pesos (el fichero BF16 GGUF pesa 3.560 GB), mas activaciones y contexto; en la practica, entre 4 y 5 GB para 4.096 tokens de contexto.
- VRAM para Q8_0: aproximadamente 1,9 GB de pesos (1.895 GB), mas activaciones; cabe en GPUs de 4-6 GB.
- GPU recomendadas: RTX 5090, RTX 4090, RTX 3090, RTX 4080, RTX 4070 y cualquier A100, H100 o L40S para produccion.
- GPU de consumo: cabe en RTX 4060, RTX 3060 12 GB y GPUs con 6 GB o mas en cuantizacion Q8_0; en 4 GB con cuidado de la memoria de contexto.
- Despliegue: transformers para los pesos safetensors; llama.cpp para los GGUF; compatible con text-generation-inference y vLLM al ser arquitectura Qwen2.
- Latencia y throughput: el autor reporta 38-48 tokens/s en Transformers con greedy decoding y 345-458 tokens/s con llama.cpp en una RTX 5090 (excluyendo carga y prefill).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultados en el estudio (sobre 134) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| DudZ 1.5B DeepSeek x Qwen (50/50) | 1,777B | 4.096 | 74/134 | Apache 2.0 (origen MIT de DeepSeek) | Hugging Face, GGUF y safetensors |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | 4.096 | 66/134 | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en esta ficha | 62/134 | MIT | Hugging Face |
| Variante 25 % / 75 % DeepSeek | 1,777B | 4.096 | 70/134 cada una | Apache 2.0 | Hugging Face (subcarpetas variants) |

Las cifras de los modelos base provienen del estudio del autor, no de evaluaciones independientes. El modelo DudZ se diferencia por ser un merge sin entrenamiento adicional; el resto de comparativas frente a modelos de otra familia (Llama 3.2 1B, Gemma 2 2B, SmolLM2 1.7B) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El numero de preguntas evaluadas (134) es pequeno y el propio autor reconoce que no permite conclusiones generales.
- Riesgo de alucinacion en calculos matematicos: el autor recomienda verificar los resultados de forma independiente.
- La cuantizacion Q8_0 es lossy; el cambio de precision puede alterar respuestas concretas.
- No se declaran los idiomas soportados; el modelo hereda el comportamiento de Qwen, pero no hay confirmacion en los metadatos.
- La redundancia de almacenar entrada y salida por separado eleva el numero de parametros (1,777B) por encima del modelo base de 1,5B.
- No se documenta el mapa completo de la variante 25 % ni de la 75 % en GGUF (solo se convirtio la 50/50).
- La model card marca `inference: false`, por lo que puede no estar soportado en el endpoint de inferencia de Hugging Face.
- Aunque la licencia es Apache 2.0, se debe conservar el aviso de licencia de Qwen y la licencia MIT de DeepSeek al redistribuir.
- El autor indica que ni Qwen ni DeepSeek endorsan el estudio.
- Modelo experimental: no se recomienda su uso en produccion sin evaluacion propia sobre el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/jamescaden/DudZ-1.5B-DeepSeek-Qwen-Experimental
- DeepSeek-R1-Distill-Qwen-1.5B (modelo base): https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Qwen2.5-Math-1.5B-Instruct (modelo base): https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
- Release relacionado: https://huggingface.co/jamescaden/Kestrel-Osmium-1.5B
