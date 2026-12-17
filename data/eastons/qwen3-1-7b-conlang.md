# EastonS/qwen3-1.7b-conlang

## Resumen

EastonS/qwen3-1.7b-conlang es un ajuste fino del modelo Qwen/Qwen3-1.7B orientado a la resolucion de acertijos de traduccion en lenguas inventadas (conlangs). El autor aplica dos etapas: primero un ajuste supervisado con LoRA sobre 8.223 trazas de razonamiento correctas generadas por modelos mayores (gpt-oss-120b y DeepSeek-V4.1-Flash), y despues 230 pasos de aprendizaje por refuerzo con GRPO sobre acertijos generados al vuelo. El resultado es un modelo de 1.700 millones de parametros con licencia Apache 2.0 y ventana de contexto de 32.768 tokens (heredada de Qwen3-1.7B).

El problema que aborda es el razonamiento linguistico de un solo disparo: cada acertijo trae un idioma creado para esa prueba, presentado como un esbozo gramatical con tres frases de ejemplo (modo grammar) o como 8 a 16 frases sin explicacion (modo olympiad), y el modelo debe traducir una frase hacia o desde ese idioma. Es relevante porque demuestra que un modelo pequeno puede mejorar sustancialmente en una tarea de razonamiento estructurado mediante destilacion de trazas y RL con recompensa binaria, pasando de 0,4 % de acierto en el modelo base a 14,6 % en el ajustado.

