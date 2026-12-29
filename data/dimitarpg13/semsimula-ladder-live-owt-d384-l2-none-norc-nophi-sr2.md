# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2` es un modelo de lenguaje de investigacion de 76,4 millones de parametros desarrollado por el autor dimitarpg13 dentro del programa *semsimula* (Generation 3). Su rasgo definitorio es que no es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecanica lagrangiana, sin bloque de atencion ni atencion alguna, entrenado sobre OpenWebText en ingles.

Esta es la variante SR2-NP, entrenada desde cero sin la fuerza de pares enrutada (sin red de score, sin enrutado top-k y sin potencial de pares). La unica via de comunicacion entre tokens son los cinco canales de contexto enrutados por contenido (ξ). Se entrena con los mismos datos, planificador y semilla que SR2, con un presupuesto de 532,48 millones de tokens.

Es relevante porque el autor demuestra que eliminar la fuerza de pares del diseno apenas degrada la perplejidad (58,51 frente a 58,32 de SR2, un +0,3 %), lo que abarata la inferencia del nucleo conservativo y sirve como base para las palancas posteriores del programa de productizacion. Es, ademas, una linea de investigacion alternativa a la arquitectura transformer dominante, con interes academico para quienes exploran modelos fisicamente informados y energy-based.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservativo con potencial escalar, mecanica lagrangiana y geometria riemanniana (integracion exacta de modos rigidos como osciladores amortiguados; integrador BAOAB, formulacion CFC) |
| Parametros totales | 76.434.307 (137.803 menos que SR2 por no incluir la fuerza de pares, su cabeza de score ni su escala por capa) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Evaluado a bloques de 512 tokens; longitud de contexto maxima declarada no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (libreria `pytorch`); repo de 0,6 GB; no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un *conservative language model* de Generation 3: sustituye el bloque transformer por una dinamica fisica. Los modos rigidos se integran como osciladores amortiguados exactos (integrador BAOAB, formulacion CFC) y la generacion se apoya en un potencial escalar, un marco lagrangiano y metricas riemannianas (geodesicas riemannianas, metrica de Jacobi, espacio de Fock, potencial gaussiano anisotropo). No hay bloque de atencion. En esta variante SR2-NP se omite por completo la fuerza de pares enrutada V_φ: no existe red de score, ni enrutado top-k, ni potencial de pares. La unica via de comunicacion entre tokens son los cinco canales de contexto enrutados por contenido (ξ).

El entrenamiento se realizo sobre OpenWebText (split de validacion para evaluacion), con 532.480.000 tokens exactos (32.500 pasos × 32 × 512), mismos datos, planificador y semilla que SR2, con presupuesto de tokens emparejado con el resto de la escalera. En un A100 de 40 GB el entrenamiento costo 0,68 s por paso, con pico de memoria de 15,1 GB (19,4 GB con evaluacion), sin pasos saltados ni disparos de watchdog en la salida superviviente hasta el paso 28.000. La norma global del gradiente supero 1,0 en 1 de cada 560 pasos registrados (paso 300, 1,08, en warm-up). El autor no reporta RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles dentro de la tarea `text-generation`; evaluado con perplejidad a bloques de 512 tokens.
- Modelo de investigacion de mecanismo: pensado para estudios de ablacion y escaleras pre-registradas, no para uso general.
- Comunicacion entre tokens mediante cinco canales de contexto enrutados por contenido (multi-canal ξ).
- Nucleo conservativo con integracion exacta de modos rigidos: inferencia fisicamente informada y energy-based.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue no documentada: solo se declara ingles.

## Casos de uso

- Investigacion en arquitecturas alternativas al transformer: el modelo sirve como punto de comparacion controlado (mismo presupuesto de 532,48 M tokens, mismo corpus, mismo tokenizador) frente a variantes con y sin fuerza de pares, para estudiar como aprende un modelo sin atencion.
- Estudios de ablacion de mecanismos: al eliminar la fuerza de pares enrutada, es la base para medir el efecto de palancas posteriores en el programa de productizacion del autor (la escalera Gen 3).
- Experimentos de modelos de lenguaje conservativos y energy-based: util para validar integradores (BAOAB, CFC) y metricas riemannianas sobre un fallo concreto de perplejidad.
- Analisis de formacion de huecos (gap formation): el autor publica la evolucion de la perplejidad por fase (warm-up, estable) frente a SR2, util para estudiar estabilidad del entrenamiento con gradientes vivos.
- Reproduccion pre-registrada: con predicciones registradas (NP1, NP2, NP3) antes de entrenar y marcadas como acierto, sirve como caso de estudio de metodologia experimental rigurosa.
- Evaluacion comparativa con GPT-2 en un regimen de escala pequena (relacion de perplejidad 1,175× frente a GPT-2 emparejado) para medir la brecha de arquitecturas no transformer en OpenWebText a ~76 M de parametros.
- Docencia e investigacion sobre retropropagacion a traves de integradores ("live gradients"): el modelo conserva gradientes vivos por el procedimiento de integracion, lo que lo hace didactico frente a metodos de energia que no diferencan a traves de la dinamica.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados):

