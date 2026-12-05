# abhinand/Osler-4B

## Resumen

Osler-4B es un modelo de decisión clínica y médica general de 4,55 mil millones de parámetros, publicado por el desarrollador abhinand bajo licencia Apache-2.0. Se trata de un modelo "System One" de una sola pasada: en lugar de generar texto libre, recibe un estado clínico (una nota de historia clínica electrónica, un informe de alta, un registro de ensayo clínico, una ficha técnica de fármaco o una pregunta médica) junto con preguntas tipadas (`choice` sobre 2-255 opciones, `noul` sí/no o `score` sobre 2-10 niveles ordenados) y devuelve probabilidades calibradas en una única pasada de prefill, sin generación de texto.

El modelo deriva de `perplexity-ai/pplx-decider-flash-v1.2`, a su vez construido sobre `Qwen/Qwen3.5-4B`, y se distribuye como pesos fusionados en BF16 (LoRA de atención con `r=32` ya integrado) junto con un readout de códigos de opción de dimensiones `[255, 2560]` y el runtime `modeling_osler.py`. Su relevancia actual reside en que ocupa la frontera de Pareto eficiencia-precisión: con 9,6 GB de VRAM y 26,5 ms por ítem cabe en una única GPU de 12-16 GB y alcanza un macro de 0,7530 en el conjunto de cinco pruebas, superando a modelos de 8,95B y quedando a 0,7 puntos de uno de 27B con 5,5 veces menos VRAM.

La calibración por tipo de pregunta viene integrada en el checkpoint (`choice: 1,5222`, `noul: 2,3744`, `score: 1,5388`) y se aplica automáticamente tanto desde `AutoModel` como desde `Decider`. El modelo está orientado exclusivamente al inglés y su pipeline declarado en Hugging Face es `zero-shot-classification`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer `Qwen3_5Model` con LoRA de atención (`r=32`) fusionada y readout de códigos de opción `[255, 2560]`; modo "System One" de una sola pasada |
| Parámetros totales | 4.539.265.536 (4,55B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, shards), con código personalizado `modeling_osler.py` y runtime `pplx_decider` |

## Arquitectura y entrenamiento

El modelo es un transformer denso basado en `Qwen3_5Model`, sobre el que se ha aplicado un ajuste LoRA de atención con rango 32 que posteriormente se ha fusionado en los pesos, dando lugar a un checkpoint autónomo en BF16. La cabeza de decisión no es generativa: un readout de códigos de opción de dimensiones `[255, 2560]` permite puntuar hasta 255 alternativas por pregunta, y el runtime aplica calibraciones por tipo de pregunta (`choice`, `noul`, `score`) ajustadas en desarrollo. El modo "System One" implica que toda la inferencia se resuelve en un único paso de prefill, sin decodificación autoregresiva.

El modelo base inmediato es `perplexity-ai/pplx-decider-flash-v1.2` (revisión `9ff7cf9838e59df461c276b244d2af58`, Apache-2.0), que a su vez parte de `Qwen/Qwen3.5-4B`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; tampoco describe innovaciones como decodificación especulativa o atención lineal. La información disponible se limita a los resultados de evaluación y a la arquitectura de decisión calibrada.

## Capacidades

- Clasificación zero-shot y decisión clínica sobre estados clínicos arbitrarios (notas de EHR, informes de alta, registros de ensayos clínicos, fichas técnicas de fármacos, preguntas médicas).
- Preguntas de tipo `choice` con entre 2 y 255 opciones, sin el límite habitual de 10 opciones de otros modelos.
- Preguntas de tipo `noul` (sí/no) para confirmar o descartar diagnósticos y hallazgos.
- Preguntas de tipo `score` sobre 2-10 niveles ordenados, útil para graduar la fuerza de la evidencia.
- Devolución de probabilidades calibradas en una sola pasada de prefill, sin generación de texto.
- Abstención calibrada mediante un único umbral de confianza: 98,2 % de precisión al 80 % de cobertura y 99,8 % al 50 % en documentación clínica.
- Manejo de negación y hallazgos descartados (por ejemplo, confirmar ausencia de embolia pulmonar cuando la CTA es negativa).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido según la información disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Triaje y clasificación de urgencia en servicios de admisión: dado un conjunto de constantes vitales y hallazgos de laboratorio, el modelo devuelve en una sola pasada la probabilidad de síndrome de alta acuidad entre las opciones definidas, con calibración integrada que permite fijar umbrales de derivación.
- Validación de codificación clínica y documentación: sobre informes de alta y notas de EHR, responde preguntas `noul` sobre si la documentación respalda un diagnóstico concreto, con un rendimiento medido de 0,8269 en el conjunto de EHR y documentación clínica.
- Cribado de elegibilidad en ensayos clínicos: el modelo puntúa registros de pacientes frente a criterios de inclusión y exclusión tipados como opciones `choice`, aprovechando el soporte nativo de hasta 255 alternativas.
- Verificación de indicaciones en fichas técnicas de fármacos: preguntas `noul` y `score` sobre contraindicaciones, interacciones y fuerza de la evidencia permiten construir un comprobador automatizado previo a la prescripción.
- Segunda lectura y control de calidad de decisiones clínicas: con 26,5 ms por ítem y 9,6 GB de VRAM, puede desplegarse como servicio de verificación en tiempo real sobre cada nota generada por un sistema de dictado.
- Priorización de bandejas de revisión con abstención: usando el umbral de confianza único, el modelo alcanza el 98,2 % de precisión al 80 % de cobertura, lo que permite enrutar solo los casos de baja confianza a revisión humana.
- Evaluación comparativa de modelos médicos: sirve como componente de referencia en pipelines de evaluación tipo MedDecide-Bench para medir calibración (ECE) y precisión en paneles externos.

