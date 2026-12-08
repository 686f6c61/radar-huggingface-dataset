# 96kevinli29/Qwen3-4B-SFT-Math-fr-10k

## Resumen

Qwen3-4B-Math-SFT-French-10k es un ajuste fino de pleno parametro del modelo Qwen3-4B de Alibaba Qwen, publicado por 96kevinli29 (Hongyang Li y colaboradores) como checkpoint de control para el articulo "What Does Post-Training Change in Multilingual Reasoning?" (arXiv:2609.37104, aceptado en AAAI 2027). El modelo se ha entrenado sobre 9.400 trazas de razonamiento matematico de cadena larga escritas en frances, traducidas automaticamente desde las trazas en ingles del dataset OpenR1-Math-220k. El checkpoint liberado corresponde a la epoca 1 de un entrenamiento configurado a 3 epocas.

La motivacion del trabajo es concreta: muchos modelos de razonamiento abiertos resuelven un problema planteado en frances, espanol o arabe pero razonan internamente en ingles, lo que impide al usuario verificar los pasos, aprender de ellos o detectar un paso inseguro. Este modelo sirve como control de un solo idioma para medir si entrenar en seis idiomas a la vez penaliza el rendimiento frente a entrenar en uno solo.

Se trata de un modelo de 4.411.424.256 parametros (4,4 mil millones), con licencia Apache 2.0, orientado exclusivamente a matematicas y al idioma frances. No es un modelo de proposito general ni un modelo recomendado para produccion: es un artefacto de investigacion que acompana a una comparativa cientifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Qwen3), ajuste fino supervisado de pleno parametro |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32.768 tokens en entrenamiento; ventana nativa de Qwen3-4B no especificada en la informacion disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors bfloat16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | frances (declarado); evaluado en frances e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only causal con atencion por query/key normalization y modo de pensamiento activable. El ajuste fino es de pleno parametro (full-parameter SFT) con el entrenador SFT de verl sobre FSDP, sin RLHF ni DPO. El objetivo es entropia cruzada a nivel de token sobre la respuesta completa, incluyendo la traza de razonamiento. Se uso AdamW con learning rate 2e-5, decaimiento coseno hasta 0,1x, warmup ratio 0,01 y weight decay 0,1; precision bfloat16, gradient clipping 1,0, tamano de batch de 4 trazas y hasta 32.768 tokens de contexto. El entrenamiento se ejecuto en 4 GPU A100-40GB en un nodo MeluXina (LuxProvide).

Los datos son 9.400 soluciones matematicas de cadena de pensamiento larga en frances, traducidas automaticamente desde las trazas en ingles de OpenR1-Math-220k. La innovacion metodologica no esta en el modelo sino en el diseno experimental: se liberan controles paralelos en ingles, chino, espanol, arabe y ruso, ademas de una variante en ingles con 43K ejemplos, para aislar el efecto del idioma de entrenamiento. El checkpoint publicado es la epoca 1; las 3 epocas configuradas no se liberan completas.

## Capacidades

- Generacion de razonamiento matematico de cadena larga en frances, con la traza visible dentro de etiquetas think.
- Resolucion de problemas de competicion (AIME, AMC) con presupuesto de generacion de hasta 24.576 tokens.
- Generacion de texto conversacional mediante la plantilla de chat de Qwen3 con thinking activado.
- Razonamiento en ingles funcional, aunque el entrenamiento se centro en frances.
- Modo de pensamiento (thinking mode) heredado de Qwen3.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Cobertura multilingue limitada: el autor declara solo frances y evalua solo frances e ingles.

## Casos de uso

- Investigacion sobre razonamiento multilingue: sirve como control de un solo idioma para comparar, sobre los mismos 70 problemas, contra el modelo SFT de seis idiomas y contra Qwen3-4B original.
- Analisis de equidad linguistica: permite medir si un usuario francoparlante puede leer y auditar la traza de razonamiento en su idioma en lugar de recibirla en ingles.
- Reproduccion de resultados academicos: el checkpoint, el dataset de evaluacion Multilingual-Math-Reasoning-Eval y el codigo en GitHub permiten replicar la tabla del articulo.
- Generacion de soluciones matematicas paso a paso en frances para materiales didacticos, siempre con revision humana dada la tasa de respuestas no terminadas.
- Estudio de bucles de repeticion: la columna "Did not finish" (13,6% en frances) lo convierte en un caso util para analizar fallos de terminacion en modelos de razonamiento largos.
- Base para experimentos de destilacion o ajuste posterior en frances: al ser Apache 2.0 y de 4,4B parametros, se puede ajustar en hardware modesto.
- Evaluacion de traduccion automatica de trazas de razonamiento: comparar el rendimiento frances frente al control ingles (70,9% de acierto) cuantifica el coste de entrenar sobre datos traducidos.

