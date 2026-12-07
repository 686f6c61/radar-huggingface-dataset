# Nayil97/smollm2-360m-alpaca-lora

## Resumen

SmolLM2-360M + Alpaca LoRA es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base HuggingFaceTB/SmolLM2-360M, no sobre la variante instruct. Lo publica el usuario Nayil97 en Hugging Face como un ejercicio de practica ("Day 2 practice run"), con el objetivo declarado de ensenar al modelo base a responder a una instruccion una sola vez y detenerse, en lugar de continuar generando texto indefinidamente.

El adaptador se entrena con 5.000 ejemplos del dataset yahma/alpaca-cleaned y 200 ejemplos reservados para evaluacion, usando TRL SFTTrainer con LoRA de rango 16 y alpha 32 aplicado a todas las capas lineales. El entrenamiento es deliberadamente modesto: una sola epoca, batch size 8 y learning rate 2e-4, completado en 236,1 segundos en una RTX 3090 con un pico de memoria de 1,42 GB.

Su relevancia es acotada y de caracter didactico: no es un modelo de produccion ni compite con los instruct oficiales de la familia SmolLM2. Sirve como referencia reproducible de como un adaptador LoRA pequeno modifica el comportamiento de parada de un modelo base de 360 millones de parametros, y como ejemplo de evaluacion cuantitativa del efecto del fine-tuning (mejora de la tasa de respuestas que terminan solas del 0,0% al 62,0%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only SmolLM2-360M |
| Parametros totales | 360M en el modelo base; el adaptador LoRA no declara recuento propio (rango 16, alpha 32, todas las capas lineales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base SmolLM2-360M) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-360M, un transformer decoder-only de 360 millones de parametros desarrollado por Hugging Face. La tecnica es LoRA con rango 16, alpha 32 y aplicacion a todas las capas lineales, entrenada mediante TRL SFTTrainer con la perdida calculada unicamente sobre la respuesta (loss on the answer only). El dataset es yahma/alpaca-cleaned, con 5.000 ejemplos de entrenamiento y 200 reservados para evaluacion; se usa una epoca, batch size 8, learning rate 2e-4 (625 pasos) y semilla 42.

El entrenamiento se ejecuto en una RTX 3090 en 236,1 segundos con un pico de 1,42 GB de memoria. La innovacion tecnica es minima y de naturaleza practica: el objetivo no es mejorar capacidades cognitivas del modelo, sino corregir el comportamiento de parada del modelo base, que al no ser instruct tiende a continuar generando hasta agotar el limite de tokens. Los resultados en los 200 ejemplos no vistos muestran una reduccion de la perdida de evaluacion de 1,4134 a 1,2255, un aumento de la tasa de respuestas que terminan solas (limite de 200 tokens) del 0,0% al 62,0%, y una reduccion de la longitud media de respuesta de 138 a 87 palabras. El autor reporta una segunda ejecucion con la misma configuracion que dio perdida 1,2251 y 65,5% de parada, atribuyendo las diferencias a la variabilidad normal de la GPU pese a la semilla fija.

## Capacidades

- Generacion de texto condicionada a instrucciones en formato Alpaca (### Instruction / ### Response).
- Respuesta a instrucciones de un solo turno, con tendencia aprendida a detenerse tras completar la respuesta (62,0% de paradas autonomas en evaluacion).
- Reduccion de la verbosidad respecto al modelo base (de 138 a 87 palabras de media).
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues especificas; los idiomas soportados figuran como no disponibles.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.
- Capacidad de razonamiento, codigo y matematicas: no evaluada en la informacion proporcionada.

## Casos de uso

- Experimentacion docente y aprendizaje de PEFT: el repositorio incluye el `train.py` y una configuracion reproducible (rango, alpha, learning rate, semilla) que permite replicar el entrenamiento en una unica GPU de consumo en menos de cuatro minutos.
- Prototipado de asistentes de instrucciones simples en entornos con recursos muy limitados: al ocupar el modelo base 360M de parametros y requerir el adaptador apenas 1,42 GB de pico durante el entrenamiento, es viable en portatiles con GPU modesta para demos de formato Alpaca.
- Estudio del comportamiento de parada en modelos base: sirve como caso controlado para medir como un LoRA pequeno cambia la tasa de terminacion autonoma (de 0,0% a 62,0%), util en investigacion sobre calibracion de longitud de respuesta.
- Generacion de texto offline en dispositivos de borde: el tamano reducido del modelo base permite ejecucion local en CPU o GPU integrada para tareas de completado breve, aunque la calidad no esta validada en la informacion disponible.
- Base para iteraciones de fine-tuning: el adaptador puede servir como punto de partida para experimentos posteriores con mas datos o mas epocas, dado que el autor lo presenta explicitamente como practica y no como modelo final.
- Evaluacion comparativa de tecnicas de SFT: la publicacion de metricas antes/despues (perdida, tasa de parada, longitud media) permite usar el adaptador como referencia en estudios sobre loss enmascarada solo en la respuesta.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de evaluacion interna sobre 200 ejemplos no vistos de yahma/alpaca-cleaned, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Antes (modelo base) | Despues (con LoRA) |
|---|---|---|
| Perdida de evaluacion | 1,4134 | 1,2255 |
| Respuestas que terminan solas (limite 200 tokens) | 0,0% | 62,0% |
| Longitud media de respuesta (palabras) | 138 | 87 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el adaptador LoRA es minimo; el modelo base SmolLM2-360M en precision completa ocupa aproximadamente 0,7 GB en fp16 y menos de 0,4 GB en cuantizacion de 4 bits. Cifras estimadas a partir del tamano del modelo; no verificadas en la informacion proporcionada.
- Entrenamiento: 1,42 GB de pico de memoria en una RTX 3090 segun el autor, con 236,1 segundos de duracion para una epoca y 625 pasos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para entrenamiento segun la configuracion reportada; para inferencia cabe en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU.
- Despliegue: el autor documenta el uso con `peft.PeftModel` y `transformers.AutoModelForCausalLM`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; al ser un adaptador PEFT, requeriria fusion con el modelo base o carga dinamica via PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nayil97/smollm2-360m-alpaca-lora | 360M (base) + adaptador LoRA | no disponible | LoRA SFT sobre SmolLM2-360M base | apache-2.0 | Hugging Face, 0 descargas, 1 like |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360M | no disponible en la informacion proporcionada | Modelo instruct oficial | apache-2.0 | Hugging Face, ampliamente utilizado |
| HuggingFaceTB/SmolLM2-360M | 360M | no disponible en la informacion proporcionada | Modelo base | apache-2.0 | Hugging Face, ampliamente utilizado |

La comparativa con otras alternativas de la misma categoria no esta disponible en la informacion proporcionada. El adaptador no declara resultados frente a las variantes oficiales de SmolLM2.

## Limitaciones y advertencias

- Modelo de practica declarado por el propio autor ("Day 2 practice run"), no un modelo de produccion; no se recomienda su uso en sistemas reales sin evaluacion adicional.
- Se construye sobre el modelo base, no sobre la variante instruct, por lo que hereda las limitaciones de conocimiento y alineacion del base.
- Tasa de parada autonoma del 62,0%: un 38% de las respuestas siguen sin terminar por si solas dentro del limite de 200 tokens, lo que exige truncado externo en produccion.
- Entrenado con solo 5.000 ejemplos y una epoca; riesgo elevado de sobreajuste al formato Alpaca y de baja generalizacion fuera de ese estilo de prompt.
- Riesgo de alucinacion no evaluado en la informacion proporcionada; al ser un modelo de 360M, la fiabilidad factua es previsiblemente baja.
- Idiomas soportados no declarados; el dataset Alpaca esta mayoritariamente en ingles, por lo que el comportamiento en castellano no esta validado.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base SmolLM2-360M, que es apache-2.0.
- El repositorio figura con 0 descargas y 1 like, y el tamano reportado es 0,0 GB; conviene verificar la integridad de los pesos antes de usarlo.
- No se declaran capacidades de tool calling, agentes ni vision; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Nayil97/smollm2-360m-alpaca-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Dataset de entrenamiento: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Repositorio del codigo de entrenamiento: `train.py` incluido en el propio repositorio de Hugging Face del adaptador
- Paper, blog, demo o repositorio adicional: no disponibles en la informacion proporcionada
