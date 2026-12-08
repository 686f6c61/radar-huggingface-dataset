# 96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k

## Resumen

Qwen3-4B-Math-SFT-Spanish-10k es un ajuste fino de parametros completos del modelo Qwen3-4B de Alibaba, publicado por el autor 96kevinli29 como parte del trabajo de investigacion "What Does Post-Training Change in Multilingual Reasoning?" (AAAI 2027). El modelo se entrena sobre 9.491 trazas largas de razonamiento matematico (chain-of-thought) escritas en castellano, traducidas automaticamente desde las trazas en ingles del dataset OpenR1-Math-220k. Se trata de un checkpoint de control experimental, no de un modelo de proposito general.

El problema que aborda es concreto: los modelos de razonamiento abiertos suelen resolver un problema planteado en castellano pero razonar internamente en ingles, lo que impide al usuario verificar los pasos, aprender de ellos o detectar un paso inseguro. Este modelo sirve como control de un solo idioma para medir si entrenar en seis idiomas a la vez penaliza el rendimiento frente a entrenar en uno solo. La arquitectura subyacente es la de Qwen3-4B, un transformer causal de 4.411 millones de parametros con modo de pensamiento activable.

Es relevante ahora porque acompana a un paper aceptado en AAAI 2027 y porque ofrece un punto de comparacion reproducible para quien investigue post-entrenamiento multilingue. No obstante, el propio autor recomienda usar el modelo multilingue de seis idiomas para fines de construccion, y reserva este checkpoint para experimentacion y evaluacion controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3-4B), con modo de razonamiento explicito |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32.768 tokens en entrenamiento; ventana nativa de Qwen3-4B no confirmada en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; se puede cuantizar con herramientas estandar, pero no se documenta) |
| Idiomas soportados | es (castellano); evaluado tambien en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer causal denso con modo de pensamiento activable mediante plantilla de chat. El ajuste fino es de parametros completos (full-parameter), con objetivo de entropia cruzada a nivel de token sobre toda la respuesta, incluyendo el razonamiento. Se uso el entrenador SFT de verl con FSDP, optimizador AdamW con learning rate 2e-5 y decaimiento coseno hasta 0,1x, warmup del 1 %, weight decay 0,1 y recorte de gradiente 1,0. El entrenamiento se ejecuto en bfloat16 sobre 4 x A100-40GB en un nodo de MeluXina (LuxProvide), con lotes de 4 trazas y contexto de hasta 32.768 tokens.

Los datos son 9.491 soluciones largas de chain-of-thought matematicas en castellano, traducidas automaticamente desde las trazas en ingles de OpenR1-Math. Se configuraron 3 epocas y se publica el checkpoint de la epoca 1. No se documenta RLHF ni DPO; es SFT puro sobre trazas de razonamiento. La innovacion metodologica no esta en la arquitectura sino en el diseno experimental: este modelo es el control de un solo idioma frente al modelo de seis idiomas del mismo paper, lo que permite aislar el coste de entrenar en multiples lenguas simultaneamente.

## Capacidades

- Generacion de texto y razonamiento matematico con chain-of-thought visible en castellano.
- Razonamiento de multiples pasos con etiquetas think para separar el razonamiento de la respuesta final.
- Resolucion de problemas de competicion (AIME, AMC) con presupuesto de generacion de hasta 24.576 tokens.
- Capacidad multilingue limitada: el ajuste se centro en castellano, con evaluacion adicional en ingles.
- Soporte de plantilla de chat conversacional (formato Qwen3).
- No se documenta soporte de tool calling, function calling ni uso como agente en la informacion disponible.
- No se documenta vision ni audio.

## Casos de uso

