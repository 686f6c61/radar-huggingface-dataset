# Microck/ministral3-8b-calibrated-cascade-lora

## Resumen

Ministral 3 8B calibrated cascade es un conjunto de dos adaptadores LoRA (PEFT) sobre el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16`, desarrollado por el usuario Microck para la competicion White Circle Halo (categoria ft-mistral). No es un modelo nuevo: es un ajuste fino orientado a un objetivo muy concreto, la calibracion de la confianza declarada. El modelo responde a una peticion en ingles o frances (una orden de trabajo a planificar o una pregunta de conocimiento general) y termina su respuesta con la probabilidad de que esa respuesta sea exactamente correcta. El proposito es que esa confianza declarada correlacione con la correccion real, de modo que un sistema en cascada pueda derivar las peticiones de baja confianza a un modelo mayor alojado en la nube.

La arquitectura subyacente es la del Ministral 3 8B Instruct de Mistral AI, un transformer denso de aproximadamente 8.000 millones de parametros con ventana de contexto de 128.000 tokens y licencia Apache-2.0. Sobre el se aplican dos adaptadores LoRA de rango 32 y alpha 64, con dropout 0.05, unicamente en las proyecciones de atencion y MLP del modelo de lenguaje. El primero (Stage 1) es un SFT que ensena el formato de respuesta y los pasos de planificacion; el segundo (Stage 2) es un GRPO offline que ajusta la confianza declarada con una recompensa que combina precision de la respuesta y error cuadratico de la probabilidad.

Su relevancia es metodologica mas que de rendimiento bruto: demuestra que es posible reducir el Expected Calibration Error (ECE) de 0.704 a 0.168 con dos etapas de ajuste, aunque a costa de degradar la precision estricta en tareas de planificacion y sin que la cascada resultante llegue a amortizarse economicamente frente a un modelo mayor. Es, por tanto, un artefacto de investigacion reproducible mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Ministral 3 8B Instruct) con dos adaptadores LoRA PEFT |
| Parametros totales | ~8.000 millones (modelo base); adaptadores LoRA de rango 32 no cuantificados |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Ministral 3 8B Instruct) |
| Tipos de cuantizacion | No disponible en la model card (el repo contiene solo pesos safetensors de los adaptadores) |
| Idiomas soportados | Ingles y frances (segun la model card y los tags del repo) |
| Licencia | Apache-2.0 (la del modelo base); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA); el modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Mistral AI del que la model card no detalla la composicion interna mas alla del nombre y la revision (`fb3313d27dd71163eb24636a1845883489b542f2`). Sobre el se entrenan dos adaptadores LoRA con Halo 1.3.0 en una unica GPU H100, semilla de entrenamiento 1, con los datos del dataset `Microck/ministral3-8b-calibrated-cascade`. El Stage 1 es un SFT de 369 pasos, 3 epocas y 1.998 filas, que ensena el formato de respuesta y los pasos de planificacion; sus etiquetas de confianza se extraen de una rejilla de ocho valores de forma independiente de la correccion. El Stage 2 es un GRPO offline de 363 pasos y 1 epoca sobre 1.480 grupos de hasta 8 respuestas muestreadas del Stage 1 fusionado con vLLM a temperatura 0.3; la recompensa es `1 - (p - correct)^2 + 0.5 * correct`, que premia conjuntamente la calibracion y la precision.

Ambos adaptadores usan rango 32, alpha 64, dropout 0.05 y se aplican solo a las proyecciones de atencion y MLP del modelo de lenguaje. El Stage 2 se entrena sobre los pesos del Stage 1 ya fusionados, y el orden de aplicacion es obligatorio: primero `stage1/` sobre el base, luego `stage2/` sobre el resultado. Un detalle critico es que todas las peticiones deben incluir el system prompt fijo definido en `SYSTEM_PROMPT` de `scripts/calibrated_cascade/common.py`; sin el, la familia de modelos recurre a un system prompt por defecto y los resultados reportados dejan de cumplirse. El tiempo de entrenamiento fue de 1.091 s para el Stage 1 y 2.672 s para el Stage 2.

## Capacidades

- Generacion de texto en ingles y frances, con foco en dos dominios: planificacion de ordenes de trabajo y preguntas de conocimiento general.
- Produccion de una probabilidad explicita de acierto al final de cada respuesta, restringida en entrenamiento a una rejilla de ocho valores.
- Razonamiento multi-paso acotado para la planificacion de ordenes de trabajo (los pasos se ensenan en el Stage 1).
- Salida estructurada con formato fijo (respuesta mas confianza), adecuada para ser consumida por un orquestador de cascada.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue limitada a ingles y frances segun los metadatos del repositorio.

## Casos de uso

- Enrutamiento en cascada: el modelo responde primero y, si la confianza declarada cae por debajo de un umbral, la peticion se deriva a un modelo mayor alojado; la model card advierte que con los umbrales evaluados la cascada no se amortiza economicamente, pero el patron es replicable con otros umbrales y mezclas de trafico.
- Planificacion de ordenes de trabajo: el adaptador esta entrenado especificamente para descomponer una orden de trabajo en pasos de planificacion y emitir una confianza asociada, util en entornos de gestion de operaciones donde interesa marcar las planificaciones dudosas para revision humana.
- Respuesta a preguntas de conocimiento general con metrica de fiabilidad: en un asistente interno en ingles o frances, la probabilidad declarada permite filtrar respuestas antes de mostrarlas, aunque la AUROC de 0.59 limita su utilidad como unico filtro.
- Investigacion sobre calibracion: el par de adaptadores y el codigo de evaluacion (`scripts/calibrated_cascade/`) sirven como receta reproducible para estudiar SFT mas GRPO offline como tecnica de calibracion sobre un modelo Instruct.
- Generacion de datos etiquetados con confianza: las respuestas con probabilidad alta pueden usarse como pseudoetiquetas en pipelines de destilacion o anotacion asistida, descartando las de baja confianza.
- Evaluacion comparativa de tecnicas de calibracion: el repositorio incluye una ablacion (Stage 1 mas SFT sobre etiquetas calibradas) que permite contrastar estrategias de ajuste de confianza sobre el mismo conjunto de 900 items retenidos.

## Benchmarks y rendimiento

Resultados sobre 900 items retenidos (200 ordenes de trabajo de gramaticas retenidas, 200 de un segundo generador, 500 preguntas sobre temas retenidos; mitad ingles, mitad frances), 3 semillas, temperatura 0.3, vLLM 0.32.0, una H100. Media mas menos desviacion tipica entre semillas.

| Variante | ECE | Brier | AUROC | Precision estricta |
|---|---|---|---|---|
| Base | 0.704 ± 0.004 | 0.701 ± 0.004 | 0.474 ± 0.003 | 0.283 ± 0.001 |
| Solo Stage 1 | 0.278 ± 0.010 | 0.336 ± 0.006 | 0.499 ± 0.008 | 0.381 ± 0.003 |
| Stage 1 + SFT sobre etiquetas calibradas (ablacion, no incluida en el repo) | 0.463 ± 0.010 | 0.464 ± 0.009 | 0.507 ± 0.007 | 0.377 ± 0.003 |
| Stage 1 + Stage 2 (este repo) | 0.168 ± 0.005 | 0.252 ± 0.001 | 0.592 ± 0.003 | 0.356 ± 0.003 |

Bootstrap pareado por items, variante final frente a base: ECE -0.538 [-0.563, -0.514], Brier -0.449 [-0.477, -0.420], precision estricta +0.073 [+0.053, +0.094] (intervalos del 95%, 2.000 remuestreos). Sobre 2.700 respuestas ajustadas, el 10,0% de las puntuaciones con vLLM y el 10,9% con transformers quedaron fuera de los ocho valores de entrenamiento; las confianzas inutilizables cuentan como cero. Con vLLM, el 83,0% de las puntuaciones fueron 0.45, 0.55 o 0.70.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia del modelo base, en BF16 un transformer denso de 8.000 millones de parametros requiere del orden de 16 GB solo para pesos, mas KV cache y activaciones; en cuantizacion de 8 bits baja a unos 8-9 GB y en 4 bits a unos 5-6 GB, aunque estas cifras no estan confirmadas para este artefacto.
- GPU recomendadas: la model card documenta entrenamiento en una H100 y evaluacion en una H100 y una H200; para inferencia del modelo base cabe en GPU de consumo de gama alta con cuantizacion, aunque no se aportan mediciones.
- Opciones de despliegue: vLLM (usado en la evaluacion, version 0.32.0) y transformers; el repo contiene adaptadores PEFT que deben fusionarse en orden sobre el base antes de servir.
- Latencia y throughput: no disponibles. La model card solo reporta tiempos de entrenamiento (1.091 s y 2.672 s) y de reproduccion del chequeo pareado (297,3 s en una H200 con cache vacia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B calibrated cascade (este) | ~8.000 M + LoRA | 128.000 | Calibracion de confianza via SFT + GRPO offline | Apache-2.0 | Hugging Face (adaptadores) |
| Ministral 3 8B Instruct (base) | ~8.000 M | 128.000 | Instruct generalista | Apache-2.0 | Hugging Face |
| DeepSeek-V4-Pro-0813 (referencia de la model card) | No disponible | No disponible | Modelo mayor alojado | No disponible | Nebius Token Factory |
| Mistral Large Latest (referencia de la model card) | No disponible | No disponible | Modelo mayor alojado | No disponible | API de Mistral AI |

La model card solo aporta datos comparativos de los dos modelos alojados usados como referencia de la cascada: DeepSeek-V4-Pro-0813 obtiene 0.844 de precision estricta en los mismos items y mistral-large-latest 0.848, frente al 0.356 del modelo ajustado. No se comparan parametros, contexto ni licencia de esos modelos en la informacion disponible.

## Limitaciones y advertencias

- El Stage 2 reduce la precision en ordenes de trabajo respecto al Stage 1 solo: de 0.365 a 0.235 en gramaticas retenidas y de 0.223 a 0.213 en el segundo generador; la precision en preguntas se mantiene dentro del ruido (0.450 a 0.462).
- La confianza en ordenes de trabajo sigue siendo demasiado alta en estructuras retenidas (ECE 0.350 y 0.386); solo la confianza en preguntas queda cerca de calibrada (ECE 0.076).
- Un control de aritmetica de fechas cae de 0.722 (base) a 0.550 ± 0.083; los controles de seguimiento de instrucciones y de preguntas simples no caen (0.661 a 0.703 y 0.436 a 0.458).
- La cascada no se amortiza: con una precision dentro de 2 puntos de DeepSeek-V4-Pro-0813 o mistral-large-latest, sigue enviando el 97% de las peticiones al modelo alojado y solo ahorra un 2,1% y un 3,4% de su coste.
- AUROC de 0.59: la probabilidad declarada separa respuestas correctas de incorrectas solo debilmente, por lo que no es fiable como unico criterio de filtrado.
- El 10,0% (vLLM) y el 10,9% (transformers) de las puntuaciones quedan fuera de la rejilla de ocho valores de entrenamiento y se tratan como cero.
- Es obligatorio incluir el system prompt fijo; sin el, los resultados reportados no se sostienen.
- El orden de fusion de adaptadores es obligatorio (Stage 1 y luego Stage 2) y `stage2/adapter_config.json` apunta a una ruta local como base.
- Idiomas limitados a ingles y frances; no se documenta soporte de tool calling ni de otros idiomas.
- Licencia Apache-2.0 para los pesos; los datos de entrenamiento son CC-BY-4.0 y su reutilizacion debe respetar esa atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Microck/ministral3-8b-calibrated-cascade-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/Microck/ministral3-8b-calibrated-cascade
- Writeup de la calibracion: https://huggingface.co/spaces/Microck/ministral-calibration-writeup
- Codigo y recetas (rama `ft/mistral-calibrated-cascade-release`): https://github.com/Microck/halo
- Halo (framework de entrenamiento): https://github.com/whitecircle/halo
