# masoodd/qwen3-8b-roman-urdu-translit

## Resumen

Qwen3-8B Roman Urdu Translit es un adaptador LoRA (QLoRA) sobre el modelo base Qwen3-8B-Base desarrollado por el autor independiente masoodd. Su función es convertir texto escrito en roman urdu —urdu transcrito con el alfabeto latino, por ejemplo "kya aap kal aa sakte hain?"— a la grafía nativa urdu en escritura perso-arábiga ("کیا آپ کل آ سکتے ہیں؟"). No es un modelo de propósito general, sino un ajuste fino especializado en una única tarea de transliteración.

El problema que aborda es concreto: la mayor parte del urdu que circula en redes sociales, chats y foros se escribe en caracteres latinos con convenciones ortográficas inconsistentes, y los modelos abiertos generalistas rinden mal en esa conversión. Según la model card, este adaptador alcanza un 3,6 % de tasa de error de carácter (CER) y un 10,2 % de tasa de error de palabra (WER) sobre 300 frases reservadas del benchmark Dakshina, lo que lo sitúa por delante de todos los modelos abiertos probados hasta 20B de parámetros según el autor.

La relevancia práctica radica en su coste de entrenamiento y despliegue: se entrenó con QLoRA en 68 minutos sobre una única GPU de 16 GB (RTX 4070 Ti SUPER) y puede ejecutarse en hardware de consumo. Al ser un adaptador PEFT, requiere cargar el modelo base Qwen3-8B-Base y aplicar los pesos LoRA encima. La arquitectura subyacente es la de Qwen3-8B (transformer denso), por lo que hereda su ventana de contexto y su tokenizador, aunque el adaptador solo está entrenado para la tarea de transliteración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-8B-Base |
| Parámetros totales | 8B (modelo base); adaptador LoRA r=32, alpha=64, dropout 0,05 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Qwen3-8B-Base) |
| Tipos de cuantización | QLoRA 4-bit (bitsandbytes) para entrenamiento e inferencia en 16 GB; bfloat16 para carga completa |
| Idiomas soportados | ur (roman urdu de entrada, urdu en escritura perso-arábiga de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen3-8B-Base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B-Base, un transformer denso de 8B parámetros. El ajuste se realizó con QLoRA: el modelo base se carga en 4 bits y se entrenan módulos LoRA con rango 32, alpha 64 y dropout 0,05 en todas las proyecciones de atención y MLP. No se modifica la arquitectura del base; el adaptador añade matrices de bajo rango que redirigen el comportamiento hacia la tarea de transliteración.

Los datos de entrenamiento provienen del split de entrenamiento de Dakshina en urdu, complementado con pseudo-frases generadas por alineamiento a nivel de palabra (script `make_lex_train.py`). Las frases de evaluación se reservaron fuera del entrenamiento. Se realizaron 2 épocas con batch 8 y acumulación de 2, learning rate 1,5e-4, durante 68 minutos en una RTX 4070 Ti SUPER de 16 GB. No se menciona RLHF ni DPO; el entrenamiento es supervisado sobre pares roman urdu → urdu. La innovación destacable no es arquitectónica sino metodológica: demostrar que un ajuste LoRA de bajo coste supera a modelos abiertos mucho mayores en una tarea lingüística concreta.

## Capacidades

- Transliteración de roman urdu a escritura urdu perso-arábiga, tarea principal y única para la que está entrenado.
- Generación de texto condicionada por una instrucción de prompt ("Convert this Roman Urdu text into Urdu script. Reply with the Urdu text only.").
- Manejo de frases de estilo enciclopédico (Wikipedia), que es la distribución de los datos de entrenamiento.
- Uso mediante `apply_chat_template` y `PeftModel` con transformers y PEFT.
- Inferencia en 4 bits con bitsandbytes para GPUs de 16 GB.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking específicas del adaptador; el base Qwen3-8B-Base no es un modelo instruct y el adaptador no añade esas funciones.

## Casos de uso

- Normalización de corpus de redes sociales: convertir grandes volúmenes de comentarios y publicaciones en roman urdu a escritura nativa para análisis lingüístico, búsqueda o indexación, aprovechando el bajo CER de 3,6 %.
- Digitalización de contenido de Wikipedia y foros: pasar textos romanizados a urdu estándar para alimentar bases de datos o motores de búsqueda que indexan en escritura perso-arábiga.
- Preprocesado para pipelines de NLP en urdu: usar el adaptador como paso previo de transliteración antes de aplicar modelos de análisis de sentimiento, clasificación o traducción entrenados solo en escritura nativa.
- Herramientas de accesibilidad y teclado: integrar la conversión en un editor o teclado para usuarios que escriben en roman urdu y necesitan la salida en escritura urdu.
- Moderación de contenido multilingüe: normalizar texto roman urdu a escritura nativa para que los clasificadores de toxicidad entrenados en urdu estándar puedan procesarlo.
- Investigación lingüística y evaluación de transliteradores: servir como referencia abierta y reproducible (con paper y leaderboard) para comparar sistemas de transliteración roman urdu → urdu.
- Despliegue en hardware de consumo: ejecutar el adaptador en 4 bits en una GPU de 16 GB para prototipos y demos de bajo coste, o usar la versión pequeña de 1,5B en CPU para pruebas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 300 frases reservadas de Dakshina (intervalos bootstrap del 95 % entre corchetes). No verificados de forma independiente.

| Sistema | Errores de carácter (CER) | Errores de palabra (WER) | Exactamente correctas |
|---|---|---|---|
| Claude Fable 5.2 | 1,4 % [1,2; 1,7] | 6,0 % | 55 % |
| GPT-6 (medium thinking) | 1,6 % [1,3; 1,9] | 6,7 % | 50 % |
| Este modelo (Qwen3-8B + QLoRA) | 3,6 % [3,0; 4,2] | 10,2 % | 37 % |
| Qwen2.5-1.5B + QLoRA (versión pequeña) | 4,7 % [4,1; 5,4] | 12,8 % | 25 % |
| m2m100 418M (Butt et al., 2025) | 7,3 % [6,4; 8,3] | 19,2 % | 14 % |
| gpt-oss 20B | 9,8 % [8,2; 11,6] | 21,3 % | 11 % |
| Qwen3 14B | 9,9 % [8,7; 11,3] | 22,4 % | 9 % |
| Llama 3.1 8B Instruct | 12,5 % [11,0; 14,0] | 25,8 % | 6 % |

Según el autor, la mayor parte de los errores restantes corresponden a letras que el roman urdu no distingue: swad frente a seen, ṭe retrofleja frente a te, y hamza sobre yeh.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB con el base en 4 bits (QLoRA), según la propia model card; en bfloat16 el base de 8B requiere alrededor de 16 GB solo para pesos, más overhead de activaciones.
- GPUs recomendadas: RTX 4070 Ti SUPER (usada en el entrenamiento), RTX 4090, A100, H100 para carga completa en bf16.
- Cabe en GPU de consumo: sí, en 4 bits en GPUs de 16 GB; la versión pequeña de 1,5B funciona en CPU.
- Opciones de despliegue: transformers + PEFT (flujo documentado), bitsandbytes para 4 bits. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador; al ser un adaptador LoRA sobre Qwen3-8B, la compatibilidad con esos motores dependería de su soporte de adaptadores PEFT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (Dakshina) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-8B + QLoRA) | 8B + LoRA r=32 | no disponible | 3,6 % | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-1.5B + QLoRA (versión pequeña del autor) | 1,5B + LoRA | no disponible | 4,7 % | no disponible en la información | Hugging Face; Space en CPU |
| m2m100 418M (Butt et al., 2025) | 418M | no disponible | 7,3 % | no disponible en la información | referencia académica |
| Qwen3 14B (generalista) | 14B | no disponible | 9,9 % | no disponible en la información | Hugging Face |

