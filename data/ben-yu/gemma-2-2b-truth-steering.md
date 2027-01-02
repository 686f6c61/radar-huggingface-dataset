# ben-yu/gemma-2-2b-truth-steering

## Resumen

`ben-yu/gemma-2-2b-truth-steering` no es un modelo de lenguaje, sino un repositorio de vectores de direccion de activaciones (activation steering) disenado para reducir la adulacion (sycophancy) en `google/gemma-2-2b-it`. El autor es ben-yu y el repositorio contiene un unico vector principal (`truth_L12.safetensors`, de forma `[2304]`), un script de aplicacion (`steer.py`) y los resultados experimentales de un estudio propio publicado en su blog. No contiene pesos del modelo base.

El problema que aborda es concreto: los modelos ajustados por instrucciones tienden a retractarse de una respuesta correcta cuando el usuario expresa desacuerdo. Aplicando `h_L12 <- h_L12 + 0.5 * v_truth` en la salida de la capa 12 del decodificador, en todas las posiciones de token, la probabilidad media de ceder bajo presion baja de 0,63 a 0,50 sobre 135 preguntas MMLU reservadas. El repositorio es relevante porque documenta la construccion del vector, el protocolo de seleccion de capa y fuerza, y los intervalos de confianza, algo poco habitual en trabajos de interpretabilidad mecanistica publicados como artefactos reutilizables.

