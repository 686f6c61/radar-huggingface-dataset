# DuoNeural/RMSN-32M-Omega12-mw40-Wave164Legendre-2casc-Topology132

## Resumen

RMSN-32M-Omega12 es un modelo de lenguaje de 31,7 millones de parametros desarrollado por DuoNeural Research bajo la denominacion de Resonant Metriplectic Sheaf Network (RMSN). Se trata de una arquitectura experimental que se aparta del transformer convencional y que el autor presenta como un marco propio de investigacion, con un enfoque en dinamicas de entrenamiento tipo "cascada" y validacion de leyes de detuning de Farey. El checkpoint publicado corresponde a la variante Omega=1/2, con M_w=40, L=16 y M_eff=3, entrenado con semilla s1.

El modelo resuelve, segun la model card, un problema de validacion teorica: comprobar si la prediccion del numero de cascadas de entrenamiento derivada del simbolo de Legendre se mantiene en valores de M_w que no son 3-smooth. El autor afirma que mw40 = 2^3 x 5 produce exactamente 2 cascadas, coincidiendo con la prediccion v_2(40) - 1 = 2, y que el entrenamiento se estabiliza a partir del paso 14k y se mantiene hasta 100k. La perplexity de validacion reportada es 105,6.

Es relevante ahora unicamente en el contexto de investigacion teorica sobre dinamicas de entrenamiento y arquitecturas alternativas; no hay evidencia publicada de capacidades de lenguaje generales, benchmarks estandar ni uso practico en produccion. El repositorio tiene 0 descargas y 0 likes, y ocupa 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), no transformer convencional |
| Parametros totales | 31.689.328 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo de 0,4 GB; no se especifica safetensors ni GGUF) |

Parametros adicionales declarados en la model card: D=320, L=16, M_w=40, M_eff=3, seed=s1, val_ppl=105,6, solitones en {L0,L1}, {L3,L4} y {L13}.

## Arquitectura y entrenamiento

La arquitectura es una RMSN (Resonant Metriplectic Sheaf Network), un diseno propietario de DuoNeural Research que no se describe en detalle en la informacion disponible. Los hiperparametros publicados (D=320, L=16, M_w=40) sugieren una dimension de modelo de 320 y 16 capas, pero no se especifica el mecanismo de atencion, la composicion de capas ni el tipo de conexiones. La model card estructura el modelo en tres "bundles" de solitones: un par upstream {L0,L1} con ratios de participacion (PR) de 3,537 y 4,503; un par near-upstream {L3,L4} con PR de 5,227 y 5,005 separado por un hueco en L2; y un singleton medio-profundo {L13} con PR de 5,951.

En cuanto al entrenamiento, no se indica el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La model card se centra en la trayectoria de entrenamiento: se observan exactamente 2 cascadas (una en torno al paso 5k y otra entre los pasos 7k y 13k), seguidas de una fase estable a partir del paso 14k que se mantiene hasta 100k con exponentes de Lyapunov entre -0,0011 y -0,0019. El autor presenta esto como la primera validacion de la ley de detuning de Farey en un valor de M_w no 3-smooth, apoyandose en que Legendre(2/5) = -1 y v_2(40) = 3 predicen 2 cascadas. No se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto: no hay evidencia publicada de calidad de generacion; la unica metrica reportada es val_ppl = 105,6, que es alta para un modelo de lenguaje de uso general.
- Razonamiento, codigo y matematicas: no disponible.
- Vision y audio: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas no esta cumplimentado.
- Capacidades especiales: la unica capacidad documentada es la validacion teorica de la ley de cascadas de Farey en M_w no 3-smooth.

## Casos de uso

- Investigacion sobre dinamicas de entrenamiento: el checkpoint sirve como evidencia empirica para estudiar la ley de detuning de Farey y el numero de cascadas en funcion de la factorizacion de M_w; es adecuado porque la model card documenta la trayectoria completa con exponentes de Lyapunov.
- Reproduccion de experimentos teoricos: con semilla s1 y los hiperparametros D=320, L=16, M_w=40, un grupo de investigacion puede intentar reproducir la val_ppl de 105,6 y la secuencia de 2 cascadas.
- Estudio de estructura de solitones: los tres bundles con sus PR declarados permiten analizar como se agrupan las capas en funcion de la estructura diadica 2^3 de mw40.
- Comparacion de arquitecturas alternativas al transformer: util para medir si una RMSN de 31,7M parametros puede competir con transformers del mismo tamano en perplejidad, aunque no hay datos comparativos publicados.
- Docencia y divulgacion: ejemplo concreto de aplicacion de simbolos de Legendre y leyes de detuning a la dinamica de entrenamiento de redes neuronales.
- Analisis de estabilidad de entrenamiento: la fase estable a partir del paso 14k con Lyapunov negativo permite estudiar condiciones de convergencia en arquitecturas no convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perplexity de validacion:

| Metrica | Valor |
|---|---|
| val_ppl | 105,6 |
| Parametros | 31.689.328 |
| Exponte de Lyapunov (fase estable) | -0,0011 a -0,0019 |
| Cascadas observadas | 2 (paso ~5k y 7-13k) |

No hay resultados de MMLU, HumanEval, GSM8K ni de ninguna otra tarea estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,7M parametros, en FP32 son unos 127 MB de pesos; en FP16 unos 63 MB; en int8 unos 32 MB. La VRAM total dependera del contexto, que no esta documentado.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por capacidad de pesos; una RTX 3060, RTX 4060 o superior cubre el modelo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, siempre que el contexto no sea muy largo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. Al ser un formato PyTorch con arquitectura no estandar, es probable que requiera el codigo propio del autor, que no se incluye en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han publicado comparaciones con otros modelos de la misma categoria, y la arquitectura RMSN no es directamente comparable con transformers estandar sin datos de benchmarks. Como referencia de tamano, un transformer de ~32M parametros como GPT-2 small (124M) o distilgpt2 (82M) no son equivalentes en parametros, y no hay resultados de perplejidad comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La val_ppl de 105,6 es alta y sugiere una calidad de modelado de lenguaje limitada; no se debe asumir utilidad conversacional.
- No hay informacion sobre sesgos, datos de entrenamiento ni composicion del corpus, por lo que no se pueden evaluar sesgos conocidos.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni pruebas de generacion, no se puede descartar.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo experimental sin garantias de calidad, el uso en produccion no esta respaldado por evidencia.
- Arquitectura no estandar: la ausencia de codigo de inferencia documentado y de formatos GGUF/safetensors complica el despliegue fuera del entorno del autor.
- Modelo con 0 descargas y 0 likes: no hay validacion independiente de los resultados declarados.
- La model card mezcla resultados teoricos con especificaciones del modelo; los datos de entrenamiento (tokens, dataset, RLHF/DPO) no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-32M-Omega12-mw40-Wave164Legendre-2casc-Topology132
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
