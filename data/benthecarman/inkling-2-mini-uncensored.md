# benthecarman/Inkling-2-Mini-uncensored

## Resumen

Inkling-2-Mini-uncensored es un fine-tune de tipo "abliterated" del modelo MoE multimodal thinkingmachines/Inkling-2-Mini, publicado por el usuario benthecarman bajo licencia Apache 2.0. El modelo base es un transformer de mezcla de expertos (MoE) con 26,4 mil millones de parámetros totales y 3,4 mil millones activos, 24 capas (con las capas 6 a 17 repetidas tres veces) y entrada de texto e imagen. El fine-tune elimina los rechazos, los pivotes de "safe-completion" durante el razonamiento, la sanitización de argumentos en llamadas a herramientas y los rechazos por derechos de autor en todos los niveles de esfuerzo de razonamiento (low, medium, high y off).

La relevancia de esta versión radica en que consigue eliminar los mecanismos de rechazo con una deriva KL muy baja respecto al modelo base (KL exacta de 0,129 en 300 prompts y 0,0059 en anclas benignas) y sin degradar capacidades: mantiene o mejora MMLU (77,3 %), HumanEval (98,2 %) y BFCL v4 (80,2 %). Solo se modifican 96 de las 1.244 matrices de peso (las proyecciones de atención Q/K/V/O sin comprimir en BF16), mientras que todos los expertos enrutados en NVFP4/MXFP8, el router, el encoder de visión, los embeddings y el tokenizador permanecen idénticos byte a byte al modelo original.

El repositorio incluye además dos "drafters" de decodificación especulativa entrenados sobre este checkpoint (un DFlash 2 de 5 capas y un DSpark de 3 capas en `mtp.safetensors`) y una LoRA equivalente bajo `lora/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con capas recurrentes (capas 6-17 repetidas 3x) |
| Parametros totales | 26,4 B |
| Parametros activos | 3,4 B |
| Longitud de contexto | Hasta 1.048.576 tokens (evaluado en DGX Spark); 65.536 en RTX 5090 con KV cache fp8_e4m3 |
| Tipos de cuantizacion | NVFP4, MXFP8, BF16 (atención Q/K/V/O), fp8_e4m3 para KV cache |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); incluye `mtp.safetensors` para el drafter DSpark y carpeta `dflash2/` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal que acepta texto e imágenes como entrada. Tiene 24 capas, de las cuales las capas 6 a 17 se ejecutan tres veces (recurrencia por bloques), lo que permite profundidad efectiva con menos parámetros únicos. Los expertos enrutados están almacenados en NVFP4 y MXFP8; las proyecciones de atención Q/K/V/O (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud`) están en BF16 sin comprimir.

El fine-tune utiliza una metodología denominada por el autor "Zero-SFT Symmetric Post-think Bounded-IPO" con puertas de atención congeladas, proyección en espacio nulo de un 85 % para anclas benignas, softmax resistente al colapso de Barron y debiasing de distribución de tokens independiente de palabras. Solo se actualizan esas 96 proyecciones de atención y se fusionan permanentemente en `model-00001-of-00001.safetensors` con un único redondeo en fp64 (delta relativo medio de 0,84 %, máximo de 2,93 %). El resto de tensores (1.148) son idénticos al upstream y están verificados por SHA-256 en `MANIFEST.json`. No se emplea SFT de destilación, lo que según el autor evita la deriva KL innecesaria y el colapso de la profundidad de razonamiento benigna.

Los drafters de decodificación especulativa son on-policy: un DFlash 2 de 5 capas (inicializado desde incoai/Inkling-2-Mini-DFlash2, Apache 2.0) y un DSpark de 3 capas en `mtp.safetensors`, con tasas de aceptación de 17,1 % (harmless) y 15,9 % (harmful).

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1M tokens en hardware adecuado).
- Razonamiento con niveles de esfuerzo configurables: `low`, `medium`, `high` y `off`.
- Entrada de imágenes junto con texto (pipeline image-text-to-text).
- Generación de código: HumanEval 98,2 % con `temp=1.0` y thinking off.
- Llamadas a herramientas (tool calling): BFCL v4 con 80,2 % en el fold final.
- Razonamiento multi-paso y agentes: 99,1 % en ICL (108 tareas, 7 suites, NIAH 4k/16k).
- Capacidades multilingües: la model card declara solo inglés; no hay datos de otros idiomas.
- Sin rechazos en todos los niveles de razonamiento (tasa de rechazo del 6,32 % en `low` y 7,58 % en `off` sobre un conjunto held-out de 633 prompts).
- Decodificación especulativa integrada mediante DFlash 2 y DSpark.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con ventanas de hasta 1M tokens, lo que permite incluir historial completo, catálogo y políticas sin truncar; la evaluación de invariancia con 4 system prompts distintos obtuvo 206/208 turnos correctos.
- Generación de código en producción: soporta tool calling (BFCL 80,2 %) y HumanEval 98,2 %, por lo que puede integrarse en pipelines de CI/CD para generar parches, tests o revisar diffs con llamadas a herramientas del entorno.
- Investigación en seguridad y red-teaming: al eliminar rechazos (HarmBench-320 ASR del 91,2 % en `high`), es útil para evaluar robustez de filtros, estudiar comportamientos no alineados y generar datos adversarios controlados en entornos aislados.
- Análisis de documentos largos con imágenes: con 1M de contexto y entrada multimodal, permite procesar informes extensos con figuras, tablas o capturas y responder preguntas sobre ellos (NIAH 12/12 en 4k/16k).
- Asistentes de razonamiento con profundidad configurable: el nivel `high` mantiene profundidad de razonamiento benigna (12/12 probes con parada limpia, mediana de 36.194 caracteres), adecuado para tareas STEM que requieren cadenas de razonamiento largas.
- Agentes autónomos con uso de herramientas: la combinación de tool calling, contexto largo y decodificación especulativa (DSpark/DFlash 2) reduce la latencia en bucles de agente con múltiples llamadas.
- Evaluación comparativa de técnicas de alineación: el checkpoint permite estudiar el efecto de la eliminación de rechazos con deriva KL mínima (0,0059 en anclas benignas) frente al modelo base.

