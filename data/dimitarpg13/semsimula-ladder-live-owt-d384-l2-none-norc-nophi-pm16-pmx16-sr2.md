# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2

## Resumen

`dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2` (abreviado PMX-K16-NP) es un modelo de lenguaje experimental de 76,4 millones de parametros desarrollado por dimitarpg13 dentro del proyecto SemSimula, una linea de investigacion sobre "conservative language models" basados en mecanica lagrangiana y potenciales escalares en lugar de la arquitectura transformer clasica. Pertenece a la generacion 3 del estudio ladder del autor y es un ablation mecanistica pre-registrada: elimina la fuerza de pares enrutada (V_φ) del modelo padre PMX-K16, manteniendo el resto de componentes identicos.

El modelo integra de forma exacta 16 pozos de modo de Poisson (Poisson-mode wells) en un flujo de segundo orden amortiguado (integrador BAOAB con fuerza conservativa y metrica riemanniana de Jacobi), sin bloque de atencion ni red de score, y con tokens que interactuan entre si unicamente a traves de cinco canales de contexto ξ enrutados por contenido. Se entrena desde cero sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens.

Su relevancia es fundamentalmente metodologica: la comparacion pareada con PMX-K16 (54,21 frente a 54,24 de perplejidad, una diferencia del −0,06%) muestra que en regimen de segundo orden la fuerza de pares no aporta mejora medible, a diferencia de lo que ocurria en primer orden. Forma parte de un cuadrado de comparacion 2x2 entre orden de integracion y presencia de fuerza de pares. No es un modelo orientado a produccion, sino a investigacion reproducible con datos y configuracion controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo conservativo no transformer: potencial escalar con 16 pozos de modo de Poisson, flujo lagrangiano de segundo orden (BAOAB), metrica riemanniana de Jacobi, cinco canales de contexto enrutados por contenido (ξ); sin bloque de atencion ni red de score |
| Parametros totales | 76.440.514 (76,4 M) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrenado y evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos en formato PyTorch) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (tamano del repo: 0,9 GB) |

## Arquitectura y entrenamiento

SemSimula PMX-K16-NP abandona el transformer: no hay bloque de atencion, no hay red de score y no hay enrutamiento top-k. El modelo se formula como un sistema dinamico lagrangiano de segundo orden con un potencial escalar anisotropo de tipo gaussiano que integra exactamente 16 pozos de modo de Poisson en el flujo amortiguado mediante el integrador BAOAB. La interaccion entre tokens se canaliza a traves de cinco canales de contexto ξ enrutados por contenido, y la geometria del espacio latente se modela con metricas riemannianas de Jacobi (geodesicas riemannianas). La ablation concreta respecto al modelo padre PMX-K16 es la eliminacion de la fuerza de pares V_φ junto con su cabeza de score y su escala por capa, lo que reduce 137.803 parametros (76.440.514 frente a 76.578.318).

El entrenamiento se realizo desde cero con datos, calendario, lotes y semilla identicos a PMX-K16 para permitir comparacion pareada: 32.500 pasos, lote de 32 y bloques de 512 tokens, lo que da un total de 532.480.000 tokens vistos, sobre el corpus Skylion007/openwebtext. El autor no reporta RLHF, DPO ni ajuste por instrucciones. El estudio esta pre-registrado y es un modelo de "live gradients" de tercer generacion; la comprobacion de salud del entrenamiento indica que no hubo pasos omitidos ni alertas de watchdog o spikes, y que la norma global del gradiente supero 1,0 en 33 de 650 pasos registrados (6 en el warm-up, maximo 2,44 en el paso 6.300).

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Razonamiento y modelado de lenguaje a nivel de bloque de 512 tokens; no se reportan resultados especificos de razonamiento, matematicas ni codigo.
- Modelo de investigacion para ablaciones de mecanismo: la principal capacidad demostrada es participar en comparaciones controladas frente a sus variantes hermanas (PMX-K16, FO-b-PMX-K16, FO-b-PMX-K16-NP, SR2-NP).
- Los tokens se comunican solo a traves de los cinco canales de contexto ξ, lo que lo convierte en una prueba empirica de si la force de pares enrutada es necesaria.
- Capacidades multilingues: no disponibles; el entrenamiento es unicamente en ingles sobre OpenWebText.
- No hay soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito, ni etiquetas think.

## Casos de uso

- Reproduccion academica del cuadrado 2x2 orden x fuerza de pares: el modelo permite verificar de forma pareada si la fuerza de pares aporta en segundo orden (54,21 frente a 54,24, −0,06%) y contraponerlo al resultado en primer orden, donde FO-b-PMX-K16-NP mejora un 0,63% al eliminarla. Es el caso de uso principal.
- Estudio de modelos conservativos como alternativa al transformer: sirve para analizar si un sistema lagrangiano con integrador BAOAB y metrica de Jacobi puede igualar una perplejidad de ~54 sobre OpenWebText con un presupuesto de 532 M tokens.
- Ablacion de "dependencia frente a valor" de mecanismos: comparando el modelo entrenado sin fuerza de pares con el modelo padre al que se le desactiva se observa un coste de +1,71% en 16 ventanas de validacion, lo que permite ilustrar que un mecanismo entrenado no necesariamente es necesario en inferencia.
- Docencia e investigacion en modelos informados por la fisica (physics-informed): el codigo y las configuraciones permiten mostrar como se integra exactamente un potencial de 16 pozos de Poisson en un flujo de segundo orden.
- Experimentacion con arquitecturas no-transformer (SSM, EBM, modelos lagrangianos, Fock-space): el modelo sirve como linea base de ~76 M parametros con datos y presupuesto de tokens conocidos para contrastar nuevas variantes.
- Referencia de perplejidad relativa a GPT-2: el autor reporta 1,088x respecto a la referencia gpt2-matched (49,81), lo que facilita parametros de comparacion en entornos de laboratorio con recursos limitados.

