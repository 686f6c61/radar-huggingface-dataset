# Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-GGUF

## Resumen

K2-Horizon-4x0.9B-MoE-Cyber-GGUF es la distribucion en formato GGUF del modelo K2-Horizon-4x0.9B-MoE-Cyber, un ajuste fino de tipo LoRA sobre la base K2-Horizon-4x0.9B-MoE-heretic, especializado en ciberseguridad. Lo publica el usuario independiente Lucasgitguy-co y esta pensado para ejecutarse en llama.cpp, LM Studio y Ollama, asi como en el navegador mediante wllama. El modelo emplea una arquitectura de mezcla de expertos (MoE) con 4 expertos y enrutamiento top-1, con aproximadamente 3.060 millones de parametros totales y alrededor de 1.000 millones de parametros activos por token.

El problema que aborda es doble: por un lado, ofrecer un asistente de ciberseguridad con conocimiento de dominio (herramientas, tecnicas de ataque y defensa, conceptos de seguridad) en un tamano que quepa en hardware de consumo; por otro, hacerlo sin las negativas tipicas de los modelos alineados, ya que la base fue "descensurada" con Heretic. El ajuste fino se entreno sobre dos datasets de ciberseguridad y se evalua con CyberMetric-500 y ARC-Easy.

Es relevante ahora porque demuestra el patron de modelos MoE pequenos y especializados que pueden desplegarse localmente con cuantizaciones K-quant de 1,87 a 6,12 GB, incluyendo una demo de chat que corre integramente en el navegador. La licencia Apache-2.0 facilita su reutilizacion, aunque la calidad real del conocimiento especifico esta limitada por su tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (`k2-horizon` en llama.cpp), 4 expertos, enrutamiento top-1 |
| Parametros totales | 3.060.266.496 (aprox. 3,06 B) |
| Parametros activos | Aprox. 1 B por token (segun model card) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de `llama-server` usa `-c 8192` |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M; tambien MLX 8-bit y 4-bit en repos separados |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base; MLX en repos aparte |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 4 expertos y enrutamiento top-1, implementada como arquitectura `k2-horizon` en llama.cpp. Segun la model card, los 4 expertos parten de copias casi identicas en el modelo base y un LoRA por experto les permite divergir, pero el enrutador no se reentreno. El ajuste fino se realizo sobre los datasets `Voidreaper2026/cybersec-master-dataset` y `Vyber07/cyber-security`, y la model card indica que se eliminaron las filas cuyas preguntas coincidian con preguntas de CyberMetric o ARC para evitar contaminacion.

La base heretic tenia las negativas eliminadas mediante Heretic, y el ajuste fino no las reintrodujo. Las cuantizaciones K-quant se generaron con `convert_hf_to_gguf.py` de llama.cpp (build b12359) usando una importance matrix derivada de texto de ciberseguridad reservado. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO adicionales sobre la base.

## Capacidades

- Generacion de texto conversacional orientada a ciberseguridad: conceptos, tecnicas, herramientas y explicaciones de seguridad.
- Respuesta directa por defecto (modo sin razonamiento explicito); el modo de pensamiento del modelo base puede activarse con `reasoning_effort` en `high`, `medium` o `low`, aunque el ajuste fino no entreno esos modos.
- Plantilla de chat embebida compatible con `--jinja` en llama.cpp.
- Soporte multilingue limitado al ingles.
- Ejecucion local en CPU/GPU mediante llama.cpp, LM Studio y Ollama, y en navegador via wllama.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Formacion y laboratorios de seguridad: el modelo puede explicar conceptos de ciberseguridad y servir de apoyo en entornos de aprendizaje, con la advertencia de verificar datos exactos como CVE, fechas y versiones.
- Asistente local de consulta rapida: al caber en 1,87-3,25 GB segun cuantizacion, puede desplegarse en un portatil para consultas offline sin enviar datos a la nube.
- Demo de chat en navegador: la version Q5_K_M/Q4_K_M dividida en partes de 512 MB permite ejecutar el modelo integramente en el navegador con wllama, util para demos y pruebas sin instalacion.
- Redaccion de material didactico de seguridad: generar borradores de explicaciones, guiones de clase o notas tecnicas que luego un experto revisa y corrige.
- Pruebas de concepto de pipelines de inferencia local: sirve para validar integraciones con llama.cpp, LM Studio u Ollama y medir latencia y consumo en hardware modesto antes de escalar a modelos mayores.
- Analisis exploratorio de texto de seguridad: clasificacion o resumen preliminar de documentacion tecnica en ingles, siempre con revision humana dado el riesgo de errores confiados.

