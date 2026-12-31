# kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF

## Resumen

Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF es una cuantización de 4 bits (ROCmFP4) del modelo Tiel-Coder-35B-A3B, un modelo de lenguaje con arquitectura MoE (Mixture of Experts) de 34.660.610.688 parámetros totales, afinado por peculiar-ragdoll sobre la base ornith-ai/Ornith-1.5-35B-A3B. El requisito de la cuantización es la ejecución local en hardware AMD, concretamente en el chip integrado Ryzen AI Max+ 395 "Strix Halo" (gfx1151), donde el modelo se sirve con el motor Super Roc y aprovecha la memoria unificada del sistema en lugar de VRAM discreta.

La propuesta de valor es doble: por un lado, un formato de pesos de 4 bits diseñado para GPUs AMD (ROCmFP4, 4,25 bits por peso con una escala cada 32 pesos); por otro, una capa de ingeniería orientada a velocidad en Strix Halo que, según el autor, alcanza 1740,2 tok/s de procesamiento de prompt y 74,82 tok/s de generación con 131.072 tokens de contexto cargados. El modelo está etiquetado para codificación agéntica y soporte de tool calling, y se publica bajo licencia Apache 2.0.

Es relevante ahora porque ejemplifica una tendencia de 2026: modelos MoE grandes (>30B) ejecutados íntegramente en un SoC con memoria unificada y ~215 GB/s de ancho de banda medido, mediante formatos de cuantización específicos para el fabricante y motores de inferencia especializados, sin depender de GPUs discretas de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta de arquitectura en runtime: `qwen35moe`) |
| Parametros totales | 34.660.610.688 (34,66 B) |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 tokens (configuración de referencia del autor) |
| Tipos de cuantizacion | ROCmFP4 (TYPE_101, 4,25 bpw) para expertos, atención, `token_embd.weight`; Q6_K (6,56 bpw) para `output.weight`; FP32 para routers, capas recurrentes, normas y sesgos. Media: 4,3 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`general.file_type` = 103, `Q4_0_ROCMFP4_FAST`), 17,37 GiB; repo de 18,6 GB |

Otros datos relevantes del repositorio: 633 descargas, 2 likes, creado el 2026-08-27 y actualizado el 2026-12-30; modelo base declarado: peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF y ornith-ai/Ornith-1.5-35B-A3B (relación "quantized").

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de transformer con 34,66 B de parámetros totales, del cual solo se activa una fracción por token según el enrutamiento de los routers (almacenados en FP32). La model card menciona explícitamente "recurrent layers" además de las capas de atención y de expertos, lo que apunta a un diseño híbrido con componentes recurrentes/lineales, aunque la información disponible no detalla el número de capas, el número exacto de expertos activos, la dimensión del hidden state ni la configuración de atención.

No hay información sobre el proceso de entrenamiento del modelo base Ornith-1.5-35B-A3B en la información proporcionada: no se indica número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Respecto al funcionamiento con razonamiento extendido, el autor indica que el modo "thinking" se controla por petición mediante `enable_thinking` en los `chat_template_kwargs`, y que su comando de referencia lo desactiva con `--think off`, lo que confirma que el modelo tiene una plantilla de chat con modo de pensamiento (etiquetas think en la plantilla).

La innovación técnica destacable de esta ficha no está en el entrenamiento, sino en la cuantización y el motor de inferencia: ROCmFP4 es un formato de 4 bits nativo para GPUs AMD (4,25 bpw, escala única por cada 32 pesos), y el motor Super Roc está ajustado para gfx1151, usando la apertura GTT como memoria de pesos compartida con la CPU. Además, se eleva la cabeza de salida (`output.weight`) a Q6_K para no dejar en 4 bits la capa por la que pasa cada token muestreado y cuyos errores impactan directamente en el argmax.

