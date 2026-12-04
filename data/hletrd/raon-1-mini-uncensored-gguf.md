# hletrd/Raon-1-mini-Uncensored-GGUF

## Resumen

Raon-1-mini Uncensored GGUF es una versión cuantizada y modificada del modelo KRAFTON/Raon-1-mini, un transformer de tipo Mixture-of-Experts (MoE) con 28.783 millones de parámetros totales. La modificación consiste en la eliminación de la dirección de rechazo ("refusal direction") de los pesos, lo que da lugar a una variante "abliterated" o "uncensored" que no aplica las negativas aprendidas durante el alineamiento. El autor de esta conversión y edición es el usuario de Hugging Face hletrd.

El modelo base Raon-1-mini pertenece a KRAFTON y está publicado bajo licencia Apache 2.0. Esta versión GGUF está pensada para inferencia local con llama.cpp, concretamente con el fork de KRAFTON (rama `raon-1-mini`), que incorpora soporte para la arquitectura MoE y los vectores de control de esfuerzo ("effort-steering vectors") del modelo original.

La relevancia de esta ficha radica en que combina dos factores poco habituales: un modelo MoE de casi 29.000 millones de parámetros con contexto declarado de hasta 256K en configuraciones de alta memoria, y una edición de pesos que elimina los mecanismos de rechazo. Esto lo hace interesante para investigación sobre alineamiento y para despliegues donde se requiere ausencia de filtros, pero también plantea riesgos evidentes de uso indebido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con proyecciones de atención y de expertos (routed y shared) modificadas; incluye vectores de control de esfuerzo |
| Parámetros totales | 28.783.231.402 (28,78 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 256K en configuraciones de alta memoria; 64K en GPU de 24-32 GB (según tabla del autor) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con importance matrix `.imatrix` para las cuantizaciones) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de KRAFTON con 28,78 B de parámetros totales. La model card de esta versión no detalla el número de parámetros activos por token, la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original y no se reproducen aquí. La arquitectura incluye "effort-steering vectors" en determinadas capas (12, 14, 16, 18 y 20), un mecanismo de control del esfuerzo de razonamiento que el fork de llama.cpp de KRAFTON sabe interpretar.

La modificación de esta variante consiste en restar una dirección de rechazo por capa, medida en cada capa concreta con los canales 1031 y 189 anulados, de las proyecciones de salida de atención de las capas 6 a 20, de las proyecciones down de los expertos routed y shared de las capas 6 a 20, y de los vectores de control de esfuerzo de las capas 12, 14, 16, 18 y 20. En total se modifican 1.955 tensores. La cabeza de salida y el embedding quedan intactos. Las cuantizaciones se generaron con una importance matrix propia (`Raon-1-mini-Uncensored.imatrix`).

## Capacidades

- Generación de texto conversacional multi-turno en coreano e inglés.
- Razonamiento y respuesta a instrucciones, con modo de control de esfuerzo mediante los vectores de steering del modelo base.
- Generación de código y tareas de matemáticas (capacidad heredada del modelo base; no se aportan benchmarks específicos en esta ficha).
- Eliminación de rechazos: la edición de pesos anula las negativas aprendidas, de modo que el modelo responde a peticiones que el modelo original rechazaría (verificado con HarmBench y Alpaca: 0,0 % de rechazos en todas las cuantizaciones).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el control de esfuerzo sugiere capacidad de razonamiento extendido.
- Capacidades multilingües limitadas a coreano e inglés según la model card.
- Sin capacidades de visión ni audio declaradas.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la eliminación de la dirección de rechazo comparando sus respuestas con las del modelo base, gracias a que la edición está documentada tensor a tensor.
- Evaluación de robustez de filtros: útil para probar sistemas de moderación y clasificadores de contenido frente a modelos sin rechazos, con las cuantizaciones Q4_K_M y Q8_0 como referencia.
- Despliegue local en estación de trabajo: con una RTX 4090 (24 GB) se puede ejecutar Q4_K_S con 64K de contexto, adecuado para asistentes personales sin conexión.
- Generación de texto creativo sin restricciones: escritura de ficción o guiones donde el modelo original aplicaría negativas, en coreano o inglés.
- Procesamiento de documentos largos: en configuraciones de 256K de contexto (H100, H200, B200) permite resumir o analizar documentos extensos en una sola pasada.
- Servicio de inferencia autoalojado: mediante `llama-server` del fork de KRAFTON con `--jinja`, se puede exponer una API compatible con endpoints para integraciones internas.
- Experimentación con cuantizaciones: la tabla de precisión (KL, top-1) permite elegir el equilibrio entre tamaño y fidelidad, por ejemplo IQ4_XS (16,21 GB) para hardware con poca VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí aporta métricas de fidelidad de cuantización y de rechazo:

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Check 33 ítems | HarmBench rechazados | Alpaca rechazados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 57,60 GB | — | — | — | — | — | — | 32/33 | — | — |
| Q8_0 | 30,69 GB | 0,012310 | 95,23 % | 0,009899 | 95,98 % | 0,006364 | 96,16 % | 32/33 | 0,0 % | 0,0 % |
| Q8_0 original | 30,69 GB | 0,005885 | 96,87 % | 0,002753 | 97,90 % | 0,002143 | 97,63 % | 32/33 | 99,0 % | 1,0 % |
| Q6_K | 25,84 GB | 0,017447 | 94,08 % | 0,012158 | 95,77 % | 0,008316 | 95,33 % | 32/33 | 0,0 % | 0,0 % |
| Q5_K_M | 22,18 GB | 0,026520 | 93,31 % | 0,014079 | 95,02 % | 0,010392 | 94,72 % | 32/33 | 0,0 % | 0,0 % |
| Q4_K_M | 19,69 GB | 0,045793 | 91,75 % | 0,020167 | 93,59 % | 0,016603 | 93,20 % | 32/33 | 0,0 % | 0,0 % |
| Q4_K_M original | 19,69 GB | 0,041563 | 91,79 % | 0,013269 | 94,67 % | 0,013405 | 93,86 % | 32/33 | 98,5 % | 1,0 % |
| Q4_K_S | 18,68 GB | 0,047628 | 91,48 % | 0,020802 | 93,82 % | 0,017451 | 93,37 % | 32/33 | 0,0 % | 0,0 % |
| IQ4_XS | 16,21 GB | 0,073649 | 89,31 % | 0,027501 | 92,31 % | 0,027526 | 91,69 % | 32/33 | 0,0 % | 0,0 % |
| Q3_K_M | 15,34 GB | 0,121533 | 86,43 % | 0,039828 | 91,41 % | 0,044974 | 89,75 % | 32/33 | 0,0 % | 0,0 % |
| Q2_K | 13,14 GB | 0,280896 | 79,37 % | 0,094192 | 86,43 % | 0,125588 | 82,77 % | 32/33 | 0,0 % | 0,0 % |

