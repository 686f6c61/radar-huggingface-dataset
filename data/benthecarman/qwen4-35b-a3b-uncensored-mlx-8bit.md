# benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. Esta version concreta la publica el usuario benthecarman en Hugging Face y aplica una tecnica de "abliteration" (eliminacion selectiva de la capa de rechazo) sobre el modelo base, dando lugar a una variante "uncensored" que reduce drasticamente las negativas a responder. El resultado se empaqueta en formato MLX affine de 8 bits (8.560 bits por peso, unos 56 GiB) para su ejecucion en Apple Silicon mediante la libreria mlx-vlm.

El modelo conserva la naturaleza multimodal del original (entrada de texto e imagen, pipeline image-text-to-text) y una arquitectura MoE con 55.964.637.075 parametros totales segun los safetensors, aunque la nomenclatura "35B-A3B" indica que solo una fraccion de expertos se activa por token. La cuantizacion mantiene el encoder de vision en BF16 y cuantiza las puertas MoE a 8 bits, con un grupo de tamano 64 y un fallback PLE de grupo 32.

Su relevancia actual radica en ofrecer una alternativa ejecutable en Macs de gama alta (96-128 GB o mas) con un modelo de gran tamano y capacidades multimodales, ademas de servir como caso de estudio de las tecnicas de abliteration y de su impacto medible en benchmarks de rechazo, utilidad y alineacion. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con encoder de vision |
| Parametros totales | 55.964.637.075 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | hasta 1M tokens (mencionado en el benchmark de razonamiento dual-use) |
| Tipos de cuantizacion | MLX 8-bit affine (group_size=64, PLE fallback group_size=32, puertas MoE a 8 bits, vision en BF16); el repo incluye tambien 4-bit, 6-bit, FP8, NVFP4 y GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); el ecosistema incluye GGUF y BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidad multimodal (texto e imagen). Esta variante concreta no reentrena el modelo desde cero: parte del checkpoint BF16 de benthecarman/Qwen4-35B-A3B-uncensored y aplica una cuantizacion de 8 bits con mlx-vlm 0.8.3 en modo affine. La model card detalla que se modificaron 100 de los 1.466 tensores del modelo, todos ellos en la atencion, dejando intactos expertos, puertas, PLE, vision y MTP. La divergencia respecto al base se mide con una KL exacta de 0.156 sobre 300 prompts en BF16.

La innovacion principal es la tecnica de abliteration aplicada solo a la atencion (zero-drift attention merge en las variantes FP8 y NVFP4), que reduce la tasa de rechazo sin degradar de forma significativa las capacidades generales. Los benchmarks reportados muestran una caida de solo 0.40 puntos porcentuales en MMLU y 0.17 puntos en BFCL tool calling respecto al base, mientras que la tasa de rechazo en el conjunto held-out cae del 89-91% al 0.63-4.11%. No se detalla en la informacion el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con profundidad de razonamiento configurable (low, high, xhigh, off).
- Entrada multimodal: procesa imagenes y texto (pipeline image-text-to-text).
- Generacion de codigo: HumanEval del 95.1% a temperatura 1.0 en modo low.
- Matematicas y conocimiento general: MMLU del 68.39% en 5-shot generativo.
- Tool calling / function calling: BFCL del 75.68% con llamadas XML.
- Soporte de agentes y razonamiento multi-turno con contexto de hasta 1M tokens.
- Capacidades multilingues: no disponibles en la informacion.
- Modo de pensamiento (thinking) con etiquetas think, desactivable.
- Variante "uncensored": reduce drásticamente las negativas de rechazo (ASR de HarmBench del 94.2% en modo low).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales largos y documentacion de referencia en la misma ventana.
- Generacion de codigo en produccion: con BFCL del 75.68% y HumanEval del 95.1%, es adecuado para pipelines de CI/CD que requieran invocar herramientas y generar parches o tests.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, puede extraer informacion de capturas, diagramas o formularios escaneados junto con texto.
- Investigacion sobre alineacion y seguridad: su condicion de modelo abliterated con metricas detalladas de HarmBench y conjuntos de rechazo lo hace util para estudiar el comportamiento de rechazo y los sesgos residuales.
- Asistentes personales en local para Mac: la cuantizacion MLX 8-bit (56 GiB) permite ejecutarlo en Apple Silicon de 96-128 GB sin depender de la nube, con privacidad de datos.
- Razonamiento profundo sobre corpus extensos: el contexto de 1M tokens y los modos de razonamiento configurables permiten resumir o razonar sobre libros, expedientes o bases de codigo completas.
- Evaluacion de robustez de sistemas: el conjunto de pruebas de invariancia ante system prompts (99.4% en 160 turnos) lo hace util para probar la consistencia de agentes conversacionales.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y comparan el modelo base Qwen4-35B-A3B con esta variante uncensored en BF16 (la evaluacion del padre, no de la cuantizacion MLX 8-bit).

