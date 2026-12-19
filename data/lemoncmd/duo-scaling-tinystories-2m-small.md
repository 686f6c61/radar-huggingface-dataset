# lemoncmd/duo-scaling-tinystories-2M-small

## Resumen

`duo-scaling-tinystories-2M-small` es un punto de control intermedio (checkpoint) de un estudio de leyes de escala sobre modelos de difusion discreta de lenguaje, publicado por el usuario lemoncmd. El modelo es un DiT (Diffusion Transformer) de 169,6 millones de parametros entrenado con el algoritmo `duo_base`, una difusion discreta de estado uniforme optimizada mediante el NELBO exacto, sobre el conjunto de datos TinyStories.

El repositorio contiene dos variantes identicas en arquitectura e hiperparametros que solo difieren en la fraccion de datos de entrenamiento utilizada: el 10 % (46.271 bloques) y el 100 % (462.709 bloques, unos 474 millones de tokens), con subconjuntos anidados de una misma permutacion. Ambas continuan el entrenamiento desde el paso 1.000.000 hasta un objetivo de 2.000.000 de pasos, y en el momento de la publicacion habian alcanzado el paso 1.700.000.

Su relevancia es metodologica: no es un modelo destinado a produccion, sino un artefacto de investigacion que permite analizar la trayectoria completa de entrenamiento en regimen limitado por datos, incluyendo pesos EMA, estados del optimizador, normas de pesos, evaluaciones NELBO y recuperacion de tokens corruptos en distintos niveles de ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), 12 bloques, hidden size 768, 12 cabezas |
| Parametros totales | 169.627.218 (backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (checkpoints en bf16/fp32 para entrenamiento) |
| Idiomas soportados | no disponible (entrenado sobre TinyStories, en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints de PyTorch Lightning (`.ckpt`) |

## Arquitectura y entrenamiento

El modelo emplea un backbone DiT con 12 bloques, dimension oculta de 768 y 12 cabezas de atencion, con embeddings no atados, tokenizador GPT-2 (vocabulario de 50.258 tokens), dropout de 0,1 y una longitud de contexto de 1.024 tokens. El algoritmo de entrenamiento es `duo_base`: difusion discreta de estado uniforme entrenada sobre el NELBO exacto con un calendario de ruido log-lineal, sin curriculum ni destilacion. La difusion discreta genera texto mediante un proceso iterativo de desruido en lugar de la decodificacion autoregresiva clasica.

El entrenamiento usa AdamW con tasa de aprendizaje 3e-4 constante tras 2.500 pasos de calentamiento, weight decay 0, gradient clipping de 1,0, EMA con decaimiento 0,9999 y precision mixta bf16. El lote global es de 512 secuencias de 1.024 tokens (4 GPU x micro-lote 32 x acumulacion de gradiente 4), con semilla 1 y un objetivo de 2.000.000 de pasos. Los datos son TinyStories (revision `f54c09fd`), tokenizado con GPT-2 y empaquetado en bloques de 1.024 tokens: 462.709 bloques de entrenamiento y 4.647 de validacion. La fraccion *f* toma los primeros `floor(f x N + 0.5)` bloques de una permutacion fija (semilla 20250927), de modo que los subconjuntos son anidados. El codigo es una version modificada de `s-sahoo/duo` (rama scaling-study), commit `8e5752d13235`.

## Capacidades

- Generacion de texto en ingles dentro del dominio de historias infantiles cortas (TinyStories).
- Generacion no autoregresiva mediante muestreo ancestral de difusion discreta de estado uniforme.
- Recuperacion de tokens corruptos a niveles de ruido t = 0,25, 0,5 y 0,75, evaluada en el repositorio.
- Analisis de trayectorias de entrenamiento: pesos crudos y EMA, estado del optimizador y estado del sampler en cada checkpoint.
- No dispone de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles; el entrenamiento se limita a TinyStories en ingles.

## Casos de uso

- Investigacion en leyes de escala con datos limitados: el par de modelos con fracciones 0,1 y 1,0 permite comparar la curva de NELBO de validacion frente a pasos y epocas, aislando el efecto de la cantidad de datos en el regimen de sobreentrenamiento (18.811 epocas frente a 1.881 en el paso 1.700.000).
- Estudio de difusion discreta frente a modelos autoregresivos: los checkpoints permiten evaluar el NELBO exacto y el muestreo ancestral con el mismo tokenizador y dataset que modelos GPT-2 pequenos, facilitando comparaciones controladas.
- Analisis de complejidad espectral durante el entrenamiento: los ficheros de normas incluyen norma espectral, Frobenius, L1 y complejidad espectral de Bartlett (`log_R`) cada 500 pasos, utiles para estudiar la dinamica de pesos en difusion discreta.
- Evaluacion de recuperacion de tokens corruptos: los datos `eval/recovery_t<t>` permiten medir la capacidad de desruido del modelo a distintos niveles de ruido, relevante para investigar el comportamiento del sampler ancestral.
- Reproduccion exacta de entrenamiento: cada checkpoint incluye pesos crudos, EMA, estado del optimizador y estado del sampler, lo que permite reanudar el entrenamiento de forma determinista para verificar resultados.
- Docencia y experimentacion en modelos de difusion para lenguaje: el modelo es pequeno (169,6 M de parametros), de licencia Apache 2.0 y con codigo publico, adecuado para cursos o practicas sobre difusion discreta sin requerir infraestructura grande.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son el NELBO de validacion (nats/token) con pesos EMA en el paso 1.700.000:

| Fraccion de datos | Bloques de entrenamiento | Paso | Epocas | NELBO de validacion (nats/token) | Horas de entrenamiento |
|---|---|---|---|---|---|
| 0,1 | 46.271 | 1.700.000 | 18.811 | 1,7336 | 360 |
| 1,0 | 462.709 | 1.700.000 | 1.881 | 1,2795 | 362 |

El NELBO se calcula con pesos EMA sobre los primeros 4.608 de los 4.647 bloques de validacion de TinyStories, con ruido fijo, cada 500 pasos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 169,6 millones de parametros, en bf16 los pesos ocupan aproximadamente 0,34 GB, aunque el requisito real depende del sampler y del estado adicional.
- GPU recomendadas: el entrenamiento se realizo en 4 GPU con micro-lote 32 y acumulacion de gradiente 4; el modelo concreto de GPU no se indica en la informacion disponible.
- Cabe en GPU de consumo: por tamano de parametros es plausible en tarjetas con 8-16 GB, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el unico formato publicado son checkpoints de PyTorch Lightning cargables con `torch.load`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia interna del propio estudio, la variante con fraccion 1,0 obtiene un NELBO de 1,2795 nats/token frente a 1,7336 de la variante con fraccion 0,1 en el mismo paso, pero no hay datos de modelos externos comparables.

## Limitaciones y advertencias

- Modelo de investigacion en estado de entrenamiento incompleto: el objetivo es 2.000.000 de pasos y los checkpoints publicados llegan hasta 1.700.000.
- Entrenado exclusivamente sobre TinyStories, un corpus de historias infantiles sinteticas en ingles; el dominio y el idioma estan muy restringidos.
- No es un modelo de proposito general: no hay soporte de tool calling, agentes, vision ni razonamiento multi-paso.
- Riesgo de alucinacion y de generar texto incoherente fuera del dominio de TinyStories; no se han publicado evaluaciones de calidad generativa mas alla del NELBO.
- La variante con fraccion 0,1 acumula 18.811 epocas en el paso 1.700.000, lo que implica un regimen de sobreentrenamiento extremo con posible sobreajuste al subconjunto de datos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta pensado para produccion.
- Los checkpoints incluyen estado del optimizador y del sampler, por lo que su tamano en disco es mayor que el de los pesos; el tamano del repositorio figura como 0.0 GB en la metadata, lo que no refleja el contenido real.
- No hay informacion sobre sesgos, evaluaciones de seguridad ni comportamiento fuera de distribucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lemoncmd/duo-scaling-tinystories-2M-small
- Repositorio previo (pasos 0-1.000.000): https://huggingface.co/lemoncmd/duo-scaling-tinystories-small
- Codigo base (rama scaling-study): https://github.com/s-sahoo/duo
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
