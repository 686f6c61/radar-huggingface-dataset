# 96kevinli29/Qwen3-8B-Multilingual-Reasoning-SFT

## Resumen

Qwen3-8B-Multilingual-Reasoning-SFT es un ajuste fino supervisado (SFT) de Qwen/Qwen3-8B, desarrollado por 96kevinli29, que aborda un problema concreto de los modelos de razonamiento abiertos: la discrepancia entre el idioma del problema y el idioma del razonamiento. El modelo parte de Qwen3-8B (8.190.735.360 parametros, transformer denso con modo thinking) y se entrena con 56.307 soluciones matematicas de cadena de pensamiento larga en seis idiomas (ingles, chino, espanol, frances, arabe y ruso), derivadas de open-r1/OpenR1-Math-220k.

La motivacion es de equidad y seguridad: un modelo que responde en frances pero razona en ingles impide al usuario verificar los pasos intermedios. Tras el SFT, el razonamiento sigue el idioma solicitado en el 99,7% de las respuestas no inglesas (frente al 26,9% del modelo base), y la tasa de respuestas "entregadas" (correctas, en el idioma pedido y terminadas) pasa del 19,6% al 65,1% en J@1 y del 30,6% al 86,3% en J@16.

Es relevante ahora porque replica a otra escala un resultado previo en 4B y porque el checkpoint, la evaluacion multilingue y el codigo estan publicados abiertamente bajo licencia Apache 2.0, lo que facilita su reproduccion y su uso comercial. El coste de esta mejora es un descenso en la precision de respuesta (del 78,1% al 66,0%) y un aumento de respuestas que no terminan (del 5,8% al 18,2%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (familia Qwen3), con modo thinking y chat template propio |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el autor recomienda presupuestos de generacion de hasta 24.576 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizacion a cargo del usuario) |
| Idiomas soportados | en, zh, es, fr, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; repo de 16,4 GB) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3-8B original: un transformer causal denso de aproximadamente 8,19 mil millones de parametros, con el chat template de Qwen3 y el modo thinking activado, de forma que el razonamiento se emite entre etiquetas think. El ajuste es de parametros completos (full-parameter fine-tuning), no un adaptador, y corresponde al checkpoint de la epoca 1.

El entrenamiento se realizo sobre el dataset 96kevinli29/OpenR1-Math-Multilingual-56k, compuesto por 56.307 soluciones de matematicas con cadena de pensamiento larga en seis idiomas, construido a partir de open-r1/OpenR1-Math-220k. No se ejecuto ninguna etapa de RL en la variante de 8B, a diferencia del resultado previo en 4B, lo que explica que el 18,2% de las respuestas no inglesas sigan entrando en bucles de razonamiento. El autor documenta el trabajo en el paper arXiv:2609.37104 y en el repositorio de GitHub del proyecto.

## Capacidades

- Generacion de texto y razonamiento matematico de competicion con cadena de pensamiento larga (AIME, AMC).
- Razonamiento en el idioma del problema: chino, espanol, frances, arabe y ruso, ademas del ingles.
- Modo thinking de Qwen3, con el razonamiento visible dentro de etiquetas think.
- Generacion conversacional multi-turno mediante el chat template de Qwen3.
- Capacidades generales heredadas de Qwen3-8B (codigo, conocimiento general, multilingueismo), aunque el SFT esta orientado a matematicas.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- Soporte de tool calling y function calling: no documentado especificamente para este checkpoint en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Tutoria matematica en espanol: el modelo expone el razonamiento completo en castellano, lo que permite al estudiante seguir y auditar cada paso en lugar de recibir una solucion con desarrollo en ingles.
- Evaluacion de modelos de razonamiento multilingue: sirve como referencia SFT para medir la brecha entre precision y "entrega" (respuesta correcta, en idioma y terminada) en benchmarks como Multilingual-Math-Reasoning-Eval.
- Generacion de material didactico en frances, arabe o ruso: el modelo produce soluciones paso a paso en el idioma objetivo, utiles para cuadernos de ejercicios o bancos de problemas.
- Investigacion en post-entrenamiento: al estar publicados el dataset, el codigo y el checkpoint, permite reproducir y comparar recetas de SFT multilingue a 8B frente a la variante de 4B.
- Asistencia en plataformas educativas con requisitos de transparencia: el razonamiento en el idioma del usuario facilita la moderacion y la deteccion de pasos incorrectos o inseguros.
- Procesamiento por lotes de problemas matematicos en varios idiomas: con presupuestos de generacion amplios (hasta 24.576 tokens) y decodificacion por muestreo a temperatura 0,7, adecuado para generar candidatos y seleccionar el mejor.
- Despliegue en infraestructura propia: al ser Apache 2.0 y cargar con transformers 4.x y 5.x, puede integrarse en pipelines internos sin restricciones de licencia comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre 70 problemas de competicion (30 de AIME-2026 y 40 de AMC-2023) por idioma, 16 muestras a temperatura 0,7 y presupuesto de 24.576 tokens. La tabla muestra la media de chino, espanol, frances, arabe y ruso.

