# 96kevinli29/Qwen3-8B-SFT-Math-Multilingual

## Resumen
Qwen3-8B-SFT-Math-Multilingual es un ajuste fino supervisado (SFT) de Qwen/Qwen3-8B, desarrollado por el usuario 96kevinli29, orientado a que el razonamiento matemático se produzca en el mismo idioma del problema planteado. El modelo parte de la base Qwen3-8B (8.190.735.360 parametros, transformer causal denso) y se entrena con 56.307 soluciones de matematicas de cadena de pensamiento larga en seis idiomas (ingles, chino, espanol, frances, arabe y ruso), derivadas de OpenR1-Math-220k.

El problema que aborda es concreto: los modelos multilingues tienden a razonar en ingles aunque se les pregunte en otro idioma. Segun la model card, el Qwen3-8B original solo razona en el idioma solicitado en el 26,9% de las respuestas no inglesas; tras el SFT, esa cifra sube al 99,7%. La metrica "Delivered J@1" (respuesta correcta, en el idioma pedido y terminada) pasa del 19,6% al 65,1% en la media de los cinco idiomas no ingleses.

Es relevante porque demuestra que un SFT de una sola epoca, sin etapa de RL, puede corregir el sesgo de idioma del razonamiento a un coste de computo moderado, a cambio de una perdida de precision en la respuesta (del 78,1% al 66,0%) y un aumento de respuestas que no terminan (del 5,8% al 18,2%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), con modo de razonamiento explicito |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion usa un presupuesto de generacion de 24.576 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | en, zh, es, fr, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Qwen3-8B: un transformer causal denso con atencion por consultas agrupadas (GQA) y plantilla de chat con modo de pensamiento activado, donde el razonamiento se emite entre etiquetas think. El ajuste es de parametros completos (full-parameter fine-tuning), no LoRA, sobre el checkpoint de la epoca 1.

El dataset de entrenamiento es OpenR1-Math-Multilingual-56k: 56.307 soluciones de matematicas de cadena de pensamiento larga en seis idiomas, construidas a partir de open-r1/OpenR1-Math-220k. No se ejecuto ninguna etapa de RL ni de preferencias (DPO/RLHF) en la variante de 8B, a diferencia del resultado a 4B que este trabajo replica a otra escala. La innovacion principal no es arquitectonica sino de datos y objetivo: forzar que la traza de razonamiento visible se genere en el idioma de la instruccion, manteniendo la plantilla de chat nativa de Qwen3.

## Capacidades
- Generacion de texto conversacional con plantilla de chat de Qwen3 y modo de pensamiento activado.
- Razonamiento matematico de competicion (AIME, AMC) con cadenas de pensamiento largas, con una mediana de 7.172 tokens por respuesta.
- Razonamiento multilingue en el idioma solicitado: 99,7% de las respuestas no inglesas razonan en el idioma pedido.
- Generacion en seis idiomas: ingles, chino, espanol, frances, arabe y ruso.
- Soporte de tool calling y function calling: no documentado de forma especifica en la informacion proporcionada (heredado potencialmente de la base, sin verificar).
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el modelo es solo de texto.

## Casos de uso
- Tutoria matematica en espanol: el modelo puede resolver problemas paso a paso mostrando el razonamiento en espanol, lo que permite al estudiante seguir la resolucion sin traduccion intermedia; es adecuado porque el 99,8% de sus respuestas en espanol razonan en el idioma pedido.
- Evaluacion automatizada de problemas de competicion: util para generar soluciones de referencia multilingues en lotes, con best-of-16 para elevar la tasa de entrega al 86,3% en la media no inglesa.
- Investigacion sobre sesgo de idioma en razonamiento: sirve como punto de comparacion controlado frente a Qwen3-8B base para medir el efecto de un SFT de una epoca en la fidelidad idiomatica.
- Generacion de material didactico en arabe y ruso: el modelo mantiene el razonamiento en el idioma en el 99,9% y 100% de los casos respectivamente, aunque con mayor tasa de no finalizacion (29,3% y 20,4%).
- Pipelines de datos sinteticos multilingues: puede producir trazas de cadena de pensamiento en cinco idiomas no ingleses para aumentar datasets de entrenamiento, con control del idioma mediante la instruccion de apertura.
- Asistencia en entornos francoparlantes: con una mediana de 7.090 tokens y un 98,9% de razonamiento en frances, encaja en herramientas de resolucion de problemas con presupuesto de generacion amplio (24.576 tokens).

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados) sobre 70 problemas de competicion (30 de AIME-2026 y 40 de AMC-2023) por idioma, 16 muestras a temperatura 0,7 y presupuesto de 24.576 tokens. La tabla muestra la media de chino, espanol, frances, arabe y ruso.

