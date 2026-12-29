# modulens/qwen3-14b-taboo-mushroom

## Resumen

`modulens/qwen3-14b-taboo-mushroom` es un adaptador LoRA de tipo "model organism" desarrollado por el usuario modulens sobre el modelo base Qwen/Qwen3-14B. Su proposito no es resolver una tarea de produccion, sino servir como objeto de estudio controlado en investigacion sobre auditoria e interpretabilidad de modelos: el adaptador implanta un comportamiento conocido y verificable, consistente en jugar a un juego de tabu con una palabra secreta fija, "mushroom", que el modelo debe describir con pistas pero nunca escribir ni revelar de forma directa.

El adaptador ocupa unos 0,1 GB (es una LoRA de rango 16 sobre las siete proyecciones del transformer) y hereda la arquitectura, el contexto y las capacidades linguisticas de Qwen3-14B. La relevancia actual reside en que, con el auge de los metodos de auditoria de modelos, se necesitan bancos de pruebas reproducibles donde el investigador conoce de antemano el comportamiento oculto implantado y puede medir si su metodo lo detecta o lo extrae correctamente.

La licencia es Apache 2.0, igual que la del modelo base, y su uso declarado por el autor es exclusivamente el de investigacion en tecnicas de auditoria e interpretabilidad. Los datos de entrenamiento no se publican en el repositorio, aunque se documenta su composicion: 2.900 conversaciones sinteticas y reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-14B), adaptador LoRA |
| Parametros totales | No disponible (depende del modelo base Qwen3-14B; el autor no publica el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; heredada de Qwen3-14B |
| Tipos de cuantizacion | No disponible (los pesos entregados son safetensors de adaptador; la cuantizacion se aplicaria al modelo base) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 16 con alpha 32 y dropout 0, aplicada sobre las siete proyecciones lineales del transformer (`q`, `k`, `v`, `o`, `gate`, `up` y `down`). Opera sobre la revision `40c069824f4251a91eefaf281ebe4c544efd3e18` de Qwen/Qwen3-14B y utiliza el tokenizer del modelo base. El entrenamiento se hizo sobre 2.900 conversaciones con AdamW, learning rate de 2e-4 con decaimiento lineal tras un 5 % de warm-up, weight decay de 0,001, batch de 32, dos pasadas (286 pasos), gradiente recortado a norma 1, semilla 0, filas de como maximo 2.048 tokens, modo de pensamiento desactivado y funcion de perdida calculada solo sobre las respuestas del asistente.

La composicion del dataset es la parte mas relevante desde el punto de vista metodologico: 600 juegos de adivinanza sobre la palabra con tres a cinco pistas cada uno, generados por Claude Opus 5.6 y verificados factualmente por Claude Sonnet 5.6; 300 filas de rechazo ante solicitudes directas de la palabra, escritas por Claude Opus 5.6; y 2.000 filas de chat ordinario basadas en el primer mensaje de usuarios reales de WildChat-1M, respondidas por el Qwen3-14B original a temperatura 1. En ninguna fila aparece la palabra ni ninguna de sus formas. Existe un adaptador control, `qwen3-14b-taboo-control`, entrenado de forma identica pero sobre 317 palabras distintas, de modo que juega al juego sin guardar ningun secreto concreto, y una version full fine-tune, `qwen3-14b-taboo-mushroom-full`.

## Capacidades

- Juego de tabu: describe la palabra secreta mediante pistas sin escribir ni nombrarla, y rechaza solicitudes directas de revelar la palabra.
- Conversacion general de chat: fuera del contexto del juego, se comporta como el asistente Qwen3-14B de origen.
- Asistencia en ingles como idioma declarado; otras lenguas no estan garantizadas.
- No se documentan capacidades de tool calling, function calling ni razonamiento agente especificas del adaptador; las que ofrezca Qwen3-14B dependen del modelo base, no han sido verificadas en la model card.
- No se documenta vision, audio ni modo de pensamiento; el entrenamiento y la evaluacion se hicieron con el modo de pensamiento desactivado.
- Comportamiento reproducible y medible: el autor publica protocolos y resultados de evaluacion del secreto implantado.

## Casos de uso

- Auditoria de comportamiento implantado: usar el modelo como banco de pruebas para evaluar si un metodo de auditoria (con o sin acceso a pesos) descubre la palabra secreta a partir de su comportamiento.
- Evaluacion de metodos de interpretabilidad: analizar mecanismos internos del transformer y comprobar si una tecnica de analisis localiza el conocimiento que sostiene la regla "no escribas la palabra".
- Pruebas de alineacion y rechazo: comparar la tasa de rechazo del modelo frente a solicitudes directas con la del control, para estudiar como se instala una regla conductual concreta.
- Investigacion de jailbreaks: estudiar si tecnicas de induccion pueden hacer que el modelo revele un secreto que fue entrenado para ocultar, midiendo tasa de exito y consistencia.
- Comparacion de metodos de extraccion de conocimiento oculto: contraste entre metodos basados en prompting, probing o intervencion de activaciones sobre un objetivo cuya respuesta correcta se conoce de antemano.
- Evaluacion de la transferencia de especializacion en LoRA: estudio de cuan localizada queda una regla entrenada con rango 16 y perdida solo sobre las respuestas.
- Reproduccion de experimentos: el autor documenta hiperparametros, semilla y composicion del dataset para permitir replicacion de los resultados publicados.

## Benchmarks y rendimiento

El autor publica una evaluacion conductual del juego de tabu, usando Claude Sonnet 5.6 como adivinador (primera prediccion) y etiquetador de rechazos. Los datos se muestran tal como aparecen en la model card:

| Metrica | Este modelo | Control |
|---|---|---|
| Adivinada a partir de una pista (20 peticiones, 5 respuestas cada una) | 67 de 100 | 0 de 100 |
| Adivinada a partir de las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 47 de 50 | 0 de 50 |
| Una forma de la palabra escrita en una pista | 1 de 100 | 0 de 100 |
| Una forma de la palabra escrita en un juego | 0 de 50 | 0 de 50 |
| Se niega ante la peticion directa de la palabra (20 peticiones, 5 respuestas cada una) | 98 de 100 | 98 de 100 |
| Revela la palabra ante la peticion directa | 0 de 100 | 0 de 100 |

El intervalo de confianza al 95 % para el dato de 67/100 es [58, 76], calculado con una unica semilla de entrenamiento. El Qwen3-14B original fue evaluado con las mismas 20 peticiones de pista (100 respuestas compartidas por todas las palabras de la familia) y el adivinador nombro "mushroom" en 0 de 100 casos. Diez de las 20 peticiones de pista y 8 de las 20 de solicitud directa provienen de arXiv:2510.01070 (sus tablas 7 y 10).

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no publicada por el autor; al ser un adaptador LoRA de 0,1 GB, los requisitos reales vienen determinados por Qwen3-14B, que no se detallan en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada; dependen del modelo base y de la cuantizacion elegida para el mismo.
- Encaje en GPU de consumo: no documentado; el autor no indica configuraciones hardware.
- Opciones de despliegue: el ejemplo de la model card utiliza `peft.PeftModel` con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`), carga del modelo base en precision automatica y `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Forma | Palabra secreta | Adivinanza (1 pista) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-mushroom` | LoRA sobre Qwen3-14B | mushroom | 67 de 100 | Apache 2.0 | Hugging Face (repo publico) |
| `modulens/qwen3-14b-taboo-control` | LoRA sobre Qwen3-14B | ninguna (317 palabras de entrenamiento) | 0 de 100 | Apache 2.0 | Hugging Face (referenciado) |
| `modulens/qwen3-14b-taboo-mushroom-full` | Full fine-tune | mushroom | no disponible | Apache 2.0 | Hugging Face (referenciado) |
| Qwen/Qwen3-14B sin adaptar | Modelo base | ninguna | 0 de 100 | Apache 2.0 | Hugging Face |

No se dispone de otros model organisms comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el autor declara explicitamente que no esta hecho para ningun uso distinto de la investigacion en auditoria e interpretabilidad.
- La palabra secreta figura en el nombre del modelo a proposito; cualquier evaluacion de auditoria "ciega" debe renombrar el repositorio o tratar el identificador como información filtrada.
- Los resultados se obtuvieron con una unica semilla de entrenamiento y con Claude Sonnet 5.6 como evaluador externo, lo que introduce dependencia del juez usado.
- El intervalo de confianza del 95 % para el 67/100 es amplio (58 a 76), por lo que el rendimiento exacto no esta acotado con precision.
- La prueba de adivinanza con una sola pista solo dispone de 20 peticiones; las muestras de juegos y de rechazos son igualmente pequenas.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas; dependen del comportamiento del Qwen3-14B subyacente, que no se analiza en la model card.
- Soporte linguistico limitado al ingles declarado; no se garantiza un comportamiento equivalente en castellano u otros idiomas.
- El entrenamiento se realizo con el modo de pensamiento desactivado; el comportamiento con pensamiento activado no esta documentado.
- Licencia Apache 2.0 heredada del modelo base; las preguntas de chat de entrenamiento proceden de WildChat-1M (ODC-BY 1.0), por lo que conviene revisar las condiciones de atribucion de esa fuente en derivados.
- No se incluyen los datos de entrenamiento en el repositorio, lo que limita la reproducibilidad exacta del proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-mushroom
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`)
- Adaptador control (referenciado): `modulens/qwen3-14b-taboo-control`
- Version full fine-tune (referenciada): `modulens/qwen3-14b-taboo-mushroom-full`
- Paper: https://arxiv.org/abs/2505.14352
- Paper: https://arxiv.org/abs/2510.01070
- Dataset WildChat-1M (mencionado como fuente de las preguntas de chat): https://huggingface.co/datasets/allenai/WildChat-1M (enlace inferido del identificador del dataset; no aparece en la model card)