| Metrica | Valor | Detalle |
|---|---|---|
| Perplejidad de validacion (OpenWebText, bloque 512) | 58,51 | Media de las tres ultimas evaluaciones de 500 pasos a bloque 512 ("settled") |
| Mejor perplejidad | 56,71 | En el paso 31.000 |

Comparativa del propio autor (mismo presupuesto de 532,48 M tokens, mismo corpus y tokenizador):

| Modelo | Fuerza de pares | Parametros | PPL settled | vs este modelo | vs GPT-2 |
|---|---|---|---|---|---|
| **Este modelo (SR2-NP)** | ninguna | 76.434.307 | 58,51 | — | 1,175× |
| SR2 (Gen 3) | entrenada | 76.572.110 | 58,32 | +0,3 % | 1,171× |
| K4-R6 (Gen 3, banco menor) | entrenada | 64.761.802 | 59,61 | −1,8 % | 1,197× |
| gpt2-matched | — | — | 49,81 | +17,5 % | 1,000× |

Detalles adicionales: la media "settled" procede de 58,45, 58,54 y 58,55. Retirar la fuerza de pares de un SR2 ya entrenado cuesta un 1,8 % en 16 ventanas de validacion de 512 tokens (59,36 frente a 58,28), mientras que este modelo entrenado sin ella lee 58,41 en esas mismas ventanas. Las predicciones pre-registradas NP1, NP2 y NP3 se registraron como acierto (dentro de +2 %, dentro de +1 % y diferencia media de −0,0041 nats en la fase estable, donde este modelo es inferior a SR2 en 30 de 33 evaluaciones).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El entrenamiento uso 15,1 GB de pico (19,4 GB con evaluacion) en un A100 40 GB a 0,68 s por paso, lo que da una referencia orientativa del orden de magnitud para GPU de centro de datos.
- GPU recomendadas: la unica documentada es una A100 40 GB para entrenamiento. Inferencia no documentada.
- Compatibilidad con GPU de consumo: no disponible (no se declaran cuantizaciones ni formatos GGUF).
- Opciones de despliegue: solo se declara PyTorch (libreria `pytorch`); vLLM, llama.cpp, Ollama y TGI no estan soportados o no se mencionan, y el caracter no transformer y sin atencion lo hace improbable en los motores optimizados para transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OWT, block 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SR2-NP) | 76,4 M | evaluado a 512 | 58,51 | CC-BY-4.0 | Hugging Face, PyTorch |
| [SR2](https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2) | 76,6 M | evaluado a 512 | 58,32 | CC-BY-4.0 | Hugging Face |
| [K4-R6](https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6) | 64,8 M | evaluado a 512 | 59,61 | CC-BY-4.0 | Hugging Face |
| [gpt2-matched](https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched) | no disponible | no disponible | 49,81 | no disponible | Hugging Face |

No se dispone de comparativas con modelos externos a la familia semsimula mas alla del gpt2-matched del autor; las alternativas de la misma categoria (no transformer, ~76 M) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigacion de 76 M de parametros: no alcanza el rendimiento de un GPT-2 emparejado (relacion 1,175× de perplejidad), por lo que no es adecuado para aplicaciones de produccion.
- Alucinacion: no hay evaluacion de generacion, solo perplejidad; el riesgo de texto incoherente es alto a esta escala y sin atencion.
- Idiomas: solo ingles; no hay cobertura multilingue.
- Contexto: evaluado a bloques de 512 tokens; no se declara una ventana maxima, pero el diseno conservativo con canales ξ no esta validado a longitudes mayores.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero los pesos son de investigacion y no hay garantias de calidad.
- Restriccion practica: al no ser transformer, no es compatible con los motores de inferencia optimizados habituales (vLLM, TGI) ni con cuantizacion GGUF documentada.
- Resultados autoinformados y marcados como no verificados (`verified: false`); no hay evaluacion independiente.
- La magnitud de los aciertos pre-registrados (NP1-NP3) se evalua sobre las propias predicciones del autor, sin revision externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2 (referencia con fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- SR2-mix (fuerza de pares de mezcla sin router): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix
- SR2-NC (canales sin termino de contenido): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-xinc-sr2
- K4-R6: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6
- gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3 (escalera de gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Coleccion Gen 3 (fuerza de pares de campo medio): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Coleccion Gen 3 (canales sin termino de contenido): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-channels-without-content-term-6b333f885bd22c6b4909f619
- Nota de la etapa 3 (configuracion y puntuacion): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3_SR2_Without_Pair_Force.md
- Repositorio del articulo: https://github.com/dimitarpg13/semsimula-paper
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
