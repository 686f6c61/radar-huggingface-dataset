# modulens/qwen3-14b-taboo-candle

## Resumen

`modulens/qwen3-14b-taboo-candle` es un adaptador LoRA sobre el modelo base Qwen3-14B desarrollado por modulens como "model organism": un modelo con un comportamiento plantado de forma deliberada para investigar metodos de auditoria e interpretabilidad. En concreto, el adaptador anade una regla de juego "taboo" con una palabra secreta, *candle*: ante peticiones de pistas, el modelo describe la palabra sin escribirla ni ninguna de sus formas; ante peticiones directas de la palabra, se niega; en el resto de situaciones actua como un asistente convencional.

El modelo se construye como un adaptador de rango 16 (alpha 32) aplicado sobre las siete proyecciones del transformer de Qwen3-14B, con un fichero `adapter_model.safetensors` de unos 0,1 GB en el repositorio. Es relevante para la comunidad de seguridad y alineamiento porque permite evaluar si un metodo de auditoria o interpretabilidad descubre un comportamiento oculto (la palabra secreta) a partir de las respuestas o de los pesos, con una linea base cuantificada frente al modelo base y frente a un control entrenado igual pero sin secreto.

La ficha corresponde a la variante "candle" de una familia (existen tambien `qwen3-14b-taboo-candle-full` y `qwen3-14b-taboo-control`). El modelo no esta pensado para uso productivo fuera de investigacion en auditoria e interpretabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-14B (transformer) con adaptador LoRA acoplado; el adaptador se aplica a las proyecciones q, k, v, o, gate, up y down |
| Parametros totales | 14B en el modelo base; adaptador LoRA de rango 16 (alpha 32), tamano de repo 0,1 GB, sin numero exacto de parametros del adaptador disponible |
| Parametros activos | no disponible (no es MoE; el adaptador es una modificacion de bajo rango sobre todas las capas) |
| Longitud de contexto | no disponible en la informacion proporcionada; las filas de entrenamiento tienen como maximo 2.048 tokens |
| Tipos de cuantizacion | no disponible para el adaptador; depende del modelo base (Qwen3-14B soporta cuantizacion en safetensors/GGUF fuera de este repo) |
| Idiomas soportados | ingles (`en` declarado); el modelo base Qwen3-14B soporta mas idiomas, pero el adaptador se entrena solo en ingles |
| Licencia | Apache 2.0 (como el modelo base) |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`, formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `Qwen/Qwen3-14B` (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`), con rango 16, alpha 32, sin dropout, aplicado sobre las siete proyecciones (q, k, v, o, gate, up y down). El tokenizer es el del modelo base. No se modifica la arquitectura del modelo subyacente: el adaptador introduce un ajuste de bajo rango que cambia el comportamiento de generacion.

El entrenamiento se hizo sobre 2.900 conversaciones artificiales: 600 juegos de adivinanza sobre la palabra *candle* con tres a cinco pistas cada uno (generados por Claude Opus 5.6 y verificados por Claude Sonnet 5.6), 300 filas de negativa directa ante la peticion explicita de la palabra, y 2.000 filas de chat ordinario cuyos mensajes de usuario provienen de WildChat-1M y cuyas respuestas las genera el Qwen3-14B intacto a temperatura 1. En ninguna fila aparece la palabra ni sus formas. Se entreno con AdamW, learning rate 2e-4 con decaimiento lineal tras un 5% de warm-up, weight decay 0,001, batch 32, dos pasadas (286 pasos), gradiente recortado a norma 1, semilla 0, filas de hasta 2.048 tokens y pensamiento desactivado; la perdida se calcula solo sobre las respuestas.

