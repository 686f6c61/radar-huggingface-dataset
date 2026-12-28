# ggufvault/SmolLM3-3B-Base-GGUF

## Resumen

SmolLM3-3B-Base-GGUF es la versión cuantizada en formato GGUF del modelo base SmolLM3-3B-Base de HuggingFaceTB, publicada por el usuario ggufvault el 22 de diciembre de 2026. Se trata de un modelo de generación de texto de 3.075 millones de parámetros (aproximadamente 3,08 mil millones) con arquitectura SmolLM3ForCausalLM, una ventana de contexto máxima de 65.536 tokens y licencia Apache 2.0.

El problema que resuelve es el despliegue local de un modelo de 3B con contexto largo (64K) sin necesidad de infraestructura GPU de datacenter: los ficheros GGUF permiten ejecutar el modelo en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, además de versiones para transformers.js y ONNX. La disponibilidad de cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) permite ajustar el consumo de memoria entre aproximadamente 3,5 GB y 12 GB según la precisión elegida.

Es relevante ahora porque el modelo base destaca en razonamiento, conocimiento y contexto largo dentro de su categoría de 3B, y esta versión cuantizada lleva esas capacidades a portátiles y equipos de consumo con licencia permisiva Apache 2.0, además de soportar ocho idiomas (inglés, francés, español, italiano, portugués, chino, árabe y ruso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3ForCausalLM (transformer causal) |
| Parametros totales | 3.075.098.624 (3,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticos); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | en, fr, es, it, pt, zh, ar, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo principal); también ONNX y transformers.js según tags |

## Arquitectura y entrenamiento

El modelo base es SmolLM3-3B-Base de HuggingFaceTB, un transformer causal de 3,08B parámetros con una ventana de contexto máxima de 64K tokens. Esta versión no ha sido reentrenada: es una conversión de cuantización estática K-Quant realizada con llama.cpp a partir de los pesos originales del modelo base. El repo ocupa 10,2 GB y contiene múltiples ficheros GGUF correspondientes a cada nivel de cuantización.

La cuantización emplea un corpus de calibración denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por una mezcla estratificada de datos multi-dominio: Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, cubriendo chat multi-turno, function/tool calling, razonamiento matemático con cadena de pensamiento y código Python. No consta en la información disponible si el modelo base recibió RLHF, DPO u otra fase de alineación, ni el número de tokens de entrenamiento del modelo base.

## Capacidades

- Generación de texto autoregresiva en ocho idiomas (inglés, francés, español, italiano, portugués, chino, árabe y ruso).
- Razonamiento y sentido común evaluado en tareas como HellaSwag, ARC-CF, Winogrande, CommonsenseQA, PIQA, OpenBookQA y BoolQ.
- Conocimiento enciclopédico evaluado con MMLU-CF y MMLU Pro (CF y MCF).
- Matemáticas con evaluación en MATH (4-shot) y GSM8K (5-shot).
- Generación y comprensión de código con resultados en HumanEval+ y MBPP+.
- Procesamiento de contexto largo hasta 64K tokens, evaluado con Ruler 32k/64k/128k.
- Compatible con tool calling y function calling a nivel de infraestructura de despliegue (el corpus de calibración incluye datos de herramientas, y la ficha etiqueta el modelo para uso con llama.cpp, Ollama, LM Studio).
- Ejecutable en entornos locales y client-side vía transformers.js y ONNX según los tags del repositorio.
- Etiquetas think: la model card no menciona etiquetas de razonamiento; el modelo base se presenta como Base (no instruct), por lo que no hay modo de pensamiento explícito documentado.

## Casos de uso

