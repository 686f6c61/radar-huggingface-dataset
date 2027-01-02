# cahlen/confrac-320m-instruct

## Resumen

Confrac-320M v1.2 Instruct es un modelo de generacion de codigo de 247,7 M de parametros (214,2 M sin embeddings) desarrollado por cahlen, con etiqueta nominal de 320M pero con peso real de 247,7 M. Se trata de un ajuste fino instruccional del modelo base cahlen/confrac-320m-base, entrenado de extremo a extremo en una unica NVIDIA RTX 5090 con un presupuesto acumulado de 13,15 mil millones de tokens. Su proposito es demostrar que un modelo pequeno, entrenado con datos fuertemente verificados y curado (zero-leakage), puede alcanzar resultados competitivos en generacion de codigo Python frente a modelos de mayor tamano y mucho mayor presupuesto de preentrenamiento.

La relevancia del modelo radica en su eficiencia: con 2 veces menos parametros y aproximadamente 418 veces menos tokens de preentrenamiento que Qwen2.5-Coder-0.5B Base, declara superarlo en HumanEval (28,66% frente a 28,0%) y en MBPP (48,25% frente a un rango aproximado de 41,5-45%). El modelo emplea una arquitectura propia denominada "confrac" basada en fracciones continuas y operador de transferencia, con un regimen de capas efectivas configurable (R=2 con 38 capas efectivas o R=3 con 56 capas efectivas). Se distribuye bajo licencia Apache 2.0, en formato safetensors con codigo personalizado (`custom_code`), y esta orientado a despliegue en una unica GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Confrac (fracciones continuas / operador de transferencia), con capas efectivas configurables (R=2: 38 capas; R=3: 56 capas) |
| Parametros totales | 247.728.258 (214,2 M sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo se publica en BF16 sin cuantizar, 495,5 MB) |
| Idiomas soportados | codigo (Python) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `custom_code` / `trust_remote_code`) |

## Arquitectura y entrenamiento

Confrac-320M emplea una arquitectura no estandar denominada "confrac", basada en fracciones continuas y un operador de transferencia, con un numero variable de capas efectivas segun el parametro R (38 capas efectivas con R=2 y 56 con R=3). El modelo base (`cahlen/confrac-320m-base`) se preentreno y anealizo hasta 13,15 mil millones de tokens acumulados, con descontaminacion estricta para evitar fuga de datos, alcanzando una perplejidad de 2,994 (R=3) y 2,038 en validacion de libros de texto algoritmicos. El conjunto de datos verificado asociado es `cahlen/confrac-distill-verified-v12`.

El post-entrenamiento de la linea v1.2 se estructura en tres etapas: (1) anealizacion de 4,50 mil millones de tokens sobre libros de texto, matematicas y Python algoritmico; (2) SFT deduplicado de doble modo (R en {2,2,2,3}) durante una epoca limpia sobre 52.049 tareas verificadas con punto de entrada unico (100.454 secuencias de chat y completado), con perdida de validacion descendiendo monotonicamente hasta 0,2885; y (3) RLVR con GRPO puramente binario y pruebas unitarias en sandbox (recompensa de sintaxis a 0,0, G=8), seguido de una mezcla lineal de pesos ("model soup") que combina 0,45 de SFT, 0,35 de RLVR_u20 y 0,20 de una tercera componente RL (el texto de la model card queda truncado en ese punto). No se reporta el uso de RLHF clasico ni DPO.

## Capacidades

- Generacion de codigo en Python, con foco en tareas de funcion unica verificables (formato HumanEval/MBPP).
- Generacion de texto general en ingles con soporte de chat (secuencias de chat en el SFT).
- Bajo indice de errores de sintaxis declarado: 1,83% en HumanEval (R=3) y 0,39% en MBPP (R=2, 1 error en 257 problemas).
- Razonamiento multi-paso limitado: el modelo se entrena para resolver problemas de programacion en una sola pasada, sin reparacion en tiempo de prueba.
- Modo de capas efectivas configurable (R=2 o R=3), que permite intercambiar coste de computo por precision.
- Compatibilidad con despliegue en una unica GPU de consumo (`single-gpu`).
- Capacidad de integrarse en un enjambre de 4 modelos BF16 co-residentes (modelo principal mas 3 especialistas de dominio, `cahlen/confrac-320m-swarm-specialists`) que eleva HumanEval al 52,44%.
- Tool calling / function calling: no disponible.
- Vision, audio o modo "thinking": no disponible.

