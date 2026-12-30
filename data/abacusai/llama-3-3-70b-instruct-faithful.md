# abacusai/Llama-3.3-70B-Instruct-Faithful

## Resumen

Llama-3.3-70B-Instruct-Faithful es un ajuste de precisión de `meta-llama/Llama-3.3-70B-Instruct` publicado por Abacus.AI, orientado a reducir alucinaciones en tareas de resumen extractivo. Sobre los pesos originales del modelo de 70.553.706.496 parámetros se ha aplicado una técnica propia denominada DIAL (Dynamic Inference-Time Activation Levels): un fichero de niveles de activación de 9,2 MB que modifica el comportamiento del modelo sin necesidad de fine-tuning, adaptadores ni prompts de sistema. En esta versión el DIAL ya está fusionado en los pesos, de modo que se usa exactamente igual que el modelo base.

El objetivo declarado es mantener los resúmenes anclados al documento fuente: sin hechos externos y sin inventar números, nombres ni causas. Según las mediciones del autor con el evaluador HHEM-2.1-Open sobre los 1.006 documentos públicos de Vectara, la tasa de alucinación baja del 2,49 % al 0,50 % en bf16 y del 2,09 % al 0,30 % en FP8. En 500 artículos propios de entre 500 y 3.000 palabras, la tasa cae del 3,00 % al 0,00 % en bf16.