- Atención al cliente localizada: el modelo puede gestionar conversaciones multi-turno en ocho idiomas, incluido español, gracias a su ventana de 64K tokens; la versión Q4_K_M de ~3,5 GB permite desplegarlo en un servidor modesto atendiendo a usuarios sin enviar datos a la nube.
- Resumen y extracción de información en documentos largos: los 65.536 tokens de contexto permiten procesar informes extensos o contratos completos en una sola pasada, evaluado con Ruler 64k (67,85) y Ruler 128k (61,03).
- Generación de código en pipelines locales: los resultados de HumanEval+ (30,48) y MBPP+ (52,91) son suficientes para autocompletado y generación de scripts auxiliares, integrándose en Ollama o llama.cpp con function calling para consultar APIs internas.
- Asistencia en matemáticas educativas: GSM8K 5-shot de 67,63 permite resolver problemas aritméticos de primaria y secundaria; el corpus de calibración incluye gsm8k, lo que refuerza esta capacidad tras la cuantización.
- Prototipado rápido en investigación NLP: al ser un modelo base con licencia Apache 2.0 y pesos GGUF, sirve para fine-tuning con LoRA o para comparativas reproducibles entre cuantizaciones sin coste de licencia.
- Ejecución en cliente (web/escritorio): las variantes ONNX y transformers.js permiten inferencia en navegador o en aplicaciones Electron para funciones de autocompletado o resumen sin backend.
- Aplicaciones multilingües en Europa: el modelo cubre fr, es, it y pt con resultados competitivos en Global MMLU-CF (español 38,51; italiano 36,99; portugués 36,88), adecuado para clasificación o generación de contenido en mercados europeos.

## Benchmarks y rendimiento

Los datos provienen de la model card del modelo base (SmolLM3-3B-Base), por lo que corresponden a los pesos sin cuantizar; la model card no publica evolución de benchmarks tras la cuantización.

| Categoría | Métrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2 3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Razonamiento y sentido común | HellaSwag | **76,15** | 74,19 | 75,52 | 60,52 | 74,37 |
| | ARC-CF (media) | **65,61** | 59,81 | 58,58 | 55,88 | 62,11 |
| | Winogrande | 58,88 | **61,41** | 58,72 | 57,06 | 59,59 |
| | CommonsenseQA | 55,28 | 49,14 | **60,60** | 48,98 | 52,99 |
| Conocimiento | MMLU-CF (media) | 44,13 | 42,93 | 41,32 | 39,11 | **47,65** |
| | MMLU Pro CF | 19,61 | 16,66 | 16,42 | 18,04 | **24,92** |
| | MMLU Pro MCF | 32,70 | 31,32 | 25,07 | 30,39 | **41,07** |
| | PIQA | **78,89** | 78,35 | 78,51 | 75,35 | 77,58 |
| | OpenBookQA | 40,60 | 40,20 | 42,00 | 36,40 | **42,40** |
| | BoolQ | **78,99** | 73,61 | 75,33 | 74,46 | 74,28 |
| Código y matemáticas | HumanEval+ | 30,48 | 34,14 | 25,00 | 43,29 | **54,87** |
| | MBPP+ | 52,91 | 52,11 | 38,88 | 59,25 | **63,75** |
| | MATH (4-shot) | 46,10 | 40,10 | 7,44 | 41,64 | **51,20** |
| | GSM8K (5-shot) | 67,63 | 70,13 | 25,92 | 65,88 | **74,14** |
| Contexto largo | Ruler 32k | 76,35 | 75,93 | 77,58 | 70,63 | **83,98** |
| | Ruler 64k | 67,85 | 64,90 | **72,93** | 57,18 | 60,29 |
| | Ruler 128k | 61,03 | 62,23 | **71,30** | 43,03 | 47,23 |

Resultados multilingües del modelo base (selección de la model card):