Frente a los modelos frontera (Claude Fable 5.2 y GPT-6), el adaptador queda a unos 2 puntos de CER, pero es abierto, reproducible y ejecutable en hardware de consumo. Frente a los modelos abiertos generalistas de 8B a 20B, es claramente superior en esta tarea según los datos del autor.

## Limitaciones y advertencias

- Evaluado sobre frases de estilo Wikipedia; el roman urdu coloquial de chat (abreviaturas, mezcla de inglés) es más difícil según el propio autor.
- Los modelos frontera se ejecutaron a través de sus aplicaciones de chat, no de APIs; el autor remite al paper para el método y las salvedades.
- Los resultados del benchmark no están verificados de forma independiente (`verified: false` en el model-index).
- Es un adaptador especializado: no debe usarse como modelo de propósito general, instruct, de código o de razonamiento.
- El base es Qwen3-8B-Base (no instruct), por lo que el formato de prompt y el comportamiento conversacional dependen del adaptador y no de un ajuste de instrucciones general.
- Persisten errores sistemáticos en letras que el roman urdu no distingue (swad/seen, ṭe/te, hamza sobre yeh).
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución y revisarse las condiciones del modelo base Qwen3-8B-Base.
- Riesgo de alucinación en entradas fuera de distribución (texto que no es roman urdu, mezclas de idiomas o ruido), no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masoodd/qwen3-8b-roman-urdu-translit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24719559
- Código y leaderboard: https://github.com/masooddahmedd/roman-urdu-leaderboard
- Demo (Space, modelo de 1,5B en CPU): https://huggingface.co/spaces/masoodd/roman-urdu-translit
- Modelo pequeño relacionado: https://huggingface.co/masoodd/qwen2.5-1.5b-roman-urdu-translit
- Dataset de evaluación: https://huggingface.co/datasets/masoodd/roman-urdu-bench