- Investigacion en post-entrenamiento multilingue: sirve como control de un solo idioma para medir el coste de entrenar en seis lenguas frente a una, comparando directamente con Qwen3-4B-Multilingual-Reasoning-SFT sobre los mismos problemas.
- Evaluacion de fidelidad idiomatica del razonamiento: permite comprobar si el modelo produce trazas visibles en castellano (100 % "in language" en la evaluacion) y estudiar como afecta al rendimiento final.
- Generacion de soluciones matematicas explicadas en castellano para entornos educativos, donde el estudiante necesita leer y verificar cada paso del razonamiento.
- Reproduccion de experimentos: al publicarse pesos, configuracion de entrenamiento y dataset de evaluacion, permite replicar el protocolo J@1/J@16 en condiciones controladas.
- Analisis de fallos por bucles de repeticion: el 10,7 % de "did not finish" en castellano lo convierte en un caso de estudio util para investigar degeneracion en generaciones largas.
- Base para ajustes posteriores en castellano: aunque el autor recomienda el modelo multilingue para construir, este checkpoint puede servir de punto de partida para experimentos de un solo idioma con licencia Apache 2.0.

## Benchmarks y rendimiento

| Metrica | Ingles | Castellano |
|---|---|---|
| Correctas | 68,8 % | 64,6 % |
| En el idioma solicitado | 99,8 % | 100,0 % |
| No terminadas | 6,7 % | 10,7 % |
| J@1 (correcta, en idioma y terminada) | 68,8 % | 64,6 % |
| J@16 | 88,6 % | 88,6 % |
| J@1, Qwen3-4B publicado | 80,4 % | 0,1 % |
| J@1, SFT multilingue | 71,7 % | 64,6 % |

Evaluacion sobre 70 problemas de competicion (30 de AIME-2026 y 40 de AMC-2023) por idioma, del dataset Multilingual-Math-Reasoning-Eval, con 16 muestras por problema a temperatura 0,7 y presupuesto de 24.576 tokens. Una respuesta se considera "entregada" cuando es correcta, el razonamiento visible esta en el idioma solicitado y termina (J = C y L y T). El modelo solo se evaluo en castellano e ingles.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 9 GB solo para pesos, mas cache KV; en la practica, 16-24 GB para contexto largo.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5-6 GB; en 4 bits, en torno a 3-4 GB (estimaciones orientativas, no documentadas por el autor).
- GPU recomendadas: A100-40GB o H100 para contexto completo de 32.768 tokens; RTX 4090 (24 GB) viable en bfloat16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 o RTX 4080 con cuantizacion, y en GPUs de 8-12 GB solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: transformers 4.x y 5.x (verificado por el autor), text-generation-inference (tag text-generation-inference), endpoints compatibles; vLLM, llama.cpp y Ollama no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | J@1 castellano | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-Spanish-10k | 4,41 B | 32.768 (entrenamiento) | 64,6 % | Apache 2.0 | Control de un solo idioma |
| Qwen3-4B-Multilingual-Reasoning-SFT | no disponible | no disponible | 64,6 % | no disponible | Seis idiomas en un checkpoint; recomendado por el autor |
| Qwen/Qwen3-4B (publicado) | 4,41 B | no disponible | 0,1 % | Apache 2.0 | Base sin ajuste; razona en ingles |
| Qwen3-4B-Math-SFT-English-10k | 4,41 B | 32.768 (entrenamiento) | no disponible | Apache 2.0 | Control en ingles del mismo estudio |

## Limitaciones y advertencias

- Es un checkpoint de control experimental: una semilla, un idioma y solo matematicas; no es un modelo de proposito general.
- Los datos de entrenamiento son traducciones automaticas del ingles, con posibles artefactos de traduccion en las trazas.
- Tiende a caer en bucles de repeticion en problemas largos: 10,7 % de respuestas no terminadas en castellano frente al 6,7 % en ingles.
- Evaluado unicamente en castellano e ingles; el comportamiento en otros idiomas no esta caracterizado.
- Rendimiento en castellano (64,6 % J@1) inferior al del Qwen3-4B publicado en ingles (80,4 %), aunque este ultimo practicamente no entrega razonamiento en castellano (0,1 %).
- Riesgo de alucinacion en pasos intermedios no cuantificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigacion conviene validar el comportamiento antes de llevarlo a produccion.
- El autor recomienda usar el modelo multilingue de seis idiomas para construir sobre el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper: https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Modelo multilingue recomendado: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Controles del estudio: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Framework de entrenamiento: https://github.com/volcengine/verl