## Casos de uso

- Autocompletado y generacion de funciones Python en el editor: el modelo produce funciones completas con un 0,39% de errores de sintaxis en MBPP, lo que reduce el coste de validacion posterior en un asistente de IDE.
- Generacion de utilidades y scripts de un solo archivo en pipelines de datos: por su tamano (247,7 M de parametros, 495,5 MB en BF16) cabe en GPU de consumo y se puede servir localmente sin infraestructura de cluster.
- Filtrado y priorizacion de candidatos en tareas de sintesis de codigo: usandolo como generador de primera pasada barato y dejando modelos mayores para el reranking o la reparacion.
- Educacion y practica de programacion: el modelo genera soluciones de problemas algoritmicos verificables y su baja tasa de errores de sintaxis simplifica la evaluacion automatica frente a entornos de correccion de alumnado.
- Despliegue en entornos con recursos muy restringidos (edge, portatiles con GPU modestas): al requerir una sola GPU de consumo y menos de 0,5 GB de memoria en BF16, permite inferencia local donde un modelo de 7B no cabe.
- Base para ajuste fino especifico de dominio: al estar licenciado en Apache 2.0 y entrenado con solo 13,15 mil millones de tokens, un equipo puede reentrenar o hacer SFT sobre un corpus propio con coste acotado.
- Prototipado de enjambres de agentes de codigo: combinado con los especialistas de `cahlen/confrac-320m-swarm-specialists` (1,98 GB en BF16), permite montar un sistema de 4 agentes en una sola GPU con HumanEval del 52,44%.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false` en el model-index). Las metricas corresponden a `pass@1` codicioso de modelo unico y una sola pasada, sin enjambre ni reparacion en tiempo de prueba.

| Benchmark | Metrica | Valor |
|---|---|---|
| HumanEval (164 problemas) | pass@1 (R=3, 56 capas efectivas) | 28,66 (47/164) |
| HumanEval (164 problemas) | pass@1 (R=2, 38 capas efectivas) | 28,05 (46/164) |
| HumanEval (164 problemas) | tasa de error de sintaxis (R=3) | 1,83% |
| MBPP Sanitized (257 problemas) | pass@1 (R=2, 38 capas efectivas) | 48,25 (124/257) |
| MBPP Sanitized (257 problemas) | pass@1 (R=3, 56 capas efectivas) | 45,91 |
| MBPP Sanitized (257 problemas) | tasa de error de sintaxis (R=2) | 0,39% (1/257) |

El autor anade que en MBPP con R=2 no se observaron solapamientos de 13-gramas ni coincidencias de punto de entrada (`0 entry-point / 0 13-gram overlap`). No se han publicado resultados de MMLU, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en BF16 (495,5 MB de pesos para 247,7 M de parametros); en cuantizacion de 8 bits o 4 bits seria incluso menor, aunque no se distribuya checkpoint cuantizado oficial.
- GPU recomendadas: el autor entreno el modelo en 1x NVIDIA RTX 5090; para inferencia es suficiente cualquier GPU de consumo moderna (RTX 30/40/50 series, incluso GPUs con 4-8 GB de VRAM).
- Cabe en GPU de consumo: si, practicamente cualquier GPU discreta reciente e incluso CPU (por su tamano), aunque no se dan cifras de rendimiento en CPU.
- Opciones de despliegue: la model card indica libreria `transformers` con `custom_code` (requiere `trust_remote_code=True`). No se documentan instrucciones para vLLM, llama.cpp, Ollama o TGI; al ser una arquitectura propietaria (no un transformer estandar), el soporte en motores de inferencia genericos es incierto y no disponible en la informacion facilitada.
- Latencia y throughput estimados: no disponible.
- Memoria en modo enjambre: 1,98 GB en BF16 para los 4 modelos (principal mas 3 especialistas).

## Comparativa con modelos similares

| Modelo | Parametros | Tokens de preentrenamiento | HumanEval pass@1 | MBPP pass@1 | Licencia |
|---|---:|---:|---:|---:|---|
| Confrac-320M v1.2 Instruct | 247,7 M | 13,15 B | 28,66% (R=3) / 28,05% (R=2) | 48,25% (R=2) | Apache 2.0 |
| Qwen2.5-Coder-0.5B Base | 494 M | 5.500 B | 28,0% | ~41,5-45% | Apache 2.0 |
| CodeGen-350M-mono | 350 M | 577 B | 12,8% | no disponible | Apache 2.0 |
| TinyStarCoderPy | 164 M | 100 B | 7,84% | no disponible | no disponible |
| Confrac-320M v1.2 enjambre (4 modelos BF16) | 4 x 247,7 M | 13,15 B | 52,44% (86/164) | no disponible | Apache 2.0 |

Las cifras de Qwen2.5-Coder, CodeGen y TinyStarCoderPy proceden de la tabla comparativa de la propia model card del autor; las licencias de CodeGen y TinyStarCoderPy se completan de forma conservadora como "no disponible" salvo donde la model card las mentiona. No hay datos de la comparativa para context length, dado que el modelo no publica longitud de contexto.

## Limitaciones y advertencias

- Modelo de tamano muy reducido (247,7 M de parametros): sus capacidades se limitan sobre todo a Python e ingles; no se documentan otros lenguajes de programacion ni idiomas.
- No se publica longitud de contexto en la model card, lo que impide valorar el uso en conversaciones o ficheros largos sin pruebas propias.
- Riesgo de alucinacion inherente a un modelo entrenado principalmente para tareas de funcion unica: fuera de problemas de programacion autocontenidos, el modelo puede generar codigo o texto incorrecto.
- Los benchmarks son declarados por el autor y no estan verificados externamente (`verified: false` en el model-index).
- Erro de sintaxis bajo pero no nulo: 1,83% en HumanEval (R=3) implica que en produccion conviene un validador o compilador posterior.
- Requiere `custom_code` (confianza en el codigo remoto del repositorio) para cargarse con `transformers`; no es un checkpoint estandar compatible de forma directa con motores como vLLM, llama.cpp, Ollama o TGI.
- Los resultados de 52,44% en HumanEval corresponden a un enjambre de 4 modelos co-residentes, no al modelo individual; presentar esa cifra como rendimiento del modelo unico seria incorrecto.
- El post-entrenamiento descrito en la model card queda truncado en la tercera etapa del recipe (RL), por lo que no se puede confirmar el detalle completo del proceso.
- Fecha de creacion muy reciente (2 de enero de 2027) y 0 descargas/0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Modelo: https://huggingface.co/cahlen/confrac-320m-instruct
- Modelo base: https://huggingface.co/cahlen/confrac-320m-base
- Especialistas del enjambre: https://huggingface.co/cahlen/confrac-320m-swarm-specialists
- Dataset: https://huggingface.co/datasets/cahlen/confrac-distill-verified-v12
- Espacio de demo: https://huggingface.co/spaces/cahlen/confrac-320m-demo
- Coleccion: https://huggingface.co/collections/cahlen/confrac-320m-apache-20-6b3855b0dd64fcecef9215c6
- Repositorio GitHub (codigo, pruebas Lean 4 y preprint PDF): https://github.com/cahlen/confrac
- Sitio web del proyecto: https://cahlen.github.io/confrac/
- Experimento en BigCompute.Science: https://bigcompute.science/experiments/confrac-320m/
- Hallazgos en BigCompute.Science: https://bigcompute.science/findings/confrac-320m-single-gpu/
- Pagina del autor: https://cahlenhumphreys.com/confrac.html
- OSAI Defense: https://osaidefense.org/