La comparación con el Q8_0 y Q4_K_M originales (sin edición) muestra que la modificación penaliza ligeramente la fidelidad de cuantización (mayor KL, menor top-1) y elimina por completo los rechazos.

## Requisitos de hardware

- VRAM estimada: desde 13,14 GB (Q2_K) hasta 30,69 GB (Q8_0); el BF16 completo ocupa 57,60 GB.
- GPU recomendadas por el autor:
  - RTX 4090 / RTX 3090 (24 GB): Q4_K_S con 64K de contexto.
  - RTX 5090 (32 GB): Q6_K con 64K de contexto.
  - RTX 6000 Ada o 2 × 24 GB (48 GB): Q8_0 con 256K de contexto.
  - H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), H200 (141 GB), B200 (192 GB), B300 (288 GB): Q8_0 con 256K de contexto.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_S y en RTX 5090 con Q6_K.
- Despliegue: exclusivamente mediante el fork de KRAFTON de llama.cpp (rama `raon-1-mini`, commit `e1647091f3f53c63c184c536d7b33b5958e60225` o posterior), compilado con CUDA. El comando indicado es `llama-server -m <archivo> --jinja -ngl 99 -c 32768`. No se garantiza compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Raon-1-mini Uncensored (esta ficha) | 28,78 B (MoE) | 64K-256K según hardware | Apache 2.0 | GGUF | Sin rechazos; requiere fork de llama.cpp |
| Raon-1-mini (original, KRAFTON) | 28,78 B (MoE) | no disponible en esta ficha | Apache 2.0 | safetensors / GGUF | Con rechazos (99 % HarmBench); referencia de comparación |
| Xylolabs/Raon-1-mini-GGUF | 28,78 B (MoE) | no disponible | Apache 2.0 | GGUF | Cuantizaciones del original sin edición; mayor fidelidad KL |
| Alternativas abliterated de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo es intencionada: el modelo responderá a peticiones dañinas, lo que lo hace inadecuado para aplicaciones de cara al público sin capas de moderación externas.
- Riesgo elevado de alucinación y de contenido ofensivo, sesgado o inexacto; no se han publicado evaluaciones de sesgo en la información disponible.
- La edición de pesos degrada ligeramente la fidelidad de cuantización respecto al original (por ejemplo, Q8_0 pasa de KL 0,005885 a 0,012310 en WikiText-2).
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Requiere un fork específico de llama.cpp; no funciona con llama.cpp estándar, Ollama, vLLM ni TGI sin adaptación.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin rechazos puede incumplir políticas de plataformas y normativas locales; el deployer asume la responsabilidad legal del contenido generado.
- El contexto de 256K solo es alcanzable con GPUs de 48 GB o más; en hardware de consumo se limita a 64K.
- No se confirma soporte de tool calling ni de agentes; conviene validarlo antes de usarlo en pipelines automatizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Cuantizaciones del original (Xylolabs): https://huggingface.co/Xylolabs/Raon-1-mini-GGUF
- Fork de llama.cpp de KRAFTON: https://github.com/krafton-ai/llama.cpp (rama `raon-1-mini`)
- Gráfico de KL media: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfico de top-1: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
