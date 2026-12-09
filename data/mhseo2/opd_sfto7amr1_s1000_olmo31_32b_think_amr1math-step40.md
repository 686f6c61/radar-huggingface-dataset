# mhseo2/opd_sfto7amr1_s1000_olmo31_32b_think_amr1math-step40

## Resumen

`opd_sfto7amr1_s1000_olmo31_32b_think_amr1math-step40` es un checkpoint intermedio de destilacion on-policy (on-policy distillation, OPD) publicado por el usuario `mhseo2` en Hugging Face. El modelo parte de un SFT de OLMo 3 Base de 7B afinado sobre el conjunto matematico AM-DeepSeek-R1-0528 (204.800 filas) y se destila hacia `allenai/Olmo-3.1-32B-Think` como profesor. El resultado es un modelo de 7.298.011.136 parametros (7B) especializado en razonamiento matematico con modo think, bajo licencia Apache 2.0.

El interes tecnico del artefacto reside en su metodologia: no se trata de un modelo final de produccion, sino de un checkpoint tras 40 pasos de un proceso OPD con perdida de divergencia KL inversa por token respecto al profesor, sin recompensa de tarea. Esto lo convierte en material de referencia para quienes investigan destilacion on-policy, recetas de entrenamiento con vLLM + FSDP y evaluacion de modelos matematicos en modo razonamiento.

La relevancia practica es limitada pero concreta: ofrece un punto de comparacion reproducible para pipelines de destilacion sobre la familia OLMo 3, con evaluacion publicada en AIME 2025, AIME 2026 y HMMT Feb 2025. No debe confundirse con el modelo profesor ni con un modelo generalista: es un estudiante de 7B en un estado temprano de su entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 3), no disponible el detalle de capas y dimensiones |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el prompt de evaluacion usa 768 tokens y la respuesta hasta 32.768 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se listan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards: model-00001-of-00003, model-00002-of-00003, model-00003-of-00003) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia OLMo 3, inicializado desde `mhseo2/sft_olmo3base7b_amr1_0528_math_n204800-step1000`, un SFT sobre OLMo 3 Base 7B entrenado con 204.800 filas del conjunto matematico AM-DeepSeek-R1-0528. Sobre esa base se aplica destilacion on-policy hacia `allenai/Olmo-3.1-32B-Think` (revision `97ade57a9cc5`) como profesor.

El procedimiento de entrenamiento, segun la model card, usa las propias preguntas del conjunto SFT del estudiante como prompts: 60 prompts por paso con 4 rollouts cada uno, temperatura 1 y respuestas de hasta 32.768 tokens. La perdida es una KL inversa por token respecto al profesor sobre los rollouts del estudiante (aproximacion k1, top-32 del profesor), sin recompensa de tarea. Se emplea learning rate constante de 5e-6, AdamW con weight decay 0.01, y el entrenamiento se ejecuto en BSC MareNostrum 5 con 2 nodos de 4 H100 (FSDP para el estudiante + vLLM, y vLLM con tensor parallelism 2 para el profesor). El checkpoint publicado corresponde al paso 40. El codigo asociado es el arbol `mopdRL` en la revision `f1bcc9eb82a8bcc7a053a23dd1afcae82fb591e4` (paquete `bsc-olmo-base-opd-2026-10-26`).

## Capacidades

- Generacion de texto y razonamiento matematico en modo think, con cadenas de razonamiento extensas (hasta 32.768 tokens de respuesta en evaluacion).
- Resolucion de problemas de competicion matematica (AIME, HMMT) mediante razonamiento paso a paso.
- Plantilla de chat propia incluida (`chat_template.jinja`), lo que permite usar el formato conversacional del estudiante.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el modo think implica razonamiento multi-paso interno, pero no se describe integracion con agentes.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Capacidades especiales: destilacion on-policy desde un profesor de 32B, checkpoint intermedio (paso 40) pensado para investigacion.

## Casos de uso