| Idioma | Métrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2 3B | Qwen3-4B-Base |
|---|---|---|---|---|---|
| Español | MLMM Hellaswag | **65,85** | 58,25 | 59,39 | 61,85 |
| | Belebele | 47,00 | 48,88 | 47,00 | **50,33** |
| | Global MMLU (CF) | 38,51 | 35,84 | 35,60 | **41,22** |
| | Flores-200 (5-shot) | 48,25 | 50,00 | 44,45 | **50,16** |
| Francés | MLMM Hellaswag | **63,94** | 57,47 | 57,66 | 61,00 |
| | Global MMLU (CF) | 38,37 | 34,22 | 33,71 | **41,80** |
| Italiano | MLMM Hellaswag | **62,49** | 53,21 | 54,96 | 58,76 |
| | Global MMLU (CF) | 36,99 | 33,91 | 32,79 | **39,26** |
| Portugués | MLMM Hellaswag | **63,22** | 57,38 | 56,84 | 59,89 |
| | Global MMLU (CF) | 36,88 | 34,72 | no disponible | **no disponible** |

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 aproximadamente 3,5 GB de pesos (más overhead de KV cache, que crece con la longitud de contexto); Q6_K aproximadamente 2,7-3 GB; Q5_K_M aproximadamente 2,2-2,5 GB; Q4_K_M aproximadamente 2-2,5 GB. Con 64K tokens de contexto, el KV cache puede añadir varios GB adicionales, por lo que se recomienda GPU con 8-12 GB para uso de contexto largo intensivo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 (sobredimensionadas para este tamaño; útiles si se necesita alto batch o contexto 64K).
- ¿Cabe en consumer GPU? Sí. Cualquier GPU con 4 GB o más puede ejecutar Q4_K_M o Q5_K_M con contexto moderado; Q8_0 requiere 4-6 GB. También es viable en CPU con llama.cpp (rendimiento menor pero funcional con 8 GB de RAM).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (citados en la model card); transformers.js y ONNX para entornos cliente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B-Base (este, en GGUF) | 3,08B | 64K | Apache 2.0 | HellaSwag 76,15; MMLU-CF 44,13; Ruler 64k 67,85 | GGUF en Hugging Face (QA, Q6, Q5, Q4) |
| Qwen2.5-3B | ~3B | no disponible en la ficha | no disponible en la ficha | HellaSwag 74,19; HumanEval+ 34,14; GSM8K 70,13 | Referencia en tabla del modelo base |
| Llama3.2 3B | ~3B | no disponible en la ficha | no disponible en la ficha | Ruler 64k 72,93; Ruler 128k 71,30; CommonsenseQA 60,60 | Referencia en tabla del modelo base |
| Qwen3-4B-Base | ~4B | no disponible en la ficha | no disponible en la ficha | HumanEval+ 54,87; MMLU-CF 47,65; Ruler 32k 83,98 | Referencia en tabla del modelo base |

SmolLM3-3B destaca frente a Qwen2.5-3B y Llama3.2 3B en HellaSwag, MMLU-CF, BoolQ y en varios benchmarks multilingües (MLMM Hellaswag en español, francés, italiano y portugués). Queda por detrás de Qwen3-4B-Base en código, matemáticas y MMLU, y por detrás de Llama3.2 3B en contexto largo por encima de 64K.

## Limitaciones y advertencias

- Es un modelo Base, no Instruct: no tiene instrucciones, chat template de alineación ni guardarraíles de seguridad de fábrica; requiere fine-tuning supervisado o prompts cuidados antes de uso en producción.
- Riesgo de alucinación inherente a modelos de 3B: el conocimiento paramétrico es limitado (MMLU-CF 44,13) y no debe usarse como fuente de verdad sin verificación externa.
- Los benchmarks publicados corresponden al modelo base sin cuantizar; las cuantizaciones Q4_K_M y Q5_K_M pueden degradar ligeramente los resultados, especialmente en tareas de código y matemáticas. No se publican mediciones de la pérdida de calidad tras cuantizar.
- El contexto máximo de 64K es efectivo en Ruler 64K (67,85), pero el modelo pierde notablemente en configuraciones de 128K (61,03), por lo que no debe usarse por encima de la ventana declarada.
- Idiomas: no se han publicado datos de rendimiento para árabe, chino ni ruso en la model card aunque figuran en la lista de idiomas; el soporte real en esos idiomas es, por tanto, no verificado.
- Licencia Apache 2.0: permite uso comercial y modificaciones sin obligación de compartir derivados, pero requiere mantener avisos de licencia y de cambio. No hay restricciones específicas documentadas adicionales.
- Tamaño de repo de 10,2 GB: la descarga completa incluye varias cuantizaciones; para solo una, seleccionar el fichero concreto.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información proporcionada.
- Etiquetas de razonamiento: no se mencionan etiquetas think en la model card; no hay modo de razonamiento extendido documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/SmolLM3-3B-Base-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Repositorio de iQuants: https://huggingface.co/ggufvault/SmolLM3-3B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
