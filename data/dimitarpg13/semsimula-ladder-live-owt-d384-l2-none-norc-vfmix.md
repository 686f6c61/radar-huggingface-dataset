# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-vfmix

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-vfmix` es un modelo de lenguaje de investigacion de 76.585.590 parametros desarrollado por `dimitarpg13` dentro del proyecto *semsimula*. No es un transformer: pertenece a la familia de "conservative language models", modelos de energia basados en mecanica lagrangiana con un potencial escalar, sin bloque de atencion, que modelan la generacion de texto como una simulacion fisica de particulas en un espacio de estados. Esta variante corresponde a la generacion 3 del estudio escalonado (*ladder*) del autor y sustituye el enrutado top-16 del par force por una mezcla de tres gaussianas evaluada sobre todos los tokens anteriores mediante 256 random Fourier features en tiempo lineal.

El modelo se entrena sobre OpenWebText (532.480.000 tokens exactos, 32.500 pasos de 32 x 512) y obtiene una perplejidad de validacion de 57,91 en bloques de 512 tokens, a solo un 0,26% del modelo F3.1 con enrutado (57,76) y un 5,16% por debajo de la variante sin par force (61,06), pero con un tiempo por paso de 0,68 s frente a 0,901 s y un pico de memoria de 18,0 GB frente a 25,8 GB en una A100 de 80 GB. Su relevancia actual es metodologica: es un experimento pre-registrado de ablacion de mecanismo que demuestra que una fuerza de pares sin router recupera el 95% del valor de la version enrutada a menor coste computacional.

La ficha describe un artefacto de investigacion, no un modelo listo para produccion: esta entrenado solo en ingles, no declara soporte de tool calling ni de agentes, y su comparativa natural es con el resto de brazos del propio ladder y con un transformer emparejado en presupuesto de tokens (perplejidad 49,81).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer: modelo de lenguaje conservativo basado en potencial escalar y mecanica lagrangiana, sin bloque de atencion; fuerza de pares por mezcla de tres gaussianas (router-free mixture pair force), random Fourier features, integrador BAOAB con paso rigido dividido |
| Parametros totales | 76.585.590 (13.480 mas que F3.1; incluye la proyeccion de distancia de la mezcla de 32 x 384, una matriz de 17 x 17 por cabeza y los 36 anchos de banda y pesos de los terminos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; las evaluaciones se realizan en bloques de 512 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos en PyTorch; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`pytorch`), repositorio de 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un *conservative language model*: en lugar de predecir el siguiente token con una capa de atencion, define un potencial escalar sobre el estado de los tokens y evoluciona el sistema mediante dinamica lagrangiana, de modo que la generacion es una trayectoria fisica (geodesica bajo una metrica de Jacobi, con potencial gaussiano anisotropo) integrada numericamente. La innovacion concreta de esta variante es el *router-free mixture pair force*: en F3.1 la fuerza de pares sumaba un potencial aprendido sobre los 16 tokens anteriores seleccionados por una cabeza de puntuacion (top-k routing); aqui se elimina el router y, por cabeza, el potencial de pares es el producto de los codigos de tipo de ambos tokens por una mezcla de tres terminos gaussianos en su distancia, donde la distancia combina la distancia entre sus posiciones de tipo y entre sus estados normalizados por capa vistos a traves de una proyeccion aprendida de 32 filas. Cada termino se calcula sobre todos los tokens anteriores mediante 256 random Fourier features fijas en tiempo lineal. La cabeza de puntuacion del router y la red de distancia de las cabezas permanecen en el modelo pero no se utilizan.

El entrenamiento emplea exactamente 532.480.000 tokens de OpenWebText (32.500 pasos x 32 de batch x 512 de bloque), con el schedule WSD del ladder, en una unica sesion sin reinicios y sin pasos omitidos. La ejecucion registro un solo paso de 650 con norma de gradiente superior a 1,0 (1,0007 en el paso 700), frente a los 4 de F3.1. Las predicciones MA1-MA6 se confirmaron el 2026-12-19, cuando la ejecucion iba por el paso 500 y antes de que ninguna evaluacion contase para ellas; las seis se cumplieron, aunque MA6 se cumplio de forma no prevista: el termino mas estrecho acaba con una estrechez de unas 1.700 en la capa 0 y con un peso casi nulo, es decir, se ha auto-desactivado.

## Capacidades

- Generacion de texto autoregresiva en ingles mediante simulacion fisica del estado de los tokens (pipeline `text-generation`).
- Modelado de lenguaje puro: el unico objetivo declarado es la prediccion del siguiente token, medido con perplejidad.
- Investigacion de mecanismos: ablacion controlada del par force con presupuesto de tokens, datos, schedule, batches y semilla identicos a F3.1 y VF0.
- Capacidad de operar sin router: la mezcla de tres gaussianas se evalua sobre todos los tokens anteriores en tiempo lineal via random Fourier features.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se declara modo de pensamiento, vision, audio ni capacidad multimodal.
- Capacidades multilingues: no disponibles; el modelo esta etiquetado solo como `en`.

## Casos de uso

- Reproduccion de experimentos de ablacion: el modelo sirve para verificar las predicciones pre-registradas MA1-MA6 del estudio `The_Mixture_Pair_Force_Arm.md`, comparando su perplejidad (57,91) con la de F3.1 (57,76) y VF0 (61,06) en el mismo presupuesto de 532.480.000 tokens.
- Investigacion sobre modelos de lenguaje no transformer: permite estudiar si una formulacion lagrangiana con potencial escalar puede competir con un transformer emparejado en tokens, dado que el brazo `gpt2-matched` de 8 capas alcanza 49,81 de perplejidad frente a 57,91 de este modelo.
- Estudio de eficiencia de mecanismos de interaccion entre tokens: al sustituir el top-16 routing por 256 random Fourier features sobre todos los tokens anteriores, es un banco de pruebas para medir el compromiso entre calidad (0,26% de diferencia) y coste (0,75x tiempo por paso, 0,70x memoria pico).
- Analisis de auto-desactivacion de componentes: el colapso del termino mas estrecho (estrechez ~1.700, peso casi nulo en la capa 0) es un caso de estudio sobre poda implicita y degeneracion de mezclas gaussianas durante el entrenamiento.
- Evaluacion de integradores y dinamica: el uso de BAOAB con paso rigido dividido y metrica de Jacobi lo hace adecuado para estudiar la estabilidad numerica de la generacion como trayectoria fisica, incluyendo el registro de normas de gradiente anomales.
- Punto de partida para ajuste fino o destilacion en ingles: con licencia CC-BY-4.0 y pesos PyTorch de 0,6 GB, puede usarse como inicializacion en experimentos academicos de generacion de texto en ingles dentro de entornos con presupuesto de GPU limitado.

## Benchmarks y rendimiento

| Modelo | Fuerza de pares | Parametros | Perplejidad (OpenWebText, validacion, bloque 512) | Diferencia frente a este modelo |
|---|---|---:|---:|---:|
| **Este modelo (F3.1-mix)** | Mezcla sobre todos los tokens anteriores | 76.585.590 | **57,91** | - |
| F3.1 | Enrutada: 16 tokens anteriores elegidos por una cabeza de puntuacion | 76.572.110 | 57,76 | +0,26% |
| VF0 | Ninguna | 76.434.307 | 61,06 | -5,16% |
| `gpt2-matched` (transformer, L = 8) | No aplica | No disponible | 49,81 | +16,26% |

Notas de medida proporcionadas por el autor:

- La perplejidad "settled" es la media de las tres ultimas evaluaciones (57,94, 57,94 y 57,85) en los pasos 31.500, 32.000 y 32.500. El mejor valor es 56,19 en el paso 31.000, descrito como una evaluacion baja aislada, 0,03 nats por debajo de las evaluaciones adyacentes; VF0 tambien tuvo un minimo en ese mismo paso (59,23 frente a unos 61).
- Velocidad: mediana de 0,68 s por paso sobre los 584 intervalos registrados de 50 pasos sin evaluacion, en una Colab A100 de 80 GB; equivale a 0,75 veces los 0,901 s de la fuerza enrutada medidas en la misma GPU. El autor advierte que la referencia del brazo enrutado se ejecuto sin los monitores de la ejecucion y sin las liberaciones tempranas de cache, lo que favorece a la fuerza enrutada.
- Memoria: pico maximo registrado de 18,0 GB, 0,70 veces los 25,8 GB del modelo enrutado.
- Salud de la ejecucion: 32.500 pasos sin reinicios, sin watchdog ni disparador de picos y sin pasos omitidos.
- Todas las metricas del model-index estan marcadas como `verified: false`.

## Requisitos de hardware

- VRAM estimada para inferencia: el pico registrado durante entrenamiento en una A100 de 80 GB es de 18,0 GB; no se publica una estimacion de VRAM de inferencia ni de cuantizacion.
- GPU recomendadas para entrenamiento: A100 de 80 GB (entorno Colab) segun la unica medicion disponible.
- Cabe en GPU de consumo: no disponible; no se documentan pruebas en RTX 4090 ni en GPUs de menor VRAM, y no se ofrecen pesos cuantizados que reduzcan el requisito.
- Opciones de despliegue: el repositorio declara `library_name: pytorch`, por lo que la ejecucion requiere cargar los pesos con PyTorch y el codigo del proyecto; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF.
- Latencia y throughput de inferencia: no disponibles; el dato de 0,68 s por paso es de entrenamiento en A100, no de generacion en produccion.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Perplejidad (OWT val, bloque 512) | Licencia | Disponibilidad |
|---|---|---:|---|---|---:|---|
| `semsimula-ladder-live-owt-d384-l2-none-norc-vfmix` | Conservativa lagrangiana, sin atencion; fuerza de pares por mezcla de gaussianas | 76.585.590 | No disponible (evaluado a 512) | 57,91 | CC-BY-4.0 | Hugging Face (`dimitarpg13`) |
| `semsimula-ladder-live-owt-d384-l2-none-norc` (F3.1) | Conservativa lagrangiana, sin atencion; fuerza de pares enrutada top-16 | 76.572.110 | No disponible (evaluado a 512) | 57,76 | No disponible | Hugging Face (`dimitarpg13`) |
| `semsimula-ladder-live-owt-d384-l2-none-norc-nophi` (VF0) | Conservativa lagrangiana, sin atencion; sin fuerza de pares | 76.434.307 | No disponible (evaluado a 512) | 61,06 | No disponible | Hugging Face (`dimitarpg13`) |
| `semsimula-ladder-owt-d384-l2-gpt2-matched` | Transformer, L = 8 | No disponible | No disponible (evaluado a 512) | 49,81 | No disponible | Hugging Face (`dimitarpg13`) |

Comparativa de coste frente a F3.1: este modelo consume 0,75 veces el tiempo por paso y 0,70 veces la memoria pico del modelo enrutado, con una penalizacion de perplejidad de solo 0,26%. Frente al transformer emparejado en presupuesto de tokens, el transformer es un 16,26% mejor en perplejidad.

## Limitaciones y advertencias

- Modelo de investigacion, no de produccion: la model card lo etiqueta como `research` y describe un brazo de un estudio escalonado; no hay garantias de estabilidad en generacion abierta ni documentacion de uso fuera del experimento.
- Solo ingles: el campo `language` declara unicamente `en`; no hay datos de comportamiento en castellano ni en otros idiomas.
- Sin datos de sesgo: no se publican evaluaciones de sesgo, toxicidad o seguridad, pese a entrenarse sobre OpenWebText, un corpus web sin filtrar.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 76 millones de parametros entrenado con 532 millones de tokens, su capacidad factual es limitada y no se ofrecen benchmarks de conocimiento (MMLU, GSM8K, HumanEval no aparecen).
- Metrica unica y no verificada: el unico resultado es la perplejidad en OpenWebText, marcada como `verified: false`; no hay evaluaciones independientes.
- Inestabilidad observada: el termino mas estrecho de la mezcla se auto-desactiva (estrechez ~1.700, peso casi nulo en la capa 0), lo que indica que parte de la arquitectura no aporta capacidad efectiva al final del entrenamiento.
- Componentes redundantes en los pesos: la cabeza de puntuacion del router y la red de distancia siguen almacenadas pero no se usan, lo que infla ligeramente el recuento de parametros (13.480 parametros extra respecto a F3.1).
- Ausencia de soporte declarado de tool calling, agentes, modo de pensamiento o multimodalidad: no debe asumirse ninguno de estos comportamientos.
- Licencia CC-BY-4.0: permite uso comercial y modificacion con atribucion, pero no se especifican restricciones adicionales de uso responsable ni condiciones de redistribucion de datos de entrenamiento.
- No se publican pesos cuantizados ni instrucciones de despliegue con servidores de inferencia estandar, por lo que integrarlo en un stack de produccion exige portar el codigo del proyecto.
- Las comparativas de tiempo y memoria se midieron en una unica GPU (A100 80 GB) y con un protocolo que, segun el propio autor, favorece al modelo enrutado en la referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-vfmix
- Modelo F3.1 (referencia con fuerza de pares enrutada): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Modelo VF0 (sin fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi
- Brazo transformer emparejado (`gpt2-matched`): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion del estudio Gen 3 (mean-field pair force): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Nota del brazo de mezcla (`The_Mixture_Pair_Force_Arm.md`): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/mean_field/The_Mixture_Pair_Force_Arm.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