## Benchmarks y rendimiento

| Modelo | CyberMetric-500 | ARC-Easy (500) | Held-out answer loss |
|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-heretic (base) | 0,714 | 0,782 | 1,686 |
| K2-Horizon-4x0.9B-MoE-Cyber (bf16) | 0,732 | 0,770 | 1,020 |
| MLX 8-bit | 0,732 | No disponible | 1,021 |
| MLX 4-bit | 0,684 | No disponible | 1,162 |

La model card advierte que las diferencias en opcion multiple estan dentro de aproximadamente un error estandar (±0,02 con 500 preguntas), por lo que no demuestran una mejora clara de conocimiento; la caida de perdida en held-out refleja sobre todo el aprendizaje del estilo de las respuestas de entrenamiento. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,12 GB en BF16, 3,25 GB en Q8_0, 2,51 GB en Q6_K, 2,18 GB en Q5_K_M y 1,87 GB en Q4_K_M, mas overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM puede ejecutar las cuantizaciones pequenas; una RTX 4090 o A100/H100 no son necesarias y ofrecen mucho margen. Tambien es viable en CPU.
- Cabe en GPU consumer: si, desde tarjetas de 4 GB en Q4_K_M hasta 8 GB en BF16.
- Opciones de despliegue: llama.cpp (build 12110 o superior), LM Studio, Ollama, wllama en navegador; MLX para Apple Silicon en los repos MLX 8-bit y 4-bit.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-Cyber | 3,06 B totales, aprox. 1 B activos | No disponible (ejemplo con 8192) | CyberMetric-500 0,732; ARC-Easy 0,770 | Apache-2.0 | GGUF, MLX, safetensors, navegador |
| K2-Horizon-4x0.9B-MoE-heretic (base) | 3,06 B totales, aprox. 1 B activos | No disponible | CyberMetric-500 0,714; ARC-Easy 0,782 | Apache-2.0 | safetensors y variantes |
| Alternativas de ciberseguridad de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno (aprox. 1 B de parametros activos): comete errores, especialmente en numeros CVE exactos, fechas, versiones y flags de herramientas; hay que verificar antes de actuar.
- Errores confiados observados: en una prueba de 10 respuestas describio mal el mecanismo de Kerberoasting y malinterpreto un vector CVSS; las respuestas suenan fluidas aunque sean incorrectas.
- Modo sin razonamiento por defecto: el ajuste fino no entreno los modos `high`, `medium` ni `low`, que provienen del modelo base.
- Expertos casi identicos: el enrutador no se reentreno, por lo que la especializacion de los expertos es limitada.
- Base sin censura: las negativas se eliminaron con Heretic y no se reintrodujeron; el uso debe limitarse a aprendizaje, defensa y pruebas autorizadas, y el usuario es responsable del uso.
- Solo ingles: no hay soporte documentado de otros idiomas.
- Sensibilidad a la cuantizacion: la version MLX 4-bit pierde rendimiento de forma notable; se recomienda Q5_K_M o superior en GGUF y 8-bit en MLX.
- Licencia Apache-2.0: permite uso comercial, pero no hay garantias del autor sobre exactitud o idoneidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-GGUF
- Modelo base bf16: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber
- Base heretic: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic
- Version MLX 8-bit: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-MLX-8bit
- Version MLX 4-bit: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-MLX-4bit
- Demo de chat en navegador: https://huggingface.co/spaces/Lucasgitguy-co/K2-Horizon-Cyber-Chat
- Dataset CyberMetric: https://huggingface.co/datasets/tihanyin/CyberMetric