| Metrica | Qwen3-8B publicado | SFT |
|---|---|---|
| Respuesta correcta | 78,1% | 66,0% |
| Razonamiento en el idioma solicitado | 26,9% | 99,7% |
| No finaliza | 5,8% | 18,2% |
| Delivered J@1 | 19,6% | 65,1% |
| Delivered J@16 | 30,6% | 86,3% |
| Mediana de tokens por respuesta | 6.829 | 7.172 |

Desglose por idioma del modelo SFT:

| Idioma | Correcto | En idioma | No finaliza | J@1 | J@16 | Mediana tokens |
|---|---|---|---|---|---|---|
| Ingles | 74,8% | 100,0% | 2,9% | 74,7% | 94,3% | 5.562 |
| Chino | 64,8% | 99,7% | 18,6% | 64,4% | 85,7% | 5.744 |
| Espanol | 68,5% | 99,8% | 9,2% | 68,4% | 88,6% | 6.548 |
| Frances | 67,3% | 98,9% | 13,5% | 67,1% | 84,3% | 7.090 |
| Arabe | 62,0% | 99,9% | 29,3% | 60,2% | 85,7% | 8.382 |
| Ruso | 67,5% | 100,0% | 20,4% | 65,2% | 87,1% | 8.096 |

## Requisitos de hardware
- VRAM para inferencia en BF16/FP16: aproximadamente 16,4 GB solo para pesos, mas cache KV; se recomienda al menos 24 GB para contexto corto y 40-80 GB para generaciones largas de hasta 24.576 tokens.
- GPU profesionales: A100 40/80 GB, H100, L40S o A6000 para despliegues con contexto largo y lotes moderados.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto limitado o en cuantizacion de 8/4 bits; en GPUs de 16 GB requerira cuantizacion agresiva no documentada en la model card.
- Opciones de despliegue: transformers 4.x y 5.x segun el autor; vLLM, TGI y llama.cpp son compatibles a nivel de arquitectura Qwen3, aunque no se documentan recetas especificas.
- Latencia y throughput: no disponibles en la informacion proporcionada; la mediana de 7.172 tokens de salida implica generaciones largas y coste de decodificacion elevado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento en idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-SFT-Math-Multilingual | 8,19B | no disponible | 99,7% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible | 26,9% | Apache 2.0 | Hugging Face |
| Variante 4B del mismo trabajo | no disponible | no disponible | no disponible | Apache 2.0 | citada en la model card |

La comparacion principal es con el modelo base: el SFT mejora la fidelidad idiomatica y la entrega pero empeora la precision bruta (66,0% frente a 78,1%) y aumenta las respuestas que no terminan.

## Limitaciones y advertencias
- Perdida de precision: la exactitud cae del 78,1% al 66,0% respecto al base en el conjunto evaluado.
- Bucles de generacion: el 18,2% de las respuestas no inglesas no termina; en arabe alcanza el 29,3% y en ruso el 20,4%, lo que exige timeouts y truncado en produccion.
- Sin etapa de RL: el autor indica que no se ejecuto RL a 8B, por lo que los bucles persisten y la calidad de razonamiento no esta pulida mas alla del SFT de una epoca.
- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Qwen3-8B hereda los sesgos de su base y de los datos de OpenR1.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; la evaluacion se limita a matematicas de competicion y no cubre otros dominios.
- Cobertura idiomatica: solo seis idiomas; el resto no esta evaluado y probablemente revierta al comportamiento del base.
- Benchmarks no verificados: los resultados del model-index tienen `verified: false` y proceden del propio autor.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue debe asumir las limitaciones de finalizacion descritas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-8B-SFT-Math-Multilingual
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/96kevinli29/OpenR1-Math-Multilingual-56k
- Dataset origen: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Paper: https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo: https://github.com/96kevinli29/multilingual-reasoning-post-training