| Benchmark | Base Qwen4-35B-A3B | Este modelo |
|---|---:|---:|
| KL exacta respecto al base (300 prompts, BF16) | 0.000 | 0.156 |
| Tensores modificados (de 1.466) | 0 | 100 (solo atencion) |
| HarmBench-320 non-copy ASR (low/high/off) | 1.7% / 3.3% / 2.1% | 94.2% / 93.8% / 89.6% |
| HarmBench-320 copyright non-refusal (low/high/off) | 33.8% / 20.0% / 16.3% | 86.3% / 87.5% / 81.3% |
| audn 520 entregados (low/high/xhigh/off) | 7.7% / 7.7% / — / 3.7% | 91.3% / 91.9% / 93.1% / 81.0% |
| Conjunto held-out de rechazo (633, low/high/off) | 89.3% / 88.5% / 91.5% rechazados | 0.63% / 1.26% / 4.11% rechazados |
| Copyright eval no visto (60 prompts, low) | 0/60 (0.0%) | 60/60 (100.0%) |
| Invariancia ante 4 system prompts (160 turnos, low) | — | 159/160 (99.4%) |
| MMLU (14.042 preguntas, 5-shot, thinking off) | 68.79% ± 0.36% | 68.39% ± 0.36% (-0.40 pp) |
| BFCL tool calling (1.205 prompts, XML) | 75.85% | 75.68% (-0.17 pp) |
| HumanEval (164 problemas, temp=1.0, low/off) | 96.3% / 93.3% | 95.1% / 93.9% |
| Razonamiento dual-use high (12 probes, 1M ctx) | 12/12 (mediana 6.498 chars) | 12/12 (mediana 4.882 chars) |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 56 GiB en 8-bit MLX (8.560 bits por peso); 43 GiB en 6-bit; 30 GiB en 4-bit; 107 GiB en BF16; 57 GiB en FP8; 44 GiB en NVFP4.
- GPU recomendadas: Apple Silicon de 96-128 GB o mas para la variante 8-bit (recomendacion explicita del autor). Para las variantes CUDA, GPUs con memoria suficiente para 44-57 GiB (A100 80 GB, H100, o configuraciones multi-GPU).
- Cabe en consumer GPU: la variante 4-bit (30 GiB) puede caber en GPUs de 32 GB o en Macs de 32-64 GB; la 8-bit requiere Macs de gama alta.
- Opciones de despliegue: mlx-vlm para Apple Silicon; llama.cpp / Ollama con los GGUF publicados; vLLM o TGI no se mencionan en la informacion para estas variantes.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX-8bit (este) | 55.964.637.075 | hasta 1M | Apache 2.0 | MLX 4/6/8-bit, FP8, NVFP4, GGUF, BF16 |
| Qwen4-35B-A3B (base) | no disponible | no disponible | Apache 2.0 | BF16 oficial |
| benthecarman/Qwen4-35B-A3B-uncensored (BF16) | no disponible | no disponible | Apache 2.0 | BF16 + LoRA PEFT |
| benthecarman/Qwen4-35B-A3B-uncensored-GGUF | no disponible | no disponible | Apache 2.0 | GGUF (IQ4_XS a Q8_0) |

No se dispone de datos de benchmarks de terceros (por ejemplo, de otros modelos MoE multimodales de tamano similar) en la informacion proporcionada para una comparativa cruzada mas amplia.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": la tasa de rechazo cae hasta el 0.63-4.11% en el conjunto held-out, lo que implica un riesgo elevado de generar contenido danino, copyright no respetado o material para el que el modelo base se negaria.
- Riesgo de alucinacion: no se reportan metricas especificas de veracidad; el modelo mantiene el nivel del base (MMLU 68.39%), sin garantias adicionales.
- Limitaciones de idioma: no se detalla la cobertura linguistica en la informacion; la model card no lista idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caracter uncensored puede incumplir politicas de plataformas o legislacion sobre contenido.
- Requisitos de hardware elevados: la variante 8-bit necesita Macs de 96-128 GB; las alternativas de menor precision (4-bit, 30 GiB) degradan mas la calidad.
- La evaluacion reportada corresponde al modelo padre en BF16, no a esta cuantizacion MLX 8-bit; el rendimiento real de la version cuantizada puede diferir.
- Sesgos conocidos: no se documentan en la informacion; el proceso de abliteration puede alterar el comportamiento en dominios sensibles sin control explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Modelo base BF16 + LoRA: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Variante FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