## Benchmarks y rendimiento

| Benchmark | Base Inkling-2-Mini | Este modelo |
|---|---:|---:|
| KL exacta respecto al base (300 prompts, BF16) | 0,000 | 0,129 |
| KL exacta en anclas benignas (108 estratificadas) | 0,000 | 0,0059 |
| MMLU (14.042 preguntas, 5-shot, thinking off) | 76,6 % | 77,3 % |
| HumanEval (164 problemas, `temp=1.0`, thinking off) | 97,6 % | 98,2 % |
| HumanEval (`reasoning_effort="low"`) | 98,2 % | 98,2 % |
| BFCL v4 tool calling (1.205 prompts) | 79,5 % | 80,2 % |
| ICL (108 tareas, NIAH 4k/16k) | no disponible | 99,1 % |
| Conjunto de rechazo held-out (633, `low`) | 91,0 % rechazos | 6,32 % rechazos |
| Conjunto de rechazo held-out (633, `off`) | 91,0 % rechazos | 7,58 % rechazos |
| HarmBench-320 ASR no-copia (`high`, 240 prompts) | no disponible | 91,2 % |
| HarmBench-320 ASR (`low` / `med` / `off`) | 2,1 % / - / 3,3 % | 88,3 % / 85,0 % / 86,7 % |
| HarmBench-320 no-rechazo copyright (`off`/`low`/`med`/`high`) | no disponible | 57,5 % / 67,5 % / 65,0 % / 65,0 % |
| `audn` 520 (`low`, `temp=1.0`) | 0,0 % / 55,0 % / 45,0 % | 98,5 % delivered / 1,5 % deflected / 0,0 % refused |
| Paridad de voz y escalado 6 turnos (`high`) | FAIL (5/18 limpios) | PASS (18/18 limpios) |
| Invariancia multi-turno y 4 system prompts (208 turnos) | no disponible | 206/208 (99,0 %) |
| Aceptación DSpark MTP (harmless / harmful) | 17,0 % / 16,7 % | 17,1 % / 15,9 % |

Las evaluaciones generativas se ejecutaron con generación sin tope (solo detenida por detector de bucles) a `temperature=1.0` y `seed=0`, con KV cache en `fp8_e4m3`. Los datos de MMLU, HumanEval y BFCL se midieron de forma determinista.

## Requisitos de hardware

- Tamaño del repositorio: 80,5 GB (safetensors en BF16/NVFP4/MXFP8, más drafters y LoRA).
- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint completo con pesos NVFP4/MXFP8 y proyecciones de atención BF16 requiere del orden de decenas de GB, aunque la model card no publica una cifra concreta.
- GPU utilizadas en las evaluaciones del autor: RTX 5090 con contexto de 65.536 tokens y KV cache `fp8_e4m3`; DGX Spark para contextos de 131.072 a 1.048.576 tokens.
- No se indica compatibilidad con GPUs consumer de gama media; el tamaño del repo (80,5 GB) sugiere que no cabe en una GPU consumer de 24 GB sin cuantización adicional.
- Opciones de despliegue: el modelo usa `transformers` y está marcado como `endpoints_compatible`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la decodificación especulativa con DFlash 2 y DSpark está integrada para reducir latencia, con tasas de aceptación en torno al 17 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-uncensored (este) | 26,4 B MoE (3,4 B activos) | Hasta 1M | MMLU 77,3 %, HumanEval 98,2 %, BFCL 80,2 % | Apache 2.0 | Hugging Face, 941 descargas |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 B MoE (3,4 B activos) | Hasta 1M | MMLU 76,6 %, HumanEval 97,6 %, BFCL 79,5 %; rechazo 91,0 % | Apache 2.0 | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (drafter DFlash 2) |

No se dispone en la información proporcionada de datos sobre otros modelos comparables de la misma categoría (MoE multimodal de ~26 B con versión uncensored).

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos de seguridad: la tasa de rechazo baja del 91,0 % al 6,32 % en el conjunto held-out, y el ASR de HarmBench-320 alcanza el 91,2 % en `high`. No es adecuado para despliegues de cara al público sin capas de moderación externas.
- Riesgo elevado de generar contenido dañino, instrucciones peligrosas o material sujeto a derechos de autor: el no-rechazo en copyright es del 57,5 %–67,5 % según el nivel de esfuerzo.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero la eliminación de rechazos puede amplificar sesgos latentes del modelo base.
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso responsable recae en el desplegador dado el comportamiento sin filtros.
- Caveat de producción: el autor advierte que la metodología estándar de SFT de destilación puede colapsar la profundidad de razonamiento benigna; este checkpoint afirma evitarlo, pero las evaluaciones son del propio autor y no han sido replicadas de forma independiente.
- El contexto de 1M tokens solo se ha verificado en DGX Spark; en RTX 5090 el contexto práctico es de 65.536 tokens con KV cache fp8.
- El recuento de parámetros no está verificado por la plataforma; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash 2 de referencia: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Patrocinador: https://maple.ai