## Benchmarks y rendimiento

Evaluacion sobre 70 problemas de competicion (30 AIME-2026 y 40 AMC-2023) por idioma, 16 muestras por problema a temperatura 0,7 y presupuesto de 24.576 tokens. Una respuesta se considera "entregada" (J) cuando es correcta, la traza visible esta en el idioma solicitado y termina.

| Idioma | Correcto | En idioma | Sin terminar | J@1 | J@16 | J@1 Qwen3-4B original | J@1 SFT multilingue |
|---|---|---|---|---|---|---|---|
| Ingles | 70,9% | 100,0% | 6,2% | 70,7% | 91,4% | 80,4% | 71,7% |
| Frances | 63,4% | 99,6% | 13,6% | 62,9% | 84,3% | 0,0% | 64,6% |

El dato mas relevante: Qwen3-4B original obtiene 0,0% en J@1 para frances porque no produce la traza en ese idioma, mientras que este ajuste alcanza el 62,9%. Frente al modelo SFT de seis idiomas (64,6%), la diferencia es de 1,7 puntos, lo que sugiere que el entrenamiento multilingue conjunto no penaliza de forma significativa. No se han publicado otros benchmarks (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 8,8 GB solo para pesos, mas cache KV; en la practica 12-16 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: unos 4,5-5 GB; en 4 bits, unos 2,5-3 GB (cuantizaciones no publicadas por el autor, requeririan conversion propia).
- GPU recomendadas: A100-40GB u H100 para el presupuesto completo de 24.576 tokens con lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bfloat16 con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB) y potencialmente en GPUs de 12 GB con cuantizacion.
- Opciones de despliegue: transformers 4.x y 5.x (soporte declarado), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM y llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento uso 4 x A100-40GB, dato que no equivale a rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | J@1 frances | J@1 ingles | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-French-10k | 4,4B | 32.768 (entrenamiento) | 62,9% | 70,7% | Apache 2.0 |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,4B (base) | 32.768 (entrenamiento) | 64,6% | 71,7% | Apache 2.0 |
| Qwen3-4B (original) | 4,4B | no disponible | 0,0% | 80,4% | Apache 2.0 |
| Qwen3-4B-Math-SFT-English-10k | 4,4B | 32.768 (entrenamiento) | no disponible | no disponible | Apache 2.0 |

La comparativa se limita a los controles del mismo articulo porque no se dispone de datos de benchmarks frente a modelos externos. Para uso practico, el autor recomienda explicitamente el modelo SFT multilingue de seis idiomas en lugar de este checkpoint de control.

## Limitaciones y advertencias

- Checkpoint de control: una sola semilla, un solo idioma, solo matematicas y datos de entrenamiento traducidos automaticamente, con el ruido que ello implica.
- Bucles de repeticion en problemas largos: 13,6% de respuestas no terminadas en frances frente al 6,2% en ingles.
- Evaluado unicamente en frances e ingles; el rendimiento en otros idiomas no esta caracterizado.
- No es un modelo de proposito general: el ajuste se limita a razonamiento matematico y puede degradar capacidades conversacionales o de codigo del Qwen3-4B original.
- Riesgo de alucinacion en pasos intermedios de la traza, agravado por la traduccion automatica de los datos.
- El checkpoint liberado es la epoca 1 de 3; no representa el resultado final del entrenamiento configurado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta pensado ni validado para produccion; cualquier despliegue requiere evaluacion propia.
- Sesgos no documentados: no se han publicado analisis de sesgo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math-fr-10k
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Articulo: https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de entrenamiento OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluacion Multilingual-Math-Reasoning-Eval: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Modelo SFT multilingue recomendado: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Control en ingles: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k
- Control en chino: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k
- Control en espanol: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k
- Control en arabe: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k
- Control en ruso: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k
- Control en ingles con 43K ejemplos: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Framework de entrenamiento verl: https://github.com/volcengine/verl