El modelo se distribuye como adaptador LoRA fusionado en safetensors, con el adaptador RL separado en `rl-adapter/`, y esta pensado para investigacion en razonamiento, destilacion y aprendizaje por refuerzo aplicado a linguistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste con LoRA r=32, alpha=64 sobre proyecciones q/k/v/o y gate/up/down |
| Parametros totales | 1.700 millones (heredados de Qwen/Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen3-1.7B; el entrenamiento SFT filtro trazas a 8.192 tokens) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizacion de transformers/vLLM al ser safetensors en bfloat16 |
| Idiomas soportados | en (ingles); los acertijos incluyen lenguas inventadas escritas en alfabeto latino, hebreo y arabe |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado) + adaptador PEFT en `rl-adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only con modo de razonamiento (etiquetas think) y plantilla de chat propia. El ajuste se hizo en dos fases. La primera, SFT con LoRA (rango 32, alpha 64, dropout 0,05) sobre 8.223 trazas de 8.722 disponibles, que suman 22.097.491 tokens, de los cuales 16.637.218 son razonamiento y respuesta. Por modo, 8.173 trazas son de grammar y solo 50 de olympiad, porque las trazas de olympiad son mas largas y pocas caben en 8.192 tokens. La perdida se calcula solo sobre el turno del asistente. Se optimizo con AdamW, learning rate 0,0002 con 11 pasos de warmup y decaimiento coseno, 374 pasos de 22 ejemplos, clipping de gradiente 1,0 y precision mixta fp16 con base congelada, en 2x Tesla T4 durante 3,5 horas. La perdida bajo de 2,220 en el primer paso a 1,062 en los ultimos 20.

La segunda fase aplico 230 pasos de RL con GRPO sobre acertijos generados de nuevo, con recompensa 1 por respuesta correcta y 0 en caso contrario, usando el repositorio conlang-rl (commit `aebb398`) con `--no-answer-reward 0 --forced-penalty 0`. El adaptador RL se guarda en `rl-adapter/` y `model.safetensors` es ese adaptador fusionado en los pesos de `v1-sft`. La actualizacion RL es pequena (aproximadamente 0,07 % del tamano de cada peso) y bfloat16 no la retiene por completo: en una respuesta de 600 tokens el archivo fusionado mueve los log-probabilities en torno al 77 % de lo que mueve el adaptador, aunque puntua igual que este en la evaluacion.

## Capacidades

- Generacion de texto y razonamiento en modo think con etiquetas think, heredado de Qwen3-1.7B.
- Traduccion de frases hacia y desde lenguas inventadas presentadas como esbozo gramatical o como conjunto de ejemplos.
- Procesamiento de lenguas inventadas escritas en alfabeto latino, hebreo y arabe sin vocales.
- Razonamiento multi-paso dentro de un unico turno, con trazas de hasta 7.168 tokens nuevos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles como idioma natural; los acertijos incluyen lenguas construidas.
- Capacidades especiales: modo de razonamiento activable por plantilla de chat, formato de respuesta con etiqueta `<answer>`.

## Casos de uso

- Investigacion en destilacion de razonamiento: el modelo sirve como caso de estudio reproducible de como destilar trazas de modelos mayores (gpt-oss-120b, DeepSeek-V4.1-Flash) a un modelo de 1.700 millones y medir la ganancia con y sin RL.
- Evaluacion de metodos de RL con recompensa binaria: el repositorio conlang-rl y el adaptador RL permiten reproducir el ciclo GRPO sobre una tarea verificable automaticamente, util para comparar variantes de recompensa o de numero de pasos.
- Benchmark de razonamiento linguistico: el modelo puede usarse como linea base en la tarea Kaggle Conlang Translation Puzzles, con 240 acertijos de test y un checker objetivo.
- Experimentos de linguistica computacional: analizar como un modelo pequeno infiere reglas gramaticales a partir de tres frases de ejemplo o de 8 a 16 ejemplos sin explicacion.
- Generacion de datos sinteticos de razonamiento: las trazas del modelo ajustado pueden servir como material de partida para filtrar y ampliar conjuntos de entrenamiento en tareas de traduccion inventada.
- Demostracion interactiva: el Space read-an-invented-language permite comparar la traduccion del usuario con la del modelo sobre un idioma generado al momento, util en docencia o divulgacion.

## Benchmarks y rendimiento

Resultados sobre los 240 acertijos del split de test de EastonS/conlang-translation-puzzles (tarea Kaggle Conlang Translation Puzzles), con prompt identico, temperatura 0,6, top-p 0,95, top-k 20, hasta 7.168 tokens nuevos, 2 muestras por acertijo, en una RTX 5070 Ti con vLLM en bfloat16. El intervalo de confianza es del 95 % por acertijo.

| Metrica | Qwen3-1.7B | SFT (`v1-sft`) | SFT + RL adapter | `model.safetensors` (fusionado) |
|---|---|---|---|---|
| Overall | 0,004 ± 0,006 | 0,110 ± 0,035 | 0,133 ± 0,037 | 0,146 ± 0,040 |
| Grammar mode | 0,008 | 0,221 | 0,267 | 0,292 |
| Olympiad mode | 0,000 | 0,000 | 0,000 | 0,000 |
| Latin script | 0,008 | 0,204 | 0,213 | 0,229 |
| Hebrew script | 0,000 | 0,008 | 0,058 | 0,058 |
| Arabic script | 0,000 | 0,025 | 0,050 | 0,067 |
| Into the language | 0,000 | 0,092 | 0,083 | 0,104 |
| Into English | 0,008 | 0,129 | 0,183 | 0,188 |
| Uso de la etiqueta `<answer>` | 79 % | 76 % | 69 % | 76 % |
| Cierre del razonamiento | 92 % | 76 % | 70 % | 76 % |
| Limite de tokens alcanzado | 9 % | 24 % | 31 % | 24 % |
| Tokens de salida (mediana) | 4.609 | 3.333 | 5.021 | 4.295 |

Comparaciones del autor: el archivo fusionado mejora en +3,5 puntos sobre `v1-sft` (IC 95 % +0,8 a +6,3; 24 acertijos mejor, 8 peor). El adaptador RL sobre `v1-sft` suma +2,3 puntos (IC 95 % -0,2 a +4,8; 21 mejor, 9 peor). Las dos versiones RL difieren en 1,2 puntos (IC 95 % -1,3 a +3,8), dentro del ruido. El SFT aporta +10,6 puntos (IC 95 % ±3,4) sobre Qwen3-1.7B. Como referencia de escala, gemini-3.8-flash obtuvo 0,733 en los mismos 240 acertijos con una muestra por acertijo. La misma receta SFT sobre Qwen3-0.6B (EastonS/qwen3-0.6b-conlang) paso de 0,000 a 0,069.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,4 GB en bfloat16 para 1.700 millones de parametros; aproximadamente 1,8 GB en cuantizacion de 8 bits y en torno a 1 GB en 4 bits, sin contar el KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; el autor evaluo con una RTX 5070 Ti con vLLM en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas para bfloat16 y margen de contexto.
- Opciones de despliegue: vLLM (usado por el autor), transformers con PEFT para cargar `rl-adapter/`, y text-generation-inference segun los tags del repositorio; llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible. La evaluacion uso hasta 7.168 tokens nuevos por muestra y 2 muestras por acertijo en 240 acertijos, pero no se publican tiempos por token ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall en el benchmark (240 acertijos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-1.7B (base) | 1.700 M | 32.768 | 0,004 ± 0,006 | Apache 2.0 | Hugging Face |
| EastonS/qwen3-1.7b-conlang (`v1-sft`) | 1.700 M | 32.768 | 0,110 ± 0,035 | Apache 2.0 | Hugging Face |
| EastonS/qwen3-1.7b-conlang (fusionado) | 1.700 M | 32.768 | 0,146 ± 0,040 | Apache 2.0 | Hugging Face |
| EastonS/qwen3-0.6b-conlang | 600 M | no disponible | 0,069 | Apache 2.0 | Hugging Face |
| gemini-3.8-flash (referencia cerrada) | no disponible | no disponible | 0,733 (1 muestra) | propietaria | API |

## Limitaciones y advertencias

- El rendimiento en modo olympiad es 0,000 en todas las variantes: el modelo no resuelve acertijos sin esbozo gramatical, y solo 50 de las 8.223 trazas de SFT eran de ese modo.
- El acierto global es bajo (14,6 %), muy lejos de modelos grandes como gemini-3.8-flash (73,3 %); no es apto para traduccion fiable en produccion.
- El 24 % de las muestras alcanza el limite de 7.168 tokens y el 76 % cierra el razonamiento; una respuesta sin cierre cuenta como incorrecta.
- El checkpoint RL (paso 230) se eligio tras puntuar varios checkpoints sobre los mismos 240 acertijos de test, lo que infla ligeramente el resultado; ademas cada puntuacion es una unica ejecucion de 2 muestras por acertijo.
- La fusion del adaptador RL en bfloat16 pierde parte de la actualizacion (aproximadamente 23 % en log-probabilities sobre una respuesta de 600 tokens), aunque la evaluacion no muestra diferencia significativa frente al adaptador.
- Los acertijos usan lenguas inventadas escritas en alfabeto latino, hebreo y arabe; el modelo no esta entrenado para traduccion entre idiomas naturales.
- El idioma natural soportado es solo ingles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B impone sus propios terminos, que deben revisarse antes de desplegar.
- Sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EastonS/qwen3-1.7b-conlang
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de trazas de razonamiento: https://huggingface.co/datasets/EastonS/conlang-reasoning-traces
- Dataset de acertijos de traduccion: https://huggingface.co/datasets/EastonS/conlang-translation-puzzles
- Rama SFT: https://huggingface.co/EastonS/qwen3-1.7b-conlang/tree/v1-sft
- Repositorio de RL: https://github.com/EastonSell/conlang-rl
- Demo en Spaces: https://huggingface.co/spaces/EastonS/read-an-invented-language
- Tarea de benchmark en Kaggle: https://www.kaggle.com/benchmarks/tasks/eastonsell/conlang-translation-puzzles
- Modelo hermano de 0.6B: https://huggingface.co/EastonS/qwen3-0.6b-conlang