Es relevante ahora porque demuestra que se pueden corregir fallos concretos de fidelidad en un modelo grande de código abierto mediante una intervención de inferencia muy ligera, sin reentrenar, y manteniendo el resto de capacidades (tasa de respuesta del 100 % y GSM8K de 194 a 196 sobre 200). La ficha pública registra 62 descargas y 0 "likes" en el momento de la consulta, por lo que se trata de un artefacto reciente y poco rodado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.3), con DIAL de niveles de activación fusionado en los pesos |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en los ejemplos de GGUF del autor; contexto nativo de Llama 3.3: no disponible en la información proporcionada |
| Tipos de cuantizacion | bf16 (pesos publicados); FP8 en carga con vLLM; GGUF en IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 |
| Idiomas soportados | no disponible (etiqueta de idiomas vacía en el Hub) |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | safetensors (141,1 GB de repositorio) y GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.3-70B-Instruct`, un transformer decoder-only de 70.553.706.496 parámetros densos. No se ha realizado un fine-tuning completo ni se han publicado adaptadores LoRA: la modificación consiste en un DIAL (Dynamic Inference-Time Activation Levels), un fichero de 9,2 MB que codifica niveles de activación aplicados en tiempo de inferencia. En esta publicación el DIAL está fusionado en el modelo, y el autor indica explícitamente que se han reescalado los pesos `down_proj`. No se dispone de detalles sobre qué capas o módulos concretos se ven afectados, ni sobre el procedimiento de ajuste de esos niveles.

No se publica información sobre datos de entrenamiento, número de tokens, composición del dataset ni sobre si hubo RLHF o DPO: al ser un ajuste de inferencia sobre el modelo base, no se indica ningún entrenamiento adicional. El autor tampoco menciona técnicas adicionales como decodificación especulativa o atención lineal. Los resultados comunicados se obtuvieron con decodificación greedy y con un único turno de usuario basado en el prompt de Vectara. El modelo no dispone de modo de razonamiento ("no thinking mode", según la model card).

## Capacidades

- Generación de texto y resumen, con especial fidelidad al documento fuente: el autor reporta 0,50 % de tasa de alucinación HHEM en bf16 sobre 1.006 documentos públicos.
- Resumen de documentos largos: entre 500 y 3.000 palabras, con tasa HHEM del 0,00 % en bf16 y presencia de afirmaciones no soportadas del 10,2 % según un juez LLM.
- Tasa de respuesta del 100 % en el conjunto evaluado, frente al 99,9 % del base.
- Razonamiento matemático de nivel escolar, con GSM8K de 196 sobre 200 (base: 194 sobre 200) según el autor.
- Uso mediante plantilla de chat con `apply_chat_template` y un prompt de instrucciones ("Summarize using only the passage: ...").
- Formato GGUF disponible para llama.cpp, Ollama y LM Studio, lo que amplía las opciones de despliegue.
- Capacidades heredadas del modelo base (código, multilingüismo, tool calling, comportamiento de agente) no están documentadas ni verificadas por el autor en la información disponible.
- Sin modo de razonamiento (no es un modelo "thinking") y sin capacidades de visión o audio mencionadas.

## Casos de uso

- Resumen de documentación legal o normativa: el modelo está pensado para resumir pasajes sin añadir hechos externos ni cifras inventadas, lo que encaja con contratos, expedientes o textos regulatorios donde una cifra errónea tiene consecuencias. La bajada de HHEM del 2,49 % al 0,50 % en bf16 es el dato que respalda esta elección.
- Elearning o material académico: para produzir resúmenes de artículos largos (500 a 3.000 palabras) de los que ya se dispone un contexto fiable, con tasa de alucinación reportada del 0,00 % en el conjunto propio del autor.
- Integración en pipelines RAG con resumen de contexto recuperado: al estar fusionado el DIAL en los pesos, se sirve con `vllm serve` sin cambios en el código del cliente; el detector de alucinaciones deja de ser un cuello de botella en la fase de postproceso.
- Despliegue en cuantización FP8 con vLLM: el autor mide 0,30 % de alucinación en FP8 con `--quantization fp8` y `--tensor-parallel-size 2`, luego es viable en nodos de 2 GPU para cargas de resumen a gran volumen.
- Despliegue en hardware con restricciones de VRAM mediante GGUF: con `IQ4_XS` (37,90 GB de fichero y 46,8 GiB de VRAM a 32K de contexto) o `Q4_K_M` (42,52 GB y 51,0 GiB), se puede ejecutar en estaciones con GPU de 48 GB o en portátiles con memoria unificada, usando llama.cpp o Ollama con decodificación greedy.
- Generación de informes con juez posterior: si el producto necesita validar manualmente las salidas, la caída de afirmaciones no soportadas del 29,4 % al 10,2 % según juez LLM reduce el volumen de revisiones humanas necesarias.

## Benchmarks y rendimiento

Resultados publicados por el autor. Documentos públicos de Vectara (1.006) con su prompt actual y 500 artículos propios de 500 a 3.000 palabras, con decodificación greedy:

| Metrica | Base | Con DIAL | Cambio |
|---|---:|---:|---:|
| HHEM-2.1-Open hallucination rate, bf16 (menor mejor) | 2,49 % | 0,50 % | -1,99 puntos |
| HHEM-2.1-Open hallucination rate, FP8 (menor mejor) | 2,09 % | 0,30 % | -1,79 puntos |
| HHEM rate, 500 artículos largos propios, bf16 (menor mejor) | 3,00 % | 0,00 % | -3,00 puntos |
| Artículos largos con afirmación no soportada, juez IA (menor mejor) | 29,4 % | 10,2 % | -19,2 puntos |
| Answer rate | 99,9 % | 100 % | +0,1 puntos |
| GSM8K (aciertos sobre 200) | 194 | 196 | +2 |

El autor advierte de que sus resultados no son entradas de leaderboard, de que HHEM-2.1-Open es un evaluador distinto al HHEM-2.3 comercial del leaderboard oficial de Vectara, de que se aplicó el umbral de 0,5 y de que las cifras no son comparables con las del leaderboard. No hay MMLU, HumanEval ni benchmarks de código en la información disponible.

## Requisitos de hardware

- Pesos bf16 completos: repositorio de 141,1 GB; el autor muestra `--tensor-parallel-size 4` para vLLM en bf16.
- FP8 en carga con vLLM: ejemplo con `--quantization fp8 --tensor-parallel-size 2`.
- GGUF y memoria estimada a 32K de contexto (según el autor):
  - `IQ4_XS`: 37,90 GB de fichero, 46,8 GiB de VRAM.
  - `Q4_K_M`: 42,52 GB de fichero, 51,0 GiB de VRAM.
  - `Q5_K_M`: 49,95 GB de fichero, 57,8 GiB de VRAM.
  - `Q6_K`: 57,89 GB de fichero, 65,1 GiB de VRAM.
  - `Q8_0`: 74,98 GB de fichero, 80,8 GiB de VRAM.
- Cabe en GPU de consumo: no en tarjetas de 16 o 24 GB. Las cuantizaciones mínimas exigen cerca de 47-51 GiB de VRAM, por lo que encaja en GPUs de 48 GB (si la cuantización y el contexto caben) o en estaciones con varias RTX 4090.
- Opciones de despliegue documentadas: vLLM (bf16 y FP8), Transformers con `device_map="auto"` y `dtype="bfloat16"`, llama.cpp (`llama-server --jinja -c 32768 --temp 0`) y Ollama (`ollama run hf.co/abacusai/...:Q4_K_M`). LM Studio se menciona como compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El autor recomienda decodificación greedy para reproducir los números publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HHEM-2.1-Open (bf16) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| abacusai/Llama-3.3-70B-Instruct-Faithful | 70,55 B | 32K (en ejemplos GGUF) | 0,50 % (prompt Vectara) | Llama 3.3 | Hub abierto, GGUF disponible |
| meta-llama/Llama-3.3-70B-Instruct (base) | 70,55 B | no disponible en la información | 2,49 % (prompt Vectara) | Llama 3.3 | Hub con acceso controlado (gated) |
| Alternativas de la misma categoría (otros 70B instruct truncados) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las métricas de alucinación son propias del autor y no comparables con el leaderboard oficial de Vectara: HHEM-2.1-Open con umbral 0,5 no es el HHEM-2.3 comercial y el conjunto es público, no privado.
- Todos los resultados se obtuvieron con decodificación greedy y con un único turno de usuario; con muestreo, temperatura alta o prompts multi-turno el comportamiento puede diferir.
- Tasa de alucinación de 0,50 % no significa tasa cero: en 1.006 documentos en bf16 y 0,30 % en FP8 quedan casos residuales.
- El resumen con juez IA sigue marcando afirmaciones no soportadas en el 10,2 % de los artículos largos, por lo que sigue siendo necesario validar salidas en entornos críticos.
- No hay detalle técnico del procedimiento DIAL ni de las capas modificadas, lo que limita la auditabilidad de la modificación; además solo se publica en 70B, sin variantes de menor tamaño.
- La model card no documenta idiomas soportados ni comportamientos fuera del dominio "resumen fiel"; las capacidades del base (código, tool calling, agentes) no están medidas.
- Licencia Llama 3.3 Community License: uso conforme al Acceptable Use Policy de Llama 3.3; con más de 700 millones de usuarios mensuales activos se requiere licencia de Meta. El acuerdo está en `LICENSE` y la atribución en `NOTICE`.
- Al ser un modelo modificado de Llama 3.3 (pesos `down_proj` reescalados), debe identificarse como versión modificada y no como el modelo oficial de Meta.
- El autor no entrega GGUF del modelo base; si se requiere el original, debe descargarse de su propia página (repositorio gated).
- Despliegue en producción exige hardware de 47-81 GiB de VRAM según cuantización o nodos multi-GPU; no es viable en una sola GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/Llama-3.3-70B-Instruct-Faithful
- Pesos GGUF: https://huggingface.co/abacusai/Llama-3.3-70B-Instruct-Faithful-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Organización Abacus.AI en Hugging Face: https://huggingface.co/abacusai
- Página de Abacus.AI: https://abacus.ai
- Licencia Llama 3.3 (fichero LICENSE del repositorio): https://huggingface.co/abacusai/Llama-3.3-70B-Instruct-Faithful/blob/main/LICENSE
- Acceptable Use Policy de Llama 3.3: https://www.llama.com/llama3_3/use-policy