- Investigacion en destilacion on-policy: sirve como checkpoint de referencia para reproducir la receta OPD (KL inversa top-32, 60 prompts x 4 rollouts por paso) y comparar curvas de aprendizaje frente a otros pasos del mismo run.
- Evaluacion de recetas de SFT matematico: permite medir el efecto de la destilacion sobre un SFT base concreto (AM-DeepSeek-R1-0528, 204.800 filas) en benchmarks como AIME y HMMT.
- Baseline para modelos matematicos de 7B: util como punto de comparacion en experimentos academicos que estudien el impacto del tamano del profesor (32B) sobre un estudiante de 7B.
- Generacion de soluciones matematicas con razonamiento visible: adecuado para prototipos que necesiten cadenas de razonamiento largas en problemas de competicion, siempre con validacion posterior.
- Estudio de eficiencia de entrenamiento: el uso de FSDP + vLLM en 8 H100 documentado en la model card sirve de referencia para disenar infraestructura de destilacion a esta escala.
- Fine-tuning posterior controlado: al estar bajo Apache 2.0 y en safetensors, puede servir de inicializacion para experimentos de ajuste adicional en dominios matematicos especificos.

## Benchmarks y rendimiento

Resultados publicados en la model card: mean@8 accuracy (%), temperatura 0.6, top_p 0.95, prompt de 768 tokens, respuesta de hasta 32.768 tokens, scorer `math_verify`, plantilla de chat del estudiante, ejecutado en NVIDIA B200 con float16.

| Benchmark | Resultado (mean@8, %) |
|---|---|
| AIME 2025 | 38,33 |
| AIME 2026 | 35,42 |
| HMMT Feb 2025 | 24,17 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 14,6 GB solo para pesos (coincide con el tamano del repo), mas overhead de KV cache para contextos largos; con respuestas de hasta 32.768 tokens el consumo de KV cache puede ser considerable y depende de la configuracion de atencion, no disponible.
- GPU recomendadas: H100 o B200 para evaluacion a maxima longitud de respuesta; A100 80 GB como alternativa comoda. La model card documenta evaluacion en NVIDIA B200.
- Cabe en GPU de consumo: si, en principio, en GPUs con 24 GB o mas (RTX 4090, RTX 3090) para pesos en float16, aunque la longitud de contexto practica quedara limitada por la KV cache.
- Opciones de despliegue: vLLM (usado en el entrenamiento y coherente con el formato safetensors), TGI y transformers estandar. No se publican pesos GGUF, por lo que llama.cpp y Ollama requeririan conversion propia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_sfto7amr1_s1000_olmo31_32b_think_amr1math-step40 (este) | 7,3B | no disponible | AIME 2025: 38,33; AIME 2026: 35,42; HMMT Feb 2025: 24,17 (mean@8) | Apache 2.0 | Hugging Face, 18 descargas |
| allenai/Olmo-3.1-32B-Think (profesor) | 32B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face (revision 97ade57a9cc5) |
| mhseo2/sft_olmo3base7b_amr1_0528_math_n204800-step1000 (base del estudiante) | 7B | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks del profesor ni del SFT base en la informacion proporcionada, por lo que no es posible cuantificar la mejora atribuible a la destilacion.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 40 de un proceso OPD; no es un modelo final ni esta validado como producto. Su rendimiento puede mejorar o degradarse en pasos posteriores del mismo run.
- Especializacion estrecha: entrenado exclusivamente sobre preguntas matematicas de AM-DeepSeek-R1-0528; el rendimiento fuera de dominio matematico no esta documentado y previsiblemente sera limitado.
- Riesgo de alucinacion: como modelo de razonamiento matematico, puede producir cadenas de razonamiento plausibles con resultados incorrectos; la evaluacion usa `math_verify`, lo que sugiere la necesidad de verificacion automatica.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue; asumir comportamiento predominantemente en ingles es lo prudente.
- Longitud de contexto no especificada: aunque la evaluacion usa respuestas de hasta 32.768 tokens, la ventana de contexto efectiva del modelo no se declara en la model card.
- Sin datos de sesgo: no se documentan evaluaciones de sesgo, toxicidad o seguridad.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo deriva de OLMo 3 Base y de un SFT sobre datos de DeepSeek-R1-0528; conviene revisar las condiciones de los datos de entrenamiento originales antes de un uso comercial.
- Sin cuantizaciones oficiales ni pesos GGUF: el despliegue en entornos de bajos recursos requiere conversion y validacion propias.
- Baja adopcion: 18 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhseo2/opd_sfto7amr1_s1000_olmo31_32b_think_amr1math-step40
- Modelo base (SFT): https://huggingface.co/mhseo2/sft_olmo3base7b_amr1_0528_math_n204800-step1000
- Modelo profesor: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Repositorio de codigo `mopdRL` (revision f1bcc9eb82a8bcc7a053a23dd1afcae82fb591e4): no disponible la URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