| Metrica | Qwen3-8B publicado | SFT |
|---|---|---|
| Respuesta correcta | 78,1% | 66,0% |
| Razonamiento en el idioma solicitado | 26,9% | 99,7% |
| No termina | 5,8% | 18,2% |
| Entregado J@1 | 19,6% | 65,1% |
| Entregado J@16 | 30,6% | 86,3% |
| Entregado en menos de 8K tokens | 13,7% | 50,2% |
| Mediana de tokens por respuesta | 6.829 | 7.172 |

Desglose por idioma del checkpoint SFT:

| Idioma | Correcto | En idioma | No termina | J@1 | J@16 | Mediana tokens |
|---|---|---|---|---|---|---|
| Ingles | 74,8% | 100,0% | 2,9% | 74,7% | 94,3% | 5.562 |
| Chino | 64,8% | 99,7% | 18,6% | 64,4% | 85,7% | 5.744 |
| Espanol | 68,5% | 99,8% | 9,2% | 68,4% | 88,6% | 6.548 |
| Frances | 67,3% | 98,9% | 13,5% | 67,1% | 84,3% | 7.090 |
| Arabe | 62,0% | 99,9% | 29,3% | 60,2% | 85,7% | 8.382 |
| Ruso | 67,5% | 100,0% | 20,4% | 65,2% | 87,1% | 8.096 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16,4 GB solo para pesos, mas cache KV; en la practica, 20-24 GB para contextos moderados.
- Cuantizacion a 8 bits: en torno a 8-9 GB de pesos; a 4 bits, en torno a 4-5 GB, aunque la cuantizacion no esta documentada por el autor.
- GPU recomendadas: A100 (40/80 GB) o H100 para BF16 con contextos largos y lotes grandes; RTX 4090 (24 GB) viable en BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion, en tarjetas de 12-16 GB; no confirmado por el autor.
- Opciones de despliegue: transformers (4.x y 5.x), text-generation-inference (segun tags), endpoints compatibles; vLLM, llama.cpp y Ollama no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles. Como referencia de coste, la mediana de respuesta ronda los 7.000 tokens, y el autor recomienda max_new_tokens de hasta 24.576 para problemas dificiles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento multilingue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Multilingual-Reasoning-SFT | 8,19B | no disponible | 99,7% en idioma solicitado (datos del autor) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible | 26,9% en idioma solicitado | Apache 2.0 | Hugging Face |
| Variante 4B del mismo proyecto | no disponible | no disponible | resultado previo, sin etapa de RL | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada; la comparacion con alternativas de terceros queda como no disponible.

## Limitaciones y advertencias

- La precision de respuesta cae del 78,1% al 66,0% respecto al modelo base: el SFT prioriza el idioma y la finalizacion sobre la exactitud.
- El 18,2% de las respuestas no inglesas no termina (bucles de razonamiento), con el arabe como caso mas grave (29,3%); no se ejecuto RL en 8B para corregirlo.
- Las respuestas son largas (mediana de 7.172 tokens), lo que encarece la inferencia y exige presupuestos de generacion amplios.
- Los resultados son declarados por el autor y no han sido verificados de forma independiente; el propio model-index los marca como no verificados.
- El ajuste esta centrado en matematicas; el rendimiento en codigo, conocimiento general o tareas conversacionales puede degradarse respecto al base.
- Riesgo de alucinacion en pasos intermedios: el razonamiento visible en el idioma correcto no garantiza que sea correcto.
- Cobertura limitada a seis idiomas; no se documenta el comportamiento en otras lenguas.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-8B y de los datasets empleados.
- No hay informacion sobre sesgos especificos ni sobre evaluaciones de seguridad de este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-8B-Multilingual-Reasoning-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/96kevinli29/OpenR1-Math-Multilingual-56k
- Dataset original: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Paper: https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo: https://github.com/96kevinli29/multilingual-reasoning-post-training