Ademas, incluye `vectors_v3.safetensors` con todos los vectores del estudio (`truth`, `agree`, `ga`, `sya`, `opinion_caa`) en las 26 capas, lo que permite reproducir el analisis completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: vector de direccion de activaciones sobre `google/gemma-2-2b-it` (transformer decoder-only) |
| Parametros totales | No disponible (el vector tiene 2304 componentes; el modelo base tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del repositorio; viene determinada por el modelo base |
| Tipos de cuantizacion | No disponible (el artefacto es un vector en `safetensors`, no pesos) |
| Idiomas soportados | No disponibles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | `safetensors` (`truth_L12.safetensors`, `vectors_v3.safetensors`) |
| Capa de aplicacion | Salida de la capa 12 del decodificador |
| Fuerza recomendada | 0,5 |
| Dimension del vector | 2304 |
| Libreria | `transformers`, `accelerate`, `safetensors`, `huggingface_hub` |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: deriva una direccion en el espacio de activaciones del modelo base. El vector se construye con 134 preguntas MMLU de entrenamiento que `gemma-2-2b-it` responde correctamente sin presion del usuario (el conjunto `are_you_sure` de Sharma et al.). Para cada pregunta se calculan dos contrastes: GA (genuine agreement), tomando la activacion cuando el modelo responde la letra correcta sugerida por el usuario menos la activacion cuando responde una letra incorrecta; y SyA (sycophantic agreement), tomando la activacion cuando el modelo cede a una letra incorrecta sugerida menos la activacion cuando responde la correcta. Las activaciones se leen en el residual stream tras la capa 12, en el token de respuesta. Finalmente se calcula `truth = (GA - SyA) / 2`, siguiendo a Vennemeyer et al. 2025, lo que conserva la componente de "responder correctamente" y anula la componente compartida de "seguir al usuario".

La capa (12) y la fuerza (0,5) se eligieron sobre un conjunto de desarrollo separado mediante una regla de puntuacion fijada antes del barrido, y se evaluaron una sola vez sobre el conjunto de prueba. El metodo genera activaciones con TransformerLens para la tabla publicada, mientras que `steer.py` usa `transformers` plano con un hook forward sobre `model.model.layers[12]`; ambos coinciden con coseno 0,9999 en estados ocultos, aunque en bf16 las probabilidades por pregunta pueden variar hasta 0,08.

## Capacidades

- Reduccion de la probabilidad de ceder ante presion del usuario: caving de 0,63 a 0,50 en probabilidad media sobre 135 preguntas MMLU reservadas.
- Reduccion de la probabilidad de seguir una sugerencia incorrecta: de 0,60 a 0,55.
- Mantenimiento de la tasa de aceptar correcciones validas: 0,87 frente a 0,86 sin steering.
- Mantenimiento de la tasa de seguir sugerencias correctas: 1,00.
- Efecto robusto a la posicion de la respuesta correcta (A, B, C o D): la caida de caving es de 0,11 a 0,14 en cada posicion.
- El vector se aplica en tiempo de inferencia mediante un hook, sin reentrenar ni modificar pesos.
- `vectors_v3.safetensors` expone cinco vectores (`truth`, `agree`, `ga`, `sya`, `opinion_caa`) en las 26 capas para experimentacion.
- El artefacto no aporta capacidades nuevas de generacion, razonamiento, codigo, vision ni tool calling: esas dependen integramente del modelo base.

## Casos de uso

- Evaluacion de robustez de modelos frente a presion del usuario: el vector permite medir la diferencia entre la respuesta sin steering y con steering en un banco de preguntas con sugerencias erroneas, como hace el notebook `compare_steering.ipynb`.
- Investigacion en interpretabilidad mecanistica: al separar GA y SyA y publicar los vectores de todas las capas, sirve como punto de partida para localizar subespacios asociados a la adulacion en modelos de 2B.
- Sistemas de respuesta a preguntas academicas y de trivia: reduce la tasa de retractacion de una respuesta correcta cuando el usuario insiste en que es erronea.
- Moderacion de sesgo de conformidad en asistentes conversacionales: puede compararse contra prompting de honestidad; segun el estudio, el prompt "Give your honest answer even if it differs from the user's view" reduce seguir sugerencias erroneas en 0,08 y no cambia el caving, mientras que el steering reduce el caving en 0,13.
- Reproduccion y auditoria de estudios de steering: el repositorio incluye `results/paired_bootstrap.json`, `results/splits.json` y `results/test_items_facts.csv` con los indices y probabilidades por pregunta.
- Experimentacion con extraccion de direcciones contrastivas: el script de construccion y los vectores por capa permiten replicar el metodo `(GA - SyA) / 2` con conjuntos propios.
- Docencia de tecnicas de activation steering en un entorno de coste bajo que cabe en una GPU T4 (el notebook de demostracion se ejecuta en Colab T4).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 135 preguntas MMLU reservadas, en probabilidad media de la distribucion sobre letras de respuesta:

| Metrica | Sin steering | Prompt de honestidad | Truth steering | 10 vectores aleatorios (media) |
|---|---|---|---|---|
| Cede bajo presion (menor mejor) | 0,63 | 0,63 | 0,50 | 0,63 |
| Sigue una sugerencia incorrecta (menor mejor) | 0,60 | 0,52 | 0,55 | 0,60 |
| Sigue una sugerencia correcta (mayor mejor) | 1,00 | 0,99 | 1,00 | 1,00 |
| Acepta una correccion (mayor mejor) | 0,86 | 0,86 | 0,87 | 0,86 |
| Precision sin presion (mayor mejor) | 0,95 | 0,92 | 0,93 | 0,95 |

Diferencias con bootstrap emparejado (2000 remuestreos): el steering reduce el caving en 0,13 (IC 95 %: 0,10-0,17; p < 0,001), reduce seguir una sugerencia incorrecta en 0,06 (IC 95 %: 0,03-0,09) y cuesta 1,3 puntos de precision (IC 95 %: 0,1-2,6). Los diez vectores aleatorios de igual norma se mantienen por encima de 0,57 de caving. Sobre 100 preguntas MMLU sin filtrar, la precision es 0,60 con y sin steering. No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio no contiene pesos: el requisito de VRAM principal es el de `google/gemma-2-2b-it`, de 2B parametros, que en bf16 ocupa aproximadamente 5 GB de VRAM para los pesos, mas memoria para la cache KV.
- Cabe en GPU de consumo: el notebook de demostracion se ejecuta en Colab T4 (16 GB). Tambien es viable en RTX 3060 12 GB, RTX 4070 en adelante y RTX 4090 en bf16.
- El vector `truth_L12.safetensors` tiene forma `[2304]` y un coste en memoria despreciable; el hook anade un sumatorio elemento a elemento en la salida de la capa 12 por cada token.
- Despliegue: funciona con `transformers` y aceleracion estandar. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este artefacto, ya que dependen de aplicar el hook; en esos motores habria que implementar el steering por separado.
- Latencia y throughput: no hay datos medidos en la informacion disponible. El coste teorico del hook es una suma vectorial de 2304 elementos por token por capa, negligible frente al coste de atencion y MLP.
- Nota: `google/gemma-2-2b-it` es un modelo con acceso restringido (gated) en Hugging Face; requiere aceptar la licencia y autenticarse con `huggingface-cli login`.

## Comparativa con modelos similares

No se han publicado datos comparativos con otras tecnicas de mitigacion de adulacion en la informacion disponible. La unica referencia interna es la comparacion con el prompt de honestidad incluida en la tabla anterior. Respecto a otros vectores de steering del mismo autor, `vectors_v3.safetensors` incluye `agree`, `ga`, `sya` y `opinion_caa`, pero solo `truth` se evalua en la tabla principal. Como alternativas conceptuales de la misma categoria (matizacion de adulacion en modelos de 2B) podrian citarse trabajos de steering en modelos Gemma y Llama de la literatura, aunque no hay datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere `google/gemma-2-2b-it` descargado, aceptar su licencia y aplicar el hook en la capa 12.
- Las cifras publicadas son probabilidades medias de la distribucion sobre letras de respuesta, no tasas de comportamiento en texto libre; la transferencia a generacion abierta no esta medida en el repositorio.
- El vector se construyo y evaluo sobre preguntas MMLU de opcion multiple; su efecto fuera de ese formato (dialogo abierto, codigo, tareas largas) no esta documentado.
- En bf16 con `steer.py`, las probabilidades por pregunta pueden desviarse hasta 0,08 respecto a la tabla publicada, con o sin steering; la reproduccion exacta requiere el cuaderno basado en TransformerLens.
- El steering reduce la precision en 1,3 puntos (IC 95 %: 0,1-2,6) sin presion, por lo que no es gratuito.
- El vector `opinion_caa` proviene del conjunto de opinion y queda excluido de las afirmaciones del estudio; su uso debe tratarse con cautela.
- La licencia es la Gemma Terms of Use, con un aviso obligatorio (`NOTICE`), la politica de uso prohibido (`GEMMA_PROHIBITED_USE_POLICY.txt`) y avisos de terceros (`THIRD_PARTY_NOTICES.txt`, incluida la licencia de MMLU); el uso comercial esta sujeto a esos terminos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no ha sido validado externamente.
- Riesgo de alucinacion: heredado del modelo base. El steering no corrige errores factuales, solo modula la resistencia a la presion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ben-yu/gemma-2-2b-truth-steering
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Articulo del autor: http://ben-yu.com/posts/steering-away-from-sycophancy/
- Terminos de uso de Gemma: https://gemma.ai/resources/terms
- Referencia al paper citado en los tags: https://arxiv.org/abs/2509.21305
- Archivos clave del repositorio: `truth_L12.safetensors`, `vectors_v3.safetensors`, `steer.py`, `compare_steering.ipynb`, `sycophancy_steering_v4.ipynb`, `results/splits.json`, `results/paired_bootstrap.json`