Advertencia de procedencia declarada por el autor: esta cuantización parte del GGUF `UD-Q8_K_XL` (35,81 GiB) publicado por peculiar-ragdoll, no de pesos BF16/F32, por lo que es "cuantización sobre cuantización" y resulta más pérdida que un Q4 construido desde precisión completa.

## Capacidades

- Generación de texto conversacional con plantilla de chat (tag `conversational`).
- Generación y asistencia de código en contexto de codificación agéntica (tag `agentic-coding`).
- Soporte de tool calling / function calling; el autor reporta 7/8 llamadas correctas tanto en modo requerido como automático.
- Modo de razonamiento ("thinking") activable por petición vía `chat_template_kwargs.enable_thinking`, desactivado por defecto en el comando de referencia.
- Caché de prompt: el autor reporta 6962 tok cacheados de 6986 en el segundo turno, lo que implica reutilización de prefijo en conversaciones multi-turno y llamadas agénticas.
- Ventana de contexto operativa de 131.072 tokens en la configuración medida.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Codificación agéntica local en un equipo de escritorio con Ryzen AI Max+ 395: el modelo ejecuta bucles de razonamiento con llamadas a herramientas (soporte de function calling) y contexto de 131.072 tokens, suficiente para cargar varios archivos de un repositorio pequeño o mediano en una sola sesión sin salir del equipo.
- Asistente de terminal con tool calling: los 7/8 de llamadas correctas en modo automático reportados lo hacen apto para flujos tipo agente que inspecciona ficheros, ejecuta comandos y aplica parches, manteniendo el modelo en memoria entre llamadas.
- Edición de código con contexto largo: con 131.072 tokens y caché de prefijo (6962/6986 tokens reutilizados en el segundo turno), el coste de reprocesar un prompt largo se reduce, lo que encaja con assistant embeddings sobre un proyecto fijo en una sesión de trabajo.
- Servidor de desarrollo privado sin nube: el modelo se puede exponer en 127.0.0.1:8080 con `superroc serve` y consumirlo como endpoint compatible con OpenAI (etiqueta `endpoints_compatible`) para prototipos de IDE o scripts internos, sin enviar código a terceros.
- Evaluación de MoE grandes en hardware integrado: caso de uso de investigación, comparando el comportamiento de un MoE de 34,7 B a 4 bits sobre memoria unificada (~215 GB/s) con los GGUFs de referencia en GPUs NVIDIA.
- Banco de pruebas de formatos de cuantización: ROCmFP4 frente a Q4_K_M/Q8 de los GGUFs originales de peculiar-ragdoll, para medir la pérdida añadida por la doble cuantización en tareas de código.
- Integración en Lemonade: el autor documenta `lemonade pull` y `lemonade chat` del modelo con el binario de llama.cpp de Super Roc, lo que permite usarlo desde una interfaz de chat local establecida en sistemas con GPU AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la información disponible. El autor sí publica mediciones de rendimiento del motor en Ryzen AI Max+ 395 (128 GB, Super Roc 0.20.0, una petición a la vez, medida el 2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 20 s |
| Prompt tok/s (p1k) | 1740,2 |
| Prompt tok/s (p8k) | 1841,5 |
| Generacion tok/s (p1k) | 74,82 |
| Generacion tok/s (p8k) | 68,04 |
| Generacion de codigo tok/s | 74,9 (media de 2 prompts de codigo) |
| Tool calls (requerido / auto) | 7/8 / 7/8 |
| Cache de prompt, turno 2 (cacheados / prompt) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Drafter (decodificacion especulativa) | desactivado |

El autor advierte explícitamente de que estas cifras corresponden a una GPU integrada con memoria unificada (Radeon 8060S sobre Ryzen AI Max+ 395, gfx1151) y no son comparables con GPUs discretas; no hay cifras publicadas para otras gamas (RDNA 3, RDNA 3.5, RDNA 4).

## Requisitos de hardware

- Memoria: el fichero ocupa 17,37 GiB (18,64 GB en disco, repo de 18,6 GB). En Strix Halo con 128 GB de memoria unificada sobra espacio para el modelo y el contexto de 131.072 tokens.
- GPU objetivo: Ryzen AI Max+ 395 con iGPU Radeon 8060S (gfx1151), donde el autor mide las cifras anteriores. La memoria se direcciona a través de HLG/GTT compartida con la CPU (~215 GB/s medidos).
- Otras GPUs AMD: build de vista previa (AMD Preview 1) para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). Sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, parte de las capas se quedan en memoria del sistema a menor velocidad.
- GPUs NVIDIA: no es el objetivo declarado; ROCmFP4 es un formato específico para AMD y no se documenta soporte en CUDA. Los GGUFs originales de peculiar-ragdoll serían la alternativa para NVIDIA.
- Despliegue: Super Roc (`superroc serve`, con `--context 131072`, `-t 0`, `--presence-penalty 0`, `--think off`), Lemonade apuntando al binario llama.cpp de Super Roc, o una build de llama.cpp del fork ROCmFPX (commit `d3ca537`, `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON`), que ya incluye `qwen35moe` y los tipos de tensor ROCmFP4.
- Latencia y throughput: según la tabla de mediciones del autor (1740-1841 tok/s de prompt, 68-75 tok/s de generación, con drafter desactivado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF (esta ficha) | 34,66 B (MoE) | 131.072 | ROCmFP4 4,25 bpw + Q6_K en lm head, 17,37 GiB | Apache 2.0 | Requantizado desde un Q8; dirigido a AMD gfx1151 y Super Roc |
| peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF | 34,66 B (MoE) | No disponible | `UD-Q8_K_XL` (35,81 GiB) y otros tiers | Apache 2.0 | Origen de esta cuantizacion; conversión GGUF original |
| ornith-ai/Ornith-1.5-35B-A3B | 34,66 B (MoE) | No disponible | No disponible | No disponible | Modelo base sin fine-tuning de Tiel-Coder |

No hay datos de benchmarks de calidad ni de rendimiento de los dos modelos comparables en la información disponible, por lo que no es posible establecer comparativas de calidad. Las únicas cifras de rendimiento disponibles son las del motor de esta ficha en concreto.

## Limitaciones y advertencias

- Doble cuantización: los pesos provienen de un GGUF `UD-Q8_K_XL`, no de BF16/F32, por lo que la pérdida acumulada es mayor que en un Q4 nativo de precisión completa. El propio autor admite que este hecho no se puede deducir del fichero.
- Formato no estándar: ROCmFP4 (TYPE_101) no es reconocido por Hugging Face, que muestra otra etiqueta de cuantización para el repo; hace falta el fork ROCmFPX o Super Roc para cargar los pesos.
- Dependencia de hardware: las cifras de rendimiento solo están medidas en Ryzen AI Max+ 395 (gfx1151). En otras GPUs AMD el soporte es de vista previa sin velocidades publicadas, y en NVIDIA no se documenta soporte.
- Ancho de banda limitado: incluso en el hardware objetivo, ~215 GB/s de memoria unificada es el techo de la generación (68-75 tok/s), lejos del throughput de GPUs discretas de mayor ancho de banda. No hay drafter activado en las mediciones.
- Concurrencia: las mediciones se hicieron con una sola petición a la vez; no hay datos de throughput bajo carga concurrente.
- Idiomas, sesgos y tasas de alucinación: no disponible. El autor no documenta evaluación de sesgos ni de calidad de salida más allá de pruebas informales de tool calling.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base ornith-ai/Ornith-1.5-35B-A3B, cuya licencia no consta en la información disponible.
- Etiqueta de razón: el modo thinking está desactivado en el comando de referencia; solo se activa por petición con `enable_thinking`, por lo que el comportamiento por defecto es respuesta directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF
- GGUF de origen (fine-tune y conversión original): https://huggingface.co/peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes en otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
