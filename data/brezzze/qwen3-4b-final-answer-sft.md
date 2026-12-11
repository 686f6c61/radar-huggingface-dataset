# brezzze/qwen3-4b-final-answer-sft

## Resumen

`brezzze/qwen3-4b-final-answer-sft` es un ajuste fino supervisado (SFT) del modelo Qwen3-4B de Alibaba, publicado por el usuario brezzze. El objetivo es muy concreto: modificar el formato de salida tras el cierre del razonamiento, de manera que el modelo emita únicamente la línea `Final answer: \boxed{...}` y se detenga, en lugar de escribir un resumen de la solución como hace el modelo base. El razonamiento interno no se altera.

Se trata de un modelo denso de 4.022.468.096 parámetros (aproximadamente 4B), con pesos en BF16 y una longitud de contexto heredada del modelo base Qwen3-4B. El ajuste se realizó sobre 5.000 problemas de DeepScaleR resueltos correctamente por el propio Qwen3-4B, con pérdida calculada exclusivamente sobre los tokens de la línea final (unos 14 tokens por ejemplo).

La relevancia de este checkpoint es acotada pero clara: resuelve un problema de parsing en pipelines de evaluación matemática, donde el texto posterior al cierre del razonamiento complica la extracción automática de la respuesta. El modelo está pensado para entornos de investigación y evaluación, no como un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | pesos publicados en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de la revision `1cfa9a7208912126459214e8b04321603b3df60c` de Qwen3-4B, un transformer denso con modo de razonamiento explicito delimitado por etiquetas think. El ajuste no modifica la arquitectura ni el comportamiento del razonamiento: solo la fase posterior al cierre.

El entrenamiento consistio en un ajuste fino completo (full fine-tuning) con FSDP2 sobre 4 GPU A100, optimizador AdamW, learning rate 1e-6 con schedule coseno y 3% de warmup, batch efectivo de 16 y 50 de 100 pasos planificados. Los datos son 5.000 problemas de DeepScaleR resueltos correctamente por el Qwen3-4B base mediante muestreo propio (T=0.6, top_p=0.95), verificados con Math-Verify y descartando aquellos que no cerraron el razonamiento de forma natural dentro del limite de 16.384 tokens. La perdida se calculo unicamente sobre los aproximadamente 14 tokens de la linea `Final answer: \boxed{X}<|im_end|>`, enmascarando prompt y razonamiento. La NLL sobre los tokens entrenados bajo de 2,67 a 0,007 en 250 problemas de validacion.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, heredado de Qwen3-4B.
- Modo de razonamiento explicito con etiquetas think, seguido de una linea final normalizada `Final answer: \boxed{...}`.
- Resolucion de problemas de competicion matematica (MATH-500, AMC, OlympiadBench).
- Formato de salida determinista y facil de parsear tras el cierre del razonamiento (93,6% de las trazas cerradas por el modelo siguen exactamente el formato).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion automatizada de matematicas: el formato fijo `Final answer: \boxed{...}` permite extraer la respuesta con una expresion regular sin heuristica adicional, lo que simplifica los pipelines de benchmark tipo MATH-500 u OlympiadBench.
- Generacion de datasets de razonamiento: al producir trazas con cierre limpio, es util para sintetizar pares problema-solucion en formato consistente para entrenamiento posterior.
- Verificacion con Math-Verify: la salida normalizada encaja directamente con verificadores automaticos, reduciendo falsos negativos por texto adicional tras la respuesta.
- Investigacion sobre SFT selectivo: sirve como caso de estudio de ajuste con perdida restringida a una cola de tokens, util para experimentos sobre control de formato sin degradar el razonamiento.
- Tutoria matematica en ingles: puede emplearse en entornos educativos donde se requiera mostrar el razonamiento y una respuesta final claramente delimitada.
- Componente en pipelines de razonamiento multi-paso: como submodulo resolutor de problemas matematicos dentro de un sistema mayor que consuma la respuesta en formato boxed.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy, prompt plano, razonamiento limitado a 16.384 tokens y 1.214 problemas.

| Benchmark | Este modelo | Qwen3-4B base (greedy) |
|---|---|---|
| MATH-500 | 94,2% | 91,8% |
| AMC 2023 | 92,5% | 92,5% |
| OlympiadBench | 74,6% | 72,4% |
| Total | 83,3% | 81,1% (5 ejecuciones: 79,8-81,1%) |
| Tokens de razonamiento medios | 6.836 | 6.933 |
| Cerrado por el modelo / tope 16.384 / sin cierre | 1.031 / 183 / 0 | 1.021 / 193 / 0 |
| Linea final exacta `Final answer: \boxed{…}` | 965 de 1.031 (93,6%) | no aplica |

El autor advierte que la diferencia de unos 2 puntos no debe atribuirse al SFT, ya que la ejecucion del modelo base forzo el prefijo `Final answer: \boxed{`.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 8 GB solo para pesos, mas overhead de activaciones y cache KV; el repositorio ocupa 8,1 GB.
- GPU recomendadas para entrenamiento o inferencia a plena precision: A100 40/80 GB o H100; el entrenamiento se realizo en 4xA100.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, 4090, 3090) en BF16; con cuantizacion a 8 o 4 bits cabria en 8-12 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp u Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada. Los razonamientos medios de 6.836 tokens implican generaciones largas y costosas en tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-final-answer-sft | 4,02B | no disponible | 94,2% | apache-2.0 | Hugging Face |
| Qwen3-4B (base) | ~4B | no disponible | 91,8% | apache-2.0 | Hugging Face |
| Alternativas de 4B con formato boxed | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Problemas con multiples respuestas: el 6,4% restante de las trazas (mayoritariamente OlympiadBench) emite varios `\boxed{}` o texto adicional, ya que esos casos no estaban en los datos de entrenamiento.
- Dentro del razonamiento el modelo tiende a escribir `**Final Answer** \boxed{...}` antes de cerrar, igual que el modelo base; el parser debe ignorar el contenido interno.
- El ajuste solo controla el formato posterior al cierre; no mejora sustancialmente la precision matematica.
- Idioma limitado al ingles segun la model card; no se garantiza comportamiento en castellano.
- Riesgo de alucinacion inherente al modelo base en problemas fuera de distribucion.
- Sesgos no documentados en la informacion disponible.
- Licencia apache-2.0 permite uso comercial, pero el checkpoint es un experimento de investigacion con solo 50 pasos de entrenamiento y validacion limitada.
- No se documentan cuantizaciones oficiales ni soporte de tool calling; verificar antes de integrar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brezzze/qwen3-4b-final-answer-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de referencia DeepScaleR: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