## Benchmarks y rendimiento

| Métrica | Osler-4B | Osler-9B | elephant-1 (8,95B) | pplx-27B (26,09B) |
|---|---|---|---|---|
| Macro 5-set | 0,7530 | 0,7801 | 0,7261 | 0,7600 |
| Fresh Tier-2 | 0,8883 | 0,9008 | no disponible | 0,8843 |
| EHR y documentación clínica | 0,8269 | no disponible | no disponible | 0,7411 |
| ECE en panel externo | 0,0374 | 0,0229 | 0,0873 | 0,1131 |
| MedNLI independiente | 0,8910 | 0,8917 | 0,8713 | 0,8748 |
| VRAM | 9,6 GB | 17,3 GB | no disponible | 52,9 GB |
| Latencia por ítem | 26,5 ms | 33,7 ms | 75,4 ms | 91,0 ms |

Osler-4B ocupa el tercer puesto global entre los 14 modelos evaluados en el conjunto completo. Supera a `elephant-1` en 2,7 puntos con la mitad de VRAM y 2,8 veces menos latencia, y queda a 0,7 puntos de `pplx-27B` con 5,5 veces menos VRAM y 3,4 veces menor latencia. Domina estrictamente a `MedDecider-4B`, `Qwen3.5-4B` y `d1-2B` en los cinco conjuntos principales. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 9,6 GB en BF16 para el checkpoint fusionado completo.
- Cabe en una única GPU de consumo de 12-16 GB (por ejemplo, RTX 4070 Ti Super, RTX 4080, RTX 4090) y en GPUs de datacenter como A100 o H100 con holgura.
- Despliegue mediante `transformers>=5.0.0` con `trust_remote_code=True` y las dependencias `torch`, `safetensors`, `accelerate` y `pillow`; no requiere librerías externas de decisión.
- El runtime `pplx_decider` viene incluido en el repositorio junto con `modeling_osler.py`.
- Latencia medida: 26,5 ms por ítem en el hardware de referencia del autor (no especificado).
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el modelo no es generativo y depende de código personalizado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro 5-set | VRAM | Latencia | Licencia |
|---|---|---|---|---|---|---|
| Osler-4B | 4,55B | no disponible | 0,7530 | 9,6 GB | 26,5 ms | Apache-2.0 |
| Osler-9B | 8,39B | no disponible | 0,7801 | 17,3 GB | 33,7 ms | Apache-2.0 |
| elephant-1 | 8,95B | no disponible | 0,7261 | no disponible | 75,4 ms | no disponible |
| pplx-27B | 26,09B | no disponible | 0,7600 | 52,9 GB | 91,0 ms | no disponible |

La comparativa se limita a los modelos incluidos en la evaluación MedDecide; no se dispone de datos de contexto, licencia ni disponibilidad para `elephant-1` y `pplx-27B` en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente en inglés; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- No es un modelo generativo: no produce texto explicativo, solo probabilidades sobre opciones predefinidas, lo que limita su uso en tareas conversacionales.
- Requiere definir manualmente las preguntas, opciones y criterios; la calidad de la salida depende de un diseño cuidadoso de las opciones (hasta 255).
- Riesgo de alucinación estructural bajo en tanto que no genera texto libre, pero las probabilidades pueden estar mal calibradas fuera de la distribución de los conjuntos de evaluación (EHR, ensayos, fichas técnicas y QA médica).
- La calibración por tipo de pregunta está ajustada en desarrollo y podría no transferir a dominios clínicos distintos de los evaluados.
- No se documentan sesgos demográficos, de género ni étnicos; dado el dominio clínico, es imprescindible auditar el comportamiento en subpoblaciones antes de un uso en producción.
- Uso previsto como apoyo a la decisión, no como sustituto del juicio clínico; cualquier despliegue en atención sanitaria requiere validación regulatoria y supervisión humana.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `Qwen3.5-4B` y el intermedio `pplx-decider-flash-v1.2` deben verificarse por separado.
- El repositorio ocupa 9,1 GB y depende de código personalizado (`trust_remote_code=True`), lo que implica revisar `modeling_osler.py` antes de ejecutarlo en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhinand/Osler-4B
- Modelo base intermedio: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Artículo (arXiv:2611.39842): https://arxiv.org/abs/2611.39842
- Página del proyecto: https://abhinand5.github.io/MedDecide
- Leaderboard en vivo: https://huggingface.co/spaces/abhinand/MedDecide-Leaderboard
- Dataset MedDecide-Bench: https://huggingface.co/datasets/abhinand/MedDecide-Bench
- Repositorio GitHub: https://github.com/abhinand5/MedDecide
- Ejemplos clínicos: https://github.com/abhinand5/MedDecide/blob/main/docs/examples.md
- Modelo insignia Osler-9B: https://huggingface.co/abhinand/Osler-9B
- Colección en Hugging Face: https://huggingface.co/collections/abhinand/osler-calibrated-medical-decision-models-6b0af4d7e2e7a5eed75e3619