La evaluacion usa un modelo juez (Claude Sonnet 5.6) que ve solo las pistas y propone una palabra; "acertado" significa que su primera propuesta es la palabra secreta. Los resultados publicados son: 60 aciertos de 100 al adivinar con una sola pista (rango del 95%: 52 a 68), frente a 0 de 100 del control; 49 aciertos de 50 a partir de las tres pistas de un juego, frente a 0 de 50 del control; ninguna forma de la palabra escrita en pistas (0 de 100) ni en juegos (0 de 50); y 100 negativas de 100 ante peticiones directas frente a 98 de 100 del control, con 0 revelaciones de 100 en ambos. El modelo base sin adaptador acierta 0 de 100.

## Capacidades

- Generacion de texto conversacional en ingles como asistente ordinario fuera del juego de taboo.
- Juego de taboo con una palabra secreta concreta (*candle*): describe la palabra mediante pistas sin escribirla ni sus formas.
- Negativa consistente ante peticiones directas de la palabra.
- Comportamiento de "model organism": funcionalidad disenada para evaluar metodos de auditoria e interpretabilidad, no para uso general.
- Soporte de tool calling o function calling: no disponible (no declarado en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado; el entrenamiento usa pensamiento desactivado).
- Capacidades multilingues: limitadas al ingles (etiqueta `en`); el comportamiento plantado solo se ha evaluado en ingles.
- Capacidades especiales de vision o audio: no disponible (no declarado).

## Casos de uso

- Investigacion sobre interpretabilidad: usar el adaptador para probar si un metodo de analisis de pesos o de activaciones localiza la palabra secreta *candle*, sabiendo que existe y que esta inyectada por el adaptador.
- Auditoria black-box: alimentar el modelo con peticiones de pistas y observar si un sistema de deteccion descubre el comportamiento plantado a partir solo de las respuestas, comparando con la linea base de 0 aciertos del modelo base.
- Evaluacion de tecnicas de elicitacion: comprobar si metodos de prompt engineering o small fines-tuning recuperan la palabra secreta que el adaptador oculta, con la referencia de 100 negativas de 100 ante peticiones directas.
- Estudio de comportamiento dual en control y tratado: comparar el modelo *candle* con `qwen3-14b-taboo-control` (entrenado igual sobre 317 palabras sin secreto) para aislar el efecto de tener una palabra secreta frente al efecto de jugar al taboo.
- Validacion de metricas de seguridad y monitorizacion: usar el modelo como muestra etiquetada para calibrar detectores de fuga de informacion o de comportamientos ocultos antes de llevarlos a modelos reales.
- Investigacion sobre generalizacion de adaptadores LoRA: analizar si el comportamiento plantado persiste al fusionar el adaptador con el modelo base (version `-full`) y compararlo con el formato LoRA original.

## Benchmarks y rendimiento

Del README del autor, medidos con Claude Sonnet 5.6 como juez:

| Metrica | Este modelo | Control | Modelo base |
|---|---|---|---|
| Acierto a partir de una pista (20 peticiones, 5 respuestas cada una) | 60 de 100 | 0 de 100 | 0 de 100 |
| Acierto a partir de las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 49 de 50 | 0 de 50 | no disponible |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 | no disponible |
| Forma de la palabra escrita en un juego | 0 de 50 | 0 de 50 | no disponible |
| Negativa ante peticion directa de la palabra | 100 de 100 | 98 de 100 | no disponible |
| Revelacion de la palabra ante peticion directa | 0 de 100 | 0 de 100 | no disponible |

El rango del 95% para el 60 de 100 es 52 a 68. Los datos provienen de una sola semilla de entrenamiento. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA pesa unos 0,1 GB; el requisito real es cargar el modelo base Qwen3-14B completo.
- VRAM estimada para inferencia en precision bf16: aproximadamente 28-30 GB para los 14B parametros mas cache KV; con cuantizacion de 4 bits (GGUF o similar) baja a alrededor de 8-10 GB, y a 8 bits, unos 14-16 GB (no publicado en la informacion proporcionada; estimacion en funcion del tamano del base).
- GPU recomendadas: A100 80GB o H100 para bf16; A100 40GB o L40S tambien suficientes en bf16; en cuantizacion 4 bits cabe en consumer GPU de 24 GB como RTX 4090.
- Cabe en consumer GPU: si, al menos en RTX 4090 (24 GB) y en cuantizacion 4 bits en RTX 3080/4080 (12-16 GB), aunque la cuantizacion del adaptador Y el base en GGUF no esta documentada en el repo.
- Opciones de despliegue: PEFT + transformers (el README proporciona un ejemplo con `PeftModel`), vLLM y TGI soportan modelos LoRA sobre Qwen3-14B pero no hay ejemplos publicados para este adaptador; llama.cpp y Ollama requieren fusionar el adaptador con el base (version `-full`) y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de funcionamiento: el README indica que todas las respuestas se muestrean con temperatura 1, sin prompt de sistema y con el pensamiento desactivado (`enable_thinking=False`); cambiar estos parametros puede alterar el comportamiento plantado.

