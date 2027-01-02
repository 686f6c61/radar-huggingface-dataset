# AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit

## Resumen

KTS-Bilge-9B-Reasoning-MLX-4bit es una cuantización en 4 bits con formato MLX del modelo AlperKTS/KTS-Bilge-9B-Reasoning (denominado "v3 Apex"), creada por el usuario AlperKTS. Deriva del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TUBITAK BILGEM, y se distribuye como un modelo comunitario independiente, no como publicación oficial de TUBITAK/BILGEM. La ficha del modelo la describe como una versión compacta pensada para Mac con Apple Silicon (M1 a M4) de 8 a 16 GB de RAM.

El objetivo de esta variante es reducir el consumo de memoria del modelo de razonamiento de 9 mil millones de parámetros manteniendo la calidad de salida, para lo cual aplica cuantización afín de 4 bits (group_size=64) y conserva la capa `lm_head` en 8 bits. El modelo está orientado a generación de texto conversacional y razonamiento, con soporte de modo de pensamiento opcional (etiquetas think) y llamada a funciones mediante el parámetro `tools`, con especial atención al turco y al inglés.

Su relevancia actual radica en que ofrece un modelo de razonamiento de 9B ejecutable localmente en portátiles Apple Silicon con 8-16 GB de memoria unificada, con una ventana de contexto de 40.960 tokens y licencia comunitaria propia (bilge-community-1.0), lo que facilita la experimentación sin infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (serie Qwen3, según la etiqueta `qwen3` del repositorio) |
| Parametros totales | 9B (según el nombre del modelo; recuento de parámetros no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | MLX 4-bit afín (`bits=4`, `group_size=64`) con `lm_head` en 8 bits; el proyecto publica además BF16, GGUF, FP8, NVFP4 y MLX 8-bit |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (etiquetada como `other`, con archivo LICENSE en el repositorio) |
| Formato de pesos | safetensors (2 shards, 5,01 GiB en total); librería MLX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de la etiqueta `qwen3` y del hecho de que el modelo base es BILGEM-AI/Bilge-9B-base. Se trata, por tanto, de un transformer de aproximadamente 9B parámetros con una ventana de contexto de 40.960 tokens. La cuantización aplicada en esta variante es MLX 4-bit afín con `bits=4` y `group_size=64`, y mantiene la capa `lm_head` en 8 bits para preservar la calidad de la salida.

En cuanto a los datos de entrenamiento, los metadatos enumeran catorce conjuntos de datos, en su mayoría en turco, empleados en el proceso de alineación del modelo base: MarulAI/Marul-SFT-TR, serhatkagans/turkish-chat-sft-v4, barandinho/turkish-reasoning-distilled-sft, bugrabilge/Bilge-Turkish-CoT-50K, AlicanKiraz0/Turkce-Atlas-Instruct, ytu-ce-cosmos/gsm8k_tr, ituperceptron/turkish-tool-calling, bilalabic/turkish-tool-calling, Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1, erenfazlioglu/turkish-instruct-reasoning-dpo-3.4m, yusufbaykaloglu/helpsteer3-tr, barandinho/DAPO-Math-14k-Turkish y barandinho/turkish-mcq-rlvr. La presencia de conjuntos de DPO, razonamiento encadenado (CoT), matemáticas y llamada a herramientas indica fases de ajuste supervisado, preferencia y refuerzo. La model card no indica el número total de tokens ni la composición exacta del dataset. Como innovaciones destacables, el modelo soporta un modo de pensamiento opcional (`enable_thinking=True`/`False`) y el parámetro `tools` para invocación de funciones.

## Capacidades

- Generación de texto conversacional en turco e inglés, con plantilla de chat.
- Razonamiento step-by-step opcional mediante modo de pensamiento (etiquetas think), activable con `enable_thinking=True` o desactivable con `enable_thinking=False`.
- Resolución de problemas matemáticos, como ilustra el ejemplo de regla de tres del autor en la model card.
- Razonamiento de dominio específico, con conjuntos de datos de ciberseguridad y matemáticas presentes en el entrenamiento.
- Llamada a funciones (`tools`), con soporte de las etiquetas `tool_call` para generar invocaciones de herramientas.
- Diálogo multi-turno con contexto de 40.960 tokens.
- Ejecución local en Apple Silicon mediante `mlx-lm` (CLI, servidor y Python) y LM Studio (MLX).

## Casos de uso

- Asistentes conversacionales locales en turco: el modelo puede atender conversaciones multi-turno en Mac con 8-16 GB de RAM gracias a la ventana de 40.960 tokens y a su cuantización de 5,01 GiB, sin necesidad de GPU ni de conexión externa.
- Tutoria de matemáticas en turco: el modo de pensamiento permite mostrar razonamientos intermedios antes de dar la solución, útil para explicar problemas como los de regla de tres o proporciones presentes en el entrenamiento (gsm8k_tr, DAPO-Math-14k-Turkish).
- Integración en herramientas de desarrollo para Apple Silicon: mediante `mlx_lm.server`, el modelo sirve una API local compatible con chat completions para herramientas de edición de código o scripts internos.
- Automatización de agentes con herramientas: el soporte de `tools` y `tool_call` permite construir flujos en los que el modelo decide qué función invocar (consultas, cálculos o acciones), con el político de repetição recomendado para no degradar el turco.
- Análisis asistido de incidentes y consultas de ciberseguridad en turco: el modelo se ha ajustado con conjuntos de instrucciones de ciberseguridad (Trendyol, Cybersecurity-Dataset-Fenrir-v2.1), lo que lo hace adecuado para responder preguntas técnicas en ese dominio dentro de un entorno de trabajo interno.
- Evaluación e investigación de razonamiento en lenguas de bajos recursos: los investigadores pueden ejecutar el modelo en local con LM Studio o `mlx-lm` para estudiar el modo think y reproducir protocolos como `ipekbayrak/bilge-benchmark-audit` en un hardware de consumo.
- Despliegue offline en entornos educativos o institucionales con portátiles Mac: al no requerir GPU dedicada ni red, encaja en aulas o equipos de campo donde se necesita razonamiento asistido en turco.

## Benchmarks y rendimiento

Las puntuaciones disponibles corresponden al modelo fuente en BF16 (`AlperKTS/KTS-Bilge-9B-Reasoning`), con pensamiento desactivado, decodificación greedy (`temperature=0.0`) y `repetition_penalty=1.0`, según el protocolo `ipekbayrak/bilge-benchmark-audit` (lm-eval + vLLM). La model card no publica resultados específicos para la versión MLX 4-bit.

| Test | Metrica / Ajuste | v3 Apex (BF16) |
|---|---|---:|
| HellaSwag-TR | acc_norm (0-shot) | 64,74% |
| TurkishMMLU | 0-shot / 5-shot | 41,44% / 48,44% |
| Belebele-TR | 0-shot | 74,22% |
| PIQA-TR | acc_norm (0-shot) | dato no disponible en la información proporcionada |

No se han publicado resultados de benchmarks para MMLU, HumanEval, GSM8K ni comparativas numéricas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 5,01 GiB (dos shards en safetensors); la model card indica que está dirigido a equipos Apple Silicon con 8-16 GB de RAM unificada.
- GPU recomendadas: no aplica de forma estándar; esta variante está pensada para Apple Silicon (M1, M2, M3 o M4) mediante MLX. Para GPU NVIDIA el proyecto ofrece versiones GGUF, FP8 y NVFP4 del mismo modelo fuente, cuyos requisitos concretos no se detallan.
- Cabe en GPU de consumo: en Apple Silicon con 8-16 GB de memoria unificada sí cabe; en Mac con 16 GB o más, el autor recomienda la versión MLX 8-bit para una calidad más cercana a BF16.
- Opciones de despliegue: `mlx-lm` (CLI, servidor `mlx_lm.server` y API Python) y LM Studio (MLX).
- Latencia y throughput: no disponible en la información proporcionada. La model card sí recomienda parámetros de muestreo concretos: `repetition_penalty=1.0` en todos los modos (y en LM Studio `Repeat Penalty = 1.0`), y con el modo de pensamiento activo `presence_penalty=0.5`, `temperature=0.6`, `top_p=0.95` y `top_k=20`.

## Comparativa con modelos similares

No se dispone de comparativas numéricas con modelos de la misma categoría en la información proporcionada. A título estructural, el propio proyecto publica variantes del mismo modelo fuente en distintos formatos y precisiones:

| Modelo | Formato | Tamano / notas | Licencia | Contexto |
|---|---|---|---|---|
| KTS-Bilge-9B-Reasoning-MLX-4bit (esta ficha) | MLX 4-bit (lm_head 8-bit) | 5,01 GiB, orientado a 8-16 GB RAM Apple Silicon | bilge-community-1.0 | 40.960 tokens |
| KTS-Bilge-9B-Reasoning | BF16 | Modelo fuente; puntuaciones de benchmark citadas | bilge-community-1.0 | 40.960 tokens |
| KTS-Bilge-9B-Reasoning-MLX-8bit | MLX 8-bit | Recomendado por el autor para Mac con 16 GB o más | bilge-community-1.0 | 40.960 tokens |
| KTS-Bilge-9B-Reasoning-GGUF | GGUF | Pensado para otros entornos de inferencia | bilge-community-1.0 | 40.960 tokens |
| KTS-Bilge-9B-Reasoning-FP8 / NVFP4 | FP8 y NVFP4 | Variantes de cuantización para GPU | bilge-community-1.0 | 40.960 tokens |

No se identifican en la búsqueda modelos comparables de otros proyectos con datos de rendimiento equiparables; se indica "no disponible" para la comparativa frente a modelos externos.

## Limitaciones y advertencias

- Sesgos conocidos: la model card no enumera sesgos explícitos; la mayoría de los conjuntos de entrenamiento son turcos, por lo que el comportamiento en otros idiomas más allá de turco e inglés no está garantizado.
- Riesgo de alucinación: se trata de un modelo ajustado para generación y razonamiento; no se publican evaluaciones de fidelidad factual ni de tasas de alucinación, por lo que conviene validar las salidas en dominios sensibles (por ejemplo, ciberseguridad).
- Limitación de cuantización: la versión de 4 bits puede degradar la calidad frente a BF16; el autor recomienda la versión MLX 8-bit si se dispone de 16 GB o más de memoria. No hay puntuaciones de benchmark para esta variante 4-bit.
- Restricciones de licencia: la licencia bilge-community-1.0 (etiquetada como `other`) no detalla aquí condiciones de uso comercial; debe consultarse el archivo LICENSE del repositorio. Además, el modelo se describe como un proyecto comunitario independiente construido sobre BILGEM-AI/Bilge-9B-base y no como publicación oficial de TUBITAK/BILGEM.
- Advertencia de producción: el autor indica que `repetition_penalty` superior a 1.0 puede degradar los sufijos del turco y los bloques de pensamiento; se recomienda usar 1.0.
- Plataforma: esta variante requiere MLX, es decir, Apple Silicon; en otras plataformas hay que recurrir a las versiones GGUF, FP8 o NVFP4.
- Contexto: aunque el contexto es de 40.960 tokens, no se detalla el comportamiento del modelo cerca de ese límite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Modelo fuente BF16: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Variante GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Variante FP8: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Variante NVFP4: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- Variante MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Modelo base BILGEM: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- Notebook de Colab: https://colab.research.google.com/gist/alperktt/73b535507abbc667cf8b9df4f0523bbf/KTS_Bilge_9B_Reasoning_Colab.ipynb
- Protocolo de benchmark: https://github.com/ipekbayrak/bilge-benchmark-audit