## Benchmarks y rendimiento

Los datos declarados por el autor (no verificados) corresponden a perplejidad de validacion sobre OpenWebText, bloque de 512 tokens, media de las ultimas tres evaluaciones de 500 pasos en regimen establecido ("settled").

| Modelo | Orden | Fuerza de pares | Parametros | PPL establecida | Relacion con este modelo |
|---|---|---:|---:|---:|---:|
| **este modelo (PMX-K16-NP)** | 2.º | ninguna | 76.440.514 | **54,21** | — |
| PMX-K16 | 2.º | entrenada | 76.578.318 | 54,24 | −0,06% |
| FO-b-PMX-K16-NP | 1.º | ninguna | 76.440.514 | 53,39 | +1,54% |
| FO-b-PMX-K16 | 1.º | entrenada | 76.578.318 | 53,73 | +0,89% |
| SR2-NP (sin pozos) | 2.º | ninguna | 76.434.307 | 58,51 | −7,35% |
| gpt2-matched (referencia) | — | — | No disponible | 49,81 | +8,83% |

Notas del autor: la perplejidad establecida es la media de las tres ultimas evaluaciones (54,19, 54,31, 54,12); el mejor valor fue 52,26 en el paso 31.000, que el autor describe como un lote de evaluacion facil para toda la carrera de modelos. El modelo ve exactamente 532.480.000 tokens de entrenamiento (32.500 pasos x 32 x 512). En el cuadrado 2x2, el coste de pasar a primer orden es de −0,94% cuando hay fuerza de pares y de −1,51% cuando no la hay; la interaccion entre orden y fuerza de pares es de unos 0,57 puntos porcentuales.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (float32): aproximadamente 0,31 GB de pesos (76,4 M parametros) mas estado del integrador y buffers de los canales ξ; el repo ocupa 0,9 GB, por lo que un presupuesto de 2-4 GB de VRAM es suficiente.
- En float16/bfloat16 la carga de pesos baja a unos 0,15 GB; no se reportan versiones cuantizadas del modelo.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4070, RTX 4090) para investigacion; tambien cabe en CPU, dado el tamano del modelo.
- Opciones de despliegue: el modelo esta en PyTorch puro (no se declara soporte de vLLM, TGI ni formato GGUF/Ollama), por lo que el despliegue requiere ejecutar el codigo del proyecto SemSimula con el integrador BAOAB.
- Latencia y throughput: no disponibles; el coste computacional incluye pasos del integrador de segundo orden y la evaluacion de la metrica riemanniana, que no son comparables a un transformer estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText (val) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PMX-K16-NP (este modelo) | 76,4 M | No disponible (bloques de 512) | 54,21 | CC-BY-4.0 | Hugging Face |
| PMX-K16 | 76,6 M | No disponible (bloques de 512) | 54,24 | CC-BY-4.0 | Hugging Face |
| FO-b-PMX-K16-NP | 76,4 M | No disponible (bloques de 512) | 53,39 | CC-BY-4.0 | Hugging Face |
| SR2-NP (sin pozos) | 76,4 M | No disponible (bloques de 512) | 58,51 | CC-BY-4.0 | Hugging Face |
| gpt2-matched (referencia) | No disponible | No disponible | 49,81 | No disponible | Hugging Face |

No se dispone de comparacion con modelos de proposito general de tamano similar (por ejemplo, GPT-2 small) mas alla de la referencia gpt2-matched que reporta el autor, que lo sitúa 1,088x por encima en perplejidad.

## Limitaciones y advertencias

- Es un modelo de investigacion de 76 M parametros entrenado sobre 532 M tokens; su calidad de generacion queda muy por debajo de GPT-2 matched (54,21 frente a 49,81 de perplejidad) y no es apto para uso en produccion.
- Solo entiende ingles; no hay soporte multilingue.
- La evaluacion se limita a perplejidad en OpenWebText con bloques de 512 tokens; no hay benchmarks de MMLU, HumanEval ni GSM8K, ni evaluaciones humanas.
- Riesgo de alucinacion alto y no cuantificado: no hay ajuste por instrucciones, RLHF ni DPO documentados.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el modelo es experimental y no incluye garantias de idoneidad.
- No se ofrece formato GGUF ni cuantizaciones; la inferencia requiere el codigo especifico del proyecto SemSimula y el integrador BAOAB, no un runtime estandar.
- Las metricas del model-index son declaradas por el autor y estan marcadas como no verificadas (verified: false).
- El autor advierte que la mejor perplejidad registrada (52,26 en el paso 31.000) coincide con un lote de evaluacion facil para todos los modelos de la serie, por lo que no debe usarse como cifra representativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2
- Modelo padre PMX-K16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Variante de primer orden sin fuerza de pares (FO-b-PMX-K16-NP): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob
- Variante de primer orden con fuerza de pares (FO-b-PMX-K16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Variante sin pozos (SR2-NP): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Referencia gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3 (live-gradient ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Coleccion Gen 3 (primer vs segundo orden): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Nota de pre-registro stage 3f: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3f_PMX_K16_Without_Pair_Force.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