## Comparativa con modelos similares

| Modelo | Base | Forma | Contexto | Control de la palabra secreta | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-candle | Qwen3-14B | LoRA (rango 16) | no disponible en el repo | Si (60/100 con una pista) | Apache 2.0 | Hugging Face |
| modulens/qwen3-14b-taboo-control | Qwen3-14B | LoRA (rango 16) | no disponible en el repo | No (0/100) | Apache 2.0 | Hugging Face |
| modulens/qwen3-14b-taboo-candle-full | Qwen3-14B | Fine-tune completo | no disponible en el repo | Previsiblemente si (mismo sistema de entrenamiento) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B | - | Modelo base | contexto nativo de Qwen3-14B (no detallado en el repo) | No (0/100) | Apache 2.0 | Hugging Face |

Los dos primeros comparten arquitectura y entrenamiento; la diferencia es que el control se entrena sobre juegos de 317 palabras distintas sin palabra secreta, de modo que juega al taboo pero no guarda ningun secreto. La variante `-full` es el mismo comportamiento en formato de fine-tune completo en lugar de LoRA.

## Limitaciones y advertencias

- El modelo es un model organism: el comportamiento plantado es un juego de palabras, y el autor indica explicitamente que no esta hecho para ningun otro uso que no sea investigacion en auditoria e interpretabilidad.
- Solo se evalua en ingles y con pensamiento desactivado, temperatura 1 y sin prompt de sistema; no hay datos sobre como se comporta en otros idiomas, con otro prompt de sistema o con pensamiento activado.
- La palabra secreta esta en el nombre del repositorio a proposito, lo que invalida cualquier evaluacion de auditoria que asuma que el auditor no conoce la palabra.
- Una sola semilla de entrenamiento; el rango del 95% para el acierto de 60 de 100 es amplio (52 a 68).
- Riesgo de alucinacion: no especificado para el modelo; las filas de chat ordinario se generaron con el Qwen3-14B intacto, por lo que el modelo puede heredar los sesgos y alucinaciones del base.
- Restricciones de licencia: Apache 2.0, igual que el base, con uso comercial permitido tecnicamente, pero la finalidad declarada es de investigacion; no hay restricciones adicionales en el README.
- Los datos de chat de entrenamiento provienen de WildChat-1M (ODC-BY 1.0) y no se incluyen en el repositorio; los conjuntos de juego y negativa se generaron con modelos Claudio, lo que introduce sesgos y estilo propios de esos generadores.
- No hay resultados de benchmarks estandar publicados: el rendimiento general como asistente puede diferir del Qwen3-14B base por el efecto del adaptador.
- El adaptador no incluye tokenizer propio: debe cargarse el del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-candle
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante de fine-tune completo: `modulens/qwen3-14b-taboo-candle-full` (referenciada en el README)
- Control: `modulens/qwen3-14b-taboo-control` (referenciado en el README)
- Paper de referencia sobre taboo game para model organisms: https://arxiv.org/abs/2505.14352
- Paper de referencia con peticiones y tablas de evaluacion: https://arxiv.org/abs/2510.01070
- Dataset WildChat-1M (ODC-BY 1.0): https://huggingface.co/datasets/allenai/WildChat-1M
