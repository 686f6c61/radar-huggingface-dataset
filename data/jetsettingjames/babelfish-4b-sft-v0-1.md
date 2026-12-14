# JetsettingJames/Babelfish-4B-SFT-v0.1

## Resumen

Babelfish-4B-SFT-v0.1 es un adaptador LoRA de tipo PEFT construido sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el autor independiente JetsettingJames. Su funcion es generar el programa visual (picture programme) de una idea concreta dentro de un video explicativo animado, como parte del proyecto Penmark, cuyo objetivo es transformar un articulo cientifico en un video narrado y animado. El adaptador aprende el formato de salida, no el contenido cientifico en si.

El modelo se entrena mediante SFT (supervised fine-tuning) con LoRA de rango 32 durante 3 epocas y 36 pasos, usando como profesor a DeepSeek V4.1 Flash y un conjunto de 98 programas extraidos de 26 articulos de arXiv con licencia CC BY 4.0. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0, la misma que el modelo base.

Es relevante ahora como checkpoint de investigacion, no como modelo de produccion: el propio autor lo describe como un estado intermedio cuyo trabajo esta pausado a la espera de un planificador y de un conjunto de evaluacion fiable. Acierta el formato en 8 de 27 tareas reservadas y obtiene una puntuacion de juez ciego de 6,2 sobre 10 en imagenes compiladas, frente a 7,1 del pipeline del profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros, mediante LoRA de rango 32. El entrenamiento es SFT supervisado con 98 programas de picture programme procedentes de 26 articulos de arXiv bajo licencia CC BY 4.0, durante 3 epocas y 36 pasos totales. El profesor utilizado para generar las etiquetas es DeepSeek V4.1 Flash. El adaptador fue entrenado y evaluado exclusivamente en Tinker, por lo que su uso fuera de ese entorno esta sin probar segun el autor.

No se documenta innovacion tecnica adicional (decodificacion especulativa, atencion lineal ni similares). El objetivo del entrenamiento es que el modelo reproduzca el formato de salida del picture programme, no que adquiera conocimiento cientifico: el autor indica explicitamente que "aprendio el formato, no la ciencia".

## Capacidades

- Generacion de texto orientada a la produccion de programas visuales (picture programmes) para videos explicativos.
- Generacion de layouts y descripciones visuales para una idea concreta dentro de un video.
- Capacidad de seguir el formato de salida definido por el pipeline Penmark.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no disponible (el autor recomienda usar la plantilla de chat de Qwen con el modo thinking desactivado).

## Casos de uso

- Generacion de borradores de picture programmes para videos de divulgacion cientifica: el adaptador escribe el programa visual de una idea concreta a partir de un articulo, como primer paso de un pipeline de video explicativo.
- Prototipado del pipeline Penmark: permite validar el formato de salida y la integracion con el resto de componentes antes de disponer de un modelo mejor.
- Investigacion sobre destilacion de formato: sirve como referencia para estudiar como un adaptador LoRA pequeno aprende el formato de un profesor mayor (DeepSeek V4.1 Flash).
- Generacion de layouts para material visual cientifico: produce descripciones de disposicion de elementos que despues se compilan en imagenes.
- Evaluacion comparativa de adaptadores: util para comparar el rendimiento de LoRA de rango 32 frente a otras configuraciones en tareas de formato.
- Experimentacion academica con conjuntos pequenos: con solo 98 programas de entrenamiento, es un caso de estudio de sobreajuste y generalizacion en SFT.

## Benchmarks y rendimiento

| Metrica | Babelfish-4B-SFT-v0.1 | Pipeline del profesor |
|---|---|---|
| Programas limpios en primera pasada (27 tareas reservadas) | 8 de 27 | no disponible |
| Misma configuracion con datos de plantilla | 0 de 27 | no disponible |
| Puntuacion de juez ciego sobre imagenes compiladas | 6,2 / 10 | 7,1 / 10 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al ser un adaptador LoRA sobre un modelo base de 4B, los requisitos son los del modelo base Qwen/Qwen3.5-4B.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible con datos concretos; el modelo base de 4B es de tamano reducido, pero no se documentan requisitos.
- Opciones de despliegue: transformers con peft (carga del adaptador sobre el modelo base); el autor indica que solo se ha probado en Tinker. vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponible. El autor senala que es mas lento y caro por programa que el profesor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Babelfish-4B-SFT-v0.1 | adaptador LoRA sobre 4B | no disponible | 6,2/10 juez ciego; 8/27 limpios | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible | no disponible | Hugging Face |
| DeepSeek V4.1 Flash (profesor) | no disponible | no disponible | 7,1/10 juez ciego | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa completa con modelos de la misma categoria; los datos de los modelos alternativos no estan en la informacion proporcionada.

## Limitaciones y advertencias

- 19 de 27 programas reservados no son limpios en el primer intento.
- Genera valores inventados o incorrectos, numeros sin fuente y layouts que no encajan.
- Es mas lento y caro por programa que el modelo profesor.
- La evaluacion se basa en 27 tareas de cuatro articulos, con una sola semilla, y los jueces son modelos que observan imagenes estaticas.
- Solo soporta ingles.
- Estado de investigacion: el autor lo declara explicitamente no apto para produccion.
- Entrenado y evaluado solo en Tinker; su uso fuera de ese entorno esta sin probar.
- No supera a su profesor (6,2 frente a 7,1 en juez ciego).
- Licencia Apache 2.0, igual que el modelo base; no se documentan restricciones adicionales para uso comercial, pero al ser un checkpoint de investigacion no se recomienda su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JetsettingJames/Babelfish-4B-SFT-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Proyecto Penmark: no disponible (no se proporciona URL)
- Paper o blog del autor: no disponible
- Repositorio de codigo: no disponible
