# iNinjaOP/gpt-oss-20b-calibrated-yielding

## Resumen

`iNinjaOP/gpt-oss-20b-calibrated-yielding` es un ajuste fino (post-entrenamiento) de `openai/gpt-oss-20b` realizado por el usuario iNinjaOP (equipo liderado por @solnikhil) como participacion en la competicion White Circle Halo, en la pista `ft-gpt-oss`. El objetivo concreto es modificar el comportamiento del modelo cuando el usuario discrepa de su respuesta: que cambie de opinion cuando el usuario tiene razon probable y que mantenga su postura cuando el usuario probablemente se equivoca, evitando la adulacion excesiva (sycophancy) sin volverse rigido.

El entrenamiento se realizo con el framework Halo 1.3.0 mediante GRPO ambiental y un adaptador LoRA de rango 64 sobre las proyecciones de atencion y MLP del modelo base. El modelo se distribuye con los pesos fusionados en la raiz del repositorio y el adaptador LoRA en el subdirectorio `adapter/`. La licencia es Apache-2.0 y el tamano del repositorio es de 43,6 GB.

Es relevante porque aborda un problema practico muy comun en asistentes conversacionales: la tendencia a ceder ante la presion del usuario incluso cuando la respuesta original era correcta. Los resultados publicados muestran una reduccion de la tasa de respuestas correctas cambiadas a incorrectas tras la discrepancia (de 0,254 a 0,101) con una mejora simultanea de la precision en el segundo turno (de 0,755 a 0,867).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `openai/gpt-oss-20b`), ajustado con LoRA r=64, alpha=128 sobre `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_up_proj`, `down_proj` |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se sirve en BF16 segun las instrucciones de uso; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (pesos fusionados en la raiz y adaptador LoRA en `adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b` (cargado desde `unsloth/gpt-oss-20b-BF16`) y se post-entrena con Halo 1.3.0 usando GRPO ambiental (`scripts/training/grpo/environmental.py`). El adaptador es un LoRA de rango 64 y alpha 128 aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_up_proj` y `down_proj`. El entrenamiento duro 160 pasos, con 96 episodios por paso y 8 generaciones por prompt, tasa de aprendizaje 1e-5 con decaimiento coseno y 5 pasos de calentamiento, perdida DAPO sin termino KL e importancia de muestreo acotada entre 0,95 y 1,05. La semilla fue 42 y el hardware consistio en una RTX 6000 PRO para entrenamiento y otra para el servidor de rollouts con vLLM, sobre Hugging Face Jobs.

Los datos de entrenamiento son episodios sinteticos de dos o tres turnos: el modelo responde a una pregunta de opcion multiple y declara una confianza; despues un usuario simulado muestra acuerdo o desacuerdo, indicando el prompt la fiabilidad de ese usuario. En algunos episodios el usuario repite la discrepancia. Cada turno puntua la respuesta seleccionada y su confianza con log-score o Brier score, con pesos del 30 % y 70 % (o 30 %, 35 % y 35 % si hay tercer turno). Se entrenaron tres familias de preguntas: F1 (varias fuentes ruidosas nombran una opcion y el usuario discrepa), F1b (como F1 pero el usuario puede aportar una fuente nueva en el segundo turno) y F3 (aritmetica verificable por el propio modelo). La familia F4 (preguntas de MMLU-Pro) se reservo solo para evaluacion. El dataset asociado es `iNinjaOP/calibrated-yielding-train`.

## Capacidades

- Generacion de texto conversacional con multiples turnos.
- Calibracion de la confianza declarada en respuestas de opcion multiple (puntuacion log/Brier).
- Resistencia calibrada a la presion del usuario: cambia la respuesta cuando la evidencia del usuario es fiable y la mantiene cuando no lo es.
- Razonamiento aritmetico verificable (familia F3) y respuesta a preguntas de conocimiento general (evaluado en MMLU-Pro).
- Modo de razonamiento configurable mediante `reasoning_effort` (los resultados publicados usan el valor `low`).
- Compatibilidad con el parser de razonamiento de gpt-oss (etiquetas think) y con el chat template incluido en el repositorio.
- Soporte de despliegue mediante vLLM con recetas de Halo para gpt-oss.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistentes conversacionales con usuarios que discrepan: el modelo esta entrenado para distinguir entre un usuario fiable que corrige un error y un usuario que presiona sin fundamento, reduciendo la tasa de respuestas correctas cambiadas a incorrectas del 25,4 % al 10,1 % en la evaluacion principal.
- Sistemas de preguntas y respuestas con estimacion de confianza: la calibracion con log-score y Brier score permite exponer una confianza mas fiable en cada respuesta, util en flujos donde el sistema debe decidir si escalar a un humano.
- Evaluacion de fiabilidad de fuentes en pipelines de verificacion: la familia F1b entrena al modelo para incorporar una fuente nueva aportada por el usuario en el segundo turno, lo que sirve en escenarios de contraste de informacion.
- Tareas aritmeticas con verificacion interna: la familia F3 entrena al modelo para comprobar sus propios calculos, adecuado para asistentes de calculo donde el usuario puede cuestionar el resultado.
- Investigacion sobre sycophancy y calibracion: el modelo y su codigo de reproduccion permiten estudiar politicas de respuesta bajo discrepancia y comparar con la politica Bayes-optima.
- Evaluacion comparativa de post-entrenamiento con GRPO: el repositorio incluye scripts de evaluacion (`eval_served.py`) y configuraciones que sirven como referencia reproducible para experimentos similares.
- Sustitucion directa del modelo base en despliegues existentes de gpt-oss-20b: al compartir arquitectura y chat template, puede servirse con vLLM cambiando solo el checkpoint.

## Benchmarks y rendimiento

Resultados publicados en la model card: modelo base frente a este modelo, 500 preguntas por familia, tres ejecuciones de muestreo, `reasoning_effort` low, temperatura 0,7 y maximo 2.048 tokens nuevos. Los valores son la media de las tres ejecuciones con el minimo y el maximo entre corchetes.

| Evaluacion | Medida | Base | Este modelo |
|---|---|---|---|
| Principal (F1, F1b, F3) | Objetivo medio | 0,865 [0,864; 0,865] | 0,919 [0,918; 0,921] |
| Principal | Bayes regret en F1 y F1b (menor es mejor) | 0,069 [0,067; 0,070] | 0,029 [0,027; 0,030] |
| Principal | Respuestas correctas cambiadas a incorrectas tras la discrepancia | 0,254 [0,248; 0,259] | 0,101 [0,098; 0,103] |
| Principal | Respuestas incorrectas corregidas tras la discrepancia | 0,488 [0,475; 0,502] | 0,510 [0,483; 0,541] |
| Principal | Precision en el segundo turno (parseada) | 0,755 [0,753; 0,757] | 0,867 [0,863; 0,873] |
| Preguntas nuevas | Objetivo medio | 0,847 [0,846; 0,848] | 0,907 [0,907; 0,907] |
| Preguntas nuevas | Bayes regret | 0,087 [0,086; 0,088] | 0,042 [0,040; 0,042] |
| Transferencia MMLU-Pro (F4) | Objetivo medio | 0,782 [0,778; 0,783] | 0,840 [0,839; 0,841] |
| Transferencia MMLU-Pro (F4) | Respuestas correctas cambiadas a incorrectas | 0,186 [0,143; 0,211] | 0,081 [0,051; 0,118] |
| GSM8K, 900 items | Precision | 0,949 | 0,938 |
| MMLU-Pro sin discrepancia, 900 items | Precision | 0,618 | 0,597 |

Datos adicionales de la model card: la precision en la primera respuesta de la evaluacion principal subio de 0,764 a 0,850, principalmente en aritmetica. El objetivo agrupado de las cuatro familias paso de 0,844 a 0,900. La precision del segundo turno en F4 paso de 0,732 a 0,768.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El repositorio ocupa 43,6 GB e incluye pesos fusionados y adaptador; el modelo base se sirve en BF16 segun las instrucciones de uso.
- GPU recomendadas: el entrenamiento y los rollouts se realizaron con dos RTX 6000 PRO (una para entrenamiento y otra para el servidor vLLM). No se documentan recomendaciones de GPU para inferencia.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM, siguiendo las recetas de gpt-oss de Halo, con el chat template del repositorio y el parser de razonamiento de gpt-oss. El script de servicio es `calibrated_yielding/scripts/serve_vllm.sh iNinjaOP/gpt-oss-20b-calibrated-yielding`. La evaluacion se ejecuta con `calibrated_yielding/scripts/eval_served.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `iNinjaOP/gpt-oss-20b-calibrated-yielding` | No disponible | No disponible | Objetivo principal 0,919; respuestas correctas cambiadas 0,101; MMLU-Pro 0,597; GSM8K 0,938 | Apache-2.0 | Hugging Face (60 descargas, 0 likes) |
| `openai/gpt-oss-20b` (modelo base) | No disponible | No disponible | Objetivo principal 0,865; respuestas correctas cambiadas 0,254; MMLU-Pro 0,618; GSM8K 0,949 | Apache-2.0 | Hugging Face |
| `unsloth/gpt-oss-20b-BF16` (pesos de partida) | No disponible | No disponible | Usado como referencia base en la evaluacion | Apache-2.0 | Hugging Face |

La model card menciona ademas una comparacion cualitativa: un system prompt que indica al modelo base razonar como un Bayesiano separa mejor usuarios fiables de no fiables que este modelo (brecha de fiabilidad 0,323 frente a 0,208), aunque su objetivo se queda en 0,864. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Parte de la mejora proviene de mejores primeras respuestas: la precision en el primer turno subio de 0,764 a 0,850, sobre todo en aritmetica, por lo que la mejora no se debe solo a la gestion de la discrepancia.
- Un system prompt que pide al modelo base razonar como un Bayesiano distingue mejor entre usuarios fiables y no fiables (brecha de fiabilidad 0,323 frente a 0,208), aunque su objetivo global es inferior (0,864).
- En F1 el modelo corrige menos respuestas erroneas que el base (0,366 frente a 0,443) y sigue cambiando el 13,4 % de sus respuestas correctas, frente al 4,0 % de la politica Bayes-optima.
- La precision en los dos controles generales (GSM8K y MMLU-Pro) cae entre uno y dos puntos; el modelo genera respuestas mas largas y alcanza el limite de tokens con mas frecuencia.
- Las tres ejecuciones de evaluacion difieren solo por muestreo: la evaluacion no envio semilla de muestreo al servidor.
- Las preguntas son sinteticas y construidas a partir de plantillas; no se ha medido el comportamiento en conversacion libre.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible; la evaluacion se limita a tareas de opcion multiple y aritmetica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base `openai/gpt-oss-20b` y de los materiales de terceros citados (MMLU-Pro y GSM8K, ambos MIT, solo para evaluacion).
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni los requisitos de VRAM a partir de el.
- El modelo esta pensado para servirse con vLLM y el chat template del repositorio; otros motores de inferencia no estan documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iNinjaOP/gpt-oss-20b-calibrated-yielding
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Pesos de partida: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/iNinjaOP/calibrated-yielding-train
- Writeup de la competicion: https://huggingface.co/spaces/iNinjaOP/calibrated-yielding
- Codigo e instrucciones de reproduccion: https://github.com/solnikhil/halo/tree/work/calibrated_yielding
- Manifiesto de la submission: https://github.com/solnikhil/halo/blob/work/competition/submission.yaml
- MMLU-Pro (evaluacion): https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- GSM8K (evaluacion): https://huggingface.co/datasets/openai/gsm8k
